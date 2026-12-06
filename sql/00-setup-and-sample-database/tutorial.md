# 00 - Setup and Sample Database: Complete Tutorial

> [!NOTE]
> **Audience:** absolute beginners to SQL, and anyone refreshing the basics before an interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** this chapter installs PostgreSQL, loads the shared practice dataset and teaches the vocabulary used by every later section.
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql`. Reading SQL is not the same as writing it.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with [solutions.sql](solutions.sql).

## Table of contents

- [0. Setup: install and load the data](#0-setup-install-and-load-the-data)
- [1. What is a relational database? (Beginner)](#1-what-is-a-relational-database-beginner)
- [2. Tour of the sample dataset (Beginner)](#2-tour-of-the-sample-dataset-beginner)
- [3. Keys: primary and foreign (Beginner)](#3-keys-primary-and-foreign-beginner)
- [4. Finding your way with psql (Beginner)](#4-finding-your-way-with-psql-beginner)
- [5. Databases, schemas and search_path (Intermediate)](#5-databases-schemas-and-search_path-intermediate)
- [6. How a SELECT is executed (Intermediate)](#6-how-a-select-is-executed-intermediate)
- [7. Solving this section's programming problems](#7-solving-this-sections-programming-problems)
- [8. Interview Q&A](#8-interview-qa)
- [9. Cheat sheet, common mistakes and further reading](#9-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup: install and load the data

The quickest route is Docker. From the folder that contains `schema.sql`:

```bash
docker run --name pg-practice -e POSTGRES_PASSWORD=postgres -p 5432:5432 -d postgres:16
docker cp schema.sql pg-practice:/schema.sql
docker exec -it pg-practice psql -U postgres -f /schema.sql
docker exec -it pg-practice psql -U postgres
```

Prefer a native install? Create a database and load the file:

```bash
psql -U postgres -c "CREATE DATABASE practice;"
psql -U postgres -d practice -f schema.sql
```

> [!TIP]
> `schema.sql` begins with `DROP TABLE IF EXISTS ... CASCADE`, so you can re-run it at any time to reset the data to its original state. Do this whenever an experiment changes rows you want back.

Check that it worked:

```sql
SELECT count(*) AS employees FROM employees;
```

```output
 employees
-----------
        10
(1 row)
```

## 1. What is a relational database? (Beginner)

### 1.1 Analogy: a filing cabinet instead of one giant spreadsheet

Imagine a shop that keeps everything in a single spreadsheet: every row repeats the customer's name, city, product name and price. Change a price and you must fix hundreds of rows; mistype a city and the customer now "lives" in two places.

A relational database is a **filing cabinet with separate drawers**: one drawer for customers, one for products, one for orders. Each card carries a small ID that points to a card in another drawer ("order 3 belongs to customer 2"). Every fact is stored once and referenced everywhere.

| Spreadsheet term | Database term |
|------------------|---------------|
| Sheet | Table |
| Column header | Column (has a fixed data type) |
| Row | Row (a record) |
| "Look it up in the other sheet" | Join through a key |

### 1.2 What SQL is

SQL (Structured Query Language) is the language you use to **describe the result you want**; PostgreSQL decides how to fetch it. This is called a *declarative* language. You write "customers in Chicago", not "loop over every customer and check the city".

SQL statements fall into families:

| Family | Purpose | Examples |
|--------|---------|----------|
| DQL (query) | Read data | `SELECT` |
| DML (manipulation) | Change rows | `INSERT`, `UPDATE`, `DELETE` |
| DDL (definition) | Change structure | `CREATE`, `ALTER`, `DROP` |
| DCL (control) | Permissions | `GRANT`, `REVOKE` |
| TCL (transaction) | Group work | `BEGIN`, `COMMIT`, `ROLLBACK` |

### 1.3 Relational versus document databases

A document database (such as MongoDB) stores self-contained JSON-like documents, often duplicating data inside each one. It is flexible when the shape changes constantly. A relational database enforces a fixed structure and relationships, which gives strong consistency and powerful joins. PostgreSQL even blends both worlds with its `jsonb` type (see section 11).

## 2. Tour of the sample dataset (Beginner)

The practice dataset models a small online shop plus a company's staff. Think of two neighbourhoods:

- **Staff:** `departments` and `employees` (employees have managers, who are also employees).
- **Shop:** `customers` place `orders`; each order has `order_items` pointing at `products`; `payments` record money received.

| Table | Rows | Role |
|-------|------|------|
| `departments` | 4 | Engineering, Sales, HR, Marketing |
| `employees` | 10 | Staff with salary, hire date, optional manager |
| `customers` | 5 | Shoppers and their city |
| `products` | 5 | Items for sale |
| `orders` | 8 | Purchases (`shipped`, `delivered`, `cancelled`) |
| `order_items` | 11 | Lines of each order |
| `payments` | 7 | Payments against orders |

The data contains deliberate edge cases that later sections exploit:

- Judy has no department, and Marketing has no employees (tests outer joins).
- Cara has no email (tests `NULL` handling).
- Eli has never ordered (tests anti-joins).
- Order 4 is cancelled and unpaid; order 5 is shipped.

Your first real query. `SELECT` picks columns, `FROM` names the table:

```sql
SELECT * FROM departments;
```

```output
 dept_id | dept_name
