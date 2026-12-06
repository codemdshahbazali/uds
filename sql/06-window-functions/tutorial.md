# 06 - Window Functions: Complete Tutorial

> [!NOTE]
> **Audience:** learners comfortable with `GROUP BY` and joins, and anyone preparing for ranking, running-total and "top N per group" interview questions.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** every example runs on the shared practice dataset; no other setup is needed.
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql` and compare your result with the `output` block.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md), then compare with chapter 13.

## Table of contents

- [0. Setup](#0-setup)
- [1. What is a window function? (Beginner)](#1-what-is-a-window-function-beginner)
- [2. PARTITION BY and ORDER BY inside OVER (Beginner)](#2-partition-by-and-order-by-inside-over-beginner)
- [3. Ranking: ROW_NUMBER, RANK, DENSE_RANK (Beginner)](#3-ranking-row_number-rank-dense_rank-beginner)
- [4. Looking at neighbours: LAG and LEAD (Beginner)](#4-looking-at-neighbours-lag-and-lead-beginner)
- [5. Running totals (Intermediate)](#5-running-totals-intermediate)
- [6. Window frames: ROWS, RANGE, GROUPS (Intermediate)](#6-window-frames-rows-range-groups-intermediate)
- [7. NTILE, FIRST_VALUE, LAST_VALUE, NTH_VALUE (Intermediate)](#7-ntile-first_value-last_value-nth_value-intermediate)
- [8. Filtering on a window result (Intermediate)](#8-filtering-on-a-window-result-intermediate)
- [9. The LAST_VALUE surprise (Advanced)](#9-the-last_value-surprise-advanced)
- [10. Moving averages (Advanced)](#10-moving-averages-advanced)
- [11. Reusing definitions with the WINDOW clause (Advanced)](#11-reusing-definitions-with-the-window-clause-advanced)
- [12. Top N per group and performance (Advanced)](#12-top-n-per-group-and-performance-advanced)
- [13. Solving this section's programming problems](#13-solving-this-sections-programming-problems)
- [14. Interview Q&A](#14-interview-qa)
- [15. Cheat sheet, common mistakes and further reading](#15-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md): run `schema.sql` in your database and open `psql`.

> [!TIP]
> Re-running `schema.sql` resets every table to its original state. Do it whenever you want a clean slate.

> [!TIP]
> Run `\pset null NULL` in `psql` first so that `NULL` prints as the word `NULL` instead of an empty cell. The outputs below use it.

Quick check:

```sql
SELECT count(*) AS payments FROM payments;
```

```output
 payments
----------
        7
(1 row)
```

## 1. What is a window function? (Beginner)

### 1.1 Analogy: a class photo with everyone's rank written underneath

`GROUP BY` is like asking each class for its average score and handing back one line per class: the individual students vanish. A **window function** is like keeping the full class photo and writing the class average under **every** student. You still see every row, and each row also sees a calculation over "its window" of related rows.

Compare. With `GROUP BY`, one row per department:

```sql
SELECT dept_id, avg(salary) AS dept_avg
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
ORDER BY dept_id;
```

```output
 dept_id |      dept_avg
---------+---------------------
       1 | 120000.000000000000
       2 |  90000.000000000000
       3 |  65000.000000000000
(3 rows)
```

With a window function, one row per employee, plus the department average next to each:

```sql
SELECT name, dept_id, salary,
       avg(salary) OVER (PARTITION BY dept_id) AS dept_avg
FROM employees
WHERE dept_id IS NOT NULL
ORDER BY dept_id, emp_id;
```

```output
 name  | dept_id |  salary   |      dept_avg
-------+---------+-----------+---------------------
 Alice |       1 | 150000.00 | 120000.000000000000
 Bob   |       1 | 120000.00 | 120000.000000000000
 Carol |       1 | 120000.00 | 120000.000000000000
 Dave  |       1 |  90000.00 | 120000.000000000000
 Eve   |       2 | 110000.00 |  90000.000000000000
 Frank |       2 |  80000.00 |  90000.000000000000
 Grace |       2 |  80000.00 |  90000.000000000000
 Heidi |       3 |  70000.00 |  65000.000000000000
 Ivan  |       3 |  60000.00 |  65000.000000000000
(9 rows)
```

The recipe is `function(...) OVER (window definition)`. The `OVER` keyword is what turns an ordinary function into a window function. Any aggregate (`sum`, `avg`, `count`, `min`, `max`) can be used this way, and there are dedicated window functions (`ROW_NUMBER`, `RANK`, `LAG`, ...).

| | `GROUP BY` aggregate | Window function |
|---|----------------------|-----------------|
| Rows returned | One per group | Same as the input |
| Can show detail columns next to the calculation | No (only grouped columns) | Yes |
| Cross-row calculations (rank, running total, previous row) | No | Yes |

**Common mistake:** trying to mix a plain aggregate with detail columns (`SELECT name, avg(salary) FROM employees`), which fails with "column must appear in the GROUP BY clause". Add `OVER (...)`.

**Your turn:** show every product's `product_name`, `price` and the average price of its `category` next to it.

<details>
<summary>Answer</summary>

```sql
SELECT product_name, price,
       avg(price) OVER (PARTITION BY category) AS category_avg
FROM products
ORDER BY product_id;
```

</details>

## 2. PARTITION BY and ORDER BY inside OVER (Beginner)

### 2.1 Analogy: separate queues, each in order

`PARTITION BY` splits the rows into independent queues (one per department). `ORDER BY` inside `OVER` decides the order of people **within each queue**. The calculation restarts for every partition.

- No `PARTITION BY`: the whole result is one partition.
- No `ORDER BY`: the order is unspecified and a plain aggregate sees the whole partition.
- With `ORDER BY`: functions that depend on position (ranking, `LAG`, running totals) become meaningful.

```sql
SELECT dept_id, name, salary,
       count(*) OVER ()                         AS everyone,
       count(*) OVER (PARTITION BY dept_id)     AS in_my_dept
