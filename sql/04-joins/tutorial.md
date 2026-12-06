# 04 - Joins: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who know basic `SELECT`, `WHERE` and `GROUP BY`, and anyone preparing for join questions in an interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** every example runs on the shared practice dataset; no other setup is needed.
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql` and compare your result with the `output` block.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md), then compare with chapter 14.

## Table of contents

- [0. Setup](#0-setup)
- [1. Why we need joins (Beginner)](#1-why-we-need-joins-beginner)
- [2. INNER JOIN (Beginner)](#2-inner-join-beginner)
- [3. LEFT and RIGHT JOIN (Beginner)](#3-left-and-right-join-beginner)
- [4. FULL OUTER JOIN (Beginner)](#4-full-outer-join-beginner)
- [5. CROSS JOIN (Beginner)](#5-cross-join-beginner)
- [6. Joining more than two tables (Intermediate)](#6-joining-more-than-two-tables-intermediate)
- [7. Row multiplication (Intermediate)](#7-row-multiplication-intermediate)
- [8. ON versus WHERE in outer joins (Intermediate)](#8-on-versus-where-in-outer-joins-intermediate)
- [9. Anti-joins and semi-joins (Intermediate)](#9-anti-joins-and-semi-joins-intermediate)
- [10. NULLs in join conditions (Intermediate)](#10-nulls-in-join-conditions-intermediate)
- [11. Self joins (Intermediate)](#11-self-joins-intermediate)
- [12. Join algorithms (Advanced)](#12-join-algorithms-advanced)
- [13. LATERAL joins and latest row per parent (Advanced)](#13-lateral-joins-and-latest-row-per-parent-advanced)
- [14. Solving this section's programming problems](#14-solving-this-sections-programming-problems)
- [15. Interview Q&A](#15-interview-qa)
- [16. Cheat sheet, common mistakes and further reading](#16-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md): run `schema.sql` in your database and open `psql`.

> [!TIP]
> Re-running `schema.sql` resets every table to its original state. Do it whenever you want a clean slate.

Quick check:

```sql
SELECT count(*) AS orders FROM orders;
```

```output
 orders
--------
      8
(1 row)
```

## 1. Why we need joins (Beginner)

### 1.1 Analogy: matching a guest list to the seating chart

A wedding has two lists. The guest list says "Ann, table 3". The seating chart says "table 3, near the stage". To tell Ann where she sits, you look up her table number on the second list. A **join** does that matching for every row, automatically.

In our shop, `orders` stores only a `customer_id`, not the customer's name (see [section 00](../00-setup-and-sample-database/tutorial.md) for why data is split into tables):

```sql
SELECT order_id, customer_id, status FROM orders ORDER BY order_id LIMIT 3;
```

```output
 order_id | customer_id |  status
----------+-------------+-----------
        1 |           1 | delivered
        2 |           1 | delivered
        3 |           2 | delivered
(3 rows)
```

"Customer 1" is not very friendly. To show names we must combine `orders` with `customers`. The two tables share the key `customer_id`: that shared value is the **join condition**.

## 2. INNER JOIN (Beginner)

### 2.1 Analogy: only guests who appear on both lists

An `INNER JOIN` keeps a row only when both sides have a partner. A guest whose table number is not on the seating chart simply disappears from the result.

```sql
SELECT o.order_id, c.name AS customer, o.status
FROM orders AS o
INNER JOIN customers AS c ON c.customer_id = o.customer_id
ORDER BY o.order_id;
```

```output
 order_id | customer |  status
----------+----------+-----------
        1 | Ann      | delivered
        2 | Ann      | delivered
        3 | Ben      | delivered
        4 | Cara     | cancelled
        5 | Ann      | shipped
        6 | Ben      | delivered
        7 | Dan      | delivered
        8 | Cara     | delivered
(8 rows)
```

Reading it: `FROM orders AS o` gives each order a short alias `o`; the join pairs it with the customer row whose `customer_id` matches. `INNER` is optional: plain `JOIN` means inner join.

> [!NOTE]
> Conceptually the database considers every pair of rows and keeps the pairs where the `ON` condition is true. The planner uses much smarter algorithms (chapter 12) but the result is defined this way.

### 2.2 ON versus USING

When the two columns have the same name you can write `USING`:

```sql
SELECT customer_id, c.name, o.order_id
FROM customers AS c
JOIN orders AS o USING (customer_id)
WHERE o.order_id <= 3
ORDER BY o.order_id;
```

```output
 customer_id | name | order_id
-------------+------+----------
           1 | Ann  |        1
           1 | Ann  |        2
           2 | Ben  |        3