---------+-------------
       1 | Engineering
       2 | Sales
       3 | HR
       4 | Marketing
(4 rows)
```

Ask for specific columns, in the order you want:

```sql
SELECT name, salary FROM employees WHERE emp_id = 1;
```

```output
 name  |  salary
-------+-----------
 Alice | 150000.00
(1 row)
```

**Your turn:** list the `product_name` and `price` of every product.

<details>
<summary>Answer</summary>

```sql
SELECT product_name, price FROM products;
```

</details>

## 3. Keys: primary and foreign (Beginner)

### 3.1 Analogy: passport number and visa stamp

A **primary key** is like a passport number: every person has exactly one, it never repeats and it is never blank. In `schema.sql`, `employees.emp_id` is the primary key, so no two employees share an ID and none can be `NULL`.

A **foreign key** is like a visa stamp that must refer to a real passport. `orders.customer_id` must match an existing `customers.customer_id`, so an order for a nonexistent customer is rejected.

```sql
INSERT INTO orders VALUES (99, 42, '2024-07-01', 'shipped');
```

```output
ERROR:  insert or update on table "orders" violates foreign key constraint "orders_customer_id_fkey"
DETAIL:  Key (customer_id)=(42) is not present in table "customers".
```

### 3.2 Primary key versus UNIQUE

| | Primary key | UNIQUE constraint |
|---|-------------|-------------------|
| Per table | Exactly one | Any number |
| `NULL` allowed | Never | Yes (multiple `NULL`s are allowed) |
| Purpose | Identify the row | Prevent duplicate values |

`departments` has both: `dept_id` is the primary key and `dept_name` is `UNIQUE`.

### 3.3 Self-reference

`employees.manager_id` points back to `employees.emp_id`. Bob's `manager_id` is 1, meaning Alice is his manager. Employees with no manager (Alice, Eve, Heidi, Judy) have `NULL` there.

> [!NOTE]
> A foreign key guarantees **referential integrity**: a child row can never point to a parent that does not exist, and (by default) a parent cannot be deleted while children still reference it.

**Your turn:** which column in `order_items` links a line to its order?

<details>
<summary>Answer</summary>

`order_id`, a foreign key to `orders.order_id`. (`product_id` likewise links to `products`.)

</details>

## 4. Finding your way with psql (Beginner)

`psql` is PostgreSQL's command-line client. Lines starting with a backslash are `psql` commands, not SQL, and need no semicolon.

| Command | Purpose |
|---------|---------|
| `\l` | list databases |
| `\dt` | list tables |
| `\d table_name` | describe a table |
| `\x` | toggle expanded output |
| `\timing` | show query time |
| `\i file.sql` | run a file |
| `\q` | quit |

```sql
\d departments
```

```output
              Table "public.departments"
   Column   |  Type   | Collation | Nullable | Default
------------+---------+-----------+----------+---------
 dept_id    | integer |           | not null |
 dept_name  | text    |           | not null |
Indexes:
    "departments_pkey" PRIMARY KEY, btree (dept_id)
    "departments_dept_name_key" UNIQUE CONSTRAINT, btree (dept_name)