FROM employees
WHERE dept_id IN (2, 3)
ORDER BY dept_id, emp_id;
```

```output
 dept_id | name  |  salary   | everyone | in_my_dept
---------+-------+-----------+----------+------------
       2 | Eve   | 110000.00 |        5 |          3
       2 | Frank |  80000.00 |        5 |          3
       2 | Grace |  80000.00 |        5 |          3
       3 | Heidi |  70000.00 |        5 |          2
       3 | Ivan  |  60000.00 |        5 |          2
(5 rows)
```

Here `OVER ()` means "all rows that survived the `WHERE`" (5 people), while `PARTITION BY dept_id` counts only the person's department.

> [!NOTE]
> Window functions run **after** `WHERE`, `GROUP BY` and `HAVING`, and before the final `ORDER BY` and `LIMIT`. So they only see rows that passed the filter.

The `ORDER BY` inside `OVER` is separate from the query's final `ORDER BY`; the first defines the calculation, the second only sorts the output.

**Common mistake:** relying on the order rows happen to come back in. Always give the window an `ORDER BY` when order matters, and also give the query a final `ORDER BY` if you need sorted output.

**Your turn:** for each customer show `name`, `city` and how many customers live in the same city.

<details>
<summary>Answer</summary>

```sql
SELECT name, city,
       count(*) OVER (PARTITION BY city) AS in_my_city
FROM customers
ORDER BY customer_id;
```

</details>

## 3. Ranking: ROW_NUMBER, RANK, DENSE_RANK (Beginner)

### 3.1 Analogy: a race where two runners tie

Three functions number the rows of each partition by the `ORDER BY`, but they treat **ties** differently:

| Function | Ties | Example for salaries 150, 120, 120, 90 |
|----------|------|----------------------------------------|
| `ROW_NUMBER()` | Never tie; arbitrary tiebreak | 1, 2, 3, 4 |
| `RANK()` | Tie, then **skip** numbers (Olympic medals) | 1, 2, 2, 4 |
| `DENSE_RANK()` | Tie, **no gaps** | 1, 2, 2, 3 |

Engineering side by side:

```sql
SELECT name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_num,
       RANK()       OVER (ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rnk
FROM employees
WHERE dept_id = 1
ORDER BY salary DESC, name;
```

```output
 name  |  salary   | row_num | rnk | dense_rnk
-------+-----------+---------+-----+-----------
 Alice | 150000.00 |       1 |   1 |         1
 Bob   | 120000.00 |       2 |   2 |         2
 Carol | 120000.00 |       3 |   2 |         2
 Dave  |  90000.00 |       4 |   4 |         3
(4 rows)
```

Bob and Carol tie at 120000. `RANK` gives them both 2 and jumps to 4 for Dave; `DENSE_RANK` gives Dave 3.

> [!TIP]
> `ROW_NUMBER` with ties is non-deterministic: Bob and Carol could swap numbers between runs. Add a unique tiebreaker to the window `ORDER BY` (for example `salary DESC, emp_id`) whenever you need stable results.

Ranking inside each partition is just `PARTITION BY` plus `ORDER BY`:

```sql
SELECT dept_id, name, salary,
       RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk
FROM employees
WHERE dept_id = 3
ORDER BY dept_id, rnk;
```

```output
 dept_id | name  |  salary  | rnk
---------+-------+----------+-----
       3 | Heidi | 70000.00 |   1
       3 | Ivan  | 60000.00 |   2
(2 rows)
```

**Common mistake:** using `ROW_NUMBER` when ties should share a rank (it hides ties), or `RANK` when you need "second highest distinct value" (the gap means rank 2 may not exist; use `DENSE_RANK`).

**Your turn:** which function would you use to find "the 2nd highest distinct salary" and why?

<details>
<summary>Answer</summary>

`DENSE_RANK() = 2`. With `RANK`, ties at the top would push the next value to rank 3 and nothing would equal 2. With `ROW_NUMBER`, a tie at the top would return a duplicate of the highest salary.

</details>

## 4. Looking at neighbours: LAG and LEAD (Beginner)

### 4.1 Analogy: glancing at the person before and after you in the queue

`LAG(col)` returns the value from the **previous** row of the partition (in the window order). `LEAD(col)` returns the value from the **next** row. If there is no such row you get `NULL`.

```sql
SELECT payment_date, amount,
       LAG(amount)  OVER (ORDER BY payment_date) AS previous_amount,
       LEAD(amount) OVER (ORDER BY payment_date) AS next_amount
FROM payments
ORDER BY payment_date;
```

```output
 payment_date | amount  | previous_amount | next_amount
--------------+---------+-----------------+-------------
 2024-04-02   | 1050.00 |            NULL |      600.00
 2024-04-11   |  600.00 |         1050.00 |       50.00
 2024-04-16   |   50.00 |          600.00 |     1000.00
 2024-05-21   | 1000.00 |           50.00 |      125.00
 2024-05-26   |  125.00 |         1000.00 |      150.00
 2024-06-02   |  150.00 |          125.00 |      100.00
 2024-06-11   |  100.00 |          150.00 |        NULL
(7 rows)
```

Both accept an offset and a default: `LAG(amount, 2, 0)` looks two rows back and returns 0 instead of `NULL` when there is none.

```sql
SELECT payment_date, amount,
       amount - LAG(amount, 1, 0) OVER (ORDER BY payment_date) AS change_from_previous
FROM payments
ORDER BY payment_date
LIMIT 3;
```

```output
 payment_date | amount  | change_from_previous
--------------+---------+----------------------
 2024-04-02   | 1050.00 |              1050.00
 2024-04-11   |  600.00 |              -450.00
 2024-04-16   |   50.00 |              -550.00
(3 rows)
```

Typical uses: day-over-day or month-over-month change, gaps between events, comparing a row with its predecessor.

**Common mistake:** forgetting `PARTITION BY` when you compare within a group. Without it the first row of department 2 would "see" the last row of department 1 as its previous row.

**Your turn:** for each order show `order_id`, `order_date` and the number of days since that customer's previous order (`NULL` for their first order). Hint: dates subtract to integers.

<details>
<summary>Answer</summary>

```sql
SELECT order_id, customer_id, order_date,
       order_date - LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date) AS days_since_prev