(3 rows)
```

Differences worth remembering:

| | `ON` | `USING` |
|---|------|---------|
| Column names | Can differ, any boolean expression | Must be identical on both sides |
| Output columns | Both columns appear with `SELECT *` | The joined column appears once |
| Qualifying | Required (`o.customer_id`) | The joined column must be unqualified |

> [!WARNING]
> Avoid `NATURAL JOIN`. It joins on every column with a matching name, so adding a column later can silently change your results.

**Common mistake:** forgetting the join condition. `FROM a JOIN b` without `ON` is a syntax error, but the old comma style `FROM a, b WHERE ...` with a missing condition silently returns every pair (chapter 5). Always use explicit `JOIN ... ON`.

**Your turn:** list `order_id` and the customer's `city` for every order, ordered by `order_id`.

<details>
<summary>Answer</summary>

```sql
SELECT o.order_id, c.city
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
ORDER BY o.order_id;
```

</details>

## 3. LEFT and RIGHT JOIN (Beginner)

### 3.1 Analogy: the full guest list, with or without a seat

A `LEFT JOIN` keeps **every row of the left table**. Guests with a seat show it; guests without one are still listed, with blanks (`NULL`) where the seating info would be.

```sql
SELECT c.customer_id, c.name, o.order_id
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.customer_id
ORDER BY c.customer_id, o.order_id;
```

```output
 customer_id | name | order_id
-------------+------+----------
           1 | Ann  |        1
           1 | Ann  |        2
           1 | Ann  |        5
           2 | Ben  |        3
           2 | Ben  |        6
           3 | Cara |        4
           3 | Cara |        8
           4 | Dan  |        7
           5 | Eli  |     NULL
(9 rows)
```

Eli never ordered, so Eli appears once with `NULL` in the order column. An inner join would have dropped Eli.

### 3.2 RIGHT JOIN is a mirror image

`A RIGHT JOIN B` equals `B LEFT JOIN A`. Most people write everything as `LEFT JOIN` so that a query reads in one direction.

```sql
SELECT d.dept_name, e.name
FROM employees AS e
RIGHT JOIN departments AS d ON d.dept_id = e.dept_id
WHERE d.dept_id IN (3, 4)
ORDER BY d.dept_id, e.name;
```

```output
 dept_name | name
-----------+-------
 HR        | Heidi
 HR        | Ivan
 Marketing | NULL
(3 rows)
```

Marketing is kept because it is on the right side, even though nobody works there.

### 3.3 Counting with outer joins

Aggregating after a `LEFT JOIN` has a classic trap. `count(*)` counts the row that Eli's missing orders produced; `count(o.order_id)` ignores `NULL`s.

```sql
SELECT c.name,
       count(*)          AS wrong_count,
       count(o.order_id) AS right_count
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE c.name = 'Eli'
GROUP BY c.name;
```

```output
 name | wrong_count | right_count
------+-------------+-------------
 Eli  |           1 |           0
(1 row)
```

**Common mistake:** `count(*)` after a `LEFT JOIN` reports 1 for unmatched parents. Count a column from the optional side.

**Your turn:** list every product with the number of order lines it appears on (`order_items`), including products never ordered (if any). Order by `product_id`.

<details>
<summary>Answer</summary>

```sql
SELECT p.product_name, count(oi.item_id) AS lines
FROM products p
LEFT JOIN order_items oi ON oi.product_id = p.product_id
GROUP BY p.product_id, p.product_name
ORDER BY p.product_id;
```

</details>

## 4. FULL OUTER JOIN (Beginner)

### 4.1 Analogy: merging two guest lists and keeping everyone

A `FULL OUTER JOIN` keeps unmatched rows from **both** sides. Unmatched rows get `NULL` for the other side's columns.

In our data, Judy has no department and Marketing has no employees, so both appear:

```sql
SELECT e.name AS employee, d.dept_name AS department
FROM employees e
FULL OUTER JOIN departments d ON d.dept_id = e.dept_id
WHERE e.emp_id IS NULL OR d.dept_id IS NULL;
```

```output
 employee | department
----------+------------
 Judy     | NULL
 NULL     | Marketing
(2 rows)
```

This filter is a handy trick: it shows only the unmatched rows from both sides, which is how you audit data for orphans.

**Common mistake:** assuming `FULL JOIN` is common. In practice it is rare; it is mainly used for reconciliation (compare two lists), and PostgreSQL only supports it when the join condition can be used by a hash or merge join.

**Your turn:** which employee has no department? Return only `name`.

<details>
<summary>Answer</summary>

```sql
SELECT e.name
FROM employees e
LEFT JOIN departments d ON d.dept_id = e.dept_id
WHERE d.dept_id IS NULL;
```

</details>

## 5. CROSS JOIN (Beginner)

### 5.1 Analogy: every shirt with every pair of trousers

A `CROSS JOIN` pairs every row of one table with every row of the other: the **Cartesian product**. 3 shirts and 4 trousers give 12 outfits. It has no `ON` clause.

```sql
SELECT d.dept_name, p.category
FROM (SELECT dept_name FROM departments WHERE dept_id <= 2) AS d
CROSS JOIN (SELECT DISTINCT category FROM products) AS p
ORDER BY d.dept_name, p.category;
```

```output
  dept_name  |  category
-------------+-------------
 Engineering | Electronics
 Engineering | Furniture
 Engineering | Stationery
 Sales       | Electronics
 Sales       | Furniture
 Sales       | Stationery
