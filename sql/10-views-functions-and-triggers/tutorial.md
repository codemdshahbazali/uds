# 10 - Views, Functions and Triggers: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who know basic `SELECT`, joins and `UPDATE`, and anyone preparing for a database interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** every example runs on the shared practice dataset; this chapter teaches views, materialized views, SQL and PL/pgSQL functions, procedures and triggers from scratch.
> Practice questions for this section live in the [README](README.md).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql`. Objects created in one chapter are reused later.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with chapter 10 below.

## Table of contents

- [0. Setup](#0-setup)
- [1. Views: saved queries (Beginner)](#1-views-saved-queries-beginner)
- [2. Updatable views and WITH CHECK OPTION (Intermediate)](#2-updatable-views-and-with-check-option-intermediate)
- [3. Materialized views (Intermediate)](#3-materialized-views-intermediate)
- [4. SQL functions (Beginner)](#4-sql-functions-beginner)
- [5. PL/pgSQL functions (Intermediate)](#5-plpgsql-functions-intermediate)
- [6. Procedures versus functions (Intermediate)](#6-procedures-versus-functions-intermediate)
- [7. Volatility and SECURITY DEFINER (Advanced)](#7-volatility-and-security-definer-advanced)
- [8. Triggers (Intermediate)](#8-triggers-intermediate)
- [9. Inlining, performance and choosing the right tool (Advanced)](#9-inlining-performance-and-choosing-the-right-tool-advanced)
- [10. Solving this section's programming problems](#10-solving-this-sections-programming-problems)
- [11. Interview Q&A](#11-interview-qa)
- [12. Cheat sheet, common mistakes and further reading](#12-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md) (`\i schema.sql`). Re-running `schema.sql` drops and recreates the seven tables and resets all data, which also removes any view that depended on them.

> [!TIP]
> Many examples below change rows. They are wrapped in `BEGIN; ... ROLLBACK;` so your data stays intact. Objects such as views and functions are *not* rolled back by you unless you do it inside the same transaction, so use a practice database.

## 1. Views: saved queries (Beginner)

### 1.1 Analogy: a window onto the warehouse

A view is like a **shop window**: customers look through it and see a curated arrangement, but the goods still live in the warehouse. A view stores no data; it stores a *query*. Each time you select from the view, PostgreSQL substitutes the saved query and runs it against the real tables, so the answer is always current.

Benefits:

- **Reuse:** write a complicated join once, query it by name.
- **Simplicity:** hide join logic from analysts.
- **Security:** expose only some columns or rows (see section 12).
- **Stable interface:** change underlying tables while keeping the view's columns the same.

```sql
CREATE VIEW order_summary AS
SELECT o.order_id, c.name AS customer, o.status,
       sum(oi.quantity * p.price) AS order_value
FROM orders o
JOIN customers   c  ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id   = o.order_id
JOIN products    p  ON p.product_id  = oi.product_id
GROUP BY o.order_id, c.name, o.status;

SELECT * FROM order_summary ORDER BY order_id;
```

```output
CREATE VIEW
 order_id | customer |  status   | order_value
----------+----------+-----------+-------------
        1 | Ann      | delivered |     1050.00
        2 | Ann      | delivered |       50.00
        3 | Ben      | delivered |      600.00
        4 | Cara     | cancelled |       25.00
        5 | Ann      | shipped   |     1000.00
        6 | Ben      | delivered |      125.00
        7 | Dan      | delivered |      150.00
        8 | Cara     | delivered |      100.00
(8 rows)
```

A view behaves like a table in `FROM`, so you can filter and join it:

```sql
SELECT customer, sum(order_value) AS total
FROM order_summary
WHERE status <> 'cancelled'
GROUP BY customer
ORDER BY customer;
```

```output
 customer |  total
----------+---------
 Ann      | 2100.00
 Ben      |  725.00
 Cara     |  100.00
 Dan      |  150.00
(4 rows)
```

Use `CREATE OR REPLACE VIEW` to change a definition. The new query must keep the existing columns (same names, order and types) and may only append new columns at the end. To drop: `DROP VIEW order_summary;`.

> [!WARNING]
> **Common mistake:** `SELECT *` inside a view is expanded when the view is created. Columns added to the table later do not appear.

```sql
CREATE TABLE star_demo (a INT, b INT);
CREATE VIEW star_view AS SELECT * FROM star_demo;
ALTER TABLE star_demo ADD COLUMN c INT;
SELECT * FROM star_view;
DROP TABLE star_demo CASCADE;
```

```output
CREATE TABLE
CREATE VIEW
ALTER TABLE
 a | b
---+---
(0 rows)

NOTICE:  drop cascades to view star_view
DROP TABLE
```

**Your turn:** create a view `expensive_products` listing `product_name` and `price` of products costing 150 or more, then select from it ordered by price.

<details>
<summary>Answer</summary>

```sql
CREATE VIEW expensive_products AS
SELECT product_name, price FROM products WHERE price >= 150;

SELECT * FROM expensive_products ORDER BY price;
```

```output
CREATE VIEW
 product_name |  price
--------------+---------
 Chair        |  150.00
 Desk         |  300.00
 Laptop       | 1000.00
(3 rows)
```

</details>

## 2. Updatable views and WITH CHECK OPTION (Intermediate)

### 2.1 Analogy: a form that writes to the original document

Some windows are **glass doors**: you can reach through and move an item. A *simple* view maps each view row to exactly one row of one base table, so PostgreSQL can translate `INSERT`, `UPDATE` and `DELETE` on the view into the same statements on the table. A view is automatically updatable when it has:

- exactly one table (or another updatable view) in `FROM`;
- no `GROUP BY`, `HAVING`, `DISTINCT`, `LIMIT`, set operations, window functions or aggregates;
- only plain column references (computed columns are read-only, other columns still writable).

```sql
CREATE VIEW open_orders AS
SELECT order_id, customer_id, order_date, status
FROM orders
WHERE status <> 'cancelled';

BEGIN;
UPDATE open_orders SET status = 'delivered' WHERE order_id = 5;
SELECT order_id, status FROM orders WHERE order_id = 5;
ROLLBACK;
```

```output
CREATE VIEW
BEGIN
UPDATE 1
 order_id |  status
----------+-----------
        5 | delivered
(1 row)

ROLLBACK
```

The aggregate view from chapter 1 is not updatable:

```sql
UPDATE order_summary SET status = 'shipped' WHERE order_id = 1;
```

```output
ERROR:  cannot update view "order_summary"
```

### 2.2 WITH CHECK OPTION: stop rows from escaping the view

A view with a `WHERE` clause can accept an `INSERT` of a row it then cannot see. `WITH CHECK OPTION` rejects such writes.

```sql
CREATE VIEW chicago_customers AS
SELECT customer_id, name, city, signup_date
FROM customers
WHERE city = 'Chicago'
WITH CHECK OPTION;