FROM orders
ORDER BY customer_id, order_date;
```

</details>

## 5. Running totals (Intermediate)

### 5.1 Analogy: a bank balance after every transaction

A running (cumulative) total is a balance: after each payment, how much has come in so far? Use `sum(...) OVER (ORDER BY ...)`.

```sql
SELECT payment_date, amount,
       sum(amount) OVER (ORDER BY payment_date) AS running_total
FROM payments
ORDER BY payment_date;
```

```output
 payment_date | amount  | running_total
--------------+---------+---------------
 2024-04-02   | 1050.00 |       1050.00
 2024-04-11   |  600.00 |       1650.00
 2024-04-16   |   50.00 |       1700.00
 2024-05-21   | 1000.00 |       2700.00
 2024-05-26   |  125.00 |       2825.00
 2024-06-02   |  150.00 |       2975.00
 2024-06-11   |  100.00 |       3075.00
(7 rows)
```

Add `PARTITION BY` for a balance per group. Running order value per customer, using payments joined to orders:

```sql
SELECT o.customer_id, p.payment_date, p.amount,
       sum(p.amount) OVER (PARTITION BY o.customer_id ORDER BY p.payment_date) AS customer_running
FROM payments p
JOIN orders o ON o.order_id = p.order_id
ORDER BY o.customer_id, p.payment_date;
```

```output
 customer_id | payment_date | amount  | customer_running
-------------+--------------+---------+------------------
           1 | 2024-04-02   | 1050.00 |          1050.00
           1 | 2024-04-16   |   50.00 |          1100.00
           1 | 2024-05-21   | 1000.00 |          2100.00
           2 | 2024-04-11   |  600.00 |           600.00
           2 | 2024-05-26   |  125.00 |           725.00
           3 | 2024-06-11   |  100.00 |           100.00
           4 | 2024-06-02   |  150.00 |           150.00
(7 rows)
```

Why does adding `ORDER BY` turn a plain `sum` into a running total? Because of the **default frame**, explained in chapter 6.

**Common mistake:** a running total over a non-unique sort key. If two rows share the same `payment_date`, the default frame treats them as peers and both show the total including both of them (chapter 6).

**Your turn:** show a running count of orders by `order_date` (`order_id`, `order_date`, `orders_so_far`), with no ranking functions.

<details>
<summary>Answer</summary>

```sql
SELECT order_id, order_date,
       count(*) OVER (ORDER BY order_date, order_id) AS orders_so_far
FROM orders
ORDER BY order_date, order_id;
```

The extra `order_id` in the window ordering makes the sort key unique.

</details>

## 6. Window frames: ROWS, RANGE, GROUPS (Intermediate)

### 6.1 Analogy: a sliding viewing window on a conveyor belt

The **frame** is the slice of the partition each row looks at. Imagine a conveyor belt of rows and a viewing window around the current row. The syntax is:

```text
function(...) OVER (
    PARTITION BY ...
    ORDER BY ...
    ROWS | RANGE | GROUPS BETWEEN <start> AND <end>
)
```

with bounds `UNBOUNDED PRECEDING`, `n PRECEDING`, `CURRENT ROW`, `n FOLLOWING`, `UNBOUNDED FOLLOWING`.

| Mode | Counts in | "Current row" means | Typical use |
|------|-----------|---------------------|-------------|
| `ROWS` | Physical rows | This exact row | Moving averages, exact running totals |
| `RANGE` | Values of the `ORDER BY` column | This row **and all peers** with the same value | Time/value windows (`RANGE BETWEEN INTERVAL '7 days' PRECEDING AND CURRENT ROW`) |
| `GROUPS` | Groups of peer rows | The whole peer group | "This group and the previous group" |

**The default frame.** If the window has an `ORDER BY` and you give no frame, it is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`: from the start of the partition up to the current row **and its peers**. Without `ORDER BY`, the frame is the whole partition.

See peers in action with salary ties in Engineering (Bob and Carol both earn 120000):

```sql
SELECT name, salary,
       sum(salary) OVER (ORDER BY salary DESC)                                    AS default_frame,
       sum(salary) OVER (ORDER BY salary DESC ROWS UNBOUNDED PRECEDING)           AS rows_frame
FROM employees
WHERE dept_id = 1
ORDER BY salary DESC, name;
```

```output
 name  |  salary   | default_frame | rows_frame
-------+-----------+---------------+------------
 Alice | 150000.00 |     150000.00 |  150000.00
 Bob   | 120000.00 |     390000.00 |  270000.00
 Carol | 120000.00 |     390000.00 |  390000.00
 Dave  |  90000.00 |     480000.00 |  480000.00
(4 rows)
```

With the default (`RANGE`) frame, Bob and Carol both show 390000 because each includes its peer. With `ROWS`, Bob shows 270000 and Carol 390000 (strict row-by-row, but order between Bob and Carol is arbitrary).

`GROUPS` counts peer groups instead of rows. "This salary level and the one just above it":

```sql
SELECT name, salary,
       sum(salary) OVER (ORDER BY salary DESC
                         GROUPS BETWEEN 1 PRECEDING AND CURRENT ROW) AS this_and_previous_group
FROM employees
WHERE dept_id = 1
ORDER BY salary DESC, name;
```

```output
 name  |  salary   | this_and_previous_group
-------+-----------+-------------------------
 Alice | 150000.00 |               150000.00
 Bob   | 120000.00 |               390000.00
 Carol | 120000.00 |               390000.00
 Dave  |  90000.00 |               330000.00
(4 rows)
```

