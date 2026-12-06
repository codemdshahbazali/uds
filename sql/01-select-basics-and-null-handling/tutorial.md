# 01 - SELECT Basics and NULL Handling: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who have loaded the sample data, and anyone refreshing the basics before an interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** every example runs on the shared dataset; no other section is required.
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql` and compare your result with the `output` block.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with the reference solutions in chapter 11.

## Table of contents

- [0. Setup](#0-setup)
- [1. SELECT, FROM, expressions and aliases (Beginner)](#1-select-from-expressions-and-aliases-beginner)
- [2. Removing duplicates with DISTINCT (Beginner)](#2-removing-duplicates-with-distinct-beginner)
- [3. Sorting and paging: ORDER BY, LIMIT, OFFSET (Beginner)](#3-sorting-and-paging-order-by-limit-offset-beginner)
- [4. NULL: the missing value (Beginner)](#4-null-the-missing-value-beginner)
- [5. Three-valued logic (Intermediate)](#5-three-valued-logic-intermediate)
- [6. NULL helpers: COALESCE, NULLIF, IS DISTINCT FROM (Intermediate)](#6-null-helpers-coalesce-nullif-is-distinct-from-intermediate)
- [7. Counting: COUNT(*) versus COUNT(column) (Intermediate)](#7-counting-count-versus-countcolumn-intermediate)
- [8. NULLs in sorting (Intermediate)](#8-nulls-in-sorting-intermediate)
- [9. The logical order of execution (Intermediate)](#9-the-logical-order-of-execution-intermediate)
- [10. DISTINCT ON, deep pagination and row order (Advanced)](#10-distinct-on-deep-pagination-and-row-order-advanced)
- [11. Solving this section's programming problems](#11-solving-this-sections-programming-problems)
- [12. Interview Q&A](#12-interview-qa)
- [13. Cheat sheet, common mistakes and further reading](#13-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md): run `schema.sql` against a database and open `psql` on it. Every example below assumes the tables from that file exist.

> [!TIP]
> Re-running `schema.sql` drops and recreates every table, so it resets the data to its original state. Only one example here (in chapter 10) changes data, and it rolls back, but re-run the file whenever your tables look different from the outputs shown.

## 1. SELECT, FROM, expressions and aliases (Beginner)

### 1.1 Analogy: ordering from a menu

`FROM` says which menu (table) you are reading. `SELECT` says which dishes (columns) you want on your plate. You never change the kitchen; you only choose what to look at.

```sql
SELECT name, city FROM customers;
```

```output
 name |   city
------+----------
 Ann  | New York
 Ben  | Chicago
 Cara | New York
 Dan  | Boston
 Eli  | Chicago
(5 rows)
```

`SELECT *` means "every column". It is handy while exploring, but see chapter 12 for why it is discouraged in real code.

```sql
SELECT * FROM products;
```

```output
 product_id | product_name |  category   |  price
------------+--------------+-------------+---------
          1 | Laptop       | Electronics | 1000.00
          2 | Mouse        | Electronics |   25.00
          3 | Desk         | Furniture   |  300.00
          4 | Chair        | Furniture   |  150.00
          5 | Notebook     | Stationery  |    5.00
(5 rows)
```

### 1.2 Expressions

The `SELECT` list can hold calculations, not just column names. PostgreSQL evaluates the expression once per row.

```sql
SELECT name, salary, salary * 12 AS yearly_salary
FROM employees
WHERE emp_id <= 3;
```

```output
 name  |  salary   | yearly_salary
-------+-----------+---------------
 Alice | 150000.00 |    1800000.00
 Bob   | 120000.00 |    1440000.00
 Carol | 120000.00 |    1440000.00
(3 rows)
```

You can even select without a table:

```sql
SELECT 2 + 3 AS five, upper('sql') AS shout, current_date IS NOT NULL AS has_date;
```

```output
 five | shout | has_date
------+-------+----------
    5 | SQL   | t
(1 row)
```

### 1.3 Aliases

An alias renames a column (or table) for the duration of the query. Think of a name badge at a conference: the person is the same, the label is friendlier. `AS` is optional but recommended, because forgetting a comma silently creates an alias.

```sql
SELECT name AS employee, salary AS pay FROM employees WHERE emp_id = 1;
```

```output
 employee |    pay
----------+-----------
 Alice    | 150000.00
(1 row)
```

Use double quotes for aliases containing spaces or capitals:

```sql
SELECT name AS "Employee Name" FROM employees WHERE emp_id = 1;
```

```output
 Employee Name
---------------
 Alice
(1 row)
```

Table aliases shorten qualified names and are essential once you join tables (section 04):

```sql
SELECT e.name, e.salary FROM employees AS e WHERE e.emp_id = 2;
```

```output
 name |  salary
------+-----------
 Bob  | 120000.00
(1 row)
```

> [!WARNING]
> **Common mistake:** a missing comma. `SELECT name city FROM customers` is valid SQL: `city` becomes an alias for `name`, so you get one column called `city` that holds names.

```sql
SELECT name city FROM customers WHERE customer_id = 1;
```

```output
 city
