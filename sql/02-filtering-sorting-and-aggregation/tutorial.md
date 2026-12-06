# 02 - Filtering, Sorting and Aggregation: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who know basic `SELECT` and `NULL`, and anyone refreshing filtering and grouping before an interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** every example runs on the shared dataset; the few `NULL` rules you need are recalled where they appear.
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql` and compare your result with the `output` block.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with the reference solutions in chapter 13.

## Table of contents

- [0. Setup](#0-setup)
- [1. Filtering rows with WHERE (Beginner)](#1-filtering-rows-with-where-beginner)
- [2. Combining conditions: AND, OR, NOT (Beginner)](#2-combining-conditions-and-or-not-beginner)
- [3. IN and BETWEEN (Beginner)](#3-in-and-between-beginner)
- [4. Pattern matching: LIKE and ILIKE (Beginner)](#4-pattern-matching-like-and-ilike-beginner)
- [5. Aggregate functions (Beginner)](#5-aggregate-functions-beginner)
- [6. GROUP BY (Intermediate)](#6-group-by-intermediate)
- [7. HAVING versus WHERE (Intermediate)](#7-having-versus-where-intermediate)
- [8. COUNT variants, NULLs and FILTER (Intermediate)](#8-count-variants-nulls-and-filter-intermediate)
- [9. Collecting values: string_agg and array_agg (Intermediate)](#9-collecting-values-string_agg-and-array_agg-intermediate)
- [10. Aliases and the order of execution (Intermediate)](#10-aliases-and-the-order-of-execution-intermediate)
- [11. Subtotals: GROUP BY GROUPING SETS, ROLLUP, CUBE (Advanced)](#11-subtotals-group-by-grouping-sets-rollup-cube-advanced)
- [12. Why non-grouped columns fail, and how GROUP BY executes (Advanced)](#12-why-non-grouped-columns-fail-and-how-group-by-executes-advanced)
- [13. Solving this section's programming problems](#13-solving-this-sections-programming-problems)
- [14. Interview Q&A](#14-interview-qa)
- [15. Cheat sheet, common mistakes and further reading](#15-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md): run `schema.sql` against a database and open `psql` on it. Every example below assumes those tables exist. Nothing here changes data, but re-running `schema.sql` resets everything if you experiment.

To see `NULL` values in `psql`, run `\pset null '(null)'` first; the examples that need it repeat the command.

## 1. Filtering rows with WHERE (Beginner)

### 1.1 Analogy: a bouncer at the door

`WHERE` is a bouncer with a rule. Each row walks up, the bouncer checks the rule, and only rows for which it is **true** get in. If the answer is false or unknown (`NULL`), the row stays outside.

```sql
SELECT name, salary FROM employees WHERE salary > 100000 ORDER BY emp_id;
```

```output
 name  |  salary
-------+-----------
 Alice | 150000.00
 Bob   | 120000.00
 Carol | 120000.00
 Eve   | 110000.00
(4 rows)
```

Comparison operators: `=`, `<>` (or `!=`), `<`, `<=`, `>`, `>=`. Text and dates compare too:

```sql
SELECT name, hire_date FROM employees WHERE hire_date >= '2022-01-01' ORDER BY hire_date;
```

```output
 name  | hire_date
-------+------------
 Grace | 2022-02-01
 Ivan  | 2023-04-04
 Judy  | 2023-08-08
(3 rows)
```

```sql
SELECT name, city FROM customers WHERE city = 'Chicago' ORDER BY customer_id;
```

```output
 name |  city
------+---------
 Ben  | Chicago
 Eli  | Chicago
(2 rows)
```

> [!WARNING]
> **Common mistake:** text comparison is case-sensitive. `city = 'chicago'` matches nothing. Also, one `=` is enough in SQL (not `==`), and strings use single quotes (double quotes are for identifiers).

```sql
SELECT name FROM customers WHERE city = 'chicago';
```

```output
 name
------
(0 rows)
```

**Your turn:** list the `product_name` of products that cost less than 100.

<details>
<summary>Answer</summary>

```sql
SELECT product_name FROM products WHERE price < 100;
```

</details>

## 2. Combining conditions: AND, OR, NOT (Beginner)

### 2.1 Analogy: house rules

`AND` means every rule must hold ("over 18 and with a ticket"). `OR` means any rule is enough. `NOT` flips a rule.

```sql
SELECT name, dept_id, salary FROM employees
WHERE dept_id = 1 AND salary >= 120000
ORDER BY emp_id;
```

```output
 name  | dept_id |  salary
-------+---------+-----------
 Alice |       1 | 150000.00
 Bob   |       1 | 120000.00
 Carol |       1 | 120000.00
(3 rows)
```

```sql
SELECT name, dept_id FROM employees
WHERE dept_id = 2 OR dept_id = 3
ORDER BY emp_id;
```

```output
 name  | dept_id
-------+---------
 Eve   |       2
 Frank |       2
 Grace |       2
 Heidi |       3
 Ivan  |       3
(5 rows)
```

### 2.2 Precedence: AND binds tighter than OR

`NOT` is evaluated first, then `AND`, then `OR`, just as multiplication comes before addition. Use parentheses to say what you mean.

```sql
-- Read as: dept 1, OR (dept 2 AND salary > 100000)
SELECT name, dept_id, salary FROM employees
WHERE dept_id = 1 OR dept_id = 2 AND salary > 100000
ORDER BY emp_id;
```

```output
 name  | dept_id |  salary