INSERT INTO chicago_customers VALUES (6, 'Fay', 'Denver', '2024-07-01');
```

```output
CREATE VIEW
ERROR:  new row violates check option for view "chicago_customers"
```

Without the check option that insert would succeed and Fay would silently vanish from the view.

> [!WARNING]
> **Common mistake:** assuming every view can be updated. If you need to write through a complex view, use an `INSTEAD OF` trigger (chapter 8) or write to the base tables directly.

**Your turn:** insert `(6, 'Fay', 'Chicago', '2024-07-01')` through `chicago_customers` inside a transaction, count the Chicago customers, then roll back.

<details>
<summary>Answer</summary>

```sql
BEGIN;
INSERT INTO chicago_customers VALUES (6, 'Fay', 'Chicago', '2024-07-01');
SELECT count(*) FROM chicago_customers;
ROLLBACK;
```

```output
BEGIN
INSERT 0 1
 count
-------
     3
(1 row)

ROLLBACK
```

</details>

## 3. Materialized views (Intermediate)

### 3.1 Analogy: a printed price list versus asking the warehouse

A normal view is calling the warehouse every time someone asks the price. A **materialized view** is a *printed price list*: fast to read, but out of date the moment prices change until you print a new one. It stores the query result physically and only changes when you run `REFRESH MATERIALIZED VIEW`.

| | View | Materialized view |
|---|------|-------------------|
| Stores data | No | Yes |
| Always current | Yes | No, only after refresh |
| Can have indexes | No | Yes |
| Read speed | As slow as the query | Like a table |

```sql
CREATE MATERIALIZED VIEW product_sales AS
SELECT p.product_id, p.product_name, sum(oi.quantity) AS units_sold
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
GROUP BY p.product_id, p.product_name;

SELECT * FROM product_sales ORDER BY product_id;
```

```output
SELECT 5
 product_id | product_name | units_sold
------------+--------------+------------
          1 | Laptop       |          2
          2 | Mouse        |          7
          3 | Desk         |          1
          4 | Chair        |          3
          5 | Notebook     |         35
(5 rows)
```

New data does not show up until a refresh. This test runs in a transaction so the data is restored:

```sql
BEGIN;
INSERT INTO order_items VALUES (12, 7, 2, 3);
SELECT units_sold AS mouse_before FROM product_sales WHERE product_id = 2;
REFRESH MATERIALIZED VIEW product_sales;
SELECT units_sold AS mouse_after FROM product_sales WHERE product_id = 2;
ROLLBACK;
```

```output
BEGIN
INSERT 0 1
 mouse_before
--------------
            7
(1 row)

REFRESH MATERIALIZED VIEW
 mouse_after
-------------
          10
(1 row)

ROLLBACK
```

### 3.2 REFRESH and CONCURRENTLY

A plain `REFRESH` takes an `ACCESS EXCLUSIVE` lock: readers wait while the view is rebuilt. `REFRESH MATERIALIZED VIEW CONCURRENTLY` builds the new result on the side and swaps differences in, so readers are not blocked. It requires **at least one unique index** on the materialized view (on plain columns, not expressions, and without a `WHERE`), and the view must already be populated.

```sql
REFRESH MATERIALIZED VIEW CONCURRENTLY product_sales;
```

```output
ERROR:  cannot refresh materialized view "public.product_sales" concurrently
```

```sql
CREATE UNIQUE INDEX product_sales_pk ON product_sales (product_id);
REFRESH MATERIALIZED VIEW CONCURRENTLY product_sales;
```

```output
CREATE INDEX
REFRESH MATERIALIZED VIEW
```

A materialized view created `WITH NO DATA` is unreadable until its first refresh:

```sql
CREATE MATERIALIZED VIEW empty_mv AS SELECT 1 AS x WITH NO DATA;
SELECT * FROM empty_mv;
```

```output
CREATE MATERIALIZED VIEW
ERROR:  materialized view "empty_mv" has not been populated
```

> [!WARNING]
> **Common mistake:** expecting a materialized view to update by itself. PostgreSQL has no automatic refresh; schedule it (cron, `pg_cron`) or trigger it from your application.

**Your turn:** create a materialized view `city_counts(city, customers)` and make it refreshable concurrently.

<details>
<summary>Answer</summary>

```sql
CREATE MATERIALIZED VIEW city_counts AS
SELECT city, count(*) AS customers FROM customers GROUP BY city;

CREATE UNIQUE INDEX city_counts_city ON city_counts (city);
REFRESH MATERIALIZED VIEW CONCURRENTLY city_counts;
SELECT * FROM city_counts ORDER BY city;
```

```output
SELECT 3
CREATE INDEX
REFRESH MATERIALIZED VIEW
   city   | customers
----------+-----------
 Boston   |         1
 Chicago  |         2
 New York |         2
(3 rows)
```

</details>

## 4. SQL functions (Beginner)

### 4.1 Analogy: a recipe card

A function is a **recipe card**: name it, list the ingredients (parameters), describe the result. Anyone can use the card without knowing the steps. A function returns a value (or a set of rows) and is called inside a query. The simplest kind is a `LANGUAGE sql` function whose body is one query.

```sql
CREATE FUNCTION line_total(qty INT, unit_price NUMERIC)
RETURNS NUMERIC
LANGUAGE sql
IMMUTABLE
AS $$ SELECT qty * unit_price $$;

SELECT oi.item_id, p.product_name, line_total(oi.quantity, p.price) AS total
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
WHERE oi.order_id = 1
ORDER BY oi.item_id;
```

```output
CREATE FUNCTION
 item_id | product_name |  total
---------+--------------+---------
       1 | Laptop       | 1000.00
       2 | Mouse        |   50.00
(2 rows)
```

Notes:

- `$$ ... $$` is *dollar quoting*: the body is a string, and dollar quotes avoid escaping single quotes.
- Parameters are referenced by name (or `$1`, `$2`).
- A function with no `RETURNS` row-set returns the result of the **last** statement's first row and first column.

### 4.2 Returning rows and default arguments

`RETURNS TABLE (...)` lets a function behave like a parameterised view. Parameters may have defaults, and you can call with named arguments.

```sql
CREATE FUNCTION orders_by_status(p_status TEXT DEFAULT 'delivered')
RETURNS TABLE (order_id INT, customer_id INT, order_date DATE)
LANGUAGE sql
STABLE
AS $$
    SELECT o.order_id, o.customer_id, o.order_date
    FROM orders o
    WHERE o.status = p_status
    ORDER BY o.order_id
$$;