------
 Ann
(1 row)
```

Where aliases may be used: in `ORDER BY` (and `GROUP BY` in PostgreSQL), but not in `WHERE`, because `WHERE` runs before `SELECT`. Chapter 9 explains why.

```sql
SELECT salary / 1000 AS salary_k FROM employees WHERE salary_k > 100;
```

```output
ERROR:  column "salary_k" does not exist
LINE 1: ...CT salary / 1000 AS salary_k FROM employees WHERE salary_k >...
                                                             ^
HINT:  Perhaps you meant to reference the column "employees.salary".
```

**Your turn:** list each product's `product_name` and its price with 10 percent tax added, named `price_with_tax`.

<details>
<summary>Answer</summary>

```sql
SELECT product_name, price * 1.10 AS price_with_tax FROM products;
```

</details>

## 2. Removing duplicates with DISTINCT (Beginner)

### 2.1 Analogy: a guest list with unique names

If two guests from Chicago RSVP, a list of "cities our guests come from" should mention Chicago once. `DISTINCT` removes repeated rows from the **result** (the stored table is untouched).

```sql
SELECT city FROM customers ORDER BY city;
```

```output
   city
----------
 Boston
 Chicago
 Chicago
 New York
 New York
(5 rows)
```

```sql
SELECT DISTINCT city FROM customers ORDER BY city;
```

```output
   city
----------
 Boston
 Chicago
 New York
(3 rows)
```

With several columns, `DISTINCT` compares the whole combination:

```sql
SELECT DISTINCT dept_id, manager_id FROM employees ORDER BY dept_id, manager_id;
```

```output
 dept_id | manager_id
---------+------------
       1 |          1
       1 |          2
       1 |
       2 |          5
       2 |
       3 |          8
       3 |
         |
(8 rows)
```

`DISTINCT` applies to the entire row, not just the first column. It also treats two `NULL`s as equal (one of the few places where that is true).

### 2.2 Cost

To find duplicates PostgreSQL must either sort all rows or build a hash table of them, so `DISTINCT` on millions of rows is expensive. It is also often used to hide a mistake, such as a join that accidentally multiplies rows (section 04). Fix the join instead of adding `DISTINCT`.

> [!WARNING]
> **Common mistake:** `SELECT DISTINCT name, city` is not "distinct names, plus a city". It removes only rows where both columns repeat.

**Your turn:** list each distinct order `status`, alphabetically.

<details>
<summary>Answer</summary>

```sql
SELECT DISTINCT status FROM orders ORDER BY status;
```

</details>

## 3. Sorting and paging: ORDER BY, LIMIT, OFFSET (Beginner)

### 3.1 Analogy: a leaderboard

`ORDER BY` arranges the leaderboard. `LIMIT` shows only the top few. `OFFSET` skips the first few entries, as when you turn to page two of the results.

```sql
SELECT product_name, price FROM products ORDER BY price DESC;
```

```output
 product_name |  price
--------------+---------
 Laptop       | 1000.00
 Desk         |  300.00
 Chair        |  150.00
 Mouse        |   25.00
 Notebook     |    5.00
(5 rows)
```

Sort by several columns; later ones break ties of earlier ones. `ASC` is the default.

```sql
SELECT name, dept_id, salary FROM employees
ORDER BY salary DESC, name ASC
LIMIT 5;
```

```output
 name  | dept_id |  salary
-------+---------+-----------
 Alice |       1 | 150000.00
 Bob   |       1 | 120000.00
 Carol |       1 | 120000.00
 Eve   |       2 | 110000.00
 Dave  |       1 |  90000.00
(5 rows)
```

`LIMIT n` returns at most `n` rows; `OFFSET m` skips `m` rows first.

```sql
SELECT product_name, price FROM products
ORDER BY price DESC
LIMIT 2 OFFSET 2;
```

```output
 product_name | price
--------------+--------
 Chair        | 150.00
 Mouse        |  25.00
(2 rows)
```

You can sort by an alias, a column position or an expression:

```sql
SELECT name, salary / 1000 AS salary_k FROM employees ORDER BY salary_k DESC, 1 LIMIT 3;
```

```output
 name  |       salary_k
-------+----------------------
 Alice | 150.0000000000000000
 Bob   | 120.0000000000000000
 Carol | 120.0000000000000000
(3 rows)
```

> [!WARNING]
> **Common mistake:** `LIMIT` without `ORDER BY` returns "some" rows, not the top ones. Always sort first when the choice of rows matters. Add a tie-breaker (such as the primary key) so that results are deterministic: Bob and Carol earn the same salary, and without a tie-breaker either could come first.

**Your turn:** return the three most recently hired employees (`name`, `hire_date`).

<details>
<summary>Answer</summary>

```sql
SELECT name, hire_date FROM employees ORDER BY hire_date DESC LIMIT 3;
```

</details>

## 4. NULL: the missing value (Beginner)

### 4.1 Analogy: a blank on a form

A blank in the "middle name" field does not mean "no middle name" and it is not an empty string either. It means **"unknown or not applicable"**. `NULL` is that blank. It is different from `0` (a real number) and from `''` (a real, zero-length text).

In our data, Judy has no department and Cara has no email:

```sql
SELECT name, dept_id FROM employees WHERE emp_id IN (9, 10);
```

```output
 name | dept_id
