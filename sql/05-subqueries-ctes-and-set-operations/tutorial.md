# 05 - Subqueries, CTEs and Set Operations: Complete Tutorial

> [!NOTE]
> **Audience:** learners who can already filter, aggregate and join, and anyone preparing for subquery, CTE and recursion questions in an interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** every example runs on the shared practice dataset (plus two tiny inline tables in one problem).
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql` and compare your result with the `output` block.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md), then compare with chapter 12.

## Table of contents

- [0. Setup](#0-setup)
- [1. Subqueries: a query inside a query (Beginner)](#1-subqueries-a-query-inside-a-query-beginner)
- [2. Table subqueries: IN, ANY and FROM (Beginner)](#2-table-subqueries-in-any-and-from-beginner)
- [3. Common table expressions with WITH (Beginner)](#3-common-table-expressions-with-with-beginner)
- [4. UNION and UNION ALL (Beginner)](#4-union-and-union-all-beginner)
- [5. Correlated subqueries and EXISTS (Intermediate)](#5-correlated-subqueries-and-exists-intermediate)
- [6. IN versus EXISTS versus JOIN, and the NOT IN trap (Intermediate)](#6-in-versus-exists-versus-join-and-the-not-in-trap-intermediate)
- [7. INTERSECT and EXCEPT (Intermediate)](#7-intersect-and-except-intermediate)
- [8. CTE materialization and the optimization fence (Intermediate)](#8-cte-materialization-and-the-optimization-fence-intermediate)
- [9. Recursive CTEs (Advanced)](#9-recursive-ctes-advanced)
- [10. Avoiding infinite loops on cyclic data (Advanced)](#10-avoiding-infinite-loops-on-cyclic-data-advanced)
- [11. Data-modifying CTEs (Advanced)](#11-data-modifying-ctes-advanced)
- [12. Solving this section's programming problems](#12-solving-this-sections-programming-problems)
- [13. Interview Q&A](#13-interview-qa)
- [14. Cheat sheet, common mistakes and further reading](#14-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md): run `schema.sql` in your database and open `psql`.

> [!TIP]
> Re-running `schema.sql` resets every table to its original state. Do it after chapter 11 (which changes data inside a transaction that we roll back) or whenever you want a clean slate.

> [!TIP]
> Run `\pset null NULL` in `psql` first so that `NULL` prints as the word `NULL` instead of an empty cell. The outputs below use it.

Quick check:

```sql
SELECT count(*) AS employees FROM employees;
```

```output
 employees
-----------
        10
(1 row)
```

## 1. Subqueries: a query inside a query (Beginner)

### 1.1 Analogy: asking a colleague before answering the boss

The boss asks "who earns more than average?". You cannot answer until a colleague tells you what "average" is. A **subquery** is that inner question: a complete `SELECT` in parentheses whose answer the outer query uses.

```sql
SELECT avg(salary) AS company_average FROM employees;
```

```output
  company_average
--------------------
 93000.000000000000
(1 row)
```

Instead of copying 93000 by hand, nest the query:

```sql
SELECT name, salary
FROM employees
WHERE salary > (SELECT avg(salary) FROM employees)
ORDER BY salary DESC, name;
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

A subquery can appear in three places:

| Place | Example | What it must return |
|-------|---------|---------------------|
| `WHERE` / `HAVING` | `salary > (SELECT avg(...))` | One value, or a list for `IN` / `ANY` |
| `SELECT` list | `(SELECT count(*) ...) AS n` | Exactly one value (scalar) |
| `FROM` | `FROM (SELECT ...) AS t` | A table (needs an alias) |

### 1.2 Scalar subqueries

A **scalar subquery** returns exactly one row and one column, so it can be used wherever a single value is allowed, even in the `SELECT` list:

```sql
SELECT name,
       salary,
       salary - (SELECT avg(salary) FROM employees) AS diff_from_avg
FROM employees
WHERE dept_id = 3
ORDER BY emp_id;
```

```output
 name  |  salary  |    diff_from_avg
-------+----------+---------------------
 Heidi | 70000.00 | -23000.000000000000
 Ivan  | 60000.00 | -33000.000000000000
(2 rows)
```

If a "scalar" subquery returns more than one row, PostgreSQL raises an error:

```sql
SELECT name FROM employees
WHERE salary = (SELECT salary FROM employees WHERE dept_id = 1);
```

```output
ERROR:  more than one row returned by a subquery used as an expression
```

If it returns zero rows, the value is `NULL` instead (and the comparison is then unknown, so no rows match).

**Common mistake:** using `=` with a subquery that can return several rows. Use `IN`, `ANY`, or aggregate the subquery (`max`, `min`) to guarantee one row.

**Your turn:** list the products priced above the average product price, with `product_name` and `price`, most expensive first.

<details>
<summary>Answer</summary>

```sql
SELECT product_name, price
FROM products
WHERE price > (SELECT avg(price) FROM products)
ORDER BY price DESC;
```

</details>

## 2. Table subqueries: IN, ANY and FROM (Beginner)

### 2.1 Analogy: checking a name against a list

A **table subquery** returns many rows (a list or a whole table). `IN` asks "is my value on that list?".

```sql
SELECT name
FROM customers
WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = 'cancelled');
```

```output
 name
------
 Cara
(1 row)
```

`ANY` and `ALL` compare against every row of the list:

```sql
SELECT name, salary
FROM employees
WHERE salary > ALL (SELECT salary FROM employees WHERE dept_id = 2)
ORDER BY salary DESC;
```