SELECT * FROM orders_by_status('shipped');
SELECT count(*) AS delivered FROM orders_by_status();
SELECT * FROM orders_by_status(p_status => 'cancelled');
```

```output
CREATE FUNCTION
 order_id | customer_id | order_date
----------+-------------+------------
        5 |           1 | 2024-05-20
(1 row)

 delivered
-----------
         6
(1 row)

 order_id | customer_id | order_date
----------+-------------+------------
        4 |           3 | 2024-05-02
(1 row)
```

> [!WARNING]
> **Common mistake:** naming a parameter the same as a column (for example `status`). Inside the body the column wins in SQL functions, giving confusing results. Prefix parameters with `p_`.

**Your turn:** write `with_tax(price NUMERIC, rate NUMERIC DEFAULT 0.20)` that returns `price * (1 + rate)` and call it for a price of 100 with the default and with a rate of 0.5.

<details>
<summary>Answer</summary>

```sql
CREATE FUNCTION with_tax(price NUMERIC, rate NUMERIC DEFAULT 0.20)
RETURNS NUMERIC LANGUAGE sql IMMUTABLE
AS $$ SELECT price * (1 + rate) $$;

SELECT with_tax(100) AS default_rate, with_tax(100, 0.5) AS high_rate;
```

```output
CREATE FUNCTION
 default_rate | high_rate
--------------+-----------
       120.00 |     150.0
(1 row)
```

</details>

## 5. PL/pgSQL functions (Intermediate)

### 5.1 Analogy: a recipe with decisions

A SQL function is a one-line recipe. **PL/pgSQL** is a recipe with *"if the sauce is thick, add water"*: variables, `IF`, loops, error handling and several statements. Structure:

```text
CREATE FUNCTION name(args) RETURNS type LANGUAGE plpgsql AS $$
DECLARE
    variable type;
BEGIN
    statements;
    RETURN value;
END;
$$;
```

```sql
CREATE FUNCTION customer_tier(p_customer_id INT)
RETURNS TEXT
LANGUAGE plpgsql
STABLE
AS $$
DECLARE
    v_paid NUMERIC;
BEGIN
    SELECT COALESCE(sum(pay.amount), 0) INTO v_paid
    FROM payments pay
    JOIN orders o ON o.order_id = pay.order_id
    WHERE o.customer_id = p_customer_id;

    IF NOT EXISTS (SELECT 1 FROM customers WHERE customer_id = p_customer_id) THEN
        RAISE EXCEPTION 'customer % does not exist', p_customer_id;
    ELSIF v_paid >= 1000 THEN
        RETURN 'gold';
    ELSIF v_paid >= 100 THEN
        RETURN 'silver';
    ELSE
        RETURN 'bronze';
    END IF;
END;
$$;

SELECT customer_id, name, customer_tier(customer_id) AS tier
FROM customers
ORDER BY customer_id;
```

```output
CREATE FUNCTION
 customer_id | name |  tier
-------------+------+--------
           1 | Ann  | gold
           2 | Ben  | silver
           3 | Cara | silver
           4 | Dan  | silver
           5 | Eli  | bronze
(5 rows)
```

`RAISE EXCEPTION` aborts the statement (and the transaction) with your message:

```sql
SELECT customer_tier(99);
```

```output
ERROR:  customer 99 does not exist
```

### 5.2 Loops, NOTICE and exception blocks

```sql
CREATE FUNCTION safe_ratio(a NUMERIC, b NUMERIC)
RETURNS NUMERIC
LANGUAGE plpgsql
IMMUTABLE
AS $$
BEGIN
    RETURN a / b;
EXCEPTION
    WHEN division_by_zero THEN
        RAISE NOTICE 'division by zero, returning NULL';
        RETURN NULL;
END;
$$;

SELECT safe_ratio(10, 4) AS ok, safe_ratio(1, 0) AS bad;
```

```output
CREATE FUNCTION
NOTICE:  division by zero, returning NULL
         ok         | bad
--------------------+-----
 2.5000000000000000 |
(1 row)
```

A `FOR ... IN query LOOP` walks result rows. Here the function builds a text summary:

```sql
CREATE FUNCTION department_roster(p_dept INT)
RETURNS TEXT
LANGUAGE plpgsql
STABLE
AS $$
DECLARE
    r      RECORD;
    result TEXT := '';
BEGIN
    FOR r IN SELECT name FROM employees WHERE dept_id = p_dept ORDER BY name LOOP
        result := result || r.name || ' ';
    END LOOP;
    RETURN trim(result);
END;
$$;

SELECT department_roster(3) AS hr_staff;
```

```output
CREATE FUNCTION
  hr_staff
------------
 Heidi Ivan
(1 row)
```

> [!WARNING]
> **Common mistake:** `SELECT ... INTO var` silently keeps `NULL` when no row matches (and takes the first row when several match). Use `INTO STRICT var` to raise an error for zero or multiple rows.

```sql
DO $$
DECLARE v_name TEXT;
BEGIN
    SELECT name INTO STRICT v_name FROM employees WHERE emp_id = 999;
END;
$$;
```

```output
ERROR:  query returned no rows
```

**Your turn:** write `salary_band(p_salary NUMERIC)` returning `'high'` at 100000 or more, `'mid'` at 70000 or more, otherwise `'low'`. Show the band for every employee with a department of 1.

<details>
<summary>Answer</summary>

```sql
CREATE FUNCTION salary_band(p_salary NUMERIC)
RETURNS TEXT LANGUAGE plpgsql IMMUTABLE
AS $$
BEGIN
    IF p_salary >= 100000 THEN RETURN 'high';
    ELSIF p_salary >= 70000 THEN RETURN 'mid';
    ELSE RETURN 'low';
    END IF;
END;
$$;

SELECT name, salary_band(salary) AS band FROM employees WHERE dept_id = 1 ORDER BY emp_id;
```

```output
CREATE FUNCTION
 name  | band
-------+------
 Alice | high
 Bob   | high
 Carol | high
 Dave  | mid
(4 rows)
```

</details>

## 6. Procedures versus functions (Intermediate)

### 6.1 Analogy: a calculator versus a task assistant

A function is a **calculator**: you use it inside an expression (`SELECT f(x)`) and it hands back a value. A procedure is a **task assistant**: you ask it to do a job with `CALL`, it returns nothing in an expression, and (the key difference) it may **commit or roll back** the transaction while it works.

| | Function | Procedure |
|---|----------|-----------|
| Invoked with | `SELECT f()` or in any expression | `CALL p()` |
| Returns a value | Yes (`RETURNS`) | No (may have `INOUT` params) |
| Transaction control (`COMMIT`/`ROLLBACK`) | No | Yes (when not called inside an explicit transaction) |
| Usable in `WHERE`, `FROM` | Yes | No |

```sql
CREATE PROCEDURE add_product(p_name TEXT, p_category TEXT, p_price NUMERIC)
LANGUAGE sql
AS $$
    INSERT INTO products
    VALUES ((SELECT max(product_id) + 1 FROM products), p_name, p_category, p_price);