> [!NOTE]
> `RANGE` with numeric or date offsets (`RANGE BETWEEN 7 PRECEDING AND CURRENT ROW`) requires exactly one `ORDER BY` column. `GROUPS` has been available since PostgreSQL 11.

**Common mistake:** assuming the default frame is `ROWS`. For ordered windows it is `RANGE ... CURRENT ROW`, which includes peers. When you want an exact row-by-row running total, either write `ROWS UNBOUNDED PRECEDING` or make the sort key unique.

**Your turn:** compute a strict running total of `salary` ordered by `emp_id` for the whole company (`emp_id`, `salary`, `running_salary`).

<details>
<summary>Answer</summary>

```sql
SELECT emp_id, salary,
       sum(salary) OVER (ORDER BY emp_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_salary
FROM employees
ORDER BY emp_id;
```

</details>

## 7. NTILE, FIRST_VALUE, LAST_VALUE, NTH_VALUE (Intermediate)

### 7.1 Analogy: splitting a queue into groups and picking out specific people

- `NTILE(n)` deals the ordered rows into `n` buckets of (nearly) equal size, like splitting a class into quartiles. Earlier buckets get the extra rows when the count does not divide evenly.
- `FIRST_VALUE(col)` is the value in the first row of the frame, "who is at the front of the queue".
- `LAST_VALUE(col)` is the value in the last row of the frame (beware: chapter 9).
- `NTH_VALUE(col, n)` is the value in the n-th row of the frame (`NULL` if the frame is shorter).

Salary quartiles for all 10 employees (10 rows into 4 buckets gives sizes 3, 3, 2, 2):

```sql
SELECT name, salary,
       NTILE(4) OVER (ORDER BY salary DESC, emp_id) AS quartile
FROM employees
ORDER BY salary DESC, emp_id;
```

```output
 name  |  salary   | quartile
-------+-----------+----------
 Alice | 150000.00 |        1
 Bob   | 120000.00 |        1
 Carol | 120000.00 |        1
 Eve   | 110000.00 |        2
 Dave  |  90000.00 |        2
 Frank |  80000.00 |        2
 Grace |  80000.00 |        3
 Heidi |  70000.00 |        3
 Ivan  |  60000.00 |        4
 Judy  |  50000.00 |        4
(10 rows)
```

Compare each employee with the best-paid person in their department, and pick the second-highest earner per department:

```sql
SELECT dept_id, name, salary,
       FIRST_VALUE(name) OVER w AS top_earner,
       NTH_VALUE(name, 2) OVER w AS second_listed
FROM employees
WHERE dept_id = 2
WINDOW w AS (PARTITION BY dept_id ORDER BY salary DESC, emp_id
             ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)
ORDER BY salary DESC, emp_id;
```

```output
 dept_id | name  |  salary   | top_earner | second_listed
---------+-------+-----------+------------+---------------
       2 | Eve   | 110000.00 | Eve        | Frank
       2 | Frank |  80000.00 | Eve        | Frank
       2 | Grace |  80000.00 | Eve        | Frank
(3 rows)
```

(The `WINDOW w AS (...)` clause is explained in chapter 11.)

**Common mistake:** using `NTILE` and expecting equal-sized groups for any row count. Sizes differ by at most one row.

**Your turn:** show each product with the cheapest product in its category (`product_name`, `category`, `price`, `cheapest_in_category`).

<details>
<summary>Answer</summary>

```sql
SELECT product_name, category, price,
       FIRST_VALUE(product_name) OVER (PARTITION BY category ORDER BY price) AS cheapest_in_category
FROM products
ORDER BY category, price;
```

`FIRST_VALUE` is safe with the default frame because the first row is always inside it.

</details>

## 8. Filtering on a window result (Intermediate)

### 8.1 Analogy: you cannot judge a race until it has finished

The database computes `WHERE` first, then window functions. At `WHERE` time the ranks do not exist yet, so referencing a window function there is an error:

```sql
SELECT name, RANK() OVER (ORDER BY salary DESC) AS rnk
FROM employees
WHERE RANK() OVER (ORDER BY salary DESC) <= 3;
```

```output
ERROR:  window functions are not allowed in WHERE
LINE 3: WHERE RANK() OVER (ORDER BY salary DESC) <= 3;
              ^
```

The fix is to compute the window in a subquery or CTE and filter in the outer query:

```sql
WITH ranked AS (
    SELECT name, salary,
           RANK() OVER (ORDER BY salary DESC) AS rnk
    FROM employees
)
SELECT name, salary, rnk
FROM ranked
WHERE rnk <= 3
ORDER BY rnk, name;
```

```output
 name  |  salary   | rnk
-------+-----------+-----
 Alice | 150000.00 |   1
 Bob   | 120000.00 |   2
 Carol | 120000.00 |   2
(3 rows)
```

> [!NOTE]
> Some databases have a `QUALIFY` clause that filters on window results directly. PostgreSQL does not; use a subquery or CTE.

Aggregates are different: filtering on `sum(...)` uses `HAVING`, which runs after `GROUP BY` but before window functions.

**Common mistake:** putting a window function in `WHERE`, `GROUP BY` or `HAVING`. It is allowed only in the `SELECT` list and `ORDER BY`.

**Your turn:** return the single most recent order per customer (`customer_id`, `order_id`, `order_date`) using `ROW_NUMBER`.

<details>
<summary>Answer</summary>

```sql
WITH numbered AS (
    SELECT customer_id, order_id, order_date,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC, order_id DESC) AS rn
    FROM orders
)
SELECT customer_id, order_id, order_date
FROM numbered
WHERE rn = 1
ORDER BY customer_id;
```

</details>

## 9. The LAST_VALUE surprise (Advanced)

### 9.1 Analogy: "the last person I can see" depends on how far I can see

With an ordered window and the default frame, the frame ends at the **current row**. So the "last row of the frame" is simply the current row, and `LAST_VALUE` returns the current row's own value, not the partition's last value.