```output
 name  |  salary
-------+-----------
 Alice | 150000.00
 Bob   | 120000.00
 Carol | 120000.00
(3 rows)
```

`> ALL (...)` means "bigger than every Sales salary", so only people above 110000 appear. `= ANY (...)` is the same as `IN`.

### 2.2 A subquery in FROM (a derived table)

A subquery in `FROM` behaves like a temporary table you can filter and join. It must have an alias.

```sql
SELECT d.dept_name, s.avg_salary
FROM (SELECT dept_id, round(avg(salary), 0) AS avg_salary
      FROM employees
      GROUP BY dept_id) AS s
JOIN departments d ON d.dept_id = s.dept_id
ORDER BY s.avg_salary DESC;
```

```output
  dept_name  | avg_salary
-------------+------------
 Engineering |     120000
 Sales       |      90000
 HR          |      65000
(3 rows)
```

Derived tables let you filter on an aggregate result or aggregate twice (average of per-department averages). Chapter 3 shows a more readable way to write this.

**Common mistake:** forgetting the alias on a `FROM` subquery (`ERROR: subquery in FROM must have an alias`).

**Your turn:** show each order's `order_id` and the number of items on it, but only for orders with more than one item, using a derived table.

<details>
<summary>Answer</summary>

```sql
SELECT t.order_id, t.item_count
FROM (SELECT order_id, count(*) AS item_count
      FROM order_items
      GROUP BY order_id) AS t
WHERE t.item_count > 1
ORDER BY t.order_id;
```

</details>

## 3. Common table expressions with WITH (Beginner)

### 3.1 Analogy: naming your scratch calculations

When solving a long maths problem you write intermediate results on a side sheet and give them names ("let A be the total"). A **CTE** (common table expression) names a subquery at the top of the statement so the main query reads top to bottom, like a recipe.

```sql
WITH dept_avg AS (
    SELECT dept_id, avg(salary) AS avg_salary
    FROM employees
    GROUP BY dept_id
)
SELECT e.name, e.salary, round(da.avg_salary, 0) AS dept_average
FROM employees e
JOIN dept_avg da ON da.dept_id = e.dept_id
WHERE e.salary > da.avg_salary
ORDER BY e.emp_id;
```

```output
 name  |  salary   | dept_average
-------+-----------+--------------
 Alice | 150000.00 |       120000
 Eve   | 110000.00 |        90000
 Heidi |  70000.00 |        65000
(3 rows)
```

Why use a CTE:

- **Readability:** break a big query into named steps.
- **Reuse:** refer to the same result several times in one statement.
- **Recursion and data-modifying steps:** only CTEs can do these (chapters 9 and 11).

You can chain several CTEs; later ones may use earlier ones:

```sql
WITH order_totals AS (
    SELECT order_id, sum(amount) AS paid
    FROM payments
    GROUP BY order_id
),
big_orders AS (
    SELECT order_id, paid FROM order_totals WHERE paid >= 600
)
SELECT o.order_id, c.name, b.paid
FROM big_orders b
JOIN orders o ON o.order_id = b.order_id
JOIN customers c ON c.customer_id = o.customer_id
ORDER BY o.order_id;
```

```output
 order_id | name |  paid
----------+------+---------
        1 | Ann  | 1050.00
        3 | Ben  |  600.00
        5 | Ann  | 1000.00
(3 rows)
```

> [!NOTE]
> A CTE exists only for the single statement it belongs to. It is not a table or a view; for something reusable, create a view (section 10).

**Common mistake:** putting a semicolon or a second `WITH` between CTEs. Separate them with commas and use `WITH` once.

**Your turn:** write a CTE `delivered` of delivered orders and count them per customer, showing `customer_id` and `n`, ordered by `customer_id`.

<details>
<summary>Answer</summary>

```sql
WITH delivered AS (
    SELECT * FROM orders WHERE status = 'delivered'
)
SELECT customer_id, count(*) AS n
FROM delivered
GROUP BY customer_id
ORDER BY customer_id;
```

</details>

## 4. UNION and UNION ALL (Beginner)

### 4.1 Analogy: stacking two lists on top of each other

A join puts tables **side by side**; a set operation stacks them **vertically**. Both queries must return the same number of columns with compatible types. Column names come from the first query.

`UNION ALL` just stacks. `UNION` stacks and then removes duplicate rows.

```sql
SELECT city FROM customers
UNION ALL
SELECT city FROM customers
ORDER BY city
LIMIT 4;
```

```output
  city
---------
 Boston
 Boston
 Chicago
 Chicago
(4 rows)
```

Now a realistic use: one list of "people names" from two different tables.

```sql
SELECT name, 'customer' AS kind FROM customers WHERE city = 'Boston'
UNION
SELECT name, 'employee' AS kind FROM employees WHERE dept_id = 3
ORDER BY kind, name;
```

```output
 name  |   kind
-------+----------
 Dan   | customer
 Heidi | employee
 Ivan  | employee
(3 rows)
```

`UNION` versus `UNION ALL` on duplicates:

```sql
SELECT count(*) AS union_rows FROM (
    SELECT city FROM customers
    UNION
    SELECT city FROM customers
) t;
```

```output
 union_rows
------------
          3
(1 row)
```

The same query with `UNION ALL` would return 10 rows. `UNION` has to sort or hash to deduplicate, so use `UNION ALL` unless you really need deduplication.

> [!IMPORTANT]
> `ORDER BY` and `LIMIT` apply to the **whole** combined result and go at the end. To order a single branch, wrap it in parentheses.