(6 rows)
```

Two departments times three categories gives six rows. Useful cases: building a calendar-by-category grid, generating test data, or combining with `generate_series`.

> [!CAUTION]
> Cross joining two large tables explodes: 100,000 rows x 100,000 rows is 10 billion rows. If a query runs forever, check for a forgotten join condition.

**Your turn:** how many rows does `departments CROSS JOIN customers` return?

<details>
<summary>Answer</summary>

```sql
SELECT count(*) FROM departments CROSS JOIN customers;
```

4 x 5 = 20 rows.

</details>

## 6. Joining more than two tables (Intermediate)

### 6.1 Analogy: following a chain of references

To learn who bought what, follow the chain: customer, then order, then order line, then product. Each `JOIN` adds one link.

```sql
SELECT c.name AS customer, o.order_id, p.product_name, oi.quantity
FROM customers c
JOIN orders o       ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id   = o.order_id
JOIN products p     ON p.product_id  = oi.product_id
WHERE c.city = 'Chicago'
ORDER BY o.order_id, oi.item_id;
```

```output
 customer | order_id | product_name | quantity
----------+----------+--------------+----------
 Ben      |        3 | Desk         |        1
 Ben      |        3 | Chair        |        2
 Ben      |        6 | Mouse        |        4
 Ben      |        6 | Notebook     |        5
(4 rows)
```

Tips for readable multi-table joins:

- One `JOIN ... ON` line per table; align them.
- Use short, meaningful aliases (`oi` for `order_items`).
- Mixing `LEFT` and `INNER` is fine, but a later inner join that requires the optional side can cancel an earlier outer join (chapter 8).

**Your turn:** list `product_name` and the `name` of each customer who bought it, ordered by product then customer, with each pair once.

<details>
<summary>Answer</summary>

```sql
SELECT DISTINCT p.product_name, c.name
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
JOIN orders o ON o.order_id = oi.order_id
JOIN customers c ON c.customer_id = o.customer_id
ORDER BY p.product_name, c.name;
```

</details>

## 7. Row multiplication (Intermediate)

### 7.1 Analogy: one parent with several children

If a parent has 2 children and 1 bank account, listing "parent x child x account" gives 2 rows for the same account. Join a "one" side to a "many" side and the "one" side repeats once per match.

Order 1 has two items and one payment of 1050:

```sql
SELECT o.order_id, oi.item_id, pay.payment_id, pay.amount
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN payments pay   ON pay.order_id = o.order_id
WHERE o.order_id = 1;
```

```output
 order_id | item_id | payment_id | amount
----------+---------+------------+---------
        1 |       1 |          1 | 1050.00
        1 |       2 |          1 | 1050.00
(2 rows)
```

The payment appears twice. Summing now doubles the money:

```sql
SELECT o.order_id, sum(pay.amount) AS inflated
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN payments pay   ON pay.order_id = o.order_id
WHERE o.order_id = 1
GROUP BY o.order_id;
```

```output
 order_id | inflated
----------+----------
        1 |  2100.00
(1 row)
```

The real total is 1050. Fix it by aggregating each "many" side separately **before** joining:

```sql
SELECT o.order_id, pay.paid, items.item_count
FROM orders o
JOIN (SELECT order_id, sum(amount) AS paid FROM payments GROUP BY order_id) pay
  ON pay.order_id = o.order_id
JOIN (SELECT order_id, count(*) AS item_count FROM order_items GROUP BY order_id) items
  ON items.order_id = o.order_id
WHERE o.order_id = 1;
```

```output
 order_id |  paid   | item_count
----------+---------+------------
        1 | 1050.00 |          2
(1 row)
```

> [!IMPORTANT]
> Whenever you join two one-to-many relationships to the same parent, you get a many-times-many blow-up. Aggregate in subqueries first, or use `count(DISTINCT ...)` for counts (it does not rescue `sum`).

**Common mistake:** a total that is suspiciously large after adding a join. Check the row count before and after every join.

**Your turn:** joining `orders` to `order_items`, how many rows come back for order 3?

<details>
<summary>Answer</summary>

```sql
SELECT count(*) FROM orders o JOIN order_items oi ON oi.order_id = o.order_id WHERE o.order_id = 3;
```

Two rows, one per item (a Desk and Chairs).

</details>

## 8. ON versus WHERE in outer joins (Intermediate)

### 8.1 Analogy: a filter on the seating chart versus on the final list

With an outer join, `ON` decides **which partners match**; `WHERE` runs **afterwards** and discards result rows. If `WHERE` tests a column from the optional side, the `NULL` rows from unmatched parents fail the test and vanish, silently turning your `LEFT JOIN` into an inner join.

Goal: every customer, with their delivered orders only.

Wrong (filter in `WHERE`):

```sql
SELECT c.name, o.order_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.status = 'delivered'
ORDER BY c.customer_id, o.order_id;
```

```output
 name | order_id
------+----------
 Ann  |        1
 Ann  |        2
 Ben  |        3
 Ben  |        6
 Cara |        8
 Dan  |        7
(6 rows)
```

Eli is gone, although Eli should still be listed. Right (filter in `ON`):

```sql
SELECT c.name, o.order_id
FROM customers c
LEFT JOIN orders o
       ON o.customer_id = c.customer_id AND o.status = 'delivered'