```sql
SELECT name, salary,
       LAST_VALUE(name) OVER (ORDER BY salary DESC, emp_id) AS looks_wrong
FROM employees
WHERE dept_id = 1
ORDER BY salary DESC, emp_id;
```

```output
 name  |  salary   | looks_wrong
-------+-----------+-------------
 Alice | 150000.00 | Alice
 Bob   | 120000.00 | Bob
 Carol | 120000.00 | Carol
 Dave  |  90000.00 | Dave
(4 rows)
```

Every row just reports its own name. Extend the frame to the end of the partition:

```sql
SELECT name, salary,
       LAST_VALUE(name) OVER (ORDER BY salary DESC, emp_id
                              ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS lowest_paid
FROM employees
WHERE dept_id = 1
ORDER BY salary DESC, emp_id;
```

```output
 name  |  salary   | lowest_paid
-------+-----------+-------------
 Alice | 150000.00 | Dave
 Bob   | 120000.00 | Dave
 Carol | 120000.00 | Dave
 Dave  |  90000.00 | Dave
(4 rows)
```

Alternatively, avoid `LAST_VALUE` by reversing the order and using `FIRST_VALUE`:

```sql
SELECT name, salary,
       FIRST_VALUE(name) OVER (ORDER BY salary ASC, emp_id DESC) AS lowest_paid
FROM employees
WHERE dept_id = 1
ORDER BY salary DESC, emp_id;
```

```output
 name  |  salary   | lowest_paid
-------+-----------+-------------
 Alice | 150000.00 | Dave
 Bob   | 120000.00 | Dave
 Carol | 120000.00 | Dave
 Dave  |  90000.00 | Dave
(4 rows)
```

> [!WARNING]
> The same trap affects `NTH_VALUE` and any aggregate used with a frame that stops at the current row. Whenever you want a value from "later" rows, widen the frame.

**Common mistake:** debugging `LAST_VALUE` by changing the data instead of the frame.

**Your turn:** show each payment with the final running total of all payments (the grand total) next to it, without using a subquery. (Hint: use a window with no `ORDER BY`.)

<details>
<summary>Answer</summary>

```sql
SELECT payment_date, amount, sum(amount) OVER () AS grand_total
FROM payments
ORDER BY payment_date;
```

Without `ORDER BY`, the frame is the whole partition, so every row sees the total of 3075.00.

</details>

## 10. Moving averages (Advanced)

### 10.1 Analogy: a 3-day weather average that smooths the zigzags

A moving average averages the current row with a few neighbours, so noisy values get smoothed. For "the last 3 rows" use a `ROWS` frame: 2 rows before plus the current row.

```sql
SELECT payment_date, amount,
       round(avg(amount) OVER (ORDER BY payment_date
                               ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3
FROM payments
ORDER BY payment_date;
```

```output
 payment_date | amount  | moving_avg_3
--------------+---------+--------------
 2024-04-02   | 1050.00 |      1050.00
 2024-04-11   |  600.00 |       825.00
 2024-04-16   |   50.00 |       566.67
 2024-05-21   | 1000.00 |       550.00
 2024-05-26   |  125.00 |       391.67
 2024-06-02   |  150.00 |       425.00
 2024-06-11   |  100.00 |       125.00
(7 rows)
```

The first row averages only itself and the second averages two rows, because fewer than three rows exist yet. If you want `NULL` until a full window is available, add `count(*) OVER (same frame) = 3` in a `CASE`.

```sql
WITH m AS (
    SELECT payment_date, amount,
           avg(amount)  OVER w AS avg3,
           count(*)     OVER w AS n
    FROM payments
    WINDOW w AS (ORDER BY payment_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
)
SELECT payment_date, amount,
       CASE WHEN n = 3 THEN round(avg3, 2) END AS full_window_avg
FROM m
ORDER BY payment_date;
```

```output
 payment_date | amount  | full_window_avg
--------------+---------+-----------------
 2024-04-02   | 1050.00 |            NULL
 2024-04-11   |  600.00 |            NULL
 2024-04-16   |   50.00 |          566.67
 2024-05-21   | 1000.00 |          550.00
 2024-05-26   |  125.00 |          391.67
 2024-06-02   |  150.00 |          425.00
 2024-06-11   |  100.00 |          125.00
(7 rows)
```

A time-based version (all payments in the previous 30 days) uses `RANGE` with an interval:

```sql
SELECT payment_date, amount,
       sum(amount) OVER (ORDER BY payment_date
                         RANGE BETWEEN INTERVAL '30 days' PRECEDING AND CURRENT ROW) AS last_30_days
FROM payments
ORDER BY payment_date;
```

```output
 payment_date | amount  | last_30_days
--------------+---------+--------------
 2024-04-02   | 1050.00 |      1050.00
 2024-04-11   |  600.00 |      1650.00
 2024-04-16   |   50.00 |      1700.00
 2024-05-21   | 1000.00 |      1000.00
 2024-05-26   |  125.00 |      1125.00
 2024-06-02   |  150.00 |      1275.00
 2024-06-11   |  100.00 |      1375.00
(7 rows)
```

**Common mistake:** using `RANGE` when you mean "3 rows". `RANGE BETWEEN 2 PRECEDING ...` measures **values** (days, dollars), not rows.

**Your turn:** compute a centred 3-row average of `amount` (previous, current and next payment).

<details>
<summary>Answer</summary>

```sql
SELECT payment_date, amount,
       round(avg(amount) OVER (ORDER BY payment_date
                               ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING), 2) AS centred_avg
FROM payments
ORDER BY payment_date;
```

</details>

## 11. Reusing definitions with the WINDOW clause (Advanced)

### 11.1 Analogy: saving a camera preset

If several functions share the same window, repeating `OVER (PARTITION BY ... ORDER BY ...)` is noisy and error-prone. Name it once with `WINDOW w AS (...)` after `HAVING` and refer to it with `OVER w`.