**Common mistake:** column count or type mismatch (`each UNION query must have the same number of columns`), and using `UNION` out of habit when `UNION ALL` is faster and correct.

**Your turn:** produce one column `product_name` containing all products plus the extra value `'Gift card'`, sorted alphabetically.

<details>
<summary>Answer</summary>

```sql
SELECT product_name FROM products
UNION ALL
SELECT 'Gift card'
ORDER BY product_name;
```

</details>

## 5. Correlated subqueries and EXISTS (Intermediate)

### 5.1 Analogy: a question that depends on each person

An **uncorrelated** subquery is answered once ("what is the average salary?"). A **correlated** subquery refers to a column of the outer row, so it is conceptually asked again for every outer row ("is this employee paid more than the average of **their own** department?").

```sql
SELECT e.name, e.dept_id, e.salary
FROM employees e
WHERE e.salary > (SELECT avg(x.salary)
                  FROM employees x
                  WHERE x.dept_id = e.dept_id)
ORDER BY e.emp_id;
```

```output
 name  | dept_id |  salary
-------+---------+-----------
 Alice |       1 | 150000.00
 Eve   |       2 | 110000.00
 Heidi |       3 |  70000.00
(3 rows)
```

The inner query uses `e.dept_id` from the outer query, which makes it correlated. (PostgreSQL does not literally re-run it row by row when it can transform the query, but the meaning is the same.)

### 5.2 EXISTS: "is there at least one?"

`EXISTS (subquery)` is true as soon as the subquery returns any row. What it selects does not matter, so people write `SELECT 1`. It is almost always correlated.

```sql
SELECT c.name
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    JOIN products p ON p.product_id = oi.product_id
    WHERE o.customer_id = c.customer_id
      AND p.category = 'Electronics'
)
ORDER BY c.name;
```

```output
 name
------
 Ann
 Ben
 Cara
(3 rows)
```

`EXISTS` stops at the first match, so it never multiplies rows the way a join can. Ann appears once even though she has several qualifying orders, and no `DISTINCT` is needed.

A correlated subquery also works in the `SELECT` list, for example an order count per customer:

```sql
SELECT c.name,
       (SELECT count(*) FROM orders o WHERE o.customer_id = c.customer_id) AS orders
FROM customers c
ORDER BY c.customer_id;
```

```output
 name | orders
------+--------
 Ann  |      3
 Ben  |      2
 Cara |      2
 Dan  |      1
 Eli  |      0
(5 rows)
```

**Common mistake:** forgetting the correlation (`WHERE o.customer_id = c.customer_id`). Then `EXISTS` is true for every row (or none), and the whole query returns everything or nothing.

**Your turn:** list customers who placed at least one `cancelled` order, using `EXISTS`.

<details>
<summary>Answer</summary>

```sql
SELECT c.name
FROM customers c
WHERE EXISTS (SELECT 1 FROM orders o
              WHERE o.customer_id = c.customer_id AND o.status = 'cancelled');
```

Only Cara.

</details>

## 6. IN versus EXISTS versus JOIN, and the NOT IN trap (Intermediate)

### 6.1 Three ways to ask "has this customer ordered?"

```sql
-- 1. IN
SELECT name FROM customers
WHERE customer_id IN (SELECT customer_id FROM orders)
ORDER BY name;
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

```sql
-- 2. EXISTS
SELECT name FROM customers c
WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id)
ORDER BY name;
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

```sql
-- 3. JOIN (needs DISTINCT, otherwise a customer repeats once per order)
SELECT DISTINCT c.name
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
ORDER BY c.name;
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

All three return Ann, Ben, Cara, Dan. How to choose:

| Form | Strengths | Watch out |
|------|-----------|-----------|
| `IN (subquery)` | Reads naturally for simple lists | `NOT IN` and `NULL` (below) |
| `EXISTS` | Null-safe, stops at first match, supports multi-column correlation | Slightly longer to write |
| `JOIN` | Gives you columns from the other table | Duplicates unless you deduplicate; needs `DISTINCT` for membership checks |

The planner usually rewrites `IN` and `EXISTS` into the same semi-join, so performance is often identical. Use `EXPLAIN` to check on your data.

### 6.2 The NOT IN trap

`x NOT IN (1, 2, NULL)` means `x <> 1 AND x <> 2 AND x <> NULL`. The last term is unknown, so the whole expression is never true. One `NULL` in the subquery result empties the output.

```sql
SELECT 1 AS found WHERE 3 NOT IN (1, 2);
```

```output
 found
-------
     1
(1 row)
```

```sql
SELECT 1 AS found WHERE 3 NOT IN (1, 2, NULL);
```

```output
 found
-------
(0 rows)
```

The fixes: `NOT EXISTS`, filter the `NULL` out of the subquery, or use `EXCEPT`.

```sql
SELECT 3 AS id
WHERE NOT EXISTS (SELECT 1 FROM (VALUES (1), (2), (NULL::int)) v(x) WHERE v.x = 3);
```

```output
 id
----
  3
(1 row)
```

> [!WARNING]
> Always prefer `NOT EXISTS` over `NOT IN` when the subquery column is nullable (or might become nullable later). It costs nothing and removes a whole class of silent bugs.

**Common mistake:** assuming `NOT IN` and `NOT EXISTS` are interchangeable. They are only equivalent when the subquery can never return `NULL`.

**Your turn:** which employees are not listed as anyone's manager? First write it with `NOT IN` (predict the result), then fix it.

<details>
<summary>Answer</summary>

```sql
-- returns 0 rows because manager_id contains NULL
SELECT name FROM employees
WHERE emp_id NOT IN (SELECT manager_id FROM employees);