$$;

BEGIN;
CALL add_product('Lamp', 'Furniture', 40);
SELECT product_id, product_name FROM products WHERE product_id > 5;
ROLLBACK;
```

```output
CREATE PROCEDURE
BEGIN
CALL
 product_id | product_name
------------+--------------
          6 | Lamp
(1 row)

ROLLBACK
```

Transaction control is the reason procedures exist. This one commits after the first batch, rolls back the second, then keeps the third:

```sql
CREATE TABLE batch_log (n INT);

CREATE PROCEDURE fill_batches()
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO batch_log VALUES (1);
    COMMIT;
    INSERT INTO batch_log VALUES (2);
    ROLLBACK;
    INSERT INTO batch_log VALUES (3);
END;
$$;

CALL fill_batches();
SELECT * FROM batch_log ORDER BY n;
```

```output
CREATE TABLE
CREATE PROCEDURE
CALL
 n
---
 1
 3
(2 rows)
```

Mixing the two keywords fails in both directions:

```sql
CALL line_total(1, 2);
SELECT add_product('x', 'y', 1);
```

```output
ERROR:  line_total(integer, integer) is not a procedure at character 6
ERROR:  add_product(unknown, unknown, integer) is a procedure at character 8
```

> [!WARNING]
> **Common mistake:** calling a procedure that uses `COMMIT` from inside `BEGIN ... COMMIT`. It fails with "invalid transaction termination". Call it as a top-level statement.

**Your turn:** which of the two, a function or a procedure, would you use to process a million rows in batches of 10,000, committing after each batch?

<details>
<summary>Answer</summary>

A procedure. Only procedures can `COMMIT` between batches, which keeps each transaction short and avoids huge locks and WAL spikes.

</details>

## 7. Volatility and SECURITY DEFINER (Advanced)

### 7.1 Analogy: ink, pencil and weather forecast

Every function carries a promise to the planner about how predictable it is.

| Category | Meaning | Analogy | Example |
|----------|---------|---------|---------|
| `IMMUTABLE` | Same arguments always give the same result, forever; no table reads | Multiplication table | `lower(x)`, `line_total` |
| `STABLE` | Same result within one statement; may read the database but not change it | Weather forecast for today | `now()`, a lookup function |
| `VOLATILE` (default) | Can return anything on every call, may change data | Rolling a die | `random()`, `nextval()` |

Why it matters: only `IMMUTABLE` functions may be used in index expressions or constant-folded at plan time; `STABLE` functions can be used in index conditions; `VOLATILE` ones are re-evaluated for every row and block many optimisations.

```sql
SELECT count(DISTINCT now()) AS now_values,
       count(DISTINCT random()) AS random_values
FROM generate_series(1, 5);
```

```output
 now_values | random_values
------------+---------------
          1 |             5
(1 row)
```

The planner enforces the rule for indexes:

```sql
CREATE FUNCTION month_label(d DATE) RETURNS TEXT
LANGUAGE sql STABLE
AS $$ SELECT to_char(d, 'YYYY-MM') $$;

CREATE INDEX orders_month_idx ON orders (month_label(order_date));
```

```output
CREATE FUNCTION
ERROR:  functions in index expression must be marked IMMUTABLE
```

```sql
CREATE FUNCTION month_label_i(d DATE) RETURNS TEXT
LANGUAGE sql IMMUTABLE
AS $$ SELECT to_char(d, 'YYYY-MM') $$;

CREATE INDEX orders_month_idx ON orders (month_label_i(order_date));
DROP INDEX orders_month_idx;
```

```output
CREATE FUNCTION
CREATE INDEX
DROP INDEX
```

> [!WARNING]
> **Common mistake:** labelling a function `IMMUTABLE` to get an index when it really depends on a table or the session time zone. The index then silently returns wrong results after the underlying data changes. (`to_char` on a `DATE` is safe; on `timestamptz` it depends on `TimeZone`.)

### 7.2 SECURITY DEFINER

A normal function runs with the privileges of the **caller** (`SECURITY INVOKER`). A `SECURITY DEFINER` function runs with the privileges of its **owner**, like a hotel concierge who opens the locked storeroom for you and hands back only what you asked for. It is how you expose a controlled slice of data to a role that has no table access.

```sql
CREATE ROLE clerk NOLOGIN;

CREATE FUNCTION customer_paid(p_customer_id INT)
RETURNS NUMERIC
LANGUAGE sql
STABLE
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
    SELECT COALESCE(sum(pay.amount), 0)
    FROM payments pay JOIN orders o ON o.order_id = pay.order_id
    WHERE o.customer_id = p_customer_id
$$;

REVOKE EXECUTE ON FUNCTION customer_paid(INT) FROM PUBLIC;
GRANT  EXECUTE ON FUNCTION customer_paid(INT) TO clerk;

SET ROLE clerk;
SELECT * FROM payments;
SELECT customer_paid(2) AS ben_paid;
RESET ROLE;
```

```output
CREATE ROLE
CREATE FUNCTION
REVOKE
GRANT
SET
ERROR:  permission denied for table payments
 ben_paid
----------
   725.00
(1 row)

RESET
```

Risks and the defences:

- **search_path hijacking:** the function body resolves unqualified names using the caller's `search_path`. A caller could create `pg_temp.payments` or another schema object that shadows a real one and run code as the owner. Always `SET search_path` on the function and schema-qualify.
- **Default `EXECUTE` for `PUBLIC`:** new functions are executable by everyone, so revoke it and grant only to intended roles.
- **Over-privileged owner:** create the function under a low-privilege owner role, not a superuser.
- **SQL injection** in dynamic SQL inside the function runs with the owner's rights.

```sql
DROP OWNED BY clerk;
DROP ROLE clerk;
```

```output
DROP OWNED
DROP ROLE
```

**Your turn:** query `pg_proc` to confirm `line_total` is marked immutable (`i`), `orders_by_status` stable (`s`) and `customer_tier` stable.

<details>
<summary>Answer</summary>

```sql
SELECT proname, provolatile
FROM pg_proc
WHERE proname IN ('line_total', 'orders_by_status', 'customer_tier')
ORDER BY proname;
```

```output
     proname      | provolatile
------------------+-------------
 customer_tier    | s
 line_total       | i
 orders_by_status | s