```sql
SELECT dept_id, name, salary,
       RANK()       OVER w AS rnk,
       DENSE_RANK() OVER w AS dense_rnk,
       salary - LAG(salary) OVER w AS diff_vs_row_above
FROM employees
WHERE dept_id = 1
WINDOW w AS (PARTITION BY dept_id ORDER BY salary DESC)
ORDER BY rnk, name;
```

```output
 dept_id | name  |  salary   | rnk | dense_rnk | diff_vs_row_above
---------+-------+-----------+-----+-----------+-------------------
       1 | Alice | 150000.00 |   1 |         1 |              NULL
       1 | Bob   | 120000.00 |   2 |         2 |         -30000.00
       1 | Carol | 120000.00 |   2 |         2 |              0.00
       1 | Dave  |  90000.00 |   4 |         3 |         -30000.00
(4 rows)
```

A named window can also be extended: `OVER (w ROWS BETWEEN ...)` reuses the partition and order of `w` and adds a frame (you cannot override its `PARTITION BY` or `ORDER BY`).

```sql
SELECT payment_date, amount,
       sum(amount) OVER (w ROWS UNBOUNDED PRECEDING) AS running_total
FROM payments
WINDOW w AS (ORDER BY payment_date)
ORDER BY payment_date
LIMIT 3;
```

```output
 payment_date | amount  | running_total
--------------+---------+---------------
 2024-04-02   | 1050.00 |       1050.00
 2024-04-11   |  600.00 |       1650.00
 2024-04-16   |   50.00 |       1700.00
(3 rows)
```

**Common mistake:** putting the `WINDOW` clause after `ORDER BY`. Its position is after `WHERE`/`GROUP BY`/`HAVING` and before `ORDER BY`.

**Your turn:** rewrite the quartile query of chapter 7 and also add `ROW_NUMBER()` using one named window.

<details>
<summary>Answer</summary>

```sql
SELECT name, salary,
       NTILE(4)    OVER w AS quartile,
       ROW_NUMBER() OVER w AS pos
FROM employees
WINDOW w AS (ORDER BY salary DESC, emp_id)
ORDER BY pos;
```

</details>

## 12. Top N per group and performance (Advanced)

### 13.1 Analogy: the podium for every event

"Top N per group" means "the 3 best-paid people in every department" or "each customer's 2 latest orders". The pattern is always: rank inside a partition in a subquery or CTE, then filter on the rank.

```sql
SELECT dept_id, name, salary
FROM (
    SELECT dept_id, name, salary,
           ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC, emp_id) AS rn
    FROM employees
    WHERE dept_id IS NOT NULL
) t
WHERE rn <= 2
ORDER BY dept_id, rn;
```

```output
 dept_id | name  |  salary
---------+-------+-----------
       1 | Alice | 150000.00
       1 | Bob   | 120000.00
       2 | Eve   | 110000.00
       2 | Frank |  80000.00
       3 | Heidi |  70000.00
       3 | Ivan  |  60000.00
(6 rows)
```

Choose the ranking function by what ties should do: `ROW_NUMBER` for exactly N rows, `RANK` / `DENSE_RANK` to keep ties.

### 13.2 What a window function costs

To evaluate `PARTITION BY dept_id ORDER BY salary DESC` PostgreSQL must feed the `WindowAgg` node rows already sorted by `(dept_id, salary DESC)`:

```sql
EXPLAIN (COSTS OFF)
SELECT dept_id, name,
       RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk
FROM employees;
```

```output
               QUERY PLAN
----------------------------------------
 WindowAgg
   ->  Sort
         Sort Key: dept_id, salary DESC
         ->  Seq Scan on employees
(4 rows)
```

Read from the bottom: scan the table, `Sort` by partition then order key, then `WindowAgg`. Practical consequences:

- The **sort** is usually the dominant cost. On a large table an index on `(dept_id, salary DESC)` can supply rows pre-sorted and let the planner skip the `Sort` node (section 09 covers indexes and `EXPLAIN`).
- Several window functions with **different** `PARTITION BY` / `ORDER BY` need separate sorts; reuse one window definition where possible.
- Windows are computed after `WHERE`, so filter early to shrink the input.
- Window functions hold a partition in memory (or spill to disk), so huge partitions with large frames are expensive.

**Common mistake:** ranking the whole table and filtering later when a `WHERE` could have reduced the rows first.

**Your turn:** list each customer's two most recent orders (`customer_id`, `order_id`, `order_date`).

<details>
<summary>Answer</summary>

```sql
SELECT customer_id, order_id, order_date
FROM (
    SELECT customer_id, order_id, order_date,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC, order_id DESC) AS rn
    FROM orders
) t
WHERE rn <= 2
ORDER BY customer_id, order_date DESC;
```

</details>

## 13. Solving this section's programming problems

### 1. Rank Employees by Salary Within Each Department Showing Ties

**Hints.**
- `RANK()` gives ties the same number and skips the next.
- Partition by `dept_id`, order by `salary DESC`.
- Exclude Judy (no department) with `WHERE dept_id IS NOT NULL`.

**Edge cases.** Dave must be ranked 4 (not 3) because Bob and Carol share rank 2. The final `ORDER BY` is separate from the window's `ORDER BY`.

<details>
<summary>Reference solution</summary>

```sql
SELECT dept_id, name, salary,
       RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS salary_rank
FROM employees
WHERE dept_id IS NOT NULL
ORDER BY dept_id, salary_rank, name;
```

```output
 dept_id | name  |  salary   | salary_rank
---------+-------+-----------+-------------
       1 | Alice | 150000.00 |           1
       1 | Bob   | 120000.00 |           2
       1 | Carol | 120000.00 |           2
       1 | Dave  |  90000.00 |           4
       2 | Eve   | 110000.00 |           1
       2 | Frank |  80000.00 |           2
       2 | Grace |  80000.00 |           2
       3 | Heidi |  70000.00 |           1
       3 | Ivan  |  60000.00 |           2
(9 rows)
```