-- correct
SELECT name FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM employees x WHERE x.manager_id = e.emp_id)
ORDER BY e.emp_id;
```

</details>

## 7. INTERSECT and EXCEPT (Intermediate)

### 7.1 Analogy: overlap and "only in the first"

Picture two guest lists. `UNION` is everyone on either list. `INTERSECT` is people on **both** lists. `EXCEPT` is people on the first list but **not** the second (order matters: `A EXCEPT B` is not `B EXCEPT A`).

Customers who ordered in April 2024 and also in May 2024:

```sql
SELECT customer_id FROM orders
WHERE order_date >= '2024-04-01' AND order_date < '2024-05-01'
INTERSECT
SELECT customer_id FROM orders
WHERE order_date >= '2024-05-01' AND order_date < '2024-06-01'
ORDER BY customer_id;
```

```output
 customer_id
-------------
           1
           2
(2 rows)
```

Customers who ordered in May but not in April:

```sql
SELECT customer_id FROM orders
WHERE order_date >= '2024-05-01' AND order_date < '2024-06-01'
EXCEPT
SELECT customer_id FROM orders
WHERE order_date >= '2024-04-01' AND order_date < '2024-05-01';
```

```output
 customer_id
-------------
           3
(1 row)
```

### 7.2 Duplicates and NULLs

- `INTERSECT` and `EXCEPT` remove duplicates by default (like `UNION`).
- `INTERSECT ALL` and `EXCEPT ALL` keep duplicates by counting: if a value appears `m` times in A and `n` times in B, `INTERSECT ALL` returns it `min(m, n)` times and `EXCEPT ALL` returns it `max(m - n, 0)` times.
- Unlike `=`, set operations treat two `NULL`s as **equal** (not distinct), so `NULL` can intersect with `NULL`.

```sql
SELECT x FROM (VALUES (1), (1), (1), (NULL)) a(x)
EXCEPT ALL
SELECT x FROM (VALUES (1), (NULL)) b(x);
```

```output
 x
---
 1
 1
(2 rows)
```

Three 1s minus one 1 leaves two; the `NULL` in A is cancelled by the `NULL` in B.

**Common mistake:** expecting `EXCEPT` to compare only the first column. It compares the whole row, so select exactly the columns you want to compare.

**Your turn:** using `EXCEPT`, list the `customer_id` values of customers who have **no** payments at all (hint: subtract the customers that have a payment, found by joining `orders` and `payments`, from all customers).

<details>
<summary>Answer</summary>

```sql
SELECT customer_id FROM customers
EXCEPT
SELECT o.customer_id FROM orders o JOIN payments p ON p.order_id = o.order_id;
```

Eli has no orders and therefore no payments, so the result is customer 5.

</details>

## 8. CTE materialization and the optimization fence (Intermediate)

### 8.1 Analogy: photocopying the answer versus rewriting the question

**Materialized** means the CTE is computed once and its result stored, like photocopying a finished worksheet and handing out the copy. **Inlined** means the CTE is treated as if you had written its text directly into the main query, so the planner can push filters inside it.

Before PostgreSQL 12, every CTE was always materialized, so it acted as an **optimization fence**: filters from the outer query could not be pushed into it. From PostgreSQL 12 on:

- a CTE that is **non-recursive, side-effect free and referenced once** is inlined automatically;
- a CTE referenced **more than once** is materialized by default;
- you can force either behaviour with `MATERIALIZED` / `NOT MATERIALIZED`.

Referenced once, the CTE is inlined, and the filter `customer_id = 1` reaches the table scan:

```sql
EXPLAIN (COSTS OFF)
WITH d AS (SELECT * FROM orders WHERE status = 'delivered')
SELECT * FROM d WHERE customer_id = 1;
```

```output
                           QUERY PLAN
----------------------------------------------------------------
 Seq Scan on orders
   Filter: ((status = 'delivered'::text) AND (customer_id = 1))
(2 rows)
```

Forcing `MATERIALIZED` brings back the fence (note the separate `CTE Scan`):

```sql
EXPLAIN (COSTS OFF)
WITH d AS MATERIALIZED (SELECT * FROM orders WHERE status = 'delivered')
SELECT * FROM d WHERE customer_id = 1;
```

```output
                   QUERY PLAN
------------------------------------------------
 CTE Scan on d
   Filter: (customer_id = 1)
   CTE d
     ->  Seq Scan on orders
           Filter: (status = 'delivered'::text)