ORDER BY c.customer_id, o.order_id;
```

```output
 name | order_id
------+----------
 Ann  |        1
 Ann  |        2
 Ben  |        3
 Ben  |        6
 Cara |        8
 Dan  |        7
 Eli  |     NULL
(7 rows)
```

Now Eli stays with a `NULL` order, and Ann's shipped order 5 is correctly excluded. Rule of thumb:

- Condition about **which rows of the optional side should match**: put it in `ON`.
- Condition about **the preserved side** (e.g. `c.city = 'Chicago'`): `WHERE` is fine.
- `WHERE o.col IS NULL` is the deliberate exception: it is how an anti-join works (chapter 9).

**Common mistake:** adding `WHERE right_table.col = ...` and wondering why unmatched rows disappeared.

**Your turn:** list every department with its employees earning more than 100000 (a department is kept even if it has none). Order by `dept_id`, then `name`.

<details>
<summary>Answer</summary>

```sql
SELECT d.dept_name, e.name
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id AND e.salary > 100000
ORDER BY d.dept_id, e.name;
```

</details>

## 9. Anti-joins and semi-joins (Intermediate)

### 9.1 Analogy: "who has not RSVP'd?" and "who has RSVP'd at least once?"

An **anti-join** returns rows with **no** match ("customers with no orders"). A **semi-join** returns rows with **at least one** match, without repeating the row when there are several matches ("customers with any order").

SQL has no `ANTI JOIN` keyword. There are three standard spellings.

**Anti-join 1: `LEFT JOIN ... IS NULL`.**

```sql
SELECT c.customer_id, c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL;
```

```output
 customer_id | name
-------------+------
           5 | Eli
(1 row)
```

Test a column that can never be `NULL` in real matches (the primary key of the right table).

**Anti-join 2: `NOT EXISTS`** (usually the best choice).

```sql
SELECT c.customer_id, c.name
FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);
```

```output
 customer_id | name
-------------+------
           5 | Eli
(1 row)
```

**Anti-join 3: `NOT IN`** works here only because `orders.customer_id` is `NOT NULL`:

```sql
SELECT customer_id, name
FROM customers
WHERE customer_id NOT IN (SELECT customer_id FROM orders);
```

```output
 customer_id | name
-------------+------
           5 | Eli
(1 row)
```

> [!WARNING]
> `NOT IN` is dangerous when the subquery can return `NULL`. `x NOT IN (1, NULL)` is never true. Look at `employees.manager_id`, which contains `NULL`s: "employees who are not anyone's manager".

```sql
SELECT name FROM employees
WHERE emp_id NOT IN (SELECT manager_id FROM employees);
```

```output
 name
------
(0 rows)
```

Zero rows, which is wrong. `NOT EXISTS` gets it right:

```sql
SELECT e.name FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM employees x WHERE x.manager_id = e.emp_id)
ORDER BY e.emp_id;
```

```output
 name
-------
 Carol
 Dave
 Frank
 Grace
 Ivan
 Judy
(6 rows)
```

### 9.2 Semi-join with EXISTS

`EXISTS` stops at the first match, so it never multiplies rows. A plain join would repeat Ann once per order.

```sql
SELECT c.name
FROM customers c
WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id)
ORDER BY c.customer_id;
```

```output
 name
------
 Ann
 Ben
 Cara
 Dan
(4 rows)
```

`WHERE x IN (SELECT ...)` is another semi-join spelling. The planner usually converts `EXISTS`, `IN` and the join-with-`DISTINCT` forms into similar plans, but `EXISTS` states the intent best.

**Your turn:** find products that have never been ordered. (There may be none; the query must still be correct.)

<details>
<summary>Answer</summary>

```sql
SELECT p.product_id, p.product_name
FROM products p
WHERE NOT EXISTS (SELECT 1 FROM order_items oi WHERE oi.product_id = p.product_id);
```

Every product has been ordered in the sample data, so the result is empty.

</details>

## 10. NULLs in join conditions (Intermediate)

### 10.1 Analogy: a blank name tag never matches another blank name tag

`NULL` means "unknown". Is one unknown equal to another unknown? Unknown. So `NULL = NULL` is not true and rows whose join key is `NULL` never match anything with `=`.

```sql
SELECT a.x AS a_x, b.x AS b_x
FROM (VALUES (1), (NULL)) AS a(x)
JOIN (VALUES (1), (NULL)) AS b(x) ON a.x = b.x;
```

```output
 a_x | b_x
-----+-----
   1 |   1
(1 row)
```

Only 1 matched 1. In the sample data, Judy's `dept_id` is `NULL`, so an inner join to departments drops her:

```sql
SELECT count(*) AS joined_employees
FROM employees e
JOIN departments d ON d.dept_id = e.dept_id;
```

```output
 joined_employees
------------------
                9
(1 row)
```

Nine of ten employees. If you really want `NULL` to match `NULL`, use the null-safe comparison:

```sql
SELECT a.x AS a_x, b.x AS b_x
FROM (VALUES (1), (NULL)) AS a(x)
JOIN (VALUES (1), (NULL)) AS b(x) ON a.x IS NOT DISTINCT FROM b.x;
```

```output
 a_x  | b_x