(3 rows)
```

</details>

## 8. Triggers (Intermediate)

### 8.1 Analogy: a motion-sensor light

A trigger is a **motion-sensor light**: nobody flips a switch; the event (a row inserted, updated or deleted) automatically runs a function. A trigger has two parts: a *trigger function* that returns type `trigger`, and a `CREATE TRIGGER` that attaches it to a table and event.

Choices when creating a trigger:

| Choice | Options | Meaning |
|--------|---------|---------|
| Timing | `BEFORE`, `AFTER`, `INSTEAD OF` | Before the row is written (can change or cancel it), after it is written, or replacing the action on a view |
| Event | `INSERT`, `UPDATE [OF cols]`, `DELETE`, `TRUNCATE` | What fires it |
| Level | `FOR EACH ROW`, `FOR EACH STATEMENT` | Once per affected row, or once per SQL statement (even for zero rows) |
| Filter | `WHEN (condition)` | Skip the call unless the condition is true |

Inside a row trigger function you get special variables: `NEW` (the row being inserted or the new version of an updated row), `OLD` (the row being deleted or the previous version), and `TG_OP`, `TG_TABLE_NAME`, `TG_WHEN`. `OLD` does not exist for `INSERT`; `NEW` does not exist for `DELETE`.

The return value matters in `BEFORE ROW` triggers: return `NEW` to proceed (with your modifications), return `NULL` to silently skip the row. The return value of `AFTER` triggers is ignored.

### 8.2 BEFORE trigger: clean data on the way in

```sql
CREATE FUNCTION normalize_customer() RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
    NEW.email := lower(NEW.email);
    RETURN NEW;
END;
$$;

CREATE TRIGGER customers_normalize
BEFORE INSERT OR UPDATE ON customers
FOR EACH ROW EXECUTE FUNCTION normalize_customer();

BEGIN;
INSERT INTO customers VALUES (6, 'Fay', 'Denver', 'FAY@Example.COM', '2024-07-01');
SELECT customer_id, email FROM customers WHERE customer_id = 6;
ROLLBACK;
```

```output
CREATE FUNCTION
CREATE TRIGGER
BEGIN
INSERT 0 1
 customer_id |      email
-------------+-----------------
           6 | fay@example.com
(1 row)

ROLLBACK
```

### 8.3 BEFORE trigger: reject bad changes

```sql
CREATE FUNCTION forbid_salary_cut() RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
    RAISE EXCEPTION 'salary of employee % may not drop from % to %',
        OLD.emp_id, OLD.salary, NEW.salary;
END;
$$;

CREATE TRIGGER employees_no_cut
BEFORE UPDATE OF salary ON employees
FOR EACH ROW
WHEN (NEW.salary < OLD.salary)
EXECUTE FUNCTION forbid_salary_cut();

UPDATE employees SET salary = salary - 1000 WHERE emp_id = 4;
```

```output
CREATE FUNCTION
CREATE TRIGGER
ERROR:  salary of employee 4 may not drop from 90000.00 to 89000.00
```

The `WHEN` clause means the function is never even called for raises, which is cheaper. Remove it when finished:

```sql
DROP TRIGGER employees_no_cut ON employees;
```

```output
DROP TRIGGER
```

### 8.4 AFTER triggers, statement-level triggers and transition tables

An `AFTER ROW` trigger sees the final row and is the usual place for audit logs (see problem 4). A **statement-level** trigger fires once per statement; with `REFERENCING` it can read all affected rows through *transition tables*.

```sql
CREATE FUNCTION report_raise() RETURNS trigger
LANGUAGE plpgsql
AS $$
DECLARE
    n INT;
BEGIN
    SELECT count(*) INTO n FROM new_rows;
    RAISE NOTICE '% on %: % row(s) changed', TG_OP, TG_TABLE_NAME, n;
    RETURN NULL;
END;
$$;

CREATE TRIGGER employees_stmt
AFTER UPDATE ON employees
REFERENCING NEW TABLE AS new_rows
FOR EACH STATEMENT EXECUTE FUNCTION report_raise();

BEGIN;
UPDATE employees SET salary = salary * 1.1 WHERE dept_id = 1;
UPDATE employees SET salary = salary WHERE dept_id = 99;
ROLLBACK;

DROP TRIGGER employees_stmt ON employees;
```

```output
CREATE FUNCTION
CREATE TRIGGER
BEGIN
NOTICE:  UPDATE on employees: 4 row(s) changed
UPDATE 4
NOTICE:  UPDATE on employees: 0 row(s) changed
UPDATE 0
ROLLBACK
DROP TRIGGER
```

The second `UPDATE` matched no rows, yet the statement trigger still fired (with 0 rows). A row-level trigger would not have run at all.

### 8.5 More facts worth knowing

- Several triggers on the same event run in **alphabetical order by name**.
- `ALTER TABLE t DISABLE TRIGGER name;` and `ENABLE TRIGGER` switch triggers off, useful during bulk loads (this needs table ownership).
- `INSTEAD OF` triggers on views make complex views writable.
- A trigger can fire other triggers; a runaway chain is a classic bug. `pg_trigger_depth()` reports the nesting level.
- `EVENT TRIGGER` fires on DDL such as `CREATE TABLE` (used for audit and guard rails).

> [!WARNING]
> **Common mistake:** forgetting `RETURN NEW` in a `BEFORE ROW` trigger. Returning nothing or `NULL` makes the row disappear without any error.

```sql
CREATE FUNCTION oops() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN RETURN NULL; END; $$;
CREATE TRIGGER customers_oops BEFORE INSERT ON customers FOR EACH ROW EXECUTE FUNCTION oops();

BEGIN;
INSERT INTO customers VALUES (7, 'Gus', 'Austin', NULL, '2024-07-02');
SELECT count(*) AS customers_after_insert FROM customers;
ROLLBACK;

DROP TRIGGER customers_oops ON customers;
```

```output
CREATE FUNCTION
CREATE TRIGGER
BEGIN
INSERT 0 0
 customers_after_insert
------------------------
                      5
(1 row)

ROLLBACK
DROP TRIGGER
```

**Your turn:** replace `customers_normalize` so that it also upper-cases `city`, then insert a customer in a transaction to prove it, and roll back.

<details>
<summary>Answer</summary>

```sql
CREATE OR REPLACE FUNCTION normalize_customer() RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
    NEW.email := lower(NEW.email);
    NEW.city  := upper(NEW.city);
    RETURN NEW;
END;
$$;

BEGIN;
INSERT INTO customers VALUES (6, 'Fay', 'Denver', 'FAY@Example.COM', '2024-07-01');
SELECT name, city, email FROM customers WHERE customer_id = 6;
ROLLBACK;

DROP TRIGGER customers_normalize ON customers;
```

```output
CREATE FUNCTION
BEGIN
INSERT 0 1
 name |  city  |      email