-------+---------+-----------
 Alice |       1 | 150000.00
 Bob   |       1 | 120000.00
 Carol |       1 | 120000.00
 Dave  |       1 |  90000.00
 Eve   |       2 | 110000.00
(5 rows)
```

```sql
-- Read as: (dept 1 OR dept 2) AND salary > 100000
SELECT name, dept_id, salary FROM employees
WHERE (dept_id = 1 OR dept_id = 2) AND salary > 100000
ORDER BY emp_id;
```

```output
 name  | dept_id |  salary
-------+---------+-----------
 Alice |       1 | 150000.00
 Bob   |       1 | 120000.00
 Carol |       1 | 120000.00
 Eve   |       2 | 110000.00
(4 rows)
```

> [!WARNING]
> **Common mistake:** mixing `AND` and `OR` without parentheses. The first query above returned Dave (90000) because `dept_id = 1` stands alone; a writer who meant "salary above 100000 in either department" needed the parentheses of the second query.

**Your turn:** find employees in department 1 or 2 whose salary is below 100000 (use parentheses).

<details>
<summary>Answer</summary>

```sql
SELECT name, dept_id, salary FROM employees
WHERE (dept_id = 1 OR dept_id = 2) AND salary < 100000
ORDER BY emp_id;
```

</details>

## 3. IN and BETWEEN (Beginner)

### 3.1 IN: a guest list

`x IN (a, b, c)` is shorthand for `x = a OR x = b OR x = c`.

```sql
SELECT name, city FROM customers WHERE city IN ('Boston', 'Chicago') ORDER BY customer_id;
```

```output
 name |  city
------+---------
 Ben  | Chicago
 Dan  | Boston
 Eli  | Chicago
(3 rows)
```

`NOT IN` is the opposite, but beware of `NULL`s in the list (see section 01 and section 05).

### 3.2 BETWEEN: a range

`x BETWEEN low AND high` is the same as `x >= low AND x <= high`. **Both ends are inclusive**, and `low` must come first.

```sql
SELECT order_id, order_date FROM orders
WHERE order_date BETWEEN '2024-04-10' AND '2024-05-02'
ORDER BY order_date;
```

```output
 order_id | order_date
----------+------------
        3 | 2024-04-10
        2 | 2024-04-15
        4 | 2024-05-02
(3 rows)
```

Orders on 2024-04-10 and 2024-05-02 are both included. With `low > high` you silently get zero rows:

```sql
SELECT count(*) AS rows_found FROM orders
WHERE order_date BETWEEN '2024-05-02' AND '2024-04-10';
```

```output
 rows_found
------------
          0
(1 row)
```

> [!WARNING]
> **Common mistake:** using `BETWEEN` for timestamps. `BETWEEN '2024-05-01' AND '2024-05-31'` on a `timestamp` column excludes most of May 31 (everything after midnight). Prefer a half-open range: `ts >= '2024-05-01' AND ts < '2024-06-01'`.

**Your turn:** list products with a price between 25 and 300 (inclusive).

<details>
<summary>Answer</summary>

```sql
SELECT product_name, price FROM products WHERE price BETWEEN 25 AND 300 ORDER BY price;
```

</details>

## 4. Pattern matching: LIKE and ILIKE (Beginner)

### 4.1 Analogy: search with wildcards

`LIKE` matches text against a pattern. `%` stands for "any number of characters (including none)" and `_` for "exactly one character".

| Pattern | Matches |
|---------|---------|
| `'A%'` | starts with A |
| `'%son'` | ends with son |
| `'%an%'` | contains an |
| `'_en'` | any one letter then en (Ben, Ken) |

```sql
SELECT name FROM customers WHERE name LIKE '%a%' ORDER BY customer_id;
```

```output
 name
------
 Cara
 Dan
(2 rows)
```

`LIKE` is case-sensitive. PostgreSQL's `ILIKE` ignores case (it is a PostgreSQL extension; standard SQL uses `LOWER(col) LIKE ...`).

```sql
SELECT name FROM customers WHERE name ILIKE '%A%' ORDER BY customer_id;
```

```output
 name
------
 Ann
 Cara
 Dan
(3 rows)
```

```sql
SELECT name, city FROM customers WHERE city ILIKE '%york%' ORDER BY name;
```

```output
 name |   city
------+----------
 Ann  | New York
 Cara | New York
(2 rows)
```

To match a literal `%` or `_`, escape it with a backslash: `LIKE '100\%'`. `NOT LIKE`, `NOT ILIKE`, `~~` and `~~*` exist too.

> [!NOTE]
> A pattern starting with `%` cannot use an ordinary B-tree index, so such filters scan the whole table. For fast substring search use the `pg_trgm` extension (section 11).

> [!WARNING]
> **Common mistake:** `LIKE 'york'` without wildcards behaves like `=`. To find a substring you need `'%york%'`.

**Your turn:** find customers whose name starts with `C` or `c` (hint: `ILIKE`).

<details>
<summary>Answer</summary>

```sql
SELECT name FROM customers WHERE name ILIKE 'c%';
```

</details>

## 5. Aggregate functions (Beginner)

### 5.1 Analogy: summarising a ledger

Instead of reading every line of a ledger, you ask for the total, the average, the biggest and smallest entries. An **aggregate function** reads many rows and returns one value.

| Function | Meaning |
|----------|---------|
| `count(*)` | number of rows |
| `count(col)` | number of non-`NULL` values |
| `sum(col)` | total |
| `avg(col)` | mean |
| `min(col)`, `max(col)` | smallest, largest |

```sql
SELECT count(*)       AS employees,
       sum(salary)    AS payroll,
       avg(salary)    AS avg_salary,
       min(salary)    AS lowest,
       max(salary)    AS highest