------+------
    1 |    1
 NULL | NULL
(2 rows)
```

> [!NOTE]
> `IS NOT DISTINCT FROM` generally cannot use a regular index efficiently, so reach for it only when you need it. Cleaner designs make the key `NOT NULL`.

**Common mistake:** expecting `NULL` keys to join together, or losing rows silently because a foreign key is optional. Use `LEFT JOIN` when the key can be `NULL`.

**Your turn:** how would an inner join `employees e JOIN employees m ON m.emp_id = e.manager_id` treat the employees with no manager? How many rows come back?

<details>
<summary>Answer</summary>

```sql
SELECT count(*) FROM employees e JOIN employees m ON m.emp_id = e.manager_id;
```

Four employees have `manager_id` `NULL` (Alice, Eve, Heidi, Judy), so the inner join returns only 6 rows.

</details>

## 11. Self joins (Intermediate)

### 11.1 Analogy: looking yourself up in the staff directory

A **self join** joins a table to itself, using two different aliases so the database can tell the "employee copy" and the "manager copy" apart. It fits any table with a parent pointer in the same table (`employees.manager_id` points to `employees.emp_id`), or whenever you compare rows of one table with each other.

```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
LEFT JOIN employees m ON m.emp_id = e.manager_id
WHERE e.dept_id = 1
ORDER BY e.emp_id;
```

```output
 employee | manager
----------+---------
 Alice    | NULL
 Bob      | Alice
 Carol    | Alice
 Dave     | Bob
(4 rows)
```

Another use: pairs within a group. To avoid duplicates (Bob-Carol and Carol-Bob) and self pairs (Bob-Bob) use `<` on the key:

```sql
SELECT a.name AS emp1, b.name AS emp2, a.dept_id
FROM employees a
JOIN employees b ON a.dept_id = b.dept_id AND a.emp_id < b.emp_id
WHERE a.dept_id = 3
ORDER BY a.emp_id, b.emp_id;
```

```output
 emp1  | emp2 | dept_id
-------+------+---------
 Heidi | Ivan |       3
(1 row)
```

**Common mistake:** using `<>` instead of `<`, which returns each pair twice.

**Your turn:** list pairs of customers who live in the same city (each pair once).

<details>
<summary>Answer</summary>

```sql
SELECT a.name, b.name, a.city
FROM customers a
JOIN customers b ON a.city = b.city AND a.customer_id < b.customer_id
ORDER BY a.customer_id;
```

</details>

## 12. Join algorithms (Advanced)

### 12.1 Analogy: three ways to match two stacks of index cards

- **Nested loop:** for each card in stack A, flip through stack B. Great when A is tiny or B is indexed.
- **Hash join:** put one stack into a labelled bucket cabinet (hash table), then drop each card of the other stack into the right bucket. Great for large, unsorted inputs and equality joins.
- **Merge join:** sort both stacks and walk down them together. Great when both are already sorted (for example by an index) or the result must be sorted anyway.

`EXPLAIN` shows what the planner chose. With tiny tables the planner's choice is cheap and may vary between servers:

```sql
EXPLAIN (COSTS OFF)
SELECT c.name, o.order_id
FROM customers c JOIN orders o ON o.customer_id = c.customer_id;
```

```output
                  QUERY PLAN
----------------------------------------------
 Hash Join
   Hash Cond: (o.customer_id = c.customer_id)
   ->  Seq Scan on orders o
   ->  Hash
         ->  Seq Scan on customers c
(5 rows)
```

We can steer the planner for experiments (never in production code) to see the alternatives:

```sql
SET enable_hashjoin = off;
SET enable_mergejoin = off;
EXPLAIN (COSTS OFF)
SELECT c.name, o.order_id
FROM customers c JOIN orders o ON o.customer_id = c.customer_id;
```

```output
SET
SET
                      QUERY PLAN
------------------------------------------------------
 Nested Loop
   ->  Seq Scan on orders o
   ->  Index Scan using customers_pkey on customers c
         Index Cond: (customer_id = o.customer_id)
(4 rows)
```

```sql
SET enable_hashjoin = off;
SET enable_nestloop = off;
EXPLAIN (COSTS OFF)
SELECT c.name, o.order_id
FROM customers c JOIN orders o ON o.customer_id = c.customer_id;
```

```output
SET
SET
                  QUERY PLAN
-----------------------------------------------
 Merge Join
   Merge Cond: (c.customer_id = o.customer_id)
   ->  Sort
         Sort Key: c.customer_id
         ->  Seq Scan on customers c
   ->  Sort
         Sort Key: o.customer_id
         ->  Seq Scan on orders o