------+--------+-----------------
 Fay  | DENVER | fay@example.com
(1 row)

ROLLBACK
DROP TRIGGER
```

</details>

## 9. Inlining, performance and choosing the right tool (Advanced)

### 9.1 Planner inlining of simple SQL functions

A simple scalar `LANGUAGE sql` function (one `SELECT`, no `VOLATILE`/`SECURITY DEFINER` surprises, not `STRICT`-blocking) is **inlined**: the planner pastes the body into the calling query before optimising, so there is no per-row function call and the optimiser can see through it (use indexes, push down filters). PL/pgSQL functions are always opaque black boxes.

```sql
EXPLAIN (VERBOSE, COSTS OFF)
SELECT line_total(quantity, 3) FROM order_items;
```

```output
                   QUERY PLAN
------------------------------------------------
 Seq Scan on public.order_items
   Output: ((quantity)::numeric * '3'::numeric)
(2 rows)
```

The call disappeared: the output is just `quantity * 3`. Now an equivalent PL/pgSQL function:

```sql
CREATE FUNCTION order_total_pl(p_order_id INT) RETURNS NUMERIC
LANGUAGE plpgsql STABLE
AS $$
BEGIN
    RETURN (SELECT COALESCE(sum(oi.quantity * p.price), 0)
            FROM order_items oi JOIN products p ON p.product_id = oi.product_id
            WHERE oi.order_id = p_order_id);
END;
$$;

EXPLAIN (VERBOSE, COSTS OFF)
SELECT order_id, order_total_pl(order_id) FROM orders;
```

```output
CREATE FUNCTION
                  QUERY PLAN
----------------------------------------------
 Seq Scan on public.orders
   Output: order_id, order_total_pl(order_id)
(2 rows)
```

The function is called once per row, each call running its own query.

### 9.2 Performance risks

- **Per-row function calls:** a function in `SELECT` or `WHERE` over a million rows is a million calls, each with its own query (the N+1 problem inside the database). Prefer a join or aggregate. A volatile function in `WHERE` also prevents index use.
- **Triggers add cost to every write:** a row trigger on a bulk `INSERT` of a million rows runs a million times; heavy logic, extra queries or cascades slow writes, lengthen locks and hurt replication lag.
- **Hidden behaviour:** triggers are invisible to the application, make debugging hard and can cause recursion.
- **Materialized views:** refresh cost grows with data size; `CONCURRENTLY` is slower but non-blocking.
- **Statement-level triggers with transition tables** are much cheaper than row-level triggers for bulk changes.

```sql
SELECT order_id FROM orders WHERE order_total_pl(order_id) > 500 ORDER BY order_id;
```

```output
 order_id
----------
        1
        3
        5
(3 rows)
```

**Your turn:** rewrite the query above without calling the function per row, using one join and `HAVING`.

<details>
<summary>Answer</summary>

```sql
SELECT oi.order_id
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY oi.order_id
HAVING sum(oi.quantity * p.price) > 500
ORDER BY oi.order_id;
```

```output
 order_id
----------
        1
        3
        5
(3 rows)
```

</details>

### 9.3 Trigger, constraint or application logic?

| Need | Best tool | Why |
|------|-----------|-----|
| Value in range, not null, unique, valid reference | Constraint (`CHECK`, `UNIQUE`, `FOREIGN KEY`) | Declarative, optimised, visible in the schema |
| Rule that must hold regardless of which application writes | Trigger or constraint | Enforced centrally in the database |
| Audit log, `updated_at`, derived or denormalised columns | Trigger | Automatic, cannot be forgotten by a client |
| Complex business workflow, external calls, email | Application logic | Easier to test, version, scale and retry |
| Rule spanning several rows or tables | Trigger (or constraint trigger / exclusion constraint) | Plain `CHECK` cannot see other rows |

Rule of thumb: use a constraint if one can express it, a trigger if the rule must be enforced or recorded in the database itself, and application code for everything else.

## 10. Solving this section's programming problems

The solutions below run in order on a fresh copy of the dataset (problems 3 and 4 modify data; re-run `schema.sql` to reset).

### 1. Create a View of Total Paid Amount per Customer

**Hints.**
- Payments belong to orders, and orders belong to customers, so join `customers` to `orders` to `payments`.
- `GROUP BY` the customer and `sum(amount)`.
- An inner join drops customers without payments, which is exactly the expected behaviour for Eli.

**Edge cases.** A `LEFT JOIN` would list Eli with a `NULL` total. Several payments for one order add up; the join does not duplicate them because `payments` is the many side.

<details>
<summary>Reference solution</summary>

```sql
CREATE VIEW customer_paid_totals AS
SELECT c.customer_id, c.name, sum(p.amount) AS total_paid
FROM customers c
JOIN orders   o ON o.customer_id = c.customer_id
JOIN payments p ON p.order_id    = o.order_id
GROUP BY c.customer_id, c.name;

SELECT * FROM customer_paid_totals ORDER BY customer_id;
```

```output
CREATE VIEW
 customer_id | name | total_paid
-------------+------+------------
           1 | Ann  |    2100.00
           2 | Ben  |     725.00
           3 | Cara |     100.00
           4 | Dan  |     150.00
(4 rows)
```

</details>

### 2. Write a SQL Function That Returns the Total Value of an Order

**Hints.**
- Join `order_items` to `products` and compute `sum(quantity * price)` filtered by the parameter.
- Declare `RETURNS NUMERIC`, `LANGUAGE sql`, and make it `STABLE` because it reads tables.
- To call it for two orders, use `VALUES`.

**Edge cases.** For an unknown order `sum` returns `NULL`; wrap with `COALESCE(..., 0)` if you prefer zero. Do not mark the function `IMMUTABLE`, since it reads tables.

<details>
<summary>Reference solution</summary>

```sql
CREATE FUNCTION order_total(p_order_id INT)
RETURNS NUMERIC
LANGUAGE sql
STABLE
AS $$
    SELECT COALESCE(sum(oi.quantity * p.price), 0)
    FROM order_items oi
    JOIN products p ON p.product_id = oi.product_id
    WHERE oi.order_id = p_order_id
$$;

SELECT o AS order_id, order_total(o) AS order_total
FROM (VALUES (3), (6)) AS v(o)
ORDER BY o;
```

```output
CREATE FUNCTION
 order_id | order_total
----------+-------------
        3 |      600.00
        6 |      125.00