FROM employees;
```

```output
 employees |  payroll  |     avg_salary     |  lowest  |  highest
-----------+-----------+--------------------+----------+-----------
        10 | 930000.00 | 93000.000000000000 | 50000.00 | 150000.00
(1 row)
```

Aggregates run after `WHERE`, so you can summarise a subset:

```sql
SELECT count(*) AS engineers, max(salary) AS top_pay
FROM employees WHERE dept_id = 1;
```

```output
 engineers |  top_pay
-----------+-----------
         4 | 150000.00
(1 row)
```

`avg` of an integer column returns `numeric`; use `round(value, 2)` to tidy it.

```sql
SELECT round(avg(salary), 2) AS avg_salary FROM employees;
```

```output
 avg_salary
------------
   93000.00
(1 row)
```

> [!WARNING]
> **Common mistake:** mixing an aggregate with a plain column and no `GROUP BY`. `SELECT name, max(salary) FROM employees` fails, because `max` collapses everything to one row but `name` has ten values.

```sql
SELECT name, max(salary) FROM employees;
```

```output
ERROR:  column "employees.name" must appear in the GROUP BY clause or be used in an aggregate function
LINE 1: SELECT name, max(salary) FROM employees;
               ^
```

**Your turn:** find the earliest and the latest `order_date` in `orders`.

<details>
<summary>Answer</summary>

```sql
SELECT min(order_date) AS first_order, max(order_date) AS last_order FROM orders;
```

</details>

## 6. GROUP BY (Intermediate)

### 6.1 Analogy: sorting laundry into piles

Aggregates over the whole table give one number. `GROUP BY` first sorts rows into piles (one pile per distinct value of the grouping column) and then applies the aggregate to each pile separately.

```sql
SELECT dept_id, count(*) AS headcount, round(avg(salary), 2) AS avg_salary
FROM employees
GROUP BY dept_id
ORDER BY dept_id;
```

```output
 dept_id | headcount | avg_salary
---------+-----------+------------
       1 |         4 |  120000.00
       2 |         3 |   90000.00
       3 |         2 |   65000.00
         |         1 |   50000.00
(4 rows)
```

Judy's `NULL` department forms its own group (shown last because `NULL` sorts high). Rule of thumb: every column in `SELECT` must either be in `GROUP BY` or inside an aggregate.

Group by several columns to make a pile per combination:

```sql
SELECT city, count(*) AS customers
FROM customers
GROUP BY city
ORDER BY customers DESC, city;
```

```output
   city   | customers
----------+-----------
 Chicago  |         2
 New York |         2
 Boston   |         1
(3 rows)
```

```sql
SELECT dept_id, manager_id, count(*) AS people
FROM employees
GROUP BY dept_id, manager_id
ORDER BY dept_id, manager_id;
```

```output
 dept_id | manager_id | people
---------+------------+--------
       1 |          1 |      2
       1 |          2 |      1
       1 |            |      1
       2 |          5 |      2
       2 |            |      1
       3 |          8 |      1
       3 |            |      1
         |            |      1
(8 rows)
```

You can group by an expression and then use the same expression in `SELECT`:

```sql
SELECT salary >= 100000 AS high_earner, count(*) AS people
FROM employees
GROUP BY salary >= 100000
ORDER BY high_earner;
```

```output
 high_earner | people
-------------+--------
 f           |      6
 t           |      4
(2 rows)
```

> [!WARNING]
> **Common mistake:** forgetting that `GROUP BY` creates a `NULL` group, so department counts can add up to more than the "real" departments. Judy shows up as a group with `dept_id` blank.

**Your turn:** count the products in each category, largest count first.

<details>
<summary>Answer</summary>

```sql
SELECT category, count(*) AS products
FROM products
GROUP BY category
ORDER BY products DESC, category;
```

</details>

## 7. HAVING versus WHERE (Intermediate)

### 7.1 Analogy: two checkpoints

`WHERE` checks **individual rows** before sorting laundry into piles. `HAVING` checks **whole piles** after they are made, using the aggregate. Anything about a single row goes in `WHERE`; anything about an aggregate goes in `HAVING`.

```sql
SELECT dept_id, round(avg(salary), 2) AS avg_salary
FROM employees
GROUP BY dept_id
HAVING avg(salary) > 85000
ORDER BY dept_id;
```

```output
 dept_id | avg_salary
---------+------------
       1 |  120000.00
       2 |   90000.00
(2 rows)
```

Use both together: first drop rows, then drop groups. Here, ignore employees without a department (row filter), then keep departments with at least 3 people (group filter):

```sql
SELECT dept_id, count(*) AS headcount
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
HAVING count(*) >= 3
ORDER BY dept_id;
```

```output
 dept_id | headcount
---------+-----------
       1 |         4
       2 |         3
(2 rows)
```

Aggregates are not allowed in `WHERE`:

```sql
SELECT dept_id FROM employees WHERE avg(salary) > 85000 GROUP BY dept_id;
```

```output
ERROR:  aggregate functions are not allowed in WHERE
LINE 1: SELECT dept_id FROM employees WHERE avg(salary) > 85000 GROU...
                                            ^