(8 rows)
```

| Algorithm | Needs | Best when | Weakness |
|-----------|-------|-----------|----------|
| Nested loop | Any condition (including `<`, `LIKE`) | Outer side small and inner side indexed | Quadratic if no index on the big inner side |
| Hash join | Equality condition | Large unsorted inputs, enough `work_mem` | Spills to disk if the hash table exceeds `work_mem` |
| Merge join | Sortable (mostly equality) condition | Inputs already sorted, or very large inputs | Needs a sort if inputs are not ordered |

The planner estimates costs from table statistics, so run `ANALYZE` after large loads. Section 09 covers reading plans in depth.

**Your turn:** which join algorithm can handle `ON a.x < b.x` (a non-equality condition)?

<details>
<summary>Answer</summary>

Only the nested loop (hash and merge joins need an equality-style condition).

</details>

## 13. LATERAL joins and latest row per parent (Advanced)

### 13.1 Analogy: a personalised question for each person in the room

A normal subquery in `FROM` is evaluated once, blind to the other tables. A `LATERAL` subquery is re-evaluated **for each row** of the tables to its left and may refer to their columns, like asking each guest "what was your last order?" using their name as the parameter.

Latest order for each customer, with `LIMIT 1` inside:

```sql
SELECT c.name, last_o.order_id, last_o.order_date
FROM customers c
CROSS JOIN LATERAL (
    SELECT o.order_id, o.order_date
    FROM orders o
    WHERE o.customer_id = c.customer_id
    ORDER BY o.order_date DESC
    LIMIT 1
) AS last_o
ORDER BY c.customer_id;
```

```output
 name | order_id | order_date
------+----------+------------
 Ann  |        5 | 2024-05-20
 Ben  |        6 | 2024-05-25
 Cara |        8 | 2024-06-10
 Dan  |        7 | 2024-06-01
(4 rows)
```

Eli vanished because the lateral subquery returned no rows. Use `LEFT JOIN LATERAL ... ON true` to keep customers without orders:

```sql
SELECT c.name, last_o.order_id, last_o.order_date
FROM customers c
LEFT JOIN LATERAL (
    SELECT o.order_id, o.order_date
    FROM orders o
    WHERE o.customer_id = c.customer_id
    ORDER BY o.order_date DESC
    LIMIT 1
) AS last_o ON true
ORDER BY c.customer_id;
```

```output
 name | order_id | order_date
------+----------+------------
 Ann  |        5 | 2024-05-20
 Ben  |        6 | 2024-05-25
 Cara |        8 | 2024-06-10
 Dan  |        7 | 2024-06-01
 Eli  |     NULL | NULL
(5 rows)
```

`LIMIT 2` or `LIMIT 3` in the subquery gives "top N per parent", something an ordinary join cannot express.

### 13.2 Other ways to get the latest row per parent

`DISTINCT ON` is a PostgreSQL shortcut (no join needed):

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

A portable alternative joins to the per-parent maximum:

```sql
SELECT o.customer_id, o.order_id, o.order_date
FROM orders o
JOIN (SELECT customer_id, max(order_date) AS last_date
      FROM orders GROUP BY customer_id) m
  ON m.customer_id = o.customer_id AND m.last_date = o.order_date
ORDER BY o.customer_id;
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

> [!NOTE]
> The max-date join returns several rows per customer when two orders share the latest date (ties). `ROW_NUMBER()` windows are another option; see [06 - Window Functions](../06-window-functions/tutorial.md).

**Common mistake:** writing `JOIN LATERAL (...)` and expecting parents with no match to survive. An inner lateral join drops them; use `LEFT JOIN LATERAL (...) ON true`.

**Your turn:** for each customer, show their largest payment amount via `LEFT JOIN LATERAL` (customers without payments must appear).

<details>
<summary>Answer</summary>

```sql
SELECT c.name, top_pay.amount
FROM customers c
LEFT JOIN LATERAL (
    SELECT p.amount
    FROM orders o JOIN payments p ON p.order_id = o.order_id
    WHERE o.customer_id = c.customer_id
    ORDER BY p.amount DESC
    LIMIT 1
) top_pay ON true
ORDER BY c.customer_id;
```

</details>

## 14. Solving this section's programming problems

### 1. List Every Customer With Their Number of Orders Including Customers Who Have Never Ordered

**Hints.**
- Keep all customers: `customers` must be the left side of a `LEFT JOIN`.
- `count(o.order_id)` ignores the `NULL` from the unmatched side; `count(*)` does not.
- Group by the customer key, then order.

**Edge cases.** Eli must show 0, not 1. Group by `customer_id` (not just `name`) in case two customers share a name.

<details>
<summary>Reference solution</summary>

```sql
SELECT c.name, count(o.order_id) AS order_count
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.name
ORDER BY c.customer_id;
```

```output
 name | order_count
------+-------------
 Ann  |           3
 Ben  |           2
 Cara |           2
 Dan  |           1
 Eli  |           0
(5 rows)
```

</details>

### 2. Find Customers Who Have Never Placed an Order

**Hints.**
- This is an anti-join; chapter 9 shows `NOT EXISTS` and `LEFT JOIN ... IS NULL`.
- Test the right table's primary key for `NULL`.

**Edge cases.** Avoid `NOT IN` unless the subquery column is `NOT NULL`.

<details>
<summary>Reference solution</summary>

```sql
SELECT c.customer_id, c.name
FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id)
ORDER BY c.customer_id;
```