------+---------
 Ivan |       3
 Judy |
(2 rows)
```

`psql` shows `NULL` as an empty cell by default. Make it visible with `\pset null`:

```sql
\pset null '(null)'
SELECT name, email FROM customers WHERE customer_id = 3;
```

```output
 name | email
------+--------
 Cara | (null)
(1 row)
```

The remaining examples in this tutorial use that setting where a `NULL` could appear.

### 4.2 Comparing with NULL

Any comparison with `NULL` yields `NULL` (unknown), never true. `WHERE` keeps only rows where the condition is **true**, so unknown rows are discarded.

```sql
\pset null '(null)'
SELECT NULL = NULL AS eq, NULL <> 1 AS ne, 1 = NULL AS one_eq_null;
```

```output
   eq   |   ne   | one_eq_null
--------+--------+-------------
 (null) | (null) | (null)
(1 row)
```

So this finds nothing, even though Judy has no department:

```sql
SELECT emp_id, name FROM employees WHERE dept_id = NULL;
```

```output
 emp_id | name
--------+------
(0 rows)
```

Use `IS NULL` and `IS NOT NULL`:

```sql
SELECT emp_id, name FROM employees WHERE dept_id IS NULL;
```

```output
 emp_id | name
--------+------
     10 | Judy
(1 row)
```

```sql
SELECT count(*) AS has_email FROM customers WHERE email IS NOT NULL;
```

```output
 has_email
-----------
         4
(1 row)
```

> [!WARNING]
> **Common mistake:** `WHERE col = NULL` or `WHERE col <> NULL`. Both return zero rows. PostgreSQL does not raise an error, which makes the bug easy to miss.

Arithmetic with `NULL` is also `NULL`: `5 + NULL` is `NULL`, and `'abc' || NULL` is `NULL`.

**Your turn:** list the `name` of customers who do have an email, in `customer_id` order.

<details>
<summary>Answer</summary>

```sql
SELECT name FROM customers WHERE email IS NOT NULL ORDER BY customer_id;
```

</details>

## 5. Three-valued logic (Intermediate)

### 5.1 Analogy: a quiz with a "don't know" answer

Ordinary logic has true and false. SQL has a third value, **unknown** (`NULL`). Combining values follows common sense about what is certain:

- `unknown AND false` is false: whatever the unknown is, one side is already false.
- `unknown OR true` is true: one side is already true.
- Anything else involving unknown stays unknown, including `NOT unknown`.

| a | b | a AND b | a OR b |
|---|---|---------|--------|
| TRUE | NULL | NULL | TRUE |
| FALSE | NULL | FALSE | NULL |
| NULL | NULL | NULL | NULL |

```sql
\pset null '(null)'
SELECT
    (NULL AND FALSE) AS null_and_false,
    (NULL OR TRUE)   AS null_or_true,
    (NULL AND TRUE)  AS null_and_true,
    (NULL OR FALSE)  AS null_or_false,
    NOT NULL::boolean AS not_null;
```

```output
 null_and_false | null_or_true | null_and_true | null_or_false | not_null
----------------+--------------+---------------+---------------+----------
 f              | t            | (null)        | (null)        | (null)
(1 row)
```

### 5.2 Why it matters in WHERE

A row passes `WHERE` only when the condition is `TRUE`. Both `FALSE` and `NULL` rows are dropped. That causes surprising results with negative conditions:

```sql
SELECT name FROM customers WHERE email <> 'ann@example.com' ORDER BY customer_id;
```

```output
 name
------
 Ben
 Dan
 Eli
(3 rows)
```

Cara is missing from the result. Her email is unknown, so "email differs from Ann's" is unknown, not true. If you want Cara too, say so explicitly:

```sql
SELECT name FROM customers
WHERE email <> 'ann@example.com' OR email IS NULL
ORDER BY customer_id;
```

```output
 name
------
 Ben
 Cara
 Dan
 Eli
(4 rows)
```

> [!CAUTION]
> `NOT IN` with a list or subquery that contains `NULL` returns no rows at all. `x NOT IN (1, NULL)` is `NOT (x = 1 OR x = NULL)`, which can never be true. Section 05 returns to this trap.

```sql
SELECT count(*) AS rows_returned FROM customers WHERE customer_id NOT IN (1, NULL);
```

```output
 rows_returned
---------------
             0
(1 row)
```

**Your turn:** what does `SELECT NULL::boolean OR NULL` return? Verify it.

<details>
<summary>Answer</summary>

```sql
\pset null '(null)'
SELECT NULL::boolean OR NULL AS result;
```

Unknown OR unknown stays unknown, so the result is `NULL`.

</details>

## 6. NULL helpers: COALESCE, NULLIF, IS DISTINCT FROM (Intermediate)

### 6.1 COALESCE: "first non-blank"

Analogy: a form with "mobile, else home phone, else work phone". `COALESCE(a, b, c)` returns the first argument that is not `NULL` (or `NULL` if all are).

```sql
SELECT name, COALESCE(email, 'unknown') AS email FROM customers ORDER BY customer_id;
```

```output
 name |      email