```

> [!TIP]
> Put conditions that do not need aggregates in `WHERE`, even when `HAVING` would work. Filtering rows early means fewer rows to group, and the intent is clearer.

> [!WARNING]
> **Common mistake:** `HAVING dept_id = 1`. It works, but belongs in `WHERE` because it filters rows, not groups.

**Your turn:** list the product categories whose average price is above 100.

<details>
<summary>Answer</summary>

```sql
SELECT category, round(avg(price), 2) AS avg_price
FROM products
GROUP BY category
HAVING avg(price) > 100
ORDER BY category;
```

</details>

## 8. COUNT variants, NULLs and FILTER (Intermediate)

### 8.1 Three kinds of COUNT

Analogy: counting envelopes, counting envelopes that contain a letter, and counting different senders.

- `count(*)`: every row.
- `count(col)`: rows where `col` is not `NULL`.
- `count(DISTINCT col)`: distinct non-`NULL` values.

```sql
SELECT count(*) AS orders,
       count(DISTINCT customer_id) AS distinct_customers,
       count(DISTINCT status)      AS statuses
FROM orders;
```

```output
 orders | distinct_customers | statuses
--------+--------------------+----------
      8 |                  4 |        3
(1 row)
```

```sql
SELECT count(*) AS customers, count(email) AS with_email, count(DISTINCT city) AS cities
FROM customers;
```

```output
 customers | with_email | cities
-----------+------------+--------
         5 |          4 |      3
(1 row)
```

### 8.2 How aggregates treat NULL

Every aggregate except `count(*)` ignores `NULL` inputs. So `avg` divides by the number of non-null values, not the number of rows. If all inputs are `NULL` (or there are no rows), `sum`, `avg`, `min` and `max` return `NULL`, while `count` returns 0.

```sql
\pset null '(null)'
SELECT count(*) AS rows, count(manager_id) AS non_null,
       avg(manager_id) AS avg_manager_id,
       sum(manager_id) AS sum_manager_id
FROM employees;
```

```output
 rows | non_null |   avg_manager_id   | sum_manager_id
------+----------+--------------------+----------------
   10 |        6 | 3.6666666666666667 |             22
(1 row)
```

Wrap with `COALESCE` when you want zero instead of `NULL`:

```sql
SELECT COALESCE(sum(salary), 0) AS payroll FROM employees WHERE dept_id = 99;
```

```output
 payroll
---------
       0
(1 row)
```

### 8.3 FILTER: conditional aggregation

Analogy: counting only the red marbles while you scan the whole bag once. `aggregate(...) FILTER (WHERE condition)` makes that single aggregate see only matching rows, which lets you compute several differently-filtered numbers in one pass (a pivot-like report).

```sql
SELECT count(*)                                       AS all_orders,
       count(*) FILTER (WHERE status = 'delivered')   AS delivered,
       count(*) FILTER (WHERE status = 'shipped')     AS shipped,
       count(*) FILTER (WHERE status = 'cancelled')   AS cancelled
FROM orders;
```

```output
 all_orders | delivered | shipped | cancelled
------------+-----------+---------+-----------
          8 |         6 |       1 |         1
(1 row)
```

The portable alternative is `sum(CASE WHEN ... THEN 1 ELSE 0 END)` (section 03).

```sql
SELECT sum(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) AS delivered FROM orders;
```

```output
 delivered
-----------
         6
(1 row)
```

> [!WARNING]
> **Common mistake:** putting the condition in `WHERE` when you need several counts. `WHERE status = 'delivered'` limits the whole query to delivered orders, so you cannot count other statuses in the same query.

**Your turn:** in one query, count how many employees earn at least 100000 and how many earn less, using `FILTER`.

<details>
<summary>Answer</summary>

```sql
SELECT count(*) FILTER (WHERE salary >= 100000) AS high,
       count(*) FILTER (WHERE salary <  100000) AS lower
FROM employees;
```

</details>

## 9. Collecting values: string_agg and array_agg (Intermediate)

### 9.1 Analogy: reading the names off each pile

Sometimes you want the members of a group, not just a number. `string_agg(expr, delimiter)` glues values into one text; `array_agg(expr)` collects them into an array. Both accept an `ORDER BY` **inside the parentheses** to control the order (otherwise it is unspecified).

```sql
SELECT dept_id,
       string_agg(name, ', ' ORDER BY name) AS members
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
ORDER BY dept_id;
```

```output
 dept_id |         members
---------+-------------------------
       1 | Alice, Bob, Carol, Dave
       2 | Eve, Frank, Grace
       3 | Heidi, Ivan
(3 rows)
```

```sql
SELECT dept_id,
       array_agg(salary ORDER BY salary DESC) AS salaries
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
ORDER BY dept_id;
```

```output
 dept_id |                 salaries
---------+------------------------------------------
       1 | {150000.00,120000.00,120000.00,90000.00}
       2 | {110000.00,80000.00,80000.00}
       3 | {70000.00,60000.00}
(3 rows)
```

Differences: `string_agg` returns `text` (or `bytea`), needs a delimiter, and skips `NULL` inputs. `array_agg` returns an array of the element type and **keeps** `NULL`s. Arrays can be indexed, unnested and compared later (section 11).

```sql
\pset null '(null)'
SELECT string_agg(email, '; ' ORDER BY customer_id) AS emails,
       array_agg(email ORDER BY customer_id)         AS email_array
FROM customers;
```

```output
                               emails                               |                              email_array