```output
 customer_id | name
-------------+------
           5 | Eli
(1 row)
```

</details>

### 3. Show Each Employee Together With the Name of Their Manager

**Hints.**
- Self join: alias `employees` twice (`e`, `m`) and match `m.emp_id = e.manager_id`.
- Use `LEFT JOIN` so employees without a manager are kept.

**Edge cases.** An inner join would lose four rows (Alice, Eve, Heidi, Judy). Their manager shows as `NULL`.

<details>
<summary>Reference solution</summary>

```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
LEFT JOIN employees m ON m.emp_id = e.manager_id
ORDER BY e.emp_id;
```

```output
 employee | manager
----------+---------
 Alice    | NULL
 Bob      | Alice
 Carol    | Alice
 Dave     | Bob
 Eve      | NULL
 Frank    | Eve
 Grace    | Eve
 Heidi    | NULL
 Ivan     | Heidi
 Judy     | NULL
(10 rows)
```

</details>

### 4. Count Employees in Every Department Including Departments With No Employees

**Hints.**
- Start from `departments` and `LEFT JOIN employees`.
- Count an `employees` column, not `*`.

**Edge cases.** Marketing must show 0. Judy has no department, so she matches no department row and is not counted anywhere.

<details>
<summary>Reference solution</summary>

```sql
SELECT d.dept_name, count(e.emp_id) AS employee_count
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY d.dept_id;
```

```output
  dept_name  | employee_count
-------------+----------------
 Engineering |              4
 Sales       |              3
 HR          |              2
 Marketing   |              0
(4 rows)
```

</details>

### 5. Show the Customer, Product and Line Total for Every Item of Order 6

**Hints.**
- Chain: `orders` to `customers`, `orders` to `order_items`, `order_items` to `products`.
- `line_total` is `quantity * price`.
- Filter with `WHERE o.order_id = 6` (all inner joins, so `WHERE` is safe).

**Edge cases.** Order by `item_id` so the Mouse line comes before the Notebook line. `NUMERIC` multiplication keeps two decimals.

<details>
<summary>Reference solution</summary>

```sql
SELECT c.name AS customer, p.product_name, oi.quantity * p.price AS line_total
FROM orders o
JOIN customers c    ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id   = o.order_id
JOIN products p     ON p.product_id  = oi.product_id
WHERE o.order_id = 6
ORDER BY oi.item_id;
```

```output
 customer | product_name | line_total
----------+--------------+------------
 Ben      | Mouse        |     100.00
 Ben      | Notebook     |      25.00
(2 rows)
```

</details>

### Practice tasks

- **Use `LATERAL` to fetch each customer's latest order:** see chapter 13 for a worked solution.
- **Find pairs of employees in the same department with a self join:** see chapter 11 (`a.emp_id < b.emp_id`); remove the `WHERE a.dept_id = 3` filter to see every department.

## 15. Interview Q&A

### Easy

**1. What is the difference between `INNER JOIN` and `LEFT JOIN`?**
`INNER JOIN` returns only rows that have a match on both sides. `LEFT JOIN` returns every left row and fills the right-side columns with `NULL` when there is no match.
*How interviewers probe:* "How many rows will each return for customers and orders?" (inner: 8 rows; left: 9, because Eli is kept).

**2. What does a `CROSS JOIN` return?**
The Cartesian product: every row of A paired with every row of B, with no condition. `m` rows times `n` rows gives `m * n` rows.
*How interviewers probe:* "Name a legitimate use" (calendar x category grids, test data) and "what happens when you forget the join condition".

**3. What is a self join and when is it used?**
A table joined to itself under two aliases. Used for hierarchies (employee to manager), comparing rows within a table (pairs, duplicates) and finding related rows in the same table.
*How interviewers probe:* "Show employees with their manager's name, keeping the top boss" (needs `LEFT JOIN`).

**4. What is the difference between `ON` and `USING`?**
`ON` takes any boolean condition and the columns may differ in name. `USING (col)` requires an identically named column on both sides, writes less and outputs that column once.
*How interviewers probe:* "What does `SELECT *` return in each case?" and "why avoid `NATURAL JOIN`?"

**5. What happens to rows with no match in a `FULL OUTER JOIN`?**
They are kept from both sides, with `NULL`s in the columns of the side that had no match.
*How interviewers probe:* "How would you show only the unmatched rows?" (`WHERE a.key IS NULL OR b.key IS NULL`).

### Medium

**1. Why does a `WHERE` condition on the right table turn a `LEFT JOIN` into an inner join, and where should the filter go?**
Unmatched parents have `NULL` in every right-side column, so a condition like `o.status = 'delivered'` evaluates to unknown and `WHERE` discards the row. Put conditions that restrict the optional side in the `ON` clause; keep conditions on the preserved (left) side in `WHERE`. See chapter 8.
*How interviewers probe:* they hand you the buggy query and ask why Eli disappeared.