------+-----------------
 Ann  | ann@example.com
 Ben  | ben@example.com
 Cara | unknown
 Dan  | dan@example.com
 Eli  | eli@example.com
(5 rows)
```

It is also the standard way to make arithmetic safe:

```sql
SELECT name, COALESCE(manager_id, 0) AS manager_or_zero FROM employees WHERE emp_id IN (1, 2);
```

```output
 name  | manager_or_zero
-------+-----------------
 Alice |               0
 Bob   |               1
(2 rows)
```

> [!NOTE]
> All arguments must have compatible types. `COALESCE(manager_id, 'none')` fails because an integer cannot be mixed with text unless you cast: `COALESCE(manager_id::text, 'none')`.

```sql
SELECT COALESCE(manager_id, 'none') FROM employees;
```

```output
ERROR:  invalid input syntax for type integer: "none"
LINE 1: SELECT COALESCE(manager_id, 'none') FROM employees;
                                    ^
```

### 6.2 NULLIF: "turn this value into blank"

`NULLIF(a, b)` returns `NULL` when `a = b`, otherwise `a`. It is the inverse of `COALESCE`. A classic use is avoiding division by zero (section 03) or turning empty strings into real `NULL`s.

```sql
\pset null '(null)'
SELECT NULLIF('', '') AS empty_to_null, NULLIF('x', '') AS stays_x;
```

```output
 empty_to_null | stays_x
---------------+---------
 (null)        | x
(1 row)
```

### 6.3 IS DISTINCT FROM: equality that understands NULL

`a IS DISTINCT FROM b` is true when the values differ, treating two `NULL`s as equal and `NULL` versus a value as different. It never returns `NULL`. `IS NOT DISTINCT FROM` is the null-safe equals.

```sql
SELECT name FROM customers
WHERE email IS DISTINCT FROM 'ann@example.com'
ORDER BY customer_id;
```

```output
 name
------
 Ben
 Cara
 Dan
 Eli
(4 rows)
```

Cara is back, unlike with `<>` in chapter 5. Side by side:

```sql
\pset null '(null)'
SELECT NULL <> 1 AS plain_ne,
       NULL IS DISTINCT FROM 1 AS distinct_from,
       NULL IS NOT DISTINCT FROM NULL AS null_safe_eq;
```

```output
 plain_ne | distinct_from | null_safe_eq
----------+---------------+--------------
 (null)   | t             | t
(1 row)
```

**Your turn:** show each employee's `name` and `manager_id`, writing `0` where there is no manager, for employees 1 to 3.

<details>
<summary>Answer</summary>

```sql
SELECT name, COALESCE(manager_id, 0) AS manager_id
FROM employees WHERE emp_id <= 3 ORDER BY emp_id;
```

</details>

## 7. Counting: COUNT(*) versus COUNT(column) (Intermediate)

### 7.1 Analogy: counting envelopes versus counting letters

`COUNT(*)` counts envelopes: every row, whatever is inside. `COUNT(column)` counts only envelopes where that column holds something (is not `NULL`). `COUNT(DISTINCT column)` counts the different non-blank values.

```sql
SELECT count(*)                AS all_rows,
       count(email)            AS with_email,
       count(DISTINCT city)    AS cities
FROM customers;
```

```output
 all_rows | with_email | cities
----------+------------+--------
        5 |          4 |      3
(1 row)
```

All aggregates except `COUNT(*)` skip `NULL`s. That is how you count "rows that satisfy a condition" without a `WHERE` clause: count a column that is `NULL` otherwise.

```sql
SELECT count(*) AS total_employees, count(manager_id) AS with_manager FROM employees;
```

```output
 total_employees | with_manager
-----------------+--------------
              10 |            6
(1 row)
```

An aggregate over zero rows: `COUNT` returns 0, while `SUM` and `AVG` return `NULL`.

```sql
\pset null '(null)'
SELECT count(*) AS cnt, sum(salary) AS total, avg(salary) AS mean
FROM employees WHERE dept_id = 99;
```

```output
 cnt | total  |  mean
-----+--------+--------
   0 | (null) | (null)
(1 row)
```

> [!WARNING]
> **Common mistake:** assuming `COUNT(column)` equals the number of rows. If the column can be `NULL`, it will be smaller. Use `COUNT(*)` when you mean "rows".

**Your turn:** in one query, return the number of products and the number of distinct categories.

<details>
<summary>Answer</summary>

```sql
SELECT count(*) AS products, count(DISTINCT category) AS categories FROM products;
```

</details>

## 8. NULLs in sorting (Intermediate)

### 8.1 Where do blanks go in a sorted list?

PostgreSQL treats `NULL` as larger than any other value. So `ASC` puts `NULL`s **last** and `DESC` puts them **first**. Override with `NULLS FIRST` or `NULLS LAST`.

```sql
\pset null '(null)'
SELECT name, manager_id FROM employees ORDER BY manager_id, emp_id;
```

```output
 name  | manager_id