--------------------------------------------------------------------+------------------------------------------------------------------------
 ann@example.com; ben@example.com; dan@example.com; eli@example.com | {ann@example.com,ben@example.com,NULL,dan@example.com,eli@example.com}
(1 row)
```

> [!WARNING]
> **Common mistake:** writing `string_agg(name, ', ') ORDER BY name`. The outer `ORDER BY` sorts result rows, not the glued text. The sort goes inside: `string_agg(name, ', ' ORDER BY name)`.

**Your turn:** list each customer city with the customer names inside it, comma separated and alphabetical.

<details>
<summary>Answer</summary>

```sql
SELECT city, string_agg(name, ', ' ORDER BY name) AS customers
FROM customers
GROUP BY city
ORDER BY city;
```

</details>

## 10. Aliases and the order of execution (Intermediate)

### 10.1 Which clause sees which names?

Recall the logical order: `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `DISTINCT`, `ORDER BY`, `LIMIT`. A clause can only use names created in earlier steps.

| Clause | Can use `SELECT` alias? | Can use aggregates? |
|--------|-------------------------|---------------------|
| `WHERE` | No | No |
| `GROUP BY` | Yes (PostgreSQL extension; standard SQL says no) | No |
| `HAVING` | No (PostgreSQL rejects it) | Yes |
| `ORDER BY` | Yes | Yes |

```sql
SELECT city AS town, count(*) AS n
FROM customers
GROUP BY town
ORDER BY n DESC, town;
```

```output
   town   | n
----------+---
 Chicago  | 2
 New York | 2
 Boston   | 1
(3 rows)
```

An alias in `HAVING` fails; repeat the expression instead:

```sql
SELECT city, count(*) AS n FROM customers GROUP BY city HAVING n > 1;
```

```output
ERROR:  column "n" does not exist
LINE 1: ...ty, count(*) AS n FROM customers GROUP BY city HAVING n > 1;
                                                                 ^
```

```sql
SELECT city, count(*) AS n FROM customers GROUP BY city HAVING count(*) > 1 ORDER BY city;
```

```output
   city   | n
----------+---
 Chicago  | 2
 New York | 2
(2 rows)
```

> [!NOTE]
> An integer in `GROUP BY` or `ORDER BY` refers to the position in the `SELECT` list (`GROUP BY 1`). It is compact but brittle if you reorder columns, so many teams avoid it in production code.

**Your turn:** show the number of orders per `status` as `n`, keep only statuses with more than one order, ordered by `n` descending. Use `HAVING` correctly.

<details>
<summary>Answer</summary>

```sql
SELECT status, count(*) AS n
FROM orders
GROUP BY status
HAVING count(*) > 1
ORDER BY n DESC;
```

</details>

## 11. Subtotals: GROUP BY GROUPING SETS, ROLLUP, CUBE (Advanced)

### 11.1 Analogy: a report with subtotals and a grand total

A plain `GROUP BY` produces one level of detail. Finance reports also want subtotals and a grand total. `GROUPING SETS` lists exactly which groupings you want in one query (a shortcut for several `GROUP BY`s joined with `UNION ALL`).

```sql
\pset null '(null)'
SELECT status, customer_id, count(*) AS orders
FROM orders
GROUP BY GROUPING SETS ((status), (customer_id), ())
ORDER BY status, customer_id;
```

```output
  status   | customer_id | orders
-----------+-------------+--------
 cancelled |      (null) |      1
 delivered |      (null) |      6
 shipped   |      (null) |      1
 (null)    |           1 |      3
 (null)    |           2 |      2
 (null)    |           3 |      2
 (null)    |           4 |      1
 (null)    |      (null) |      8
(8 rows)
```

Read it as three reports in one: orders per status (customer blank), orders per customer (status blank) and the grand total (both blank). A rolled-up column shows `NULL`, which looks like data `NULL`s. Use `GROUPING(col)` (1 when the column is aggregated away) to tell them apart.

### 11.2 ROLLUP and CUBE

- `ROLLUP (a, b)` gives groupings `(a, b)`, `(a)` and `()`: a hierarchy of subtotals and a grand total.
- `CUBE (a, b)` gives every combination: `(a, b)`, `(a)`, `(b)` and `()`.

```sql
\pset null '(null)'
SELECT p.category, p.product_name, sum(oi.quantity) AS units
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY ROLLUP (p.category, p.product_name)
ORDER BY p.category, p.product_name;
```

```output
  category   | product_name | units
-------------+--------------+-------
 Electronics | Laptop       |     2
 Electronics | Mouse        |     7
 Electronics | (null)       |     9
 Furniture   | Chair        |     3
 Furniture   | Desk         |     1
 Furniture   | (null)       |     4
 Stationery  | Notebook     |    35
 Stationery  | (null)       |    35
 (null)      | (null)       |    48
(9 rows)
```

```sql
SELECT COALESCE(p.category, 'ALL CATEGORIES') AS category,
       GROUPING(p.category) AS is_total,
       sum(oi.quantity) AS units
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY ROLLUP (p.category)
ORDER BY GROUPING(p.category), p.category;
```

```output
    category    | is_total | units
----------------+----------+-------
 Electronics    |        0 |     9
 Furniture      |        0 |     4
 Stationery     |        0 |    35
 ALL CATEGORIES |        1 |    48
(4 rows)
```

> [!NOTE]
> The `JOIN` above connects each order line to its product; joins are the topic of section 04. For now read it as "bring in the product's category".