**2. How do you find rows in one table that have no match in another (anti-join)? Compare `LEFT JOIN ... IS NULL`, `NOT EXISTS` and `NOT IN`.**
- `LEFT JOIN ... WHERE right.pk IS NULL`: works and is easy to read, but you must pick a column that is never `NULL` for real matches.
- `NOT EXISTS (correlated subquery)`: safest and generally the best; null-safe and the planner turns it into an anti-join.
- `NOT IN (subquery)`: simple but returns no rows if the subquery yields any `NULL`, and it is not always optimised as an anti-join.

*How interviewers probe:* "Employees who are not anyone's manager" with `manager_id` containing `NULL` (chapter 9).

**3. What is a semi-join and how does `EXISTS` implement it?**
A semi-join returns rows of A that have at least one match in B, but returns each A row at most once and exposes no B columns. `EXISTS (SELECT 1 FROM b WHERE b.k = a.k)` stops scanning at the first match, so it never multiplies rows; `IN (subquery)` is equivalent.
*How interviewers probe:* "Why not just `JOIN` and `DISTINCT`?" (works, but wastes work and can hide fan-out bugs).

**4. How do `NULL` values behave in join conditions?**
`NULL = NULL` is unknown, not true, so `NULL` keys never match with `=`. Inner joins drop those rows; outer joins keep them with `NULL` partners. `IS NOT DISTINCT FROM` matches `NULL` with `NULL`.
*How interviewers probe:* "Judy has no department: what does `employees JOIN departments` do with her?"

**5. What happens when you join on a non-unique column (row multiplication)?**
Each left row pairs with every matching right row, so `m` matches on one side and `n` on the other produce `m * n` rows per key. Aggregates (`SUM`, `COUNT(*)`) then inflate.
*How interviewers probe:* "Total payments per order after joining `order_items` and `payments` gives wrong totals. Why, and how do you fix it?" (pre-aggregate each many-side; chapter 7).

### Hard

**1. What are the nested loop, hash and merge join algorithms, and when does the planner pick each?**
Nested loop: for each outer row, probe the inner side (best with a small outer side and an index on the inner side; works for any condition). Hash join: build a hash table from the smaller input, probe with the other (equality joins on large, unsorted data). Merge join: both inputs sorted on the join key and scanned together (large inputs, or presorted via an index, or when the output must be sorted). The planner picks by estimated cost using table statistics, row counts, available indexes and `work_mem`.
*How interviewers probe:* "A query is slow after a data load: what do you check?" (stale statistics, missing index on the inner side, `EXPLAIN ANALYZE` row estimates versus actuals).

**2. What is a `LATERAL` join and when is it needed?**
A `LATERAL` subquery or function in `FROM` can reference columns from tables earlier in the `FROM` list, so it runs once per outer row. Needed for "top N per group" with `ORDER BY ... LIMIT`, for set-returning functions that take row values (`unnest`, `generate_series(1, t.n)`) and for reusing computed values. Use `LEFT JOIN LATERAL ... ON true` to keep outer rows with no result.
*How interviewers probe:* "Latest 2 orders per customer" and the cost with and without an index on `(customer_id, order_date DESC)`.

**3. How would you join to find the most recent related row per parent row?**
Options: `LEFT JOIN LATERAL (... ORDER BY date DESC LIMIT 1) ON true`; `DISTINCT ON (parent) ... ORDER BY parent, date DESC`; join to a `max(date)` subquery (beware ties); or `ROW_NUMBER() OVER (PARTITION BY parent ORDER BY date DESC) = 1` in a subquery. Chapter 13 shows the first three.
*How interviewers probe:* "What about ties?" (add a tiebreaker such as the primary key to the `ORDER BY`).

## 16. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Need | Pattern |
|------|---------|
| Only matching rows | `A JOIN B ON ...` |
| Keep all of A | `A LEFT JOIN B ON ...` |
| Keep all of both | `A FULL JOIN B ON ...` |
| Every combination | `A CROSS JOIN B` |
| Rows of A with no match | `WHERE NOT EXISTS (...)` or `LEFT JOIN ... WHERE b.pk IS NULL` |
| Rows of A with a match, once | `WHERE EXISTS (...)` |
| Compare rows in one table | Self join with aliases |
| Per-row subquery | `JOIN LATERAL (...) ON true` |
| Null-safe equality | `a.x IS NOT DISTINCT FROM b.x` |

**Common mistakes**

- Filtering the optional side of a `LEFT JOIN` in `WHERE`.
- `count(*)` instead of `count(optional.col)` after an outer join.
- Using `NOT IN` against a nullable column.
- Joining two one-to-many tables and then summing.
- Using `<>` instead of `<` for self-join pairs.
- Relying on `NATURAL JOIN`.
- Forgetting that `NULL` keys never match.

**Further reading**

- [Joins between tables (tutorial)](https://www.postgresql.org/docs/current/tutorial-join.html)
- [Joined tables (reference)](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-FROM)
- [LATERAL subqueries](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-LATERAL)
- [Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)
- [Subquery expressions (IN, NOT IN, EXISTS)](https://www.postgresql.org/docs/current/functions-subquery.html)

Next: [05 - Subqueries, CTEs and Set Operations](../05-subqueries-ctes-and-set-operations/tutorial.md)