-------+------------
 Bob   |          1
 Carol |          1
 Dave  |          2
 Frank |          5
 Grace |          5
 Ivan  |          8
 Alice |     (null)
 Eve   |     (null)
 Heidi |     (null)
 Judy  |     (null)
(10 rows)
```

```sql
\pset null '(null)'
SELECT name, manager_id FROM employees ORDER BY manager_id DESC, emp_id;
```

```output
 name  | manager_id
-------+------------
 Alice |     (null)
 Eve   |     (null)
 Heidi |     (null)
 Judy  |     (null)
 Ivan  |          8
 Frank |          5
 Grace |          5
 Dave  |          2
 Bob   |          1
 Carol |          1
(10 rows)
```

```sql
\pset null '(null)'
SELECT name, manager_id FROM employees ORDER BY manager_id DESC NULLS LAST, emp_id;
```

```output
 name  | manager_id
-------+------------
 Ivan  |          8
 Frank |          5
 Grace |          5
 Dave  |          2
 Bob   |          1
 Carol |          1
 Alice |     (null)
 Eve   |     (null)
 Heidi |     (null)
 Judy  |     (null)
(10 rows)
```

> [!NOTE]
> Other databases differ (MySQL treats `NULL` as smallest). If you need the same behaviour everywhere, always write `NULLS FIRST` or `NULLS LAST` explicitly.

**Your turn:** list employees by `dept_id` ascending but with the department-less employee first.

<details>
<summary>Answer</summary>

```sql
SELECT name, dept_id FROM employees ORDER BY dept_id NULLS FIRST, emp_id;
```

</details>

## 9. The logical order of execution (Intermediate)

### 9.1 Analogy: a kitchen assembly line

You write `SELECT` first, but the database does not run it first. Think of a kitchen: fetch ingredients (`FROM`), discard the bad ones (`WHERE`), group them into piles (`GROUP BY`), keep only the big piles (`HAVING`), plate the dish (`SELECT`), remove duplicate plates (`DISTINCT`), arrange them (`ORDER BY`), serve the first few (`LIMIT`/`OFFSET`).

| Step | Clause | Notes |
|------|--------|-------|
| 1 | `FROM` / `JOIN` | choose and combine tables |
| 2 | `WHERE` | filter rows (no aliases, no aggregates) |
| 3 | `GROUP BY` | form groups |
| 4 | `HAVING` | filter groups |
| 5 | `SELECT` | compute expressions, define aliases |
| 6 | `DISTINCT` | remove duplicate rows |
| 7 | `ORDER BY` | sort (aliases allowed) |
| 8 | `LIMIT` / `OFFSET` | cut the result |

This is the *logical* order, used to reason about meaning. The planner may physically run things differently as long as the answer is the same. Sections 02 and 06 use this table heavily.

Consequences you can test: an alias is not visible in `WHERE` (it does not exist yet) but is visible in `ORDER BY`:

```sql
SELECT name, salary * 2 AS double_pay FROM employees WHERE double_pay > 200000;
```

```output
ERROR:  column "double_pay" does not exist
LINE 1: ...me, salary * 2 AS double_pay FROM employees WHERE double_pay...
                                                             ^
```

```sql
SELECT name, salary * 2 AS double_pay FROM employees WHERE salary * 2 > 200000 ORDER BY double_pay DESC;
```

```output
 name  | double_pay
-------+------------
 Alice |  300000.00
 Bob   |  240000.00
 Carol |  240000.00
 Eve   |  220000.00
(4 rows)
```

**Your turn:** why can `WHERE` not contain `count(*) > 1`?

<details>
<summary>Answer</summary>

`WHERE` runs before groups exist, so no aggregate has been computed yet. Filtering on an aggregate belongs in `HAVING` (section 02).

```sql
SELECT count(*) FROM employees WHERE count(*) > 1;
```

```output
ERROR:  aggregate functions are not allowed in WHERE
LINE 1: SELECT count(*) FROM employees WHERE count(*) > 1;
                                             ^
```

</details>

## 10. DISTINCT ON, deep pagination and row order (Advanced)

### 10.1 DISTINCT ON: "the first row of each group"

Analogy: for every customer, pull out only the top receipt of their stack, where "top" is whatever the `ORDER BY` puts first.

`DISTINCT ON (expr)` is a PostgreSQL extension. It keeps the first row for each distinct value of `expr`, where "first" is decided by `ORDER BY`. The `ORDER BY` must start with the same expressions.

```sql
SELECT DISTINCT ON (customer_id) customer_id, order_id, order_date
FROM orders
ORDER BY customer_id, order_date DESC;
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

Differences from `DISTINCT`: plain `DISTINCT` removes rows that are identical in every selected column; `DISTINCT ON` compares only the listed expressions and lets you keep other columns from the winning row.