**Your turn:** use `CUBE (dept_id)` on `employees` (departments 1 and 2 only) to get each department's headcount plus a grand total. (With one column `CUBE` and `ROLLUP` are the same.)

<details>
<summary>Answer</summary>

```sql
SELECT dept_id, count(*) AS people
FROM employees
WHERE dept_id IN (1, 2)
GROUP BY CUBE (dept_id)
ORDER BY dept_id;
```

</details>

## 12. Why non-grouped columns fail, and how GROUP BY executes (Advanced)

### 12.1 The "bare column" error

After grouping, each group becomes **one** output row, but a group may contain many names. PostgreSQL refuses to guess which one you want:

```sql
SELECT dept_id, name, max(salary) FROM employees GROUP BY dept_id;
```

```output
ERROR:  column "employees.name" must appear in the GROUP BY clause or be used in an aggregate function
LINE 1: SELECT dept_id, name, max(salary) FROM employees GROUP BY de...
                        ^
```

Fixes, depending on what you actually need:

1. Add the column to `GROUP BY` (changes the meaning: one row per department and name).
2. Wrap it in an aggregate (`min(name)`, `string_agg(name, ', ')`).
3. To get **the employee with the highest salary in each department**, you want a row, not an aggregate: use `DISTINCT ON`, or a window function (section 06).

```sql
SELECT DISTINCT ON (dept_id) dept_id, name, salary
FROM employees
WHERE dept_id IS NOT NULL
ORDER BY dept_id, salary DESC, emp_id;
```

```output
 dept_id | name  |  salary
---------+-------+-----------
       1 | Alice | 150000.00
       2 | Eve   | 110000.00
       3 | Heidi |  70000.00
(3 rows)
```

> [!NOTE]
> If you group by a table's primary key, PostgreSQL knows every other column of that table is functionally dependent and allows them in `SELECT`: `SELECT e.emp_id, e.name ... GROUP BY e.emp_id` is valid. MySQL's older permissive behaviour (picking any row) does not exist in PostgreSQL.

### 12.2 Hash aggregate versus sort and group

PostgreSQL has two main strategies to form groups (see the plan with `EXPLAIN`, section 09):

- **HashAggregate:** build an in-memory hash table keyed by the group value; one pass, no sorted output. Needs memory proportional to the number of groups (it spills to disk if `work_mem` is exceeded).
- **Sort + GroupAggregate:** sort rows by the group key and aggregate neighbours. Good when input is already sorted (for example from an index), or when the groups are too many for memory; output comes out ordered.

The planner picks by estimated cost. You can discourage hashing to see the other plan:

```sql
EXPLAIN (COSTS OFF)
SELECT city, count(*) FROM customers GROUP BY city;
```

```output
         QUERY PLAN
-----------------------------
 HashAggregate
   Group Key: city
   ->  Seq Scan on customers
(3 rows)
```

```sql
SET enable_hashagg = off;
EXPLAIN (COSTS OFF)
SELECT city, count(*) FROM customers GROUP BY city;
```

```output
            QUERY PLAN
-----------------------------------
 GroupAggregate
   Group Key: city
   ->  Sort
         Sort Key: city
         ->  Seq Scan on customers
(5 rows)
```

> [!TIP]
> `enable_hashagg` is a diagnostic setting for experiments, not something to change in production. Prefer fixing statistics, indexes or `work_mem`.

**Your turn:** which strategy would you expect if an index on `city` existed and the table was large? (Answer in the details.)

<details>
<summary>Answer</summary>

A sorted index scan feeds rows already ordered by `city`, so a `GroupAggregate` (no extra sort) becomes attractive, especially when the result must also be ordered by `city`. The planner still decides on cost.

</details>

## 13. Solving this section's programming problems

Try each problem yourself first. Open the hints before the solution.

### 13.1 Count Orders for Each Order Status