(2 rows)
```

</details>

### 3. Show That a Materialized View Stays Stale Until It Is Refreshed

**Hints.**
- `to_char(payment_date, 'YYYY-MM')` produces the month label.
- Create the view, query June, insert, query June again, refresh, query June a third time.
- The row you query in the second step must still show the old number.

**Edge cases.** The view is created with data (the default), otherwise the first select fails. A plain `REFRESH` works without an index; `CONCURRENTLY` would need a unique index on `month`.

<details>
<summary>Reference solution</summary>

```sql
CREATE MATERIALIZED VIEW monthly_revenue AS
SELECT to_char(payment_date, 'YYYY-MM') AS month, sum(amount) AS revenue
FROM payments
GROUP BY 1;

SELECT 'before refresh' AS moment, month, revenue
FROM monthly_revenue WHERE month = '2024-06';

INSERT INTO payments VALUES (8, 7, 10.00, '2024-06-15');

SELECT 'stale, no refresh yet' AS moment, month, revenue
FROM monthly_revenue WHERE month = '2024-06';

REFRESH MATERIALIZED VIEW monthly_revenue;

SELECT 'after refresh' AS moment, month, revenue
FROM monthly_revenue WHERE month = '2024-06';
```

```output
SELECT 3
     moment     |  month  | revenue
----------------+---------+---------
 before refresh | 2024-06 |  250.00
(1 row)

INSERT 0 1
        moment         |  month  | revenue
-----------------------+---------+---------
 stale, no refresh yet | 2024-06 |  250.00
(1 row)

REFRESH MATERIALIZED VIEW
    moment     |  month  | revenue
---------------+---------+---------
 after refresh | 2024-06 |  260.00
(1 row)
```

The first and third rows are the two rows of the README's expected table; the middle result proves the view stayed stale after the insert.

</details>

### 4. Log Every Salary Change With a Trigger

**Hints.**
- Create `salary_audit` first, then a trigger function that inserts `OLD.salary` and `NEW.salary`.
- Use `AFTER UPDATE OF salary ... FOR EACH ROW`.
- `UPDATE OF salary` fires whenever `salary` appears in the `SET` list, even when the value is unchanged; add `WHEN (OLD.salary IS DISTINCT FROM NEW.salary)` to log only real changes.

**Edge cases.** One `UPDATE` touching many employees creates one audit row per employee. Use `IS DISTINCT FROM` rather than `<>` so that changes involving `NULL` are not missed (the `salary` column is `NOT NULL` here, but the habit is valuable).

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE salary_audit (
    emp_id     INT,
    old_salary NUMERIC(10, 2),
    new_salary NUMERIC(10, 2)
);

CREATE FUNCTION log_salary_change() RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO salary_audit VALUES (NEW.emp_id, OLD.salary, NEW.salary);
    RETURN NULL;
END;
$$;

CREATE TRIGGER employees_salary_audit
AFTER UPDATE OF salary ON employees
FOR EACH ROW
WHEN (OLD.salary IS DISTINCT FROM NEW.salary)
EXECUTE FUNCTION log_salary_change();

UPDATE employees SET salary = 95000 WHERE emp_id = 4;

SELECT * FROM salary_audit;
```

```output
CREATE TABLE
CREATE FUNCTION
CREATE TRIGGER
UPDATE 1
 emp_id | old_salary | new_salary
--------+------------+------------
      4 |   90000.00 |   95000.00
(1 row)
```

</details>

### Practice tasks

**Reject payments larger than the order total.** Hints: a `BEFORE INSERT ... FOR EACH ROW` trigger; call `order_total(NEW.order_id)` from problem 2; `RAISE EXCEPTION` when `NEW.amount` is larger.

<details>
<summary>Solution</summary>

```sql
CREATE FUNCTION check_payment_amount() RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
    IF NEW.amount > order_total(NEW.order_id) THEN
        RAISE EXCEPTION 'payment % exceeds order total %', NEW.amount, order_total(NEW.order_id);
    END IF;
    RETURN NEW;
END;
$$;

CREATE TRIGGER payments_check
BEFORE INSERT ON payments
FOR EACH ROW EXECUTE FUNCTION check_payment_amount();

INSERT INTO payments VALUES (9, 3, 999.00, '2024-07-01');
```

```output
CREATE FUNCTION
CREATE TRIGGER
ERROR:  payment 999.00 exceeds order total 600.00
```

```sql
DROP TRIGGER payments_check ON payments;
```

</details>

**Return a table of a customer's orders from PL/pgSQL.** Hints: `RETURNS TABLE (...)` plus `RETURN QUERY`. The output column names are variables inside the body, so qualify table columns with an alias (`o.order_id`) or you will get an "ambiguous" error.

<details>
<summary>Solution</summary>

```sql
CREATE FUNCTION customer_orders(p_customer_id INT)
RETURNS TABLE (order_id INT, order_date DATE, status TEXT)
LANGUAGE plpgsql
STABLE
AS $$
BEGIN
    RETURN QUERY
    SELECT o.order_id, o.order_date, o.status
    FROM orders o
    WHERE o.customer_id = p_customer_id
    ORDER BY o.order_id;
END;
$$;

SELECT * FROM customer_orders(1);
```

```output
CREATE FUNCTION
 order_id | order_date |  status
----------+------------+-----------
        1 | 2024-04-01 | delivered
        2 | 2024-04-15 | delivered
        5 | 2024-05-20 | shipped
(3 rows)
```

</details>

## 11. Interview Q&A

### Easy

**1. What is a view and what are its benefits?**
A view is a named, stored `SELECT`; it holds no data and runs its query each time it is read. Benefits: reuse of complex queries, simpler interfaces, column/row-level exposure for security, and a stable layer over changing tables. *Probe:* "Does a view make a query faster?" No; it is expanded like a macro, so the cost is that of the underlying query.

**2. What is the difference between a view and a materialized view?**
A view stores only the query and is always current; a materialized view stores the result on disk, is fast to read, can be indexed, but is stale until `REFRESH MATERIALIZED VIEW`. *Probe:* when to choose each (expensive aggregates read often and tolerant of staleness favour materialized views).

**3. What is a function and how does it differ from a procedure?**
A function returns a value or row set and is used inside queries (`SELECT f()`); a procedure is run with `CALL`, returns no value in an expression and, unlike functions, can `COMMIT`/`ROLLBACK` inside its body. Procedures arrived in PostgreSQL 11. *Probe:* "Can a function commit?" No.

**4. What is a trigger?**
Code (a trigger function) that PostgreSQL runs automatically when `INSERT`, `UPDATE`, `DELETE` or `TRUNCATE` happens on a table or view, before, after or instead of the event, per row or per statement. *Probe:* name a legitimate use (audit log, `updated_at`) and a bad one (long business workflow).

### Medium