> [!WARNING]
> **Common mistake:** writing `DISTINCT ON (customer_id)` with `ORDER BY order_date DESC` only. PostgreSQL rejects it: the leftmost `ORDER BY` expressions must match the `DISTINCT ON` expressions.

```sql
SELECT DISTINCT ON (customer_id) customer_id, order_id
FROM orders
ORDER BY order_date DESC;
```

```output
ERROR:  SELECT DISTINCT ON expressions must match initial ORDER BY expressions
LINE 1: SELECT DISTINCT ON (customer_id) customer_id, order_id
                            ^
```

### 10.2 Why OFFSET gets slower on deep pages

Analogy: to read page 500 of a phone book that has no tabs, you must flip past the 499 pages before it. `OFFSET 10000 LIMIT 10` makes PostgreSQL produce and throw away 10,000 rows first, so cost grows with the page number. Rows can also shift between requests if data is inserted, causing duplicates or skipped rows.

The faster alternative is **keyset (seek) pagination**: remember the last key you showed and ask for rows after it. With an index on the sort key it jumps straight to the right place (indexes: section 09).

```sql
-- page 1 (two rows per page)
SELECT order_id, order_date FROM orders ORDER BY order_id LIMIT 2;
```

```output
 order_id | order_date
----------+------------
        1 | 2024-04-01
        2 | 2024-04-15
(2 rows)
```

```sql
-- page 2: continue after the last order_id seen (2)
SELECT order_id, order_date FROM orders WHERE order_id > 2 ORDER BY order_id LIMIT 2;
```

```output
 order_id | order_date
----------+------------
        3 | 2024-04-10
        4 | 2024-05-02
(2 rows)
```

### 10.3 Row order without ORDER BY

No order is guaranteed. Without `ORDER BY`, PostgreSQL returns rows in whatever order is convenient, usually the physical order on disk, but that changes after `UPDATE`s, `VACUUM`, parallel scans or a different plan. An update writes a new version of the row at a new spot, so the row can move:

```sql
BEGIN;
UPDATE customers SET city = 'Austin' WHERE customer_id = 1;
SELECT customer_id, city FROM customers LIMIT 3;
ROLLBACK;
```

```output
 customer_id |   city
-------------+----------
           2 | Chicago
           3 | New York
           4 | Boston
(3 rows)
```

Customer 1 is no longer first, because the updated row version was written elsewhere. (The `ROLLBACK` undoes the change, so your data is unharmed.)

> [!IMPORTANT]
> If the order matters, say so with `ORDER BY`, and include a unique tie-breaker column.

**Your turn:** use `DISTINCT ON` to return the cheapest product of each category (`category`, `product_name`, `price`).

<details>
<summary>Answer</summary>

```sql
SELECT DISTINCT ON (category) category, product_name, price
FROM products
ORDER BY category, price;
```

</details>

## 11. Solving this section's programming problems

Try each problem yourself first. Open the hints before the solution.

### 11.1 List the Distinct Cities Where Customers Live in Alphabetical Order