Question: [README problem 1](README.md#1-count-orders-for-each-order-status).

**Hints**

- One output row per status means `GROUP BY status`.
- `count(*)` counts the orders in each group; alias it `order_count`.

**Edge cases:** a status with zero orders does not appear at all (groups only exist for existing rows); sort explicitly because `GROUP BY` does not guarantee order.

<details>
<summary>Reference solution</summary>

```sql
SELECT status, count(*) AS order_count
FROM orders
GROUP BY status
ORDER BY status;
```

```output
  status   | order_count
-----------+-------------
 cancelled |           1
 delivered |           6
 shipped   |           1
(3 rows)
```

</details>

### 13.2 Find Departments Whose Average Salary Is Greater Than 85,000

Question: [README problem 2](README.md#2-find-departments-whose-average-salary-is-greater-than-85000).

**Hints**

- Remove employees without a department in `WHERE` (row filter).
- Filter on the average in `HAVING` (group filter), repeating the expression, not the alias.
- `round(avg(salary), 2)` for the display value.

**Edge cases:** without the `WHERE`, Judy's `NULL` group (average 50000) would be filtered out by `HAVING` anyway here, but the condition documents intent and matters if the threshold were lower; "strictly greater" means `>`, not `>=`.

<details>
<summary>Reference solution</summary>

```sql
SELECT dept_id, round(avg(salary), 2) AS avg_salary
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
HAVING avg(salary) > 85000
ORDER BY dept_id;
```

```output
 dept_id | avg_salary
---------+------------
       1 |  120000.00
       2 |   90000.00
(2 rows)
```

</details>

### 13.3 Find Customers Whose City Contains the Text 'york' Regardless of Case

Question: [README problem 3](README.md#3-find-customers-whose-city-contains-the-text-york-regardless-of-case).

**Hints**

- You need a substring match, so wildcards go on both sides.
- Case-insensitive matching: `ILIKE`.

**Edge cases:** `LIKE` would match nothing for `'%york%'` because the data says `New York`; a city containing `%` or `_` would need escaping.

<details>
<summary>Reference solution</summary>

```sql
SELECT name
FROM customers
WHERE city ILIKE '%york%'
ORDER BY name;
```

```output
 name
------
 Ann
 Cara
(2 rows)
```

</details>

### 13.4 Calculate Total Revenue per Product Category Excluding Cancelled Orders

Question: [README problem 4](README.md#4-calculate-total-revenue-per-product-category-excluding-cancelled-orders).

**Hints**

- Revenue of a line is `quantity * price`; `quantity` lives in `order_items`, `price` and `category` in `products`, and `status` in `orders`.
- Connect the three tables with `JOIN ... ON` (see section 04 for details).
- Exclude cancelled orders in `WHERE`, then `GROUP BY category` and `sum(...)`.

**Edge cases:** use `status <> 'cancelled'` (status is `NOT NULL`, so no `NULL` trap); a category with only cancelled sales would vanish; `sum` of `numeric` keeps two decimals.

<details>
<summary>Reference solution</summary>

```sql
SELECT p.category, sum(oi.quantity * p.price) AS revenue
FROM order_items oi
JOIN orders   o ON o.order_id   = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status <> 'cancelled'
GROUP BY p.category
ORDER BY revenue DESC;
```

```output
  category   | revenue
-------------+---------
 Electronics | 2150.00
 Furniture   |  750.00
 Stationery  |  175.00
(3 rows)
```

</details>

### 13.5 List Customers Who Placed at Least Two Orders With Their Order Counts

Question: [README problem 5](README.md#5-list-customers-who-placed-at-least-two-orders-with-their-order-counts).

**Hints**

- Join `customers` to `orders`, group by the customer (include `customer_id` so two customers with the same name stay separate), count orders.
- Keep groups with `HAVING count(*) >= 2`.
- Sort by count descending, then name.

**Edge cases:** Eli has no orders, so an inner join drops him (correct here, because he cannot reach 2 anyway); count all statuses, as the question says.

<details>
<summary>Reference solution</summary>

```sql
SELECT c.name, count(*) AS order_count
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.name
HAVING count(*) >= 2
ORDER BY order_count DESC, c.name;
```

```output
 name | order_count
------+-------------
 Ann  |           3
 Ben  |           2
 Cara |           2
(3 rows)
```

</details>

### 13.6 Practice tasks

**Use `ROLLUP` to get revenue per category with a grand total.** Hint: `GROUP BY ROLLUP (category)` and `COALESCE` the `NULL` label.

<details>
<summary>Reference solution</summary>

```sql
SELECT COALESCE(p.category, 'TOTAL') AS category,
       sum(oi.quantity * p.price)    AS revenue
FROM order_items oi
JOIN orders   o ON o.order_id   = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status <> 'cancelled'
GROUP BY ROLLUP (p.category)
ORDER BY GROUPING(p.category), revenue DESC;
```

```output
  category   | revenue
-------------+---------
 Electronics | 2150.00
 Furniture   |  750.00
 Stationery  |  175.00
 TOTAL       | 3075.00
(4 rows)
```

</details>

**Use `string_agg` to list the employee names in each department.** Hint: put the `ORDER BY` inside `string_agg`.

<details>
<summary>Reference solution</summary>

```sql
SELECT d.dept_name, string_agg(e.name, ', ' ORDER BY e.name) AS employees
FROM departments d
JOIN employees e ON e.dept_id = d.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY d.dept_id;
```

```output
  dept_name  |        employees
-------------+-------------------------
 Engineering | Alice, Bob, Carol, Dave
 Sales       | Eve, Frank, Grace
 HR          | Heidi, Ivan
(3 rows)
```

</details>

## 14. Interview Q&A

### Easy

**1. What is the difference between `WHERE` and `HAVING`?**
`WHERE` filters individual rows before grouping and cannot use aggregates; `HAVING` filters groups after aggregation and can. Row-level conditions belong in `WHERE` because it reduces work early. *Probe:* "write a query for departments with more than 3 employees earning over 50k" (row filter in `WHERE`, `HAVING count(*) > 3`).

**2. What does `GROUP BY` do and what must appear in the `SELECT` list?**
It partitions rows into groups of equal values and collapses each group to one row. Every selected column must be in `GROUP BY` or wrapped in an aggregate (exception: columns functionally dependent on a grouped primary key). `NULL`s form one group.

**3. What are the common aggregate functions?**
`count`, `sum`, `avg`, `min`, `max`; also `string_agg`, `array_agg`, `bool_and`/`bool_or`, `stddev`, `percentile_cont` (ordered-set). They ignore `NULL` inputs except `count(*)`.

**4. What is the difference between `LIKE` and `ILIKE`?**
`LIKE` is case-sensitive; `ILIKE` is the PostgreSQL case-insensitive version. Both use `%` (any characters) and `_` (one character). Neither is index-friendly with a leading wildcard unless you use trigram indexes. For regular expressions use `~` and `~*`.

**5. How do `BETWEEN` and `IN` work? Is `BETWEEN` inclusive?**
`x BETWEEN a AND b` means `x >= a AND x <= b`, so yes, both ends are inclusive, and `a` must be the smaller value. `x IN (a, b, c)` means `x = a OR x = b OR x = c`; `NOT IN` is dangerous when the list contains `NULL`. *Probe:* "why is `BETWEEN` risky with timestamps?" (the upper bound excludes the rest of that day; use a half-open range).

### Medium

**1. What is the difference between `COUNT(*)`, `COUNT(col)` and `COUNT(DISTINCT col)`?**
Rows; non-null values; distinct non-null values. On `customers`: 5, 4 (one missing email) and, for city, 3 distinct.

**2. How do aggregates handle `NULL` values?**
They skip them (only `count(*)` counts rows regardless). An aggregate over no rows, or only `NULL`s, returns `NULL`, except `count`, which returns 0. `avg` divides by the number of non-null values. Use `COALESCE` to supply defaults.

**3. What does the `FILTER (WHERE ...)` clause do on an aggregate?**
It restricts which rows feed that one aggregate, so one scan can produce several conditional counts or sums: `count(*) FILTER (WHERE status = 'shipped')`. It is cleaner than `SUM(CASE WHEN ...)` and is the idiomatic PostgreSQL pivot technique.

**4. Can you use a column alias in `HAVING`? In `GROUP BY`?**
In `GROUP BY` yes (PostgreSQL allows output-column names and positions). In `HAVING` no; repeat the aggregate expression, or wrap the query in a subquery/CTE and filter outside. Aliases are also allowed in `ORDER BY`.

**5. What are `GROUPING SETS`, `ROLLUP` and `CUBE`?**
Extensions of `GROUP BY` that compute several groupings in one pass. `GROUPING SETS` lists them explicitly; `ROLLUP (a, b)` yields `(a, b)`, `(a)`, `()`; `CUBE (a, b)` yields all four combinations. `GROUPING(col)` distinguishes subtotal `NULL`s from real ones.

### Hard

**1. Why does `SELECT dept_id, name, MAX(salary) ... GROUP BY dept_id` fail, and how can you fix it?**
`name` is neither grouped nor aggregated, and a department has many names, so the result would be ambiguous. Fix by choosing the semantics: group by `name` too, aggregate it, or, to get the top earner's row, use `DISTINCT ON (dept_id) ... ORDER BY dept_id, salary DESC` or `ROW_NUMBER()` over a partition (section 06). A correlated subquery or join to the grouped maximum also works but returns ties.

**2. How does PostgreSQL execute a `GROUP BY` (hash aggregate vs sort + group aggregate)?**
`HashAggregate` builds a hash table of groups in one pass (unsorted output, memory-bound, spills to disk on large cardinality). `GroupAggregate` needs input sorted by the keys (explicit sort or an index) and streams groups, producing sorted output. `Parallel` variants partially aggregate in workers. The planner chooses by cost estimates; `EXPLAIN ANALYZE` shows which. *Probe:* "how would an index change it?" (ordered index scan avoids the sort).

**3. What is the difference between `string_agg` and `array_agg`, and how do you order their output?**
`string_agg(expr, delim)` yields one delimited text and ignores `NULL`s; `array_agg(expr)` yields an array of the input type and keeps `NULL`s. Both take an aggregate-level `ORDER BY` inside the parentheses (`string_agg(name, ', ' ORDER BY name)`); without it the order is unspecified. `DISTINCT` can be added: `array_agg(DISTINCT city ORDER BY city)`.

## 15. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Goal | Syntax |
|------|--------|
| Filter rows | `WHERE cond` |
| Range, inclusive | `x BETWEEN a AND b` |
| Membership | `x IN (a, b, c)` |
| Substring, any case | `col ILIKE '%text%'` |
| Per-group numbers | `GROUP BY key` + aggregate |
| Filter groups | `HAVING aggregate_cond` |
| Conditional aggregate | `count(*) FILTER (WHERE cond)` |
| Glue names | `string_agg(col, ', ' ORDER BY col)` |
| Subtotals | `GROUP BY ROLLUP (a, b)` |
| Distinct count | `count(DISTINCT col)` |

**Common mistakes**

- Mixing `AND` and `OR` without parentheses.
- Using `BETWEEN` for timestamps or putting the bounds in the wrong order.
- Using an aggregate in `WHERE`, or a plain row filter in `HAVING`.
- Selecting a column that is not in `GROUP BY` and not aggregated.
- Using a `SELECT` alias in `HAVING` or `WHERE`.
- Forgetting that `count(col)` skips `NULL` and `GROUP BY` makes a `NULL` group.
- Expecting `GROUP BY` to sort the output; add `ORDER BY`.
- Putting `ORDER BY` outside `string_agg(...)` instead of inside.

**Further reading**

- [Comparison functions and operators](https://www.postgresql.org/docs/current/functions-comparison.html)
- [Pattern matching: LIKE, ILIKE](https://www.postgresql.org/docs/current/functions-matching.html)
- [Aggregate functions](https://www.postgresql.org/docs/current/functions-aggregate.html)
- [GROUP BY and HAVING](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-GROUP)
- [GROUPING SETS, CUBE and ROLLUP](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-GROUPING-SETS)
- [Aggregate expressions and FILTER](https://www.postgresql.org/docs/current/sql-expressions.html#SYNTAX-AGGREGATES)

Next: [03 - Functions, CASE and Type Casting](../03-functions-case-and-type-casting/tutorial.md)
