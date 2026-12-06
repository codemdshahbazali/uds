# 14 - Advanced Query Patterns: Complete Tutorial

> [!NOTE]
> **Audience:** learners who know joins, aggregation, CTEs and window functions (sections 02-06) and want the classic interview patterns.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** the examples use the shared dataset plus a few small inline tables (`logins`, `contacts`, `events`) that each chapter creates when needed.
> Practice questions for this section live in the [README](README.md).

## How to use this tutorial

1. Read the chapters in order. Each pattern is a small recipe; the later ones combine earlier recipes.
2. Run every `sql` block yourself in `psql`. Several patterns look like magic until you print the intermediate columns.
3. Try each **Your turn** exercise before opening the answer.
4. Interviewers rarely want the fanciest query. They want a correct one, explained step by step, with the edge cases named (ties, `NULL`s, duplicates, empty groups).

## Table of contents

- [0. Setup](#0-setup)
- [1. Pivoting rows into columns (Beginner)](#1-pivoting-rows-into-columns-beginner)
- [2. Finding and deleting duplicates (Beginner)](#2-finding-and-deleting-duplicates-beginner)
- [3. Medians and percentiles (Intermediate)](#3-medians-and-percentiles-intermediate)
- [4. Top N per group (Intermediate)](#4-top-n-per-group-intermediate)
- [5. Gaps and islands (Intermediate)](#5-gaps-and-islands-intermediate)
- [6. First event per entity and date arithmetic (Intermediate)](#6-first-event-per-entity-and-date-arithmetic-intermediate)
- [7. Filling missing time buckets (Intermediate)](#7-filling-missing-time-buckets-intermediate)
- [8. Cohorts and retention (Advanced)](#8-cohorts-and-retention-advanced)
- [9. Sessionization (Advanced)](#9-sessionization-advanced)
- [10. Pagination and sorting over a joined result (Advanced)](#10-pagination-and-sorting-over-a-joined-result-advanced)
- [11. Solving this section's programming problems](#11-solving-this-sections-programming-problems)
- [12. Interview Q&A](#12-interview-qa)
- [13. Cheat sheet, common mistakes and further reading](#13-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md). Re-running `schema.sql` resets the shared tables. The small inline tables created in this tutorial (`contacts`, `logins`, `events`, ...) are not part of `schema.sql`; drop them manually if you want to recreate them.

Check that the data is there:

```sql
SELECT count(*) AS orders FROM orders;
```

```output
 orders
--------
      8
(1 row)
```

## 1. Pivoting rows into columns (Beginner)

### 1.1 Analogy: turning a ledger into a scoreboard

A ledger lists one line per event ("May, delivered"). A scoreboard has one row per month and one column per outcome. **Pivoting** turns the values of one column into column headings. PostgreSQL has a `crosstab` function in the `tablefunc` extension, but it needs a fixed output type declaration and is awkward. The portable technique is **conditional aggregation**: aggregate once per output column, each aggregate counting only matching rows.

Start with the long form (one row per month and status):

```sql
SELECT to_char(order_date, 'YYYY-MM') AS month, status, count(*)
FROM orders GROUP BY 1, 2 ORDER BY 1, 2;
```

```output
  month  |  status   | count
---------+-----------+-------
 2024-04 | delivered |     3
 2024-05 | cancelled |     1
 2024-05 | delivered |     1
 2024-05 | shipped   |     1
 2024-06 | delivered |     2
(5 rows)
```

Now pivot with the `FILTER` clause. Each `count(*) FILTER (WHERE ...)` is a column:

```sql
SELECT to_char(order_date, 'YYYY-MM') AS month,
       count(*) FILTER (WHERE status = 'delivered') AS delivered,
       count(*) FILTER (WHERE status = 'shipped')   AS shipped,
       count(*) FILTER (WHERE status = 'cancelled') AS cancelled
FROM orders
GROUP BY 1
ORDER BY 1;
```

```output
  month  | delivered | shipped | cancelled
---------+-----------+---------+-----------
 2024-04 |         3 |       0 |         0
 2024-05 |         1 |       1 |         1
 2024-06 |         2 |       0 |         0
(3 rows)
```

The classic `CASE` version works in every database and gives the same result:

```sql
SELECT to_char(order_date, 'YYYY-MM') AS month,
       sum(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) AS delivered,
       sum(CASE WHEN status = 'shipped'   THEN 1 ELSE 0 END) AS shipped,
       sum(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled
FROM orders
GROUP BY 1
ORDER BY 1;
```

```output
  month  | delivered | shipped | cancelled
---------+-----------+---------+-----------
 2024-04 |         3 |       0 |         0
 2024-05 |         1 |       1 |         1
 2024-06 |         2 |       0 |         0
(3 rows)
```

You can pivot sums as well as counts. Here revenue per city, split by category (cancelled orders excluded):

```sql
SELECT c.city,
       sum(oi.quantity * p.price) FILTER (WHERE p.category = 'Electronics') AS electronics,
       sum(oi.quantity * p.price) FILTER (WHERE p.category = 'Furniture')   AS furniture
FROM orders o
JOIN customers c    USING (customer_id)
JOIN order_items oi USING (order_id)
JOIN products p     USING (product_id)
WHERE o.status <> 'cancelled'
GROUP BY c.city
ORDER BY c.city;
```

```output
   city   | electronics | furniture
----------+-------------+-----------
 Boston   |             |    150.00
 Chicago  |      100.00 |    600.00
 New York |     2050.00 |
(3 rows)
```

> [!NOTE]
> The set of output columns is fixed when you write the query. If new statuses appear, you must add columns (or generate the SQL dynamically). That is the price of "pivot without `crosstab`".

**Common mistake:** `sum(CASE WHEN ... THEN 1 END)` without an `ELSE 0` returns `NULL`, not `0`, for groups with no matches. Use `count(*) FILTER (...)` (always an integer) or add `ELSE 0`. A pivot cell that should be `0` but prints blank is this bug.

**Your turn:** one row per customer name with the number of `delivered` and `shipped` orders, ordered by name (customers with no orders may be left out).

<details>
<summary>Answer</summary>

```sql
SELECT c.name,
       count(*) FILTER (WHERE o.status = 'delivered') AS delivered,
       count(*) FILTER (WHERE o.status = 'shipped')   AS shipped
FROM customers c JOIN orders o USING (customer_id)
GROUP BY c.name
ORDER BY c.name;
```

```output
 name | delivered | shipped
------+-----------+---------
 Ann  |         2 |       1
 Ben  |         2 |       0
 Cara |         1 |       0
 Dan  |         1 |       0
(4 rows)
```

</details>

## 2. Finding and deleting duplicates (Beginner)

### 2.1 Analogy: two copies of the same letter in the post pile

To remove duplicates you first have to decide what makes two rows "the same" (here: the same `email`) and which copy to keep (here: the lowest `id`). Always *find* before you delete.

```sql
CREATE TABLE contacts (id INT, email TEXT);
INSERT INTO contacts VALUES (1,'a@x.com'), (2,'b@x.com'), (3,'a@x.com'), (4,'a@x.com');

SELECT email, count(*) AS copies, array_agg(id ORDER BY id) AS ids
FROM contacts
GROUP BY email
HAVING count(*) > 1;
```

```output
CREATE TABLE
INSERT 0 4
  email  | copies |   ids
---------+--------+---------
 a@x.com |      3 | {1,3,4}
(1 row)
```

`ROW_NUMBER()` numbers the copies within each group; anything with `rn > 1` is a surplus copy:

```sql
SELECT id, email, row_number() OVER (PARTITION BY email ORDER BY id) AS rn
FROM contacts ORDER BY id;
```

```output
 id |  email  | rn
----+---------+----
  1 | a@x.com |  1
  2 | b@x.com |  1
  3 | a@x.com |  2
  4 | a@x.com |  3
(4 rows)
```

There are three standard ways to delete the surplus. We run each inside a transaction and roll back, so the table keeps its four rows for the next experiment.

**Way 1: self-join with `DELETE ... USING`.** Delete a row if another row with the same email has a smaller id:

```sql
BEGIN;
DELETE FROM contacts c USING contacts k
WHERE c.email = k.email AND c.id > k.id;
SELECT id, email FROM contacts ORDER BY id;
ROLLBACK;
```

```output
BEGIN
DELETE 2
 id |  email
----+---------
  1 | a@x.com
  2 | b@x.com
(2 rows)

ROLLBACK
```

**Way 2: delete the ids numbered above 1.**

```sql
BEGIN;
DELETE FROM contacts
WHERE id IN (SELECT id FROM (
    SELECT id, row_number() OVER (PARTITION BY email ORDER BY id) AS rn
    FROM contacts) t
    WHERE rn > 1);
SELECT id, email FROM contacts ORDER BY id;
ROLLBACK;
```

```output
BEGIN
DELETE 2
 id |  email
----+---------
  1 | a@x.com
  2 | b@x.com
(2 rows)

ROLLBACK
```

**Way 3: keep the minimum id per group.**

```sql
BEGIN;
DELETE FROM contacts
WHERE id NOT IN (SELECT min(id) FROM contacts GROUP BY email);
SELECT id, email FROM contacts ORDER BY id;
ROLLBACK;
```

```output
BEGIN
DELETE 2
 id |  email
----+---------
  1 | a@x.com
  2 | b@x.com
(2 rows)

ROLLBACK
```

### 2.2 Duplicates with no id column

If rows have no unique column at all, use the physical row address `ctid` as a tie-breaker. Afterwards, add a unique index so the problem cannot return:

```sql
CREATE TABLE contacts_noid (email TEXT);
INSERT INTO contacts_noid VALUES ('a@x.com'), ('b@x.com'), ('a@x.com'), ('a@x.com');
DELETE FROM contacts_noid
WHERE ctid NOT IN (SELECT min(ctid) FROM contacts_noid GROUP BY email);
SELECT email, count(*) FROM contacts_noid GROUP BY email ORDER BY email;
CREATE UNIQUE INDEX contacts_noid_email_uq ON contacts_noid (email);
INSERT INTO contacts_noid VALUES ('a@x.com');
```

```output
CREATE TABLE
INSERT 0 4
DELETE 2
  email  | count
---------+-------
 a@x.com |     1
 b@x.com |     1
(2 rows)

CREATE INDEX
ERROR:  duplicate key value violates unique constraint "contacts_noid_email_uq"
DETAIL:  Key (email)=(a@x.com) already exists.
```

> [!WARNING]
> `ctid` is not a stable identifier: it changes when a row is updated or the table is vacuumed. Use it only inside a single cleanup statement.

**Common mistake:** `NOT IN` with a subquery that can return `NULL` deletes nothing (the `NOT IN` trap, section 05). `min(id)` over a `NOT NULL` id is safe; if `id` could be `NULL`, prefer `NOT EXISTS` or the `ROW_NUMBER` form. Also: always run the matching `SELECT` first, and delete inside a transaction.

**Your turn:** write the query that lists the ids that would be deleted (the surplus copies).

<details>
<summary>Answer</summary>

```sql
SELECT id FROM (
    SELECT id, row_number() OVER (PARTITION BY email ORDER BY id) AS rn
    FROM contacts) t
WHERE rn > 1 ORDER BY id;
```

```output
 id
----
  3
  4
(2 rows)
```

</details>

## 3. Medians and percentiles (Intermediate)

### 3.1 Analogy: the person in the middle of a line

Line everyone up by salary. The **median** is the salary of the person standing in the middle. Unlike the average, one billionaire does not move it. If the line has an even number of people, the median is the midpoint of the two middle ones.

PostgreSQL has **ordered-set aggregates**: `percentile_cont` (continuous, interpolates) and `percentile_disc` (discrete, picks an actual value). They use the `WITHIN GROUP (ORDER BY ...)` syntax:

```sql
SELECT percentile_cont(0.5) WITHIN GROUP (ORDER BY salary) AS median
FROM employees;
```

```output
 median
--------
  85000
(1 row)
```

The ten salaries sorted are 50000, 60000, 70000, 80000, 80000, 90000, 110000, 120000, 120000, 150000. The middle two are 80000 and 90000, so the continuous median is 85000. The discrete version returns an actual row value instead of interpolating:

```sql
SELECT percentile_disc(0.5) WITHIN GROUP (ORDER BY salary) AS median_disc
FROM employees;
```

```output
 median_disc
-------------
    80000.00
(1 row)
```

`percentile_cont` returns `double precision`. Rounding with `round(x, 2)` needs `numeric`, so cast first:

```sql
SELECT round(percentile_cont(0.5) WITHIN GROUP (ORDER BY salary), 2) AS median_salary
FROM employees;
```

```output
ERROR:  function round(double precision, integer) does not exist
LINE 1: SELECT round(percentile_cont(0.5) WITHIN GROUP (ORDER BY sal...
               ^
HINT:  No function matches the given name and argument types. You might need to add explicit type casts.
```

```sql
SELECT round(percentile_cont(0.5) WITHIN GROUP (ORDER BY salary)::numeric, 2) AS median_salary
FROM employees;
```

```output
 median_salary
---------------
      85000.00
(1 row)
```

Percentiles work per group and in arrays:

```sql
SELECT d.dept_name,
       percentile_cont(0.5) WITHIN GROUP (ORDER BY e.salary) AS median
FROM employees e JOIN departments d USING (dept_id)
GROUP BY d.dept_name ORDER BY d.dept_name;

SELECT avg(salary) AS mean,
       percentile_cont(ARRAY[0.25, 0.5, 0.75]) WITHIN GROUP (ORDER BY salary) AS quartiles
FROM employees;
```

```output
  dept_name  | median
-------------+--------
 Engineering | 120000
 HR          |  65000
 Sales       |  80000
(3 rows)

        mean        |      quartiles
--------------------+----------------------
 93000.000000000000 | {72500,85000,117500}
(1 row)
```

Note the mean (93000) differs from the median (85000): the high earners pull the mean up.

### 3.2 The portable way: row numbers

Where ordered-set aggregates are unavailable, number the rows and average the middle one or two:

```sql
SELECT round(avg(salary), 2) AS median_by_hand
FROM (SELECT salary,
             row_number() OVER (ORDER BY salary) AS rn,
             count(*) OVER () AS n
      FROM employees) t
WHERE rn IN ((n + 1) / 2, (n + 2) / 2);
```

```output
 median_by_hand
----------------
       85000.00
(1 row)
```

With `n = 10` the integer divisions give 5 and 6; with `n = 9` both give 5. That trick handles odd and even counts.

**Common mistake:** `avg()` is not a median, and `percentile_cont` on an empty set returns `NULL` (not an error). Remember that `NULL` values are ignored by the aggregate.

**Your turn:** the median price per product category.

<details>
<summary>Answer</summary>

```sql
SELECT category,
       percentile_cont(0.5) WITHIN GROUP (ORDER BY price) AS median_price
FROM products GROUP BY category ORDER BY category;
```

```output
  category   | median_price
-------------+--------------
 Electronics |        512.5
 Furniture   |          225
 Stationery  |            5
(3 rows)
```

</details>

## 4. Top N per group (Intermediate)

### 4.1 Analogy: the podium for every event

At a sports day each event has its own podium. A global `ORDER BY ... LIMIT 3` would give you the three best athletes overall; you need the top three **within each event**. That needs a per-group ranking: `PARTITION BY` the group, `ORDER BY` the measure, keep the rows whose rank is at most N.

First, the revenue per product (cancelled orders excluded), so we know what we are ranking:

```sql
SELECT p.category, p.product_name, sum(oi.quantity * p.price) AS revenue
FROM order_items oi
JOIN orders o   ON o.order_id = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status <> 'cancelled'
GROUP BY p.category, p.product_name
ORDER BY 1, 3 DESC;
```

```output
  category   | product_name | revenue
-------------+--------------+---------
 Electronics | Laptop       | 2000.00
 Electronics | Mouse        |  150.00
 Furniture   | Chair        |  450.00
 Furniture   | Desk         |  300.00
 Stationery  | Notebook     |  175.00
(5 rows)
```

Now rank inside each category and filter. A window function cannot appear in `WHERE`, so wrap it in a CTE or subquery:

```sql
WITH product_revenue AS (
    SELECT p.category, p.product_name, sum(oi.quantity * p.price) AS revenue
    FROM order_items oi
    JOIN orders o   ON o.order_id = oi.order_id
    JOIN products p ON p.product_id = oi.product_id
    WHERE o.status <> 'cancelled'
    GROUP BY p.category, p.product_name
), ranked AS (
    SELECT category, product_name, revenue,
           rank() OVER (PARTITION BY category ORDER BY revenue DESC) AS rank
    FROM product_revenue
)
SELECT category, product_name, revenue, rank
FROM ranked
WHERE rank <= 2
ORDER BY category, rank;
```

```output
  category   | product_name | revenue | rank
-------------+--------------+---------+------
 Electronics | Laptop       | 2000.00 |    1
 Electronics | Mouse        |  150.00 |    2
 Furniture   | Chair        |  450.00 |    1
 Furniture   | Desk         |  300.00 |    2
 Stationery  | Notebook     |  175.00 |    1
(5 rows)
```

### 4.2 Choosing between ROW_NUMBER, RANK and DENSE_RANK

They differ only when values tie. Engineering has Bob and Carol both at 120000:

```sql
SELECT name, salary,
       row_number() OVER (ORDER BY salary DESC) AS rn,
       rank()       OVER (ORDER BY salary DESC) AS rnk,
       dense_rank() OVER (ORDER BY salary DESC) AS drnk
FROM employees
WHERE dept_id = 1
ORDER BY salary DESC, name;
```

```output
 name  |  salary   | rn | rnk | drnk
-------+-----------+----+-----+------
 Alice | 150000.00 |  1 |   1 |    1
 Bob   | 120000.00 |  2 |   2 |    2
 Carol | 120000.00 |  3 |   2 |    2
 Dave  |  90000.00 |  4 |   4 |    3
(4 rows)
```

| Function | Ties | "Top 2" returns |
|----------|------|-----------------|
| `row_number()` | Arbitrary tie-break, always unique | Exactly 2 rows per group |
| `rank()` | Equal rank, then a gap | 2 or more (all tied for 2nd) |
| `dense_rank()` | Equal rank, no gap | Rows for the 2 best distinct values |

If you need exactly N rows, use `row_number()` and add a deterministic tie-breaker to the `ORDER BY`.

### 4.3 Latest row per group: DISTINCT ON and LATERAL

For "top 1 per group" PostgreSQL has a shorthand, `DISTINCT ON`, which keeps the first row of each group according to `ORDER BY`:

```sql
SELECT DISTINCT ON (customer_id) customer_id, order_id, order_date
FROM orders
ORDER BY customer_id, order_date DESC, order_id DESC;
```

```output
 customer_id | order_id | order_date
-------------+----------+------------
           1 |        5 | 2024-05-20
           2 |        6 | 2024-05-25
           3 |        8 | 2024-06-10
           4 |        7 | 2024-06-01
(4 rows)
```

For "top N per group" with a small N and an index, a `LATERAL` subquery runs once per group and stops after N rows:

```sql
SELECT c.name, o.order_id, o.order_date
FROM customers c
CROSS JOIN LATERAL (
    SELECT order_id, order_date
    FROM orders o
    WHERE o.customer_id = c.customer_id
    ORDER BY order_date DESC
    LIMIT 2
) o
ORDER BY c.name, o.order_date DESC;
```

```output
 name | order_id | order_date
------+----------+------------
 Ann  |        5 | 2024-05-20
 Ann  |        2 | 2024-04-15
 Ben  |        6 | 2024-05-25
 Ben  |        3 | 2024-04-10
 Cara |        8 | 2024-06-10
 Cara |        4 | 2024-05-02
 Dan  |        7 | 2024-06-01
(7 rows)
```

Eli has no orders, so `CROSS JOIN LATERAL` drops him; use `LEFT JOIN LATERAL (...) o ON true` to keep customers without rows.

**Common mistake:** `WHERE rank() OVER (...) <= 2` is illegal: window functions are evaluated after `WHERE`. Wrap the ranking in a subquery or CTE. Another: forgetting a tie-breaker, which makes the result differ between runs.

**Your turn:** the two highest-paid employees per department (ignore employees with no department), using `row_number()` with ties broken by name.

<details>
<summary>Answer</summary>

```sql
SELECT dept_id, name, salary FROM (
    SELECT dept_id, name, salary,
           row_number() OVER (PARTITION BY dept_id ORDER BY salary DESC, name) AS rn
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

</details>

## 5. Gaps and islands (Intermediate)

### 5.1 Analogy: dots on a calendar

Mark every day a user logged in with a dot on a calendar. Runs of adjacent dots are **islands** (streaks); the blank stretches between them are **gaps**. The problem: find each island's start, end and length.

```sql
CREATE TABLE logins (user_id INT, login_date DATE);
INSERT INTO logins VALUES
(1,'2024-01-01'),(1,'2024-01-02'),(1,'2024-01-03'),
(1,'2024-01-05'),(1,'2024-01-06'),(1,'2024-01-10');
```

```output
CREATE TABLE
INSERT 0 6
```

### 5.2 The trick: date minus row number

Within one user, number the login days 1, 2, 3, ... While the dates advance by exactly one day per row, `date - row_number` stays **constant**. When a day is skipped, the date jumps but the row number does not, so the difference changes. Rows in the same island share the same difference:

```sql
SELECT user_id, login_date,
       row_number() OVER (PARTITION BY user_id ORDER BY login_date) AS rn,
       login_date - (row_number() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
FROM logins
ORDER BY login_date;
```

```output
 user_id | login_date | rn |    grp
---------+------------+----+------------
       1 | 2024-01-01 |  1 | 2023-12-31
       1 | 2024-01-02 |  2 | 2023-12-31
       1 | 2024-01-03 |  3 | 2023-12-31
       1 | 2024-01-05 |  4 | 2024-01-01
       1 | 2024-01-06 |  5 | 2024-01-01
       1 | 2024-01-10 |  6 | 2024-01-04
(6 rows)
```

The `grp` value is meaningless by itself; it is just a label that is identical within an island. Group by it:

```sql
SELECT user_id,
       min(login_date) AS streak_start,
       max(login_date) AS streak_end,
       count(*)        AS days
FROM (
    SELECT user_id, login_date,
           login_date - (row_number() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
    FROM (SELECT DISTINCT user_id, login_date FROM logins) d
) t
GROUP BY user_id, grp
ORDER BY streak_start;
```

```output
 user_id | streak_start | streak_end | days
---------+--------------+------------+------
       1 | 2024-01-01   | 2024-01-03 |    3
       1 | 2024-01-05   | 2024-01-06 |    2
       1 | 2024-01-10   | 2024-01-10 |    1
(3 rows)
```

The inner `SELECT DISTINCT` matters: see the common mistake below.

### 5.3 The gaps themselves with LAG

`LAG` looks at the previous row. A gap exists wherever the difference to the previous date is more than one day:

```sql
SELECT user_id, login_date,
       login_date - lag(login_date) OVER (PARTITION BY user_id ORDER BY login_date) AS gap
FROM logins
ORDER BY login_date;
```

```output
 user_id | login_date | gap
---------+------------+-----
       1 | 2024-01-01 |
       1 | 2024-01-02 |   1
       1 | 2024-01-03 |   1
       1 | 2024-01-05 |   2
       1 | 2024-01-06 |   1
       1 | 2024-01-10 |   4
(6 rows)
```

The missing ranges (the "gaps" in gaps-and-islands) are:

```sql
SELECT user_id, prev_date + 1 AS gap_start, login_date - 1 AS gap_end
FROM (SELECT user_id, login_date,
             lag(login_date) OVER (PARTITION BY user_id ORDER BY login_date) AS prev_date
      FROM logins) t
WHERE login_date - prev_date > 1
ORDER BY gap_start;
```

```output
 user_id | gap_start  |  gap_end
---------+------------+------------
       1 | 2024-01-04 | 2024-01-04
       1 | 2024-01-07 | 2024-01-09
(2 rows)
```

An alternative island technique avoids the subtraction trick: flag the first row of each island with `LAG`, then take a running sum of the flags as the island id (the same idea reappears in sessionization, chapter 9).

**Common mistake:** duplicate dates break the row-number trick, because the row number advances while the date does not. Watch what happens if user 1 logs in twice on 2 January (inside a transaction that we roll back):

```sql
BEGIN;
INSERT INTO logins VALUES (1, '2024-01-02');
SELECT user_id, min(login_date) AS streak_start, max(login_date) AS streak_end, count(*) AS days
FROM (SELECT user_id, login_date,
             login_date - (row_number() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
      FROM logins) t
GROUP BY user_id, grp
ORDER BY streak_start;
ROLLBACK;
```

```output
BEGIN
INSERT 0 1
 user_id | streak_start | streak_end | days
---------+--------------+------------+------
       1 | 2024-01-01   | 2024-01-06 |    4
       1 | 2024-01-02   | 2024-01-03 |    2
       1 | 2024-01-10   | 2024-01-10 |    1
(3 rows)

ROLLBACK
```

Wrong islands. De-duplicate with `SELECT DISTINCT user_id, login_date` first, as in the solution above. For timestamps, truncate to the day first.

**Your turn:** return the length of the longest streak in `logins`.

<details>
<summary>Answer</summary>

```sql
SELECT max(days) AS longest_streak FROM (
    SELECT count(*) AS days
    FROM (SELECT login_date,
                 login_date - (row_number() OVER (ORDER BY login_date))::int AS grp
          FROM logins) t
    GROUP BY grp
) s;
```

```output
 longest_streak
----------------
              3
(1 row)
```

</details>

## 6. First event per entity and date arithmetic (Intermediate)

### 6.1 Analogy: how long until the first purchase

"How long after signing up did each customer first buy?" is the first step of every onboarding or conversion analysis. You need the earliest event per entity (a `min()` per group) and date subtraction. In PostgreSQL, `date - date` returns an **integer number of days**.

```sql
SELECT c.name, c.signup_date,
       min(o.order_date) AS first_order,
       min(o.order_date) - c.signup_date AS days_to_first_order
FROM customers c
LEFT JOIN orders o USING (customer_id)
GROUP BY c.customer_id, c.name, c.signup_date
ORDER BY c.name;
```

```output
 name | signup_date | first_order | days_to_first_order
------+-------------+-------------+---------------------
 Ann  | 2024-01-05  | 2024-04-01  |                  87
 Ben  | 2024-01-20  | 2024-04-10  |                  81
 Cara | 2024-02-10  | 2024-05-02  |                  82
 Dan  | 2024-03-01  | 2024-06-01  |                  92
 Eli  | 2024-03-15  |             |
(5 rows)
```

Eli never ordered: the `LEFT JOIN` keeps him with `NULL`, and a `NULL <= 90` comparison is not true, so a `WHERE` filter on the days drops him automatically. Group by the primary key (`customer_id`) plus the selected columns so the date subtraction is legal.

When you need *other* columns of the first order (its id, its amount), use `DISTINCT ON`, a window `ROW_NUMBER`, or a `LATERAL` subquery with `LIMIT 1`:

```sql
SELECT c.name, f.order_date - c.signup_date AS days_to_first_order
FROM customers c
JOIN LATERAL (
    SELECT order_date FROM orders o
    WHERE o.customer_id = c.customer_id
    ORDER BY order_date, order_id
    LIMIT 1
) f ON true
WHERE f.order_date - c.signup_date <= 90
ORDER BY c.name;
```

```output
 name | days_to_first_order
------+---------------------
 Ann  |                  87
 Ben  |                  81
 Cara |                  82
(3 rows)
```

> [!NOTE]
> Does a cancelled order count as a "first order"? That is a business decision. The README problem counts every order, so Cara's cancelled order 4 is her first. If you only counted non-cancelled orders, Cara's first order would be 8 (121 days) and she would drop out of the 90-day list. Always ask.

**Common mistake:** putting the day-limit in the `JOIN` condition instead of after taking the minimum. Filtering orders to "within 90 days" before `min()` finds the first order *inside* the window, not the first order overall, and silently changes the meaning.

**Your turn:** list customers who have never placed an order.

<details>
<summary>Answer</summary>

```sql
SELECT c.name
FROM customers c LEFT JOIN orders o USING (customer_id)
WHERE o.order_id IS NULL;
```

```output
 name
------
 Eli
(1 row)
```

</details>

## 7. Filling missing time buckets (Intermediate)

### 7.1 Analogy: a calendar with some pages torn out

A `GROUP BY week` only returns weeks that have data. A chart built from it silently skips quiet weeks. To show zero for empty periods, first **generate** every bucket with `generate_series`, then `LEFT JOIN` the facts onto it.

Without the series, weeks 22 April to 13 May simply vanish:

```sql
SELECT date_trunc('week', payment_date)::date AS week, sum(amount) AS revenue
FROM payments GROUP BY 1 ORDER BY 1;
```

```output
    week    | revenue
------------+---------
 2024-04-01 | 1050.00
 2024-04-08 |  600.00
 2024-04-15 |   50.00
 2024-05-20 | 1125.00
 2024-05-27 |  150.00
 2024-06-10 |  100.00
(6 rows)
```

Generate the weeks, then left join:

```sql
SELECT w::date AS week, coalesce(sum(p.amount), 0) AS revenue
FROM generate_series('2024-04-01'::date, '2024-05-27'::date, interval '1 week') AS w
LEFT JOIN payments p
       ON p.payment_date >= w AND p.payment_date < w + interval '1 week'
GROUP BY w
ORDER BY w;
```

```output
    week    | revenue
------------+---------
 2024-04-01 | 1050.00
 2024-04-08 |  600.00
 2024-04-15 |   50.00
 2024-04-22 |       0
 2024-04-29 |       0
 2024-05-06 |       0
 2024-05-13 |       0
 2024-05-20 | 1125.00
 2024-05-27 |  150.00
(9 rows)
```

Two details matter. The date conditions go in the `ON` clause (putting them in `WHERE` would turn the outer join back into an inner join and drop the empty weeks). And `coalesce(..., 0)` turns the `NULL` sum of an empty bucket into zero. The half-open range `>= w AND < w + 1 week` avoids double counting boundaries.

### 7.2 A 7-day rolling sum over a daily series

Once every day exists, a window frame over the series gives a rolling total. A range frame with an interval offset works on the timestamp column:

```sql
SELECT d::date AS day,
       coalesce(sum(p.amount), 0) AS revenue,
       sum(coalesce(sum(p.amount), 0)) OVER (
           ORDER BY d RANGE BETWEEN interval '6 days' PRECEDING AND CURRENT ROW
       ) AS rolling_7d
FROM generate_series('2024-05-20'::date, '2024-05-30'::date, interval '1 day') AS d
LEFT JOIN payments p ON p.payment_date = d::date
GROUP BY d
ORDER BY d;
```

```output
    day     | revenue | rolling_7d
------------+---------+------------
 2024-05-20 |       0 |          0
 2024-05-21 | 1000.00 |    1000.00
 2024-05-22 |       0 |    1000.00
 2024-05-23 |       0 |    1000.00
 2024-05-24 |       0 |    1000.00
 2024-05-25 |       0 |    1000.00
 2024-05-26 |  125.00 |    1125.00
 2024-05-27 |       0 |    1125.00
 2024-05-28 |       0 |     125.00
 2024-05-29 |       0 |     125.00
 2024-05-30 |       0 |     125.00
(11 rows)
```

The 1000 payment of 21 May drops out of the window on 28 May, exactly seven days later. This is README practice task 2.

**Common mistake:** `RANGE BETWEEN 6 PRECEDING ...` on a date or timestamp column fails (`RANGE with offset PRECEDING/FOLLOWING is not supported for column type ...`); give the offset an `interval` type, or use `ROWS BETWEEN 6 PRECEDING AND CURRENT ROW` on a gap-free daily series.

**Your turn:** count customer signups for each month from January to May 2024, showing 0 for months without signups.

<details>
<summary>Answer</summary>

```sql
SELECT m::date AS month, count(c.customer_id) AS signups
FROM generate_series('2024-01-01'::date, '2024-05-01'::date, interval '1 month') AS m
LEFT JOIN customers c ON date_trunc('month', c.signup_date) = m
GROUP BY m ORDER BY m;
```

```output
   month    | signups
------------+---------
 2024-01-01 |       2
 2024-02-01 |       1
 2024-03-01 |       2
 2024-04-01 |       0
 2024-05-01 |       0
(5 rows)
```

`count(c.customer_id)` counts only non-`NULL` values, so empty months give 0 (while `count(*)` would give 1).

</details>

## 8. Cohorts and retention (Advanced)

### 8.1 Analogy: school year groups

A **cohort** is a group of people who started at the same time, like a school class of 2024. **Retention** asks what fraction of each class is still active N periods later. The report has one row per cohort and one column per period offset.

Recipe: (1) assign each customer a cohort (their signup month), (2) list the distinct months each customer was active, (3) compute the offset between cohort month and activity month, (4) count distinct customers per cohort and offset, (5) divide by the cohort size.

```sql
WITH cohort AS (
    SELECT customer_id, date_trunc('month', signup_date)::date AS cohort_month
    FROM customers
), activity AS (
    SELECT DISTINCT customer_id, date_trunc('month', order_date)::date AS active_month
    FROM orders
)
SELECT c.cohort_month,
       (extract(year FROM age(a.active_month, c.cohort_month)) * 12
        + extract(month FROM age(a.active_month, c.cohort_month)))::int AS months_since,
       count(DISTINCT c.customer_id) AS active_customers
FROM cohort c
JOIN activity a USING (customer_id)
GROUP BY 1, 2
ORDER BY 1, 2;
```

```output
 cohort_month | months_since | active_customers
--------------+--------------+------------------
 2024-01-01   |            3 |                2
 2024-01-01   |            4 |                2
 2024-02-01   |            3 |                1
 2024-02-01   |            4 |                1
 2024-03-01   |            3 |                1
(5 rows)
```

The sample data is tiny, so every active customer first buys three or more months after signup. Pivot this long table into the familiar retention matrix and add the cohort size so percentages are possible:

```sql
WITH cohort AS (
    SELECT customer_id, date_trunc('month', signup_date)::date AS cohort_month
    FROM customers
), activity AS (
    SELECT DISTINCT customer_id, date_trunc('month', order_date)::date AS active_month
    FROM orders
), sizes AS (
    SELECT cohort_month, count(*) AS size FROM cohort GROUP BY 1
), act AS (
    SELECT c.cohort_month,
           ((extract(year FROM a.active_month) - extract(year FROM c.cohort_month)) * 12
            + extract(month FROM a.active_month) - extract(month FROM c.cohort_month))::int AS m,
           count(DISTINCT c.customer_id) AS active
    FROM cohort c JOIN activity a USING (customer_id)
    GROUP BY 1, 2
)
SELECT s.cohort_month, s.size,
       max(active) FILTER (WHERE m = 3) AS m3,
       max(active) FILTER (WHERE m = 4) AS m4,
       max(active) FILTER (WHERE m = 5) AS m5,
       round(100.0 * coalesce(max(active) FILTER (WHERE m = 3), 0) / s.size, 1) AS m3_pct
FROM sizes s LEFT JOIN act USING (cohort_month)
GROUP BY s.cohort_month, s.size
ORDER BY 1;
```

```output
 cohort_month | size | m3 | m4 | m5 | m3_pct
--------------+------+----+----+----+--------
 2024-01-01   |    2 |  2 |  2 |    |  100.0
 2024-02-01   |    1 |  1 |  1 |    |  100.0
 2024-03-01   |    2 |  1 |    |    |   50.0
(3 rows)
```

The March cohort has two customers (Dan and Eli); only Dan was active in month 3, so retention is 50 percent. Note the `FILTER`-based pivot from chapter 1 and `DISTINCT` activity rows, which stop a customer with several orders in one month from being counted twice. This is README practice task 3.

**Common mistake:** counting orders instead of distinct customers, or dividing by the number of active customers rather than the cohort size. Retention's denominator is always the cohort size.

**Your turn:** how many customers signed up in each month (the cohort sizes)?

<details>
<summary>Answer</summary>

```sql
SELECT to_char(signup_date, 'YYYY-MM') AS cohort, count(*) AS customers
FROM customers GROUP BY 1 ORDER BY 1;
```

```output
 cohort  | customers
---------+-----------
 2024-01 |         2
 2024-02 |         1
 2024-03 |         2
(3 rows)
```

</details>

## 9. Sessionization (Advanced)

### 9.1 Analogy: a conversation that ends after a long silence

If two friends stop texting for 30 minutes, you would say that conversation is over and the next message starts a new one. **Sessionization** groups a user's events into sessions by that rule: a gap of more than 30 minutes starts a new session.

It is the island technique from chapter 5 with a different gap rule: flag the first event of each session, then take a running sum of the flags to number the sessions.

```sql
CREATE TABLE events (user_id INT, ts TIMESTAMP, page TEXT);
INSERT INTO events VALUES
(1,'2024-05-01 09:00','home'), (1,'2024-05-01 09:10','search'), (1,'2024-05-01 09:25','item'),
(1,'2024-05-01 10:30','home'), (1,'2024-05-01 10:45','cart'),
(2,'2024-05-01 09:05','home'), (2,'2024-05-01 12:00','home');

WITH flagged AS (
    SELECT user_id, ts, page,
           CASE WHEN lag(ts) OVER (PARTITION BY user_id ORDER BY ts) IS NULL
                  OR ts - lag(ts) OVER (PARTITION BY user_id ORDER BY ts) > interval '30 minutes'
                THEN 1 ELSE 0 END AS new_session
    FROM events
), numbered AS (
    SELECT *, sum(new_session) OVER (PARTITION BY user_id ORDER BY ts) AS session_no
    FROM flagged
)
SELECT user_id, session_no,
       min(ts) AS started, max(ts) AS ended,
       count(*) AS events, max(ts) - min(ts) AS duration
FROM numbered
GROUP BY user_id, session_no
ORDER BY user_id, session_no;
```

```output
CREATE TABLE
INSERT 0 7
 user_id | session_no |       started       |        ended        | events | duration
---------+------------+---------------------+---------------------+--------+----------
       1 |          1 | 2024-05-01 09:00:00 | 2024-05-01 09:25:00 |      3 | 00:25:00
       1 |          2 | 2024-05-01 10:30:00 | 2024-05-01 10:45:00 |      2 | 00:15:00
       2 |          1 | 2024-05-01 09:05:00 | 2024-05-01 09:05:00 |      1 | 00:00:00
       2 |          2 | 2024-05-01 12:00:00 | 2024-05-01 12:00:00 |      1 | 00:00:00
(4 rows)
```

Step by step: `lag(ts)` is `NULL` for a user's first event, so that event opens session 1. For later events, a gap over 30 minutes yields `new_session = 1`. The running `sum()` of the flags is the session number: it increments exactly at each session start. User 1's 65-minute pause between 09:25 and 10:30 splits the day into two sessions.

**Common mistake:** forgetting the `IS NULL` case for the first event (the comparison with `NULL` is not true, so the first session would get number 0 rather than 1; still consistent, but the flag logic becomes surprising), or partitioning by nothing so sessions mix users.

**Your turn:** count the sessions per user.

<details>
<summary>Answer</summary>

```sql
WITH f AS (
    SELECT user_id, ts,
           CASE WHEN lag(ts) OVER (PARTITION BY user_id ORDER BY ts) IS NULL
                  OR ts - lag(ts) OVER (PARTITION BY user_id ORDER BY ts) > interval '30 minutes'
                THEN 1 ELSE 0 END AS new_session
    FROM events
)
SELECT user_id, sum(new_session) AS sessions
FROM f GROUP BY user_id ORDER BY user_id;
```

```output
 user_id | sessions
---------+----------
       1 |        2
       2 |        2
(2 rows)
```

</details>

## 10. Pagination and sorting over a joined result (Advanced)

### 10.1 Analogy: a book with a bookmark versus counting pages from the front

`OFFSET n` is like re-counting the first n pages every time you open the book: the database still produces and discards those n rows, so page 1000 is slow. **Keyset pagination** (also called the seek method) uses a bookmark: "give me rows after the last one I saw".

Offset pagination, page 2 of size 3:

```sql
SELECT o.order_id, o.order_date, c.name
FROM orders o JOIN customers c USING (customer_id)
ORDER BY o.order_date, o.order_id
LIMIT 3 OFFSET 3;
```

```output
 order_id | order_date | name
----------+------------+------
        4 | 2024-05-02 | Cara
        5 | 2024-05-20 | Ann
        6 | 2024-05-25 | Ben
(3 rows)
```

Keyset pagination: remember the last row of the previous page `(2024-04-15, 2)` and continue after it, using a **row comparison**:

```sql
SELECT o.order_id, o.order_date, c.name
FROM orders o JOIN customers c USING (customer_id)
WHERE (o.order_date, o.order_id) > ('2024-04-15', 2)
ORDER BY o.order_date, o.order_id
LIMIT 3;
```

```output
 order_id | order_date | name
----------+------------+------
        4 | 2024-05-02 | Cara
        5 | 2024-05-20 | Ann
        6 | 2024-05-25 | Ben
(3 rows)
```

Same page, but with a composite index on `(order_date, order_id)` PostgreSQL can jump straight to the bookmark in time independent of the page number. The sort key **must be unique** (hence the `order_id` tie-breaker), otherwise rows with equal dates are skipped or repeated. For descending order, flip both the sort and the comparison:

```sql
SELECT o.order_id, o.order_date, c.name
FROM orders o JOIN customers c USING (customer_id)
WHERE (o.order_date, o.order_id) < ('2024-06-01', 7)
ORDER BY o.order_date DESC, o.order_id DESC
LIMIT 3;
```

```output
 order_id | order_date | name
----------+------------+------
        6 | 2024-05-25 | Ben
        5 | 2024-05-20 | Ann
        4 | 2024-05-02 | Cara
(3 rows)
```

Tips for joined results:

- Put the sort columns, and the filter, on the table that drives the join so one index can serve both (here `orders`).
- Paginate first, join afterwards: select the page of ids from the big table in a subquery or CTE, then join the lookup tables to just those rows.
- Do not join one-to-many tables inside the paginated query; you would page over duplicated parent rows. Aggregate or fetch children in a second query.
- A total row count (`count(*) OVER ()`) forces the database to compute the whole result, so cache it or show "next page" without a total.

Trade-offs: keyset cannot jump to "page 57" and is harder to combine with arbitrary user-chosen sort columns; offset is simple and fine for small, shallow lists.

**Common mistake:** `ORDER BY` on a non-unique column with `LIMIT`/`OFFSET`. Ties can come back in a different order on different pages, so rows duplicate or vanish between pages.

**Your turn:** fetch the next two orders after `(2024-05-20, 5)` in ascending date order.

<details>
<summary>Answer</summary>

```sql
SELECT o.order_id, o.order_date, c.name
FROM orders o JOIN customers c USING (customer_id)
WHERE (o.order_date, o.order_id) > ('2024-05-20', 5)
ORDER BY o.order_date, o.order_id
LIMIT 2;
```

```output
 order_id | order_date | name
----------+------------+------
        6 | 2024-05-25 | Ben
        7 | 2024-06-01 | Dan
(2 rows)
```

</details>

## 11. Solving this section's programming problems

### 1. Return the Top Two Products by Revenue in Each Category Excluding Cancelled Orders

**Hints.**
- Step 1: revenue per product = `sum(quantity * price)` over order lines whose order is not cancelled, grouped by category and product.
- Step 2: rank inside each category with `rank() OVER (PARTITION BY category ORDER BY revenue DESC)`.
- Step 3: filter `rank <= 2` in an outer query, because window functions cannot be used in `WHERE`.

**Edge cases.** Ties: `rank()` returns all products tied for second place, `row_number()` returns exactly two. Stationery has only one product, so it contributes one row (fewer than N rows is fine). The filter on `status <> 'cancelled'` must be applied before aggregation: Mouse would otherwise show 175 instead of 150.

<details>
<summary>Reference solution</summary>

```sql
WITH product_revenue AS (
    SELECT p.category, p.product_name, sum(oi.quantity * p.price) AS revenue
    FROM order_items oi
    JOIN orders o   ON o.order_id = oi.order_id
    JOIN products p ON p.product_id = oi.product_id
    WHERE o.status <> 'cancelled'
    GROUP BY p.category, p.product_name
), ranked AS (
    SELECT category, product_name, revenue,
           rank() OVER (PARTITION BY category ORDER BY revenue DESC) AS rank
    FROM product_revenue
)
SELECT category, product_name, revenue, rank
FROM ranked
WHERE rank <= 2
ORDER BY category, rank;
```

```output
  category   | product_name | revenue | rank
-------------+--------------+---------+------
 Electronics | Laptop       | 2000.00 |    1
 Electronics | Mouse        |  150.00 |    2
 Furniture   | Chair        |  450.00 |    1
 Furniture   | Desk         |  300.00 |    2
 Stationery  | Notebook     |  175.00 |    1
(5 rows)
```

</details>

### 2. Find Each Streak of Consecutive Login Days per User

**Hints.**
- Create the `logins` table from chapter 5 first.
- Number each user's days with `row_number()` and subtract it from the date; equal results mean the same streak.
- Group by user and that difference; take `min`, `max` and `count(*)`.

**Edge cases.** De-duplicate `(user_id, login_date)` first, or the row-number trick fails when someone logs in twice in a day. A single isolated day is a streak of length 1. The date minus an `integer` needs the `::int` cast because `row_number()` returns `bigint`.

<details>
<summary>Reference solution</summary>

```sql
SELECT user_id,
       min(login_date) AS streak_start,
       max(login_date) AS streak_end,
       count(*)        AS days
FROM (
    SELECT user_id, login_date,
           login_date - (row_number() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
    FROM (SELECT DISTINCT user_id, login_date FROM logins) d
) t
GROUP BY user_id, grp
ORDER BY streak_start;
```

```output
 user_id | streak_start | streak_end | days
---------+--------------+------------+------
       1 | 2024-01-01   | 2024-01-03 |    3
       1 | 2024-01-05   | 2024-01-06 |    2
       1 | 2024-01-10   | 2024-01-10 |    1
(3 rows)
```

</details>

### 3. Pivot Order Counts by Status Into Columns for Each Month

**Hints.**
- Group by the month: `to_char(order_date, 'YYYY-MM')`.
- One `count(*) FILTER (WHERE status = ...)` per output column.
- Order by month.

**Edge cases.** `count(*) FILTER` returns 0, never `NULL`, for months without a matching status. If you use `sum(CASE ...)` add `ELSE 0`. A month with no orders at all will not appear (see chapter 7 for filling buckets).

<details>
<summary>Reference solution</summary>

```sql
SELECT to_char(order_date, 'YYYY-MM') AS month,
       count(*) FILTER (WHERE status = 'delivered') AS delivered,
       count(*) FILTER (WHERE status = 'shipped')   AS shipped,
       count(*) FILTER (WHERE status = 'cancelled') AS cancelled
FROM orders
GROUP BY 1
ORDER BY 1;
```

```output
  month  | delivered | shipped | cancelled
---------+-----------+---------+-----------
 2024-04 |         3 |       0 |         0
 2024-05 |         1 |       1 |         1
 2024-06 |         2 |       0 |         0
(3 rows)
```

</details>

### 4. Delete Duplicate Contacts Keeping Only the Row With the Lowest ID

**Hints.**
- Decide the keeper: `min(id)` per email.
- Delete every row whose id is not a keeper (or whose `row_number()` is above 1).
- Select the survivors ordered by id.

**Edge cases.** Do it in a transaction when trying it on real data. The `NOT IN` form is safe here because `min(id)` is never `NULL`; with nullable keys use `NOT EXISTS`. For the tutorial's earlier experiments the table `contacts` is still intact because we rolled back; this solution uses a fresh table `contacts2` so it can be run on its own.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE contacts2 (id INT, email TEXT);
INSERT INTO contacts2 VALUES (1,'a@x.com'), (2,'b@x.com'), (3,'a@x.com'), (4,'a@x.com');

DELETE FROM contacts2
WHERE id NOT IN (SELECT min(id) FROM contacts2 GROUP BY email);

SELECT id, email FROM contacts2 ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 4
DELETE 2
 id |  email
----+---------
  1 | a@x.com
  2 | b@x.com
(2 rows)
```

</details>

### 5. Find Customers Whose First Order Came Within 90 Days of Signing Up

**Hints.**
- First order date = `min(order_date)` per customer.
- `date - date` is an integer number of days.
- Filter the difference `<= 90` after aggregating (use a subquery, or `HAVING`).

**Edge cases.** Eli has no orders, so an inner join drops him (a `LEFT JOIN` would give `NULL`, which fails the `<=` test anyway). Dan is excluded because 92 is over the limit. Cancelled orders count as orders here. Do not filter orders to the window before taking the minimum.

<details>
<summary>Reference solution</summary>

```sql
SELECT name, days_to_first_order
FROM (
    SELECT c.name, min(o.order_date) - c.signup_date AS days_to_first_order
    FROM customers c
    JOIN orders o USING (customer_id)
    GROUP BY c.customer_id, c.name, c.signup_date
) t
WHERE days_to_first_order <= 90
ORDER BY name;
```

```output
 name | days_to_first_order
------+---------------------
 Ann  |                  87
 Ben  |                  81
 Cara |                  82
(3 rows)
```

</details>

### 6. Compute the Median Salary of All Employees

**Hints.**
- `percentile_cont(0.5) WITHIN GROUP (ORDER BY salary)`.
- The result is `double precision`; cast to `numeric` before `round(..., 2)`.

**Edge cases.** An even count means interpolation between the two middle values (80000 and 90000 give 85000). Use `percentile_disc` if you need an actual stored value. `NULL` salaries are ignored.

<details>
<summary>Reference solution</summary>

```sql
SELECT round(percentile_cont(0.5) WITHIN GROUP (ORDER BY salary)::numeric, 2) AS median_salary
FROM employees;
```

```output
 median_salary
---------------
      85000.00
(1 row)
```

</details>

### Practice tasks

- **Sessionize events using `LAG` with a 30-minute gap.** Chapter 9 solves it; extend it to report the page of the first and last event in each session (`first_value` / `last_value`, or `array_agg(page ORDER BY ts)`).
- **7-day rolling revenue with a date series.** Chapter 7.2; try the `ROWS` version and compare, and change the series to cover all of April to June.
- **Cohort retention table by signup month.** Chapter 8; add a percentage column for every month offset, or switch the activity definition to payments.

## 12. Interview Q&A

### Medium

**1. How do you get the top N rows per group?**
Rank the rows inside each group with a window function (`row_number()`, `rank()` or `dense_rank()` over `PARTITION BY group ORDER BY measure DESC`), then filter `rank <= N` in an outer query or CTE. For N = 1 PostgreSQL's `DISTINCT ON` is shorter; for a small N with an index, `CROSS JOIN LATERAL (... LIMIT N)` can be fastest. *Probe:* "What happens on ties?" (`rank` returns extras, `row_number` picks arbitrarily unless you add a tie-breaker.)

**2. How do you pivot rows into columns without `crosstab`?**
Conditional aggregation: group by the row key and compute one aggregate per output column with `FILTER (WHERE ...)` or `CASE`, for example `count(*) FILTER (WHERE status = 'shipped')`. The columns must be known when you write the query; dynamic columns need generated SQL or `crosstab`. *Probe:* "Why does my pivot show `NULL` instead of 0?" (`sum(CASE ...)` without `ELSE 0`.)

**3. What is the gaps-and-islands problem?**
Finding runs of consecutive values (islands) and the breaks between them (gaps), for example login streaks. Technique one: `value - row_number()` is constant within an island, so group by it. Technique two: flag rows whose `lag()` difference exceeds the allowed step, then running-sum the flags to label islands. De-duplicate first. *Probe:* "How does it change for timestamps with a 30-minute rule?" (Sessionization.)

**4. How do you find duplicate rows and delete all but one?**
Find with `GROUP BY key HAVING count(*) > 1`. Delete with `row_number() OVER (PARTITION BY key ORDER BY id)` and remove `rn > 1`, or `DELETE ... USING` a self-join on a smaller id, or `NOT IN (SELECT min(id) ... GROUP BY key)`. Without an id use `ctid`. Afterwards add a `UNIQUE` constraint. *Probe:* "What if the id can be `NULL`?" (Use `NOT EXISTS`; `NOT IN` with `NULL`s deletes nothing.)

**5. How do you compute a median in PostgreSQL?**
`percentile_cont(0.5) WITHIN GROUP (ORDER BY col)` interpolates between the two middle values; `percentile_disc(0.5)` returns an existing value. The result is `double precision`, so cast to `numeric` before `round`. The portable alternative is `row_number()` plus `count(*) OVER ()` and averaging the middle rows. *Probe:* "What is the difference between median and mean?" (Median is robust to outliers.)

### Hard

**1. How would you compute a retention or cohort report?**
Assign each user a cohort (signup period), collect distinct activity periods per user, compute the offset between activity period and cohort period, count distinct users per cohort and offset, and divide by cohort size. Pivot offsets into columns with `FILTER`. Use a `LEFT JOIN` from cohort sizes so empty periods still show. *Probe:* "Why distinct users, and why is the denominator the cohort size?"

**2. When is `DISTINCT ON` better than `ROW_NUMBER()` for latest-per-group?**
`DISTINCT ON (group) ... ORDER BY group, ts DESC` is shorter, needs no subquery, and can use an index on `(group, ts DESC)`. Prefer `ROW_NUMBER()` when you need the top N (not just 1), tie handling like `rank()`, a portable query, or the rank value itself. `DISTINCT ON` is PostgreSQL-specific and its `ORDER BY` must start with the `DISTINCT ON` expressions. For few groups with many rows each, a `LATERAL ... LIMIT 1` per group is often faster still.

**3. How would you compute sessionization of events with a 30-minute inactivity gap?**
Per user, compare each event time with `lag(ts)`; flag the event as a session start if there is no previous event or the gap exceeds 30 minutes; the running `sum()` of the flags numbered by time is the session id; then group by user and session id for start, end and event counts (chapter 9). *Probe:* "What if events arrive out of order or timestamps tie?" (Add a tie-breaker to the window order.)

**4. How do you do pagination and sorting over a joined result efficiently?**
Avoid deep `OFFSET`; use keyset pagination with a row comparison on a unique sort key `(sort_col, id)` backed by a composite index. Paginate the driving table first and join afterwards, avoid joining one-to-many tables inside the page query, and avoid computing a total count on every request. Offset remains fine for shallow, small lists. *Probe:* "How do you support jumping to an arbitrary page?" (You can't cheaply with keyset; that is the trade-off.)

**5. How do you fill missing time buckets in a report?**
Generate the buckets with `generate_series` (dates with an interval step), `LEFT JOIN` the facts onto them with the range condition in the `ON` clause, and `coalesce(sum(...), 0)`. Putting the range in `WHERE` turns it back into an inner join. Use half-open ranges (`>= start AND < start + step`). *Probe:* "How do you get a rolling 7-day sum?" (Window `RANGE ... INTERVAL '6 days' PRECEDING` over the gap-free series.)

## 13. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Pattern |
|------|---------|
| Top N per group | `rank()/row_number() OVER (PARTITION BY g ORDER BY m DESC)` then `WHERE rank <= N` |
| Latest per group | `SELECT DISTINCT ON (g) ... ORDER BY g, ts DESC` |
| Pivot | `count(*) FILTER (WHERE col = 'x') AS x` |
| Islands | `date - row_number() OVER (PARTITION BY u ORDER BY date)` then `GROUP BY` |
| Gaps | `lag(date)` and `date - prev > 1` |
| Find duplicates | `GROUP BY key HAVING count(*) > 1` |
| Delete duplicates | `DELETE ... WHERE id NOT IN (SELECT min(id) ... GROUP BY key)` |
| Median | `percentile_cont(0.5) WITHIN GROUP (ORDER BY x)` |
| Fill buckets | `generate_series(...)` `LEFT JOIN` facts, `coalesce(..., 0)` |
| Sessions | `lag` flag, running `sum` of flags |
| Keyset paging | `WHERE (a, id) > (:a, :id) ORDER BY a, id LIMIT n` |

**Common mistakes**

- Using a window function in `WHERE` instead of an outer query.
- No tie-breaker in `ORDER BY` of a ranking or pagination query.
- Pivot cells that are `NULL` because `CASE` had no `ELSE 0`.
- Forgetting to de-duplicate before the gaps-and-islands trick.
- Filtering the right table of a `LEFT JOIN` in `WHERE`, removing the empty buckets.
- Rounding `percentile_cont` without casting to `numeric`.
- Deleting duplicates without first running the matching `SELECT` and without a transaction.
- Counting orders where the question asks for distinct customers.

**Further reading**

- [Window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Aggregate functions (ordered-set and `FILTER`)](https://www.postgresql.org/docs/current/functions-aggregate.html)
- [SELECT: `DISTINCT ON`](https://www.postgresql.org/docs/current/sql-select.html#SQL-DISTINCT)
- [Set returning functions (`generate_series`)](https://www.postgresql.org/docs/current/functions-srf.html)
- [Date/time functions and operators](https://www.postgresql.org/docs/current/functions-datetime.html)
- [LIMIT and OFFSET](https://www.postgresql.org/docs/current/queries-limit.html)
- [Row constructor comparison](https://www.postgresql.org/docs/current/functions-comparisons.html#ROW-WISE-COMPARISON)

Back to the section index: [SQL practice sections](../README.md)