Question: [README problem 1](README.md#1-list-the-distinct-cities-where-customers-live-in-alphabetical-order).

**Hints**

- Which keyword removes repeated values from a result?
- Sort with `ORDER BY` on the same column.

**Edge cases:** two spellings of one city (`new york` and `New York`) count as different values; `NULL` cities would appear as one row (not applicable here since `city` is `NOT NULL`).

<details>
<summary>Reference solution</summary>

```sql
SELECT DISTINCT city
FROM customers
ORDER BY city;
```

```output
   city
----------
 Boston
 Chicago
 New York
(3 rows)
```

</details>

### 11.2 Find Employees Who Are Not Assigned to Any Department

Question: [README problem 2](README.md#2-find-employees-who-are-not-assigned-to-any-department).

**Hints**

- Which operator tests for `NULL`? It is not `=`.
- Do not forget `ORDER BY emp_id`.

**Edge cases:** an empty string is not `NULL`; a department id that does not exist cannot be stored because of the foreign key.

<details>
<summary>Reference solution</summary>

```sql
SELECT emp_id, name
FROM employees
WHERE dept_id IS NULL
ORDER BY emp_id;
```

```output
 emp_id | name
--------+------
     10 | Judy
(1 row)
```

</details>

### 11.3 Show Each Customer's Email, Replacing Missing Emails With the Text 'unknown'

Question: [README problem 3](README.md#3-show-each-customers-email-replacing-missing-emails-with-the-text-unknown).

**Hints**

- `COALESCE(column, fallback)` returns the first non-`NULL` argument.
- Keep the output column named `email` using an alias.

**Edge cases:** an empty-string email is not `NULL` and would pass through unchanged; wrap with `NULLIF(email, '')` first if that matters.

<details>
<summary>Reference solution</summary>

```sql
SELECT name, COALESCE(email, 'unknown') AS email
FROM customers
ORDER BY customer_id;
```

```output
 name |      email
------+-----------------
 Ann  | ann@example.com
 Ben  | ben@example.com
 Cara | unknown
 Dan  | dan@example.com
 Eli  | eli@example.com
(5 rows)
```

</details>

### 11.4 Return the Third and Fourth Most Expensive Products

Question: [README problem 4](README.md#4-return-the-third-and-fourth-most-expensive-products).

**Hints**

- Sort by `price DESC`, then by `product_id` so ties are deterministic.
- `OFFSET` skips rows, `LIMIT` caps how many are returned.

**Edge cases:** if two products share a price the tie-breaker keeps pages stable; if fewer than four products exist you simply get fewer rows.

<details>
<summary>Reference solution</summary>

```sql
SELECT product_name, price
FROM products
ORDER BY price DESC, product_id
LIMIT 2 OFFSET 2;
```

```output
 product_name | price
--------------+--------
 Chair        | 150.00
 Mouse        |  25.00
(2 rows)
```

</details>

### 11.5 Count All Employees and Count Only Employees Who Have a Manager in One Query

Question: [README problem 5](README.md#5-count-all-employees-and-count-only-employees-who-have-a-manager-in-one-query).

**Hints**

- `COUNT(*)` counts rows; `COUNT(column)` skips `NULL`s.
- No `WHERE` is allowed, so let the aggregate do the filtering.

**Edge cases:** on an empty table both counts are 0; if `manager_id` held a placeholder such as 0 instead of `NULL`, `COUNT(manager_id)` would count it.

<details>
<summary>Reference solution</summary>

```sql
SELECT count(*)          AS total_employees,
       count(manager_id) AS with_manager
FROM employees;
```

```output
 total_employees | with_manager
-----------------+--------------
              10 |            6
(1 row)
```

</details>

### 11.6 Practice tasks

The README lists two extra tasks.

**Use `DISTINCT ON` to get each customer's most recent order.** Hint: `DISTINCT ON (customer_id)` with `ORDER BY customer_id, order_date DESC` (see chapter 10.1).

<details>
<summary>Reference solution</summary>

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

</details>

**Sort employees by `manager_id` with `NULL` values last.** Hint: `ASC` already puts `NULL` last in PostgreSQL, but spell it out.

<details>
<summary>Reference solution</summary>

```sql
\pset null '(null)'
SELECT emp_id, name, manager_id
FROM employees
ORDER BY manager_id NULLS LAST, emp_id;
```

```output
 emp_id | name  | manager_id
--------+-------+------------
      2 | Bob   |          1
      3 | Carol |          1
      4 | Dave  |          2
      6 | Frank |          5
      7 | Grace |          5
      9 | Ivan  |          8
      1 | Alice |     (null)
      5 | Eve   |     (null)
      8 | Heidi |     (null)
     10 | Judy  |     (null)
(10 rows)
```

</details>

## 12. Interview Q&A

### Easy

**1. What is the logical order of execution of a `SELECT` statement?**
`FROM`/`JOIN`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `DISTINCT`, `ORDER BY`, `LIMIT`/`OFFSET`. This is why `WHERE` cannot see `SELECT` aliases while `ORDER BY` can. *Probe:* "why does `WHERE count(*) > 1` fail?" (aggregates are computed after `WHERE`; use `HAVING`).

**2. What does `SELECT DISTINCT` do and when is it expensive?**
It removes duplicate rows from the result, comparing whole rows (and treating `NULL`s as equal). It needs a sort or a hash over all rows, so it is costly on large or wide results. *Probe:* "a join returns duplicates, would you add `DISTINCT`?" (usually the join condition is wrong, or an `EXISTS` is a better fit).

**3. What is the difference between `LIMIT` and `OFFSET`?**
`LIMIT n` caps the number of rows returned; `OFFSET m` skips the first `m` rows before returning anything. Together they implement pages. Both are only meaningful with a deterministic `ORDER BY`. *Probe:* "give me page 3 with 10 per page" (`LIMIT 10 OFFSET 20`).

**4. What is `NULL` and how is it different from an empty string or zero?**
`NULL` means unknown or missing. `0` and `''` are real values. `NULL = NULL` is not true, empty strings equal each other, and aggregates skip `NULL`s but count `0` and `''`. (Oracle treats `''` as `NULL`; PostgreSQL does not.)

**5. Why does `WHERE col = NULL` return no rows? What should you use?**
Comparing with `NULL` gives unknown, and `WHERE` keeps only true rows. Use `IS NULL` / `IS NOT NULL`, or `IS NOT DISTINCT FROM` when comparing two possibly-null expressions.

**6. What is a column alias and where can it be used (`WHERE`, `ORDER BY`)?**
An alias is a temporary name given with `AS`. It can be used in `ORDER BY` (and `GROUP BY` in PostgreSQL) because those run after `SELECT`, but not in `WHERE` or `HAVING`, which run before it. Repeat the expression or use a subquery/CTE instead.

### Medium

**1. What is three-valued logic? What is the result of `NULL AND FALSE` and `NULL OR TRUE`?**
SQL conditions evaluate to `TRUE`, `FALSE` or `UNKNOWN` (`NULL`). `NULL AND FALSE` is `FALSE` and `NULL OR TRUE` is `TRUE`, because the known operand decides the result; `NULL AND TRUE` and `NULL OR FALSE` stay `NULL`. `WHERE` drops unknown rows, while a `CHECK` constraint accepts them. *Probe:* "what does `NOT IN` do when the list contains `NULL`?" (returns no rows).

**2. What is the difference between `COUNT(*)` and `COUNT(column)`?**
`COUNT(*)` counts rows; `COUNT(column)` counts rows where the column is not `NULL`; `COUNT(DISTINCT column)` counts distinct non-null values. In this dataset `count(*)` is 10 on employees while `count(manager_id)` is 6.

**3. How do `IS DISTINCT FROM` and `<>` differ when `NULL` is involved?**
`<>` returns `NULL` if either side is `NULL`, so such rows vanish from `WHERE`. `IS DISTINCT FROM` treats `NULL` as an ordinary comparable value: `NULL IS DISTINCT FROM 1` is true, `NULL IS DISTINCT FROM NULL` is false. It is the null-safe not-equals.

**4. How does `ORDER BY` treat `NULL` values by default, and how do you change it (`NULLS FIRST/LAST`)?**
`NULL` sorts as the largest value: last for `ASC`, first for `DESC`. Append `NULLS FIRST` or `NULLS LAST` per sort key to override.

**5. What is the difference between `SELECT *` and listing columns, and why is `SELECT *` discouraged in production?**
`*` expands to all columns at run time. Problems: it fetches unneeded data (more I/O and network, and it can defeat index-only scans), it breaks code when columns are added, reordered or dropped, and it makes views and joins ambiguous (duplicate column names). Listing columns documents intent and is stable. `SELECT *` is fine for ad-hoc exploration and inside `EXISTS`.

### Hard

**1. Why can `OFFSET` pagination get slower on deep pages?**
The server must generate and discard all `OFFSET` rows before returning `LIMIT` rows, so the work grows linearly with the page number, and concurrent inserts shift rows between pages. Use keyset pagination (`WHERE (sort_key) > (last_seen) ORDER BY sort_key LIMIT n`) backed by an index. *Probe:* "how do you paginate by a non-unique column?" (compare a row value `(created_at, id) > (...)` using a unique tie-breaker).

**2. Is the row order of a query without `ORDER BY` guaranteed?**
No. It is whatever the plan produces (heap order, index order, hash order, parallel workers) and can change after updates, vacuum, new indexes or plan changes. Only `ORDER BY` guarantees order, ideally with a unique tie-breaker.

**3. What is `DISTINCT ON` in PostgreSQL and how does it differ from `DISTINCT`?**
`DISTINCT ON (a, b)` keeps the first row for each distinct `(a, b)`, where "first" is defined by `ORDER BY` (whose leading columns must match). Other columns come from that surviving row. Plain `DISTINCT` compares all selected columns and cannot pick which row survives. `DISTINCT ON` is PostgreSQL-specific; the portable alternative is `ROW_NUMBER()` in a subquery (section 06). Typical use: latest order per customer.

## 13. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Goal | Syntax |
|------|--------|
| Unique values | `SELECT DISTINCT col FROM t` |
| Top N | `ORDER BY col DESC LIMIT n` |
| Page k of size n | `LIMIT n OFFSET (k-1)*n` |
| Missing value test | `col IS NULL` / `col IS NOT NULL` |
| Default for NULL | `COALESCE(col, default)` |
| Value to NULL | `NULLIF(col, value)` |
| Null-safe compare | `a IS NOT DISTINCT FROM b` |
| Count rows / non-null | `count(*)` / `count(col)` |
| Control NULL sorting | `ORDER BY col NULLS LAST` |
| First row per group | `SELECT DISTINCT ON (g) ... ORDER BY g, sort` |

**Common mistakes**

- Writing `= NULL` instead of `IS NULL`.
- Using a `SELECT` alias in `WHERE`.
- Using `LIMIT` without `ORDER BY`, or `ORDER BY` without a tie-breaker.
- Forgetting a comma in the `SELECT` list, which creates an accidental alias.
- Using `NOT IN` against a list that may contain `NULL`.
- Adding `DISTINCT` to hide duplicate rows caused by a faulty join.
- Assuming `COUNT(col)` counts rows.

**Further reading**

- [SELECT reference](https://www.postgresql.org/docs/current/sql-select.html)
- [Comparison functions and operators (IS DISTINCT FROM, IS NULL)](https://www.postgresql.org/docs/current/functions-comparison.html)
- [Conditional expressions: COALESCE, NULLIF](https://www.postgresql.org/docs/current/functions-conditional.html)
- [Sorting rows (ORDER BY)](https://www.postgresql.org/docs/current/queries-order.html)
- [LIMIT and OFFSET](https://www.postgresql.org/docs/current/queries-limit.html)
- [Logical operators and three-valued logic](https://www.postgresql.org/docs/current/functions-logical.html)

Next: [02 - Filtering, Sorting and Aggregation](../02-filtering-sorting-and-aggregation/tutorial.md)