**1. Can you update data through a view? What makes a view updatable?**
Yes, if the view is simple: one base table or updatable view in `FROM`, no `DISTINCT`, `GROUP BY`, `HAVING`, `LIMIT`, set operations, aggregates or window functions in the top level. Writes translate to the base table. `WITH CHECK OPTION` stops rows leaving the view. Non-updatable views can be made writable with `INSTEAD OF` triggers or rules. *Probe:* "Which columns can you update?" Plain columns, not computed ones.

**2. How do you refresh a materialized view and what does `CONCURRENTLY` require?**
`REFRESH MATERIALIZED VIEW name;` rebuilds it under an `ACCESS EXCLUSIVE` lock. With `CONCURRENTLY` readers keep reading the old data while changes are merged in, but the view must already be populated and have at least one unique index on plain columns covering all rows. *Probe:* trade-off: slower and more I/O, but no blocking.

**3. What are `BEFORE` and `AFTER` triggers, and row-level vs statement-level triggers?**
`BEFORE` runs before the row is written and may modify (`NEW`) or skip it (return `NULL`); `AFTER` sees committed-to-statement results and is used for logging and propagation. Row-level triggers fire once per affected row; statement-level triggers fire once per statement, even with zero rows, and can use transition tables. *Probe:* which can cancel the operation? `BEFORE` (return `NULL` or raise).

**4. What are `OLD` and `NEW` in a trigger function?**
Record variables holding the row before and after the change. `INSERT`: only `NEW`; `DELETE`: only `OLD`; `UPDATE`: both. Not available in statement-level triggers (use transition tables). *Probe:* what to return from a `BEFORE DELETE` trigger to allow the delete (`OLD`).

**5. What do `IMMUTABLE`, `STABLE` and `VOLATILE` mean for a function?**
They describe predictability: `IMMUTABLE` always the same output for the same input; `STABLE` constant within a statement and may read data; `VOLATILE` may differ per call or have side effects (default). They drive optimisation: index expressions need `IMMUTABLE`, `STABLE` functions can drive index scans, `VOLATILE` ones are re-run per row. *Probe:* classify `now()` (stable), `random()` (volatile), `lower()` (immutable).

### Hard

**1. What is `SECURITY DEFINER` and what risks does it carry?**
The function runs with its owner's privileges instead of the caller's, enabling controlled access to data the caller cannot read. Risks: `search_path` hijacking (fix with `SET search_path = ..., pg_temp` and schema-qualified names), the default `EXECUTE` grant to `PUBLIC` (revoke it), an over-privileged (superuser) owner, and injection in dynamic SQL. *Probe:* "Write a safe definition".

**2. What are the performance risks of triggers and of functions called per row?**
Triggers add work to every write, can cascade, hold locks longer and hurt bulk loads; per-row functions mean one call (and possibly one query) per row, hiding N+1 patterns, blocking index use when `VOLATILE`, and PL/pgSQL functions are opaque to the planner (row estimates default to 1000 or the function's `ROWS`). Mitigate with set-based SQL, statement-level triggers, `WHEN` clauses and correct volatility. *Probe:* how would you find them? `EXPLAIN ANALYZE` shows trigger time at the bottom; `pg_stat_user_functions` with `track_functions`.

**3. When would you choose a trigger over application logic or a constraint?**
Use a constraint whenever it can express the rule. Use a trigger when the rule must be enforced no matter which client writes (several apps, manual fixes), needs old and new values (audit), maintains derived data (`updated_at`, counters, search vectors) or spans rows. Keep it in the application for complex workflows, external calls and logic that needs unit testing. *Probe:* downsides of triggers (hidden, order-dependent, cost).

**4. How does the planner inline simple SQL functions?**
For a scalar `LANGUAGE sql` function consisting of a single `SELECT` expression (not `SECURITY DEFINER`, no `SET` clauses, not volatile-with-side-effects, arguments evaluated safely), the planner substitutes the body into the calling query before planning, so statistics and indexes apply and there is no call overhead. Set-returning SQL functions can also be inlined into `FROM`. `PL/pgSQL` functions are never inlined. `EXPLAIN VERBOSE` shows whether the call disappeared. *Probe:* name a property that blocks inlining (`SECURITY DEFINER`, a `SET` clause, `VOLATILE` in some cases, multiple statements).

## 12. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Command |
|------|---------|
| Create or change a view | `CREATE [OR REPLACE] VIEW v AS SELECT ...;` |
| Forbid escaping rows | `... WITH CHECK OPTION` |
| Materialized view | `CREATE MATERIALIZED VIEW m AS ...;` |
| Refresh | `REFRESH MATERIALIZED VIEW [CONCURRENTLY] m;` (needs unique index) |
| SQL function | `CREATE FUNCTION f(a INT) RETURNS INT LANGUAGE sql IMMUTABLE AS $$ SELECT a $$;` |
| PL/pgSQL | `LANGUAGE plpgsql AS $$ BEGIN ... END; $$;` |
| Procedure | `CREATE PROCEDURE p() ...; CALL p();` |
| Trigger | `CREATE TRIGGER t AFTER UPDATE OF col ON tbl FOR EACH ROW WHEN (...) EXECUTE FUNCTION fn();` |
| Safe definer | `SECURITY DEFINER SET search_path = public, pg_temp` |
| List functions / triggers | `\df`, `\d table` |

**Common mistakes**

- Using `SELECT *` in a view definition and expecting new columns to appear.
- Expecting a materialized view to refresh itself, or using `CONCURRENTLY` without a unique index.
- Forgetting `RETURN NEW` in a `BEFORE ROW` trigger.
- Naming parameters or output columns like table columns (ambiguity errors, wrong results).
- Marking functions `IMMUTABLE` when they read tables or depend on time zone.
- `SECURITY DEFINER` without a fixed `search_path` and without revoking `EXECUTE` from `PUBLIC`.
- Calling `COMMIT` in a procedure that was invoked inside an explicit transaction.
- Putting heavy business logic in triggers.

**Further reading**

- [CREATE VIEW](https://www.postgresql.org/docs/current/sql-createview.html)
- [Materialized views and REFRESH](https://www.postgresql.org/docs/current/sql-refreshmaterializedview.html)
- [User-defined functions](https://www.postgresql.org/docs/current/xfunc.html)
- [PL/pgSQL](https://www.postgresql.org/docs/current/plpgsql.html)
- [Function volatility categories](https://www.postgresql.org/docs/current/xfunc-volatility.html)
- [Triggers](https://www.postgresql.org/docs/current/triggers.html)
- [CREATE TRIGGER](https://www.postgresql.org/docs/current/sql-createtrigger.html)
- [CREATE PROCEDURE](https://www.postgresql.org/docs/current/sql-createprocedure.html)

Next: [11 - PostgreSQL-Specific Features](../11-postgres-specific-features/tutorial.md)