(5 rows)
```

When is `MATERIALIZED` useful? When the CTE is expensive and referenced several times, or when you deliberately want it computed exactly once (for example, it calls a volatile function). When is `NOT MATERIALIZED` useful? When a CTE is referenced more than once but you still want filters pushed down.

> [!NOTE]
> Data-modifying CTEs (chapter 11) and recursive CTEs are never inlined.

**Common mistake:** believing "CTE equals temp table equals always faster". Modern PostgreSQL usually inlines them; measure with `EXPLAIN ANALYZE` before forcing anything.

**Your turn:** what would happen to the plan if you wrote `WITH d AS NOT MATERIALIZED (...)` and used `d` twice? Answer in words.

<details>
<summary>Answer</summary>

Each reference is expanded inline, so the planner can optimise each one independently (pushing filters in), at the cost of possibly evaluating the underlying query twice.

</details>

## 9. Recursive CTEs (Advanced)

### 9.1 Analogy: following the chain of command upward or downward

To find everybody who reports to Alice, first find her direct reports, then their direct reports, and so on until no new people appear. A **recursive CTE** automates exactly that loop.

Structure:

```text
WITH RECURSIVE name AS (
    <anchor query>        -- the starting rows, runs once
    UNION ALL             -- (or UNION to discard duplicates)
    <recursive query>     -- refers to `name`; runs repeatedly on the newest rows
)
SELECT ... FROM name;
```

How it runs:

1. Run the **anchor** once; those rows are the first "working set".
2. Run the **recursive term** using only the rows produced by the previous step.
3. Add its new rows to the result and make them the new working set.
4. **Terminate** when a step produces no rows.

Everyone under Alice (`emp_id = 1`) with their depth:

```sql
WITH RECURSIVE chain AS (
    SELECT emp_id, name, 0 AS depth
    FROM employees
    WHERE emp_id = 1
    UNION ALL
    SELECT e.emp_id, e.name, c.depth + 1
    FROM employees e
    JOIN chain c ON e.manager_id = c.emp_id
)
SELECT name, depth FROM chain ORDER BY depth, name;
```

```output
 name  | depth
-------+-------
 Alice |     0
 Bob   |     1
 Carol |     1
 Dave  |     2
(4 rows)
```

Building a readable path as you go:

```sql
WITH RECURSIVE chain AS (
    SELECT emp_id, name, 0 AS depth, name::text AS path
    FROM employees
    WHERE emp_id = 1
    UNION ALL
    SELECT e.emp_id, e.name, c.depth + 1, c.path || ' > ' || e.name
    FROM employees e
    JOIN chain c ON e.manager_id = c.emp_id
)
SELECT path FROM chain ORDER BY path;
```

```output
        path
--------------------
 Alice
 Alice > Bob
 Alice > Bob > Dave
 Alice > Carol
(4 rows)
```

Other classic uses: bill of materials, category trees, graph traversal, generating number or date series.

```sql
WITH RECURSIVE n(i) AS (
    SELECT 1
    UNION ALL
    SELECT i + 1 FROM n WHERE i < 5
)
SELECT i FROM n;
```

```output
 i
---
 1
 2
 3
 4
 5
(5 rows)
```

The `WHERE i < 5` is the **termination condition**. Without it the loop would never stop.

**Common mistake:** a type mismatch between the anchor and the recursive term. The anchor fixes the column types, so cast it when later rows may differ (for example `name::text` for a path that grows). The recursive term must also reference the CTE exactly once.

**Your turn:** list everyone below Eve (`emp_id = 5`) with their depth, excluding Eve herself.

<details>
<summary>Answer</summary>

```sql
WITH RECURSIVE chain AS (
    SELECT emp_id, name, 0 AS depth FROM employees WHERE emp_id = 5
    UNION ALL
    SELECT e.emp_id, e.name, c.depth + 1
    FROM employees e JOIN chain c ON e.manager_id = c.emp_id
)
SELECT name, depth FROM chain WHERE depth > 0 ORDER BY depth, name;
```

Frank and Grace, both at depth 1.

</details>

## 10. Avoiding infinite loops on cyclic data (Advanced)

### 10.1 Analogy: a roundabout with no exit

If employee 1 reports to 2, 2 to 3 and 3 back to 1, a naive recursive query circles forever. Our `employees` table is a clean tree, so use a small inline graph with a cycle (1 to 2 to 3 back to 1):

Option 1: **use `UNION` instead of `UNION ALL`**. The recursion stops when a step produces only rows already seen.

```sql
WITH RECURSIVE edges(src, dst) AS (
    VALUES (1, 2), (2, 3), (3, 1)
),
walk AS (
    SELECT src, dst FROM edges WHERE src = 1
    UNION
    SELECT e.src, e.dst FROM edges e JOIN walk w ON e.src = w.dst
)
SELECT * FROM walk ORDER BY src;
```

```output
 src | dst
-----+-----
   1 |   2
   2 |   3
   3 |   1
(3 rows)
```

This works when rows are identical on revisits. If you carry a changing column such as `depth`, rows differ every lap and `UNION` no longer saves you.

Option 2: **track the path and refuse to revisit a node**.

```sql
WITH RECURSIVE edges(src, dst) AS (
    VALUES (1, 2), (2, 3), (3, 1)
),
walk AS (
    SELECT src, dst, ARRAY[src] AS visited
    FROM edges WHERE src = 1
    UNION ALL
    SELECT e.src, e.dst, w.visited || e.src
    FROM edges e
    JOIN walk w ON e.src = w.dst
    WHERE e.src <> ALL (w.visited)
)
SELECT src, dst, visited FROM walk ORDER BY array_length(visited, 1);
```

```output
 src | dst | visited
-----+-----+---------
   1 |   2 | {1}
   2 |   3 | {1,2}
   3 |   1 | {1,2,3}
(3 rows)
```

Option 3: the built-in **`CYCLE` clause** (PostgreSQL 14+) adds a flag column and stops following a row once its key has been seen before. The last row below (`is_cycle = t`) is the step that closed the loop:

```sql
WITH RECURSIVE edges(src, dst) AS (
    VALUES (1, 2), (2, 3), (3, 1)
),
walk AS (
    SELECT src, dst FROM edges WHERE src = 1
    UNION ALL
    SELECT e.src, e.dst FROM edges e JOIN walk w ON e.src = w.dst
) CYCLE src SET is_cycle USING path
SELECT src, dst, is_cycle FROM walk;
```

```output
 src | dst | is_cycle
-----+-----+----------
   1 |   2 | f
   2 |   3 | f
   3 |   1 | f
   1 |   2 | t