</details>

### 2. Calculate the Running Total of Payments by Payment Date

**Hints.**
- `sum(amount) OVER (ORDER BY payment_date)`.
- Dates are distinct, so the default frame is safe; for ties add `ROWS UNBOUNDED PRECEDING`.

**Edge cases.** If two payments shared a date, the default `RANGE` frame would give both rows the same (full) total. Writing the frame explicitly protects against that.

<details>
<summary>Reference solution</summary>

```sql
SELECT payment_date, amount,
       sum(amount) OVER (ORDER BY payment_date ROWS UNBOUNDED PRECEDING) AS running_total
FROM payments
ORDER BY payment_date;
```

```output
 payment_date | amount  | running_total
--------------+---------+---------------
 2024-04-02   | 1050.00 |       1050.00
 2024-04-11   |  600.00 |       1650.00
 2024-04-16   |   50.00 |       1700.00
 2024-05-21   | 1000.00 |       2700.00
 2024-05-26   |  125.00 |       2825.00
 2024-06-02   |  150.00 |       2975.00
 2024-06-11   |  100.00 |       3075.00
(7 rows)
```

</details>

### 3. Show Month-over-Month Payment Revenue Change

**Hints.**
- Aggregate first (one row per month with `to_char(payment_date, 'YYYY-MM')`), then apply `LAG` on the aggregated rows. Window functions run after `GROUP BY`, so you can even do it in one query, but a CTE is clearer.
- `change = revenue - prev_revenue`; subtracting `NULL` gives `NULL` for the first month automatically.

**Edge cases.** A month with no payments would be missing from the result, and `LAG` would then compare with the previous month that has data. Use `generate_series` plus a left join if gaps matter.

<details>
<summary>Reference solution</summary>

```sql
WITH monthly AS (
    SELECT to_char(payment_date, 'YYYY-MM') AS month,
           sum(amount) AS revenue
    FROM payments
    GROUP BY 1
)
SELECT month,
       revenue,
       LAG(revenue) OVER (ORDER BY month)           AS prev_revenue,
       revenue - LAG(revenue) OVER (ORDER BY month) AS change
FROM monthly
ORDER BY month;
```

```output
  month  | revenue | prev_revenue | change
---------+---------+--------------+---------
 2024-04 | 1700.00 |         NULL |    NULL
 2024-05 | 1125.00 |      1700.00 | -575.00
 2024-06 |  250.00 |      1125.00 | -875.00
(3 rows)
```

</details>

### 4. Find the Employees Earning the Second Highest Salary in Each Department

**Hints.**
- `DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC)`.
- Filter `= 2` in an outer query (windows cannot be used in `WHERE`).

**Edge cases.** Ties both appear (Bob and Carol, Frank and Grace). Departments with only one distinct salary return no row. Judy is excluded because her `dept_id` is `NULL` (she would form her own partition, so filter her out explicitly).

<details>
<summary>Reference solution</summary>

```sql
SELECT dept_id, name, salary
FROM (
    SELECT dept_id, name, salary,
           DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk
    FROM employees
    WHERE dept_id IS NOT NULL
) ranked
WHERE rnk = 2
ORDER BY dept_id, name;
```

```output
 dept_id | name  |  salary
---------+-------+-----------
       1 | Bob   | 120000.00
       1 | Carol | 120000.00
       2 | Frank |  80000.00
       2 | Grace |  80000.00
       3 | Ivan  |  60000.00
(5 rows)
```

</details>

### Practice tasks

- **Compute a 3-row moving average of payment amounts:** see chapter 10.
- **Split employees into 4 salary quartiles with `NTILE(4)`:** see chapter 7.

## 14. Interview Q&A

### Easy

**1. What is a window function and how does it differ from an aggregate with `GROUP BY`?**
A window function computes a value over a set of rows related to the current row (its window, defined by `OVER`) while keeping every input row. `GROUP BY` collapses each group into one row and drops detail columns. Window functions can rank, look at neighbouring rows and compute running totals, which grouping cannot.
*How interviewers probe:* "Show each employee with their department's average salary without a subquery" (`avg(salary) OVER (PARTITION BY dept_id)`).

**2. What do `PARTITION BY` and `ORDER BY` do inside `OVER`?**
`PARTITION BY` splits rows into independent groups; the calculation restarts for each. `ORDER BY` orders the rows inside each partition, which is required for ranking and `LAG`/`LEAD` and turns aggregates into running calculations by changing the default frame. Both are optional.
*How interviewers probe:* "What is the window if you write `OVER ()`?" (all rows.)

**3. What is the difference between `ROW_NUMBER`, `RANK` and `DENSE_RANK`?**
`ROW_NUMBER` assigns unique consecutive numbers (ties broken arbitrarily). `RANK` gives ties the same number and skips the following numbers (1, 2, 2, 4). `DENSE_RANK` gives ties the same number without gaps (1, 2, 2, 3).
*How interviewers probe:* "Second highest salary per department, including ties" (`DENSE_RANK() = 2`).

**4. What do `LAG` and `LEAD` return?**
`LAG(col, n, default)` returns the value `n` rows before the current row in the partition order (default `n = 1`); `LEAD` returns the value `n` rows after. If the row does not exist they return `NULL` or the supplied default. They ignore the frame clause.
*How interviewers probe:* "Month-over-month growth" (problem 3) and "what is returned for the first row?"

### Medium