Referenced by:
    TABLE "employees" CONSTRAINT "employees_dept_id_fkey" FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
```

A GUI such as pgAdmin or DBeaver offers the same abilities with buttons and a result grid. `psql` is scriptable, ships with PostgreSQL and is available on every server, so it is worth learning even if you prefer a GUI.

> [!TIP]
> If a statement seems to hang, `psql` is probably waiting for the closing semicolon. Type `;` and press Enter.

## 5. Databases, schemas and search_path (Intermediate)

### 5.1 Analogy: building, floor, shelf

- A **database** is a whole building. Connections happen to one building at a time.
- A **schema** is a floor inside it: a named folder of tables.
- A **table** is a shelf on that floor.

Every database starts with a `public` schema, which is where `schema.sql` creates the tables. The full name of a table is `schema.table`, for example `public.employees`.

### 5.2 search_path

When you write `employees` without a schema, PostgreSQL looks through the schemas listed in `search_path` in order and uses the first match.

```sql
SHOW search_path;
```

```output
   search_path
-----------------
 "$user", public
(1 row)
```

`"$user"` is a schema named after your login (usually nonexistent), so lookups fall through to `public`. To be explicit, qualify the name:

```sql
SELECT count(*) FROM public.employees;
```

Change it for the session with `SET search_path TO analytics, public;`.

## 6. How a SELECT is executed (Intermediate)

You **write** `SELECT` first, but the database **evaluates** it in a different order. Analogy: a restaurant kitchen. First collect ingredients (`FROM`), throw out the unwanted ones (`WHERE`), group them into dishes (`GROUP BY`), keep only dishes that meet a standard (`HAVING`), plate them (`SELECT`), sort the plates (`ORDER BY`) and finally serve only the first few (`LIMIT`).

| Step | Clause | Meaning |
|------|--------|---------|
| 1 | `FROM` / `JOIN` | Build the working rows |
| 2 | `WHERE` | Filter rows |
| 3 | `GROUP BY` | Form groups |
| 4 | `HAVING` | Filter groups |
| 5 | `SELECT` | Compute output columns and aliases |
| 6 | `DISTINCT` | Remove duplicates |
| 7 | `ORDER BY` | Sort |
| 8 | `LIMIT` / `OFFSET` | Trim |

Consequence: a column alias created in `SELECT` does not exist yet in `WHERE`.

```sql
SELECT salary * 12 AS yearly FROM employees WHERE yearly > 1000000;
```

```output
ERROR:  column "yearly" does not exist
LINE 1: SELECT salary * 12 AS yearly FROM employees WHERE yearly > 1...
```

Repeat the expression instead (aliases *are* allowed in `ORDER BY`):

```sql
SELECT name, salary * 12 AS yearly
FROM employees
WHERE salary * 12 > 1000000
ORDER BY yearly DESC;
```

```output
 name  |  yearly
-------+------------
 Alice | 1800000.00
 Bob   | 1440000.00
 Carol | 1440000.00
 Eve   | 1320000.00
 Dave  | 1080000.00
(5 rows)
```

## 7. Solving this section's programming problems

### 1. Verify the sample database loaded correctly by counting rows in every table

**Hints.**
- You need one result row per table, so think `UNION ALL` of seven small `SELECT count(*)` queries.
- Put each table name in as a string literal next to its count.
- Sort the combined result with a single `ORDER BY` at the end.

**Edge cases.** Use `UNION ALL`, not `UNION`. Plain `UNION` removes duplicate rows (and sorts to do so), which is wasted work here. `UNION ALL` is cheaper and states the intent.

<details>
<summary>Reference solution</summary>

```sql
SELECT 'departments' AS table_name, count(*) AS row_count FROM departments
UNION ALL SELECT 'employees',   count(*) FROM employees
UNION ALL SELECT 'customers',   count(*) FROM customers
UNION ALL SELECT 'products',    count(*) FROM products
UNION ALL SELECT 'orders',      count(*) FROM orders
UNION ALL SELECT 'order_items', count(*) FROM order_items
UNION ALL SELECT 'payments',    count(*) FROM payments
ORDER BY table_name;
```

```output
 table_name  | row_count