(4 rows)
```

Option 4: a **depth limit** as a safety net, for example `WHERE depth < 20`.

> [!TIP]
> In production, add a depth cap to every recursive CTE over data you do not fully control. A runaway recursion can eat memory and time until the statement is cancelled.

**Common mistake:** assuming the data is a tree. Bad data (a manager pointing to their own report) turns a harmless query into an infinite loop.

**Your turn:** which option would you choose if you also need the full path of each result row? Explain briefly.

<details>
<summary>Answer</summary>

Option 2 (or option 3 with `USING path`): both record the visited nodes in an array, which doubles as the path.

</details>

## 11. Data-modifying CTEs (Advanced)

### 11.1 Analogy: a conveyor belt that moves items and reports what moved

A data-modifying CTE wraps `INSERT`, `UPDATE` or `DELETE ... RETURNING` inside `WITH`, so the rows it changed can feed the next step in the **same statement**. A typical use is "move rows from one table to another" atomically.

This example runs inside a transaction that we roll back, so your data stays intact:

```sql
BEGIN;

CREATE TABLE payments_archive (LIKE payments);

WITH moved AS (
    DELETE FROM payments
    WHERE payment_date < '2024-04-15'
    RETURNING *
)
INSERT INTO payments_archive
SELECT * FROM moved
RETURNING payment_id, amount;

SELECT (SELECT count(*) FROM payments)         AS left_in_payments,
       (SELECT count(*) FROM payments_archive) AS in_archive;

ROLLBACK;
```

```output
BEGIN
CREATE TABLE
 payment_id | amount
------------+---------
          1 | 1050.00
          3 |  600.00
(2 rows)

INSERT 0 2
 left_in_payments | in_archive
------------------+------------
                5 |          2
(1 row)

ROLLBACK
```

Rules to remember:

- All sub-statements see the **same snapshot**; they cannot see each other's changes to the same table. Use `RETURNING` to pass rows between them.
- A data-modifying CTE always runs to completion, even if the main query never reads it.
- They are never inlined.
- The whole statement is atomic: it succeeds or fails as one unit.

Check that the rollback worked:

```sql
SELECT count(*) AS payments_after_rollback FROM payments;
```

```output
 payments_after_rollback
-------------------------
                       7
(1 row)
```

**Common mistake:** expecting a later CTE to see rows that an earlier CTE inserted into the same table. It does not; only `RETURNING` carries rows forward.

**Your turn:** write (do not run for real) a statement that deletes cancelled orders' items and returns the number deleted. Hint: `DELETE ... RETURNING` inside a CTE, then `SELECT count(*)`.

<details>
<summary>Answer</summary>

```sql
BEGIN;
WITH gone AS (
    DELETE FROM order_items
    WHERE order_id IN (SELECT order_id FROM orders WHERE status = 'cancelled')
    RETURNING item_id
)
SELECT count(*) AS deleted FROM gone;
ROLLBACK;
```

</details>

## 12. Solving this section's programming problems

### 1. Find Employees Who Earn More Than the Company-Wide Average Salary

**Hints.**
- A scalar subquery in `WHERE` returns the average.
- "Strictly more" means `>`, not `>=`.
- Order by `salary DESC, name`.

**Edge cases.** The average (93,000) is not a salary anyone earns exactly, but use `>` anyway. `NULL` salaries would be ignored by `avg`; here `salary` is `NOT NULL`.

<details>
<summary>Reference solution</summary>

```sql
SELECT name, salary
FROM employees
WHERE salary > (SELECT avg(salary) FROM employees)
ORDER BY salary DESC, name;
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

</details>

### 2. Find Customers Who Have Bought at Least One Furniture Product

**Hints.**
- `customers` is the outer query; `EXISTS` holds a correlated subquery joining `orders`, `order_items` and `products`.
- Correlate with `o.customer_id = c.customer_id`.

**Edge cases.** A customer with several furniture orders must appear once: `EXISTS` guarantees that without `DISTINCT`. Cancelled orders still count here because the question does not exclude them.

<details>
<summary>Reference solution</summary>

```sql
SELECT c.name
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    JOIN products p     ON p.product_id = oi.product_id
    WHERE o.customer_id = c.customer_id
      AND p.category = 'Furniture'
)
ORDER BY c.name;
```

```output
 name
------
 Ben
 Dan
(2 rows)
```

</details>

### 3. List Alice and Everyone Who Reports to Her Directly or Indirectly With Their Depth

**Hints.**
- Anchor: Alice (`emp_id = 1`) at depth 0.
- Recursive term: employees whose `manager_id` is in the previous level, depth plus 1.
- Use `WITH RECURSIVE` and `UNION ALL`.

**Edge cases.** The recursion ends on its own because the hierarchy is a tree. If the data could contain a cycle, add a depth limit or the `CYCLE` clause (chapter 10).

<details>
<summary>Reference solution</summary>

```sql
WITH RECURSIVE chain AS (
    SELECT emp_id, name, 0 AS depth
    FROM employees
    WHERE emp_id = 1
    UNION ALL
    SELECT e.emp_id, e.name, c.depth + 1
    FROM employees e
    JOIN chain c ON e.manager_id = c.emp_id
)
SELECT name, depth
FROM chain
ORDER BY depth, name;
```

```output
 name  | depth
-------+-------
 Alice |     0
 Bob   |     1
 Carol |     1
 Dave  |     2
(4 rows)
```

</details>

### 4. Find Customers Who Ordered in May 2024 but Not in April 2024