**1. How do you compute a running total?**
`sum(x) OVER (ORDER BY key)`, optionally with `PARTITION BY` for per-group totals. For an exact row-by-row total add `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (or make `key` unique), because the default frame includes peers.
*How interviewers probe:* "Why do two rows on the same date show the same total?" (peers in the default `RANGE` frame.)

**2. What is a window frame? Compare `ROWS`, `RANGE` and `GROUPS`.**
The frame is the subset of the partition (relative to the current row) that the function aggregates over. `ROWS` counts physical rows. `RANGE` uses the value of the `ORDER BY` column and includes all peers of the current row (and supports value offsets such as `INTERVAL '7 days'`). `GROUPS` counts groups of peer rows. Frame bounds: `UNBOUNDED PRECEDING`, `n PRECEDING`, `CURRENT ROW`, `n FOLLOWING`, `UNBOUNDED FOLLOWING`.
*How interviewers probe:* "Give a case where `ROWS` and `RANGE` differ" (ties in the order key).

**3. What is the default frame when `ORDER BY` is present?**
`RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, i.e. from the partition start through the current row and all its peers. Without `ORDER BY` the frame is the entire partition.
*How interviewers probe:* "So what does `LAST_VALUE` return by default?" (the current row's value, or its peers' last value.)

**4. What do `NTILE`, `FIRST_VALUE`, `LAST_VALUE` and `NTH_VALUE` do?**
`NTILE(n)` splits the ordered partition into `n` nearly equal buckets and returns the bucket number. `FIRST_VALUE`, `LAST_VALUE` and `NTH_VALUE(col, n)` return the value of `col` from the first, last or n-th row of the **frame**. `NTILE` ignores the frame; the other three depend on it.
*How interviewers probe:* "Split 10 employees into 4 groups: how large is each?" (3, 3, 2, 2.)

**5. Why can't you use a window function in `WHERE`, and how do you filter on its result?**
`WHERE` is evaluated before window functions, so the values do not exist yet; PostgreSQL raises "window functions are not allowed in WHERE". Compute the window in a subquery or CTE and filter in the outer query (PostgreSQL has no `QUALIFY`).
*How interviewers probe:* "Top 3 salaries per department" (chapter 12) and "order of evaluation of a SELECT" (`FROM`, `WHERE`, `GROUP BY`, `HAVING`, window functions, `SELECT`, `DISTINCT`, `ORDER BY`, `LIMIT`).

### Hard

**1. Why does `LAST_VALUE` often give surprising results with the default frame?**
With `ORDER BY` the default frame ends at the current row (plus peers), so "last row of the frame" is the current row, and `LAST_VALUE` just echoes the row's own value. Fix by widening the frame (`ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`) or by reversing the order and using `FIRST_VALUE`.
*How interviewers probe:* they show the wrong output and ask you to fix it (chapter 9).

**2. What is the performance cost of window functions and how do indexes help?**
Each distinct window specification needs the input sorted by `PARTITION BY` then `ORDER BY` columns, so the sort dominates, plus memory for each partition and frame. A B-tree index on `(partition_cols, order_cols)` can deliver pre-sorted rows and avoid the sort; filter rows early with `WHERE`, share window definitions to reduce sorts, and check `EXPLAIN (ANALYZE)` for `Sort Method: external merge` (disk spill, raise `work_mem`).
*How interviewers probe:* "Latest order per customer on 50 million rows: window function, `DISTINCT ON` or `LATERAL`?" (compare with an index on `(customer_id, order_date DESC)`; see section 04's LATERAL chapter.)

**3. How would you compute a moving average over the last 3 rows?**
`avg(x) OVER (ORDER BY key ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`. Use `ROWS` (not `RANGE`) so it counts physical rows. The first two rows average fewer values; use `count(*) OVER` the same frame to mask them if needed.
*How interviewers probe:* "What if timestamps have gaps and you want the last 7 days?" (`RANGE BETWEEN INTERVAL '7 days' PRECEDING AND CURRENT ROW`.)

**4. Can you reuse a window definition (`WINDOW w AS (...)`)?**
Yes. Define it once after `WHERE`/`GROUP BY`/`HAVING` with `WINDOW w AS (PARTITION BY ... ORDER BY ...)` and reference it as `OVER w`. A function can extend it with a frame (`OVER (w ROWS ...)`) but cannot redefine its `PARTITION BY` or `ORDER BY` if it already has them.
*How interviewers probe:* "Why bother?" (less repetition, guaranteed identical windows, and the planner can share one sort.)

## 15. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Need | Pattern |
|------|---------|
| Aggregate per group, keep rows | `avg(x) OVER (PARTITION BY g)` |
| Rank with gaps / no gaps / unique | `RANK()` / `DENSE_RANK()` / `ROW_NUMBER()` |
| Previous / next row | `LAG(x)` / `LEAD(x)` |
| Running total | `sum(x) OVER (ORDER BY k ROWS UNBOUNDED PRECEDING)` |
| Moving average of 3 | `avg(x) OVER (ORDER BY k ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)` |
| Buckets | `NTILE(4) OVER (ORDER BY x)` |
| Last row of partition | frame `... UNBOUNDED FOLLOWING`, or flip the order and `FIRST_VALUE` |
| Filter on rank | window in a CTE/subquery, `WHERE rnk = n` outside |
| Reuse a definition | `WINDOW w AS (...)` then `OVER w` |

**Common mistakes**

- Window function in `WHERE`, `GROUP BY` or `HAVING`.
- Forgetting `PARTITION BY` and ranking across groups.
- `ROW_NUMBER` on ties without a deterministic tiebreaker.
- Relying on the default frame for running totals when the order key has duplicates.
- `LAST_VALUE` with the default frame.
- Using `RANK` for "second highest distinct value".
- Confusing the window's `ORDER BY` with the query's final `ORDER BY`.
- `RANGE` offsets when you meant "n rows".

**Further reading**

- [Window function tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Window function syntax and frames](https://www.postgresql.org/docs/current/sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS)
- [Built-in window functions](https://www.postgresql.org/docs/current/functions-window.html)
- [Window function processing](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-WINDOW)
- [Aggregate functions](https://www.postgresql.org/docs/current/functions-aggregate.html)

Next: [07 - DDL, Constraints and Data Types](../07-ddl-constraints-and-data-types/tutorial.md)