-------------+-----------
 customers   |         5
 departments |         4
 employees   |        10
 order_items |        11
 orders      |         8
 payments    |         7
 products    |         5
(7 rows)
```

</details>

### 2. List the names and column counts of all tables in the public schema

**Hints.**
- `information_schema.columns` has one row per column of every table.
- Filter on `table_schema = 'public'`, then `GROUP BY table_name` and `count(*)`.

**Edge cases.** Views also appear in `information_schema.columns`. Join to `information_schema.tables` and filter `table_type = 'BASE TABLE'` if you only want real tables.

<details>
<summary>Reference solution</summary>

```sql
SELECT table_name, count(*) AS column_count
FROM information_schema.columns
WHERE table_schema = 'public'
GROUP BY table_name
ORDER BY table_name;
```

```output
 table_name  | column_count
-------------+--------------
 customers   |            5
 departments |            2
 employees   |            6
 order_items |            4
 orders      |            4
 payments    |            4
 products    |            4
(7 rows)
```

</details>

## 8. Interview Q&A

### Conceptual questions

**1. What is the difference between a database, a schema and a table in PostgreSQL?**
A database is an isolated container; you connect to exactly one at a time and cannot join across databases. A schema is a namespace inside a database that groups tables, views and functions (default `public`). A table stores rows. Full name: `database.schema.table` (the database part is implied by the connection).

**2. What is the difference between `psql` and a GUI client such as pgAdmin?**
Both send SQL to the server. `psql` is a scriptable terminal client bundled with PostgreSQL (backslash meta-commands, `\i` for files, works over SSH). GUIs add visual browsing, ER diagrams and result grids but are optional extras.

**3. What is a primary key and how does it differ from a unique constraint?**
A primary key uniquely identifies a row, cannot be `NULL`, and a table has only one. A `UNIQUE` constraint prevents duplicates but allows `NULL`s (several, since `NULL` is not equal to `NULL`) and a table can have many. Both are backed by a unique index.

**4. What is a foreign key and what does it guarantee?**
A column (or columns) referencing the primary or unique key of another table. It guarantees referential integrity: no orphan child rows, and by default a referenced parent row cannot be deleted. `ON DELETE CASCADE`, `SET NULL` and others change that behaviour (section 07).

**5. What does the `search_path` setting do?**
It is the ordered list of schemas PostgreSQL searches when you use an unqualified object name, and where new objects are created (first existing schema). Misconfigured paths cause "relation does not exist" errors; it is also a security concern for functions (section 12).

**6. What is the difference between a relational and a document database?**
Relational: fixed schema, normalised tables, joins, ACID transactions. Document: flexible nested records, data often denormalised, scales out easily, weaker joins. Choose relational when relationships and consistency matter; PostgreSQL's `jsonb` covers semi-structured fields inside a relational design.

**7. What is the order of execution of a SELECT query?**
`FROM`/`JOIN`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `DISTINCT`, `ORDER BY`, `LIMIT`/`OFFSET`. This explains why aliases cannot be used in `WHERE` but can be used in `ORDER BY`.

> [!TIP]
> Interviewers love question 7 as a follow-up: "why does `WHERE count(*) > 1` fail?" Answer: aggregates are computed after `WHERE`; use `HAVING`.

## 9. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Command |
|------|---------|
| Reset the data | `\i schema.sql` |
| List tables | `\dt` |
| Describe table | `\d employees` |
| Show schemas | `\dn` |
| Current search path | `SHOW search_path;` |
| Time a query | `\timing` |

**Common mistakes**

- Forgetting the closing semicolon in `psql`.
- Using an alias from `SELECT` inside `WHERE`.
- Assuming `UNIQUE` columns cannot hold `NULL`.
- Running a native `psql` against the wrong database and wondering why the tables are missing (check with `\conninfo`).

**Further reading**

- [PostgreSQL tutorial: getting started](https://www.postgresql.org/docs/current/tutorial.html)
- [psql reference](https://www.postgresql.org/docs/current/app-psql.html)
- [Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [Schemas and search_path](https://www.postgresql.org/docs/current/ddl-schemas.html)

Next: [01 - SELECT Basics and NULL Handling](../01-select-basics-and-null-handling/tutorial.md)