**Hints.**
- Two queries on `orders`, one per month, joined by `EXCEPT` (May first).
- Use half-open date ranges (`>= first day` and `< first day of next month`) rather than `BETWEEN`.

**Edge cases.** `EXCEPT` removes duplicates, so customer 1 and 2 (who ordered in both months) disappear and customer 3 appears once. Order status is ignored on purpose.

<details>
<summary>Reference solution</summary>

```sql
SELECT customer_id FROM orders
WHERE order_date >= '2024-05-01' AND order_date < '2024-06-01'
EXCEPT
SELECT customer_id FROM orders
WHERE order_date >= '2024-04-01' AND order_date < '2024-05-01';
```

```output
 customer_id
-------------
           3
(1 row)
```

</details>

### 5. Return IDs That Exist in One Table but Not in Another When the Second Table Contains NULL

**Hints.**
- First create the two inline tables from the README.
- The naive `NOT IN` returns nothing because of the `NULL` in `b`.
- Use `NOT EXISTS`, or `EXCEPT`, or filter the `NULL` out of the subquery.

**Edge cases.** The `NULL` in `a` (if any) would not match anything in `b` either; here `a` has no `NULL`.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE a (id INT);
CREATE TABLE b (id INT);
INSERT INTO a VALUES (1), (2), (3);
INSERT INTO b VALUES (1), (NULL);
```

```output
CREATE TABLE
CREATE TABLE
INSERT 0 3
INSERT 0 2
```

The naive version, which is wrong:

```sql
SELECT id FROM a WHERE id NOT IN (SELECT id FROM b) ORDER BY id;
```

```output
 id
----
(0 rows)
```

The correct version:

```sql
SELECT a.id
FROM a
WHERE NOT EXISTS (SELECT 1 FROM b WHERE b.id = a.id)
ORDER BY a.id;
```

```output
 id
----
  2
  3
(2 rows)
```

Two equivalent alternatives:

```sql
SELECT id FROM a EXCEPT SELECT id FROM b ORDER BY id;
```

```output
 id
----
  2
  3
(2 rows)
```

```sql
SELECT id FROM a WHERE id NOT IN (SELECT id FROM b WHERE id IS NOT NULL) ORDER BY id;
```

```output
 id
----
  2
  3
(2 rows)
```

Clean up:

```sql
DROP TABLE a, b;
```

```output
DROP TABLE
```

</details>

### Practice tasks

- **Rewrite problem 2 using `JOIN` and `DISTINCT` and compare plans.**

```sql
SELECT DISTINCT c.name
FROM customers c
JOIN orders o       ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id   = o.order_id
JOIN products p     ON p.product_id  = oi.product_id
WHERE p.category = 'Furniture'
ORDER BY c.name;
```

```output
 name
------
 Ben
 Dan
(2 rows)
```

  Run `EXPLAIN` on both versions: `EXISTS` becomes a semi-join (it stops at the first match), while the `JOIN` version needs a `HashAggregate` or `Unique` step for `DISTINCT`. On tiny tables the plans look similar; on big tables the semi-join avoids building duplicates first.

- **Build the full management path (`Alice > Bob > Dave`).** Chapter 9 already does it: add `path` to the recursive CTE and concatenate with `' > '`.

## 13. Interview Q&A

### Easy

**1. What is a subquery and where can it appear (`SELECT`, `FROM`, `WHERE`)?**
A subquery is a `SELECT` nested in another statement and written in parentheses. It can appear in `WHERE`/`HAVING` (as a value, list or `EXISTS`), in the `SELECT` list (must return one value) and in `FROM` (a derived table that needs an alias). It can also appear in `INSERT`, `UPDATE` and `DELETE`.
*How interviewers probe:* "Write the employees paid above average without hard-coding the number."

**2. What is the difference between a scalar subquery and a table subquery?**
A scalar subquery returns one row and one column and can be used like a value; with more than one row it errors, with none it yields `NULL`. A table subquery returns many rows and/or columns and is used with `IN`, `ANY`, `ALL`, `EXISTS` or in `FROM`.
*How interviewers probe:* "What happens if your `=` subquery returns two rows?"

**3. What is a CTE (`WITH`) and why use one?**
A named, statement-scoped subquery defined before the main query. It improves readability, lets you reuse a result several times, and is required for recursion and data-modifying steps.
*How interviewers probe:* "Is a CTE the same as a view or a temp table?" (No: it lives for one statement only and is not stored.)

**4. What is the difference between `UNION` and `UNION ALL`?**
`UNION ALL` concatenates results; `UNION` also removes duplicate rows, which requires a sort or hash and is slower. Use `UNION ALL` unless duplicates must go.
*How interviewers probe:* "Two queries return 3 rows each and share exactly one identical row; how many rows does each operator give?" (`UNION ALL`: 6; `UNION`: 5, because the shared row appears once.)

### Medium

**1. What is a correlated subquery and how does it differ from an uncorrelated one?**
A correlated subquery references columns from the outer query, so its result depends on the current outer row (conceptually run once per row). An uncorrelated subquery stands alone and is evaluated once. Correlated ones are often rewritten by the planner into joins; very naive forms can be slow.
*How interviewers probe:* "Employees earning above their own department's average" (chapter 5) and "how else could you write it?" (join to a per-department aggregate, or a window function).

**2. Compare `IN`, `EXISTS` and `JOIN` for membership checks.**
All can answer "does a matching row exist?". `IN` is concise; `EXISTS` is null-safe, stops at the first match and handles multi-column correlation; `JOIN` can duplicate rows and needs `DISTINCT`. The planner usually produces the same semi-join for `IN` and `EXISTS`. `NOT IN` is different from `NOT EXISTS` when `NULL` can appear.
*How interviewers probe:* "Which would you use for 'customers with at least one order' and why?"

**3. Why can `NOT IN` return no rows when the subquery contains `NULL`?**
`x NOT IN (a, b, NULL)` expands to `x <> a AND x <> b AND x <> NULL`. The last comparison is unknown, so the conjunction is never true and no row qualifies. Use `NOT EXISTS`, filter `IS NOT NULL` inside the subquery, or use `EXCEPT`.
*How interviewers probe:* they give the `a`/`b` tables (problem 5) and ask for the result of the naive query and the fix.

**4. What do `INTERSECT` and `EXCEPT` do, and how do they treat duplicates?**
`INTERSECT` returns rows present in both inputs; `EXCEPT` returns rows of the first not in the second. Both remove duplicates by default; the `ALL` variants keep them by count (`min(m, n)` for `INTERSECT ALL`, `max(m - n, 0)` for `EXCEPT ALL`). `NULL`s are treated as equal in set operations.
*How interviewers probe:* "Is `EXCEPT` commutative?" (No.)

**5. Are CTEs materialized in PostgreSQL? What do `MATERIALIZED` / `NOT MATERIALIZED` do?**
Since PostgreSQL 12, a side-effect-free, non-recursive CTE referenced once is inlined; one referenced more than once is materialized by default. `MATERIALIZED` forces computing it once and storing the result (a fence); `NOT MATERIALIZED` forces inlining even when referenced several times.
*How interviewers probe:* "A CTE query is slow with a filter outside it: what would you try?" (`NOT MATERIALIZED` or move the filter inside.)

### Hard

**1. How does a recursive CTE work (anchor, recursive term, termination)?**
The anchor runs once and seeds the working set. The recursive term joins the CTE name (the previous step's new rows only) to other data to produce the next rows, which are appended to the result. It stops when an iteration yields no new rows. `UNION ALL` keeps every row; `UNION` also deduplicates.
*How interviewers probe:* "Walk me through the intermediate results for Alice's reports" (iteration 0: Alice; 1: Bob and Carol; 2: Dave; 3: nothing, so stop).

**2. How do you avoid infinite loops in a recursive CTE over cyclic data?**
Use `UNION` (when rows repeat exactly), carry a path array and exclude visited nodes with `<> ALL(path)`, use the PostgreSQL 14+ `CYCLE` clause, and/or cap the depth with `WHERE depth < N`.
*How interviewers probe:* "Your query ran forever in production: how do you find out why and prevent it?" (cyclic data; add a cycle guard and a depth limit; use `statement_timeout`.)

**3. When can a CTE act as an optimization fence, and how did this change in PostgreSQL 12?**
Before 12, every CTE was materialized, so outer predicates were never pushed in and the planner optimised it separately. From 12, simple CTEs referenced once are inlined and optimised with the outer query; the fence now exists only for recursive CTEs, data-modifying CTEs, CTEs referenced more than once, or when `MATERIALIZED` is specified (or the CTE has side effects such as volatile functions).
*How interviewers probe:* "Why did a query get faster after upgrading from 11 to 12?"

**4. What are data-modifying CTEs (`WITH ... INSERT ... RETURNING`)?**
CTEs that contain `INSERT`, `UPDATE` or `DELETE` (with `RETURNING` to expose rows) so one atomic statement can, for example, delete rows from one table and insert them into another. All parts run against the same snapshot and always execute to completion even if unused; they are never inlined.
*How interviewers probe:* "Archive old rows in one statement" (chapter 11) and "what if two CTEs modify the same row?" (the result is unpredictable; avoid it).

## 14. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Need | Pattern |
|------|---------|
| One value from a query | `(SELECT max(x) FROM t)` |
| Is the value in a list? | `x IN (SELECT ...)` |
| Does a related row exist? | `EXISTS (SELECT 1 FROM ... WHERE correlated)` |
| No related row (safe) | `NOT EXISTS (...)` |
| Name a step | `WITH step AS (SELECT ...) SELECT ... FROM step` |
| Stack results, keep duplicates | `... UNION ALL ...` |
| In both / only in first | `INTERSECT` / `EXCEPT` |
| Walk a tree | `WITH RECURSIVE t AS (anchor UNION ALL recursive)` |
| Stop cycles | `UNION`, path array, `CYCLE` clause, depth cap |
| Control inlining | `WITH c AS [NOT] MATERIALIZED (...)` |

**Common mistakes**

- `=` with a subquery that returns several rows.
- Missing alias on a `FROM` subquery.
- `NOT IN` against a nullable column.
- Missing correlation in an `EXISTS` subquery.
- `UNION` where `UNION ALL` would do.
- `ORDER BY` placed inside one branch of a set operation without parentheses.
- Recursive CTE without a termination condition on data that might contain cycles.
- Assuming a CTE is always materialized (true only before PostgreSQL 12).

**Further reading**

- [Subquery expressions](https://www.postgresql.org/docs/current/functions-subquery.html)
- [WITH queries (CTEs, recursive, data-modifying)](https://www.postgresql.org/docs/current/queries-with.html)
- [Combining queries (UNION, INTERSECT, EXCEPT)](https://www.postgresql.org/docs/current/queries-union.html)
- [SELECT reference: the WITH clause](https://www.postgresql.org/docs/current/sql-select.html#SQL-WITH)

Next: [06 - Window Functions](../06-window-functions/tutorial.md)
