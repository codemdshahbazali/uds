# 07 - DDL, Constraints and Data Types: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who can already write a `SELECT`, and anyone preparing for the "design a table" part of an interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** every example runs on the shared dataset (or on small throwaway tables created in this tutorial).
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql`, in order. Several chapters create small scratch tables that later chapters reuse.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with chapter 15.

## Table of contents

- [0. Setup](#0-setup)
- [1. The families of SQL and CREATE TABLE (Beginner)](#1-the-families-of-sql-and-create-table-beginner)
- [2. Choosing data types: text, numbers, dates (Beginner)](#2-choosing-data-types-text-numbers-dates-beginner)
- [3. NOT NULL and DEFAULT (Beginner)](#3-not-null-and-default-beginner)
- [4. PRIMARY KEY and UNIQUE (Beginner)](#4-primary-key-and-unique-beginner)
- [5. CHECK constraints (Beginner)](#5-check-constraints-beginner)
- [6. FOREIGN KEY and ON DELETE actions (Intermediate)](#6-foreign-key-and-on-delete-actions-intermediate)
- [7. Identity columns and SERIAL (Intermediate)](#7-identity-columns-and-serial-intermediate)
- [8. ALTER TABLE (Intermediate)](#8-alter-table-intermediate)
- [9. DELETE, TRUNCATE and DROP (Intermediate)](#9-delete-truncate-and-drop-intermediate)
- [10. Money and time: NUMERIC, floats and TIMESTAMPTZ (Intermediate)](#10-money-and-time-numeric-floats-and-timestamptz-intermediate)
- [11. Transactional DDL (Advanced)](#11-transactional-ddl-advanced)
- [12. Deferrable constraints (Advanced)](#12-deferrable-constraints-advanced)
- [13. Generated columns, domains and EXCLUDE (Advanced)](#13-generated-columns-domains-and-exclude-advanced)
- [14. ALTER TABLE locks and safe migrations (Advanced)](#14-alter-table-locks-and-safe-migrations-advanced)
- [15. Solving this section's programming problems](#15-solving-this-sections-programming-problems)
- [16. Interview Q&A](#16-interview-qa)
- [17. Cheat sheet, common mistakes and further reading](#17-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md) (`\i schema.sql`). This tutorial creates a few scratch tables (`gadgets`, `members`, ...) and a few changes to the shared tables are wrapped in `BEGIN; ... ROLLBACK;` so the dataset stays intact.

> [!TIP]
> Re-running `schema.sql` resets the shared tables but does not drop scratch tables you created. To start completely fresh, run `DROP SCHEMA public CASCADE; CREATE SCHEMA public;` and then load `schema.sql` again.

## 1. The families of SQL and CREATE TABLE (Beginner)

### 1.1 Analogy: building a house versus living in it

Think of a database as a house. **DDL** (Data Definition Language) is the architect and builder: it creates rooms, walls and doors (`CREATE`, `ALTER`, `DROP`). **DML** (Data Manipulation Language) is the resident moving furniture in and out (`INSERT`, `UPDATE`, `DELETE`). **DQL** (Data Query Language) is a visitor looking around (`SELECT`). **DCL** (Data Control Language) is the key-holder deciding who may enter which room (`GRANT`, `REVOKE`).

| Family | Purpose | Examples |
|--------|---------|----------|
| DDL | Define or change structure | `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`, `TRUNCATE` |
| DML | Change rows | `INSERT`, `UPDATE`, `DELETE`, `MERGE` |
| DQL | Read rows | `SELECT` |
| DCL | Permissions | `GRANT`, `REVOKE` |

(Some authors fold `SELECT` into DML, and `TRUNCATE` is sometimes called DML-like because it empties rows; PostgreSQL treats it as DDL-ish. Know the common textbook split above.)

### 1.2 Your first CREATE TABLE

A table definition is a list of columns, each with a name, a type and optional constraints. Constraints are rules the database enforces for you, so bad data never gets in.

```sql
CREATE TABLE gadgets (
    gadget_id INT PRIMARY KEY,
    name      TEXT NOT NULL,
    price     NUMERIC(8, 2)
);
INSERT INTO gadgets VALUES (1, 'Torch', 9.50);
SELECT * FROM gadgets;
```

```output
CREATE TABLE
INSERT 0 1
 gadget_id | name  | price
-----------+-------+-------
         1 | Torch |  9.50
(1 row)
```

Look at the structure with `\d`:

```sql
\d gadgets
```

```output
                  Table "public.gadgets"
  Column   |     Type     | Collation | Nullable | Default
-----------+--------------+-----------+----------+---------
 gadget_id | integer      |           | not null |
 name      | text         |           | not null |
 price     | numeric(8,2) |           |          |
Indexes:
    "gadgets_pkey" PRIMARY KEY, btree (gadget_id)
```

> [!NOTE]
> PostgreSQL named the primary key index `gadgets_pkey` for you. Auto-generated names follow the pattern `table_column_suffix` (`_pkey`, `_key`, `_check`, `_fkey`). You will see them in error messages.

**Common mistake:** forgetting that `CREATE TABLE` fails if the table already exists. Use `CREATE TABLE IF NOT EXISTS` in scripts you may re-run (it silently skips, even if the existing definition differs).

**Your turn:** create a table `notes(note_id INT PRIMARY KEY, body TEXT NOT NULL)` and insert one row.

<details>
<summary>Answer</summary>

```sql
CREATE TABLE notes (
    note_id INT PRIMARY KEY,
    body    TEXT NOT NULL
);
INSERT INTO notes VALUES (1, 'buy milk');
SELECT * FROM notes;
```

```output
CREATE TABLE
INSERT 0 1
 note_id |   body
---------+----------
       1 | buy milk
(1 row)
```

</details>

## 2. Choosing data types: text, numbers, dates (Beginner)

### 2.1 Analogy: choosing the right container

You would not store soup in a paper bag or screws in a bucket of water. A column type is the container: it decides what can go in, how much space it takes and which operations make sense (you can add numbers but not names).

| Need | Use | Notes |
|------|-----|-------|
| Whole numbers | `SMALLINT`, `INTEGER`, `BIGINT` | 2, 4, 8 bytes. Use `BIGINT` for ids that may exceed 2.1 billion |
| Exact decimals (money) | `NUMERIC(p, s)` | `NUMERIC(10,2)` = 10 digits total, 2 after the point |
| Approximate decimals | `REAL`, `DOUBLE PRECISION` | Fast but inexact; for measurements, not money |
| Text | `TEXT`, `VARCHAR(n)`, `CHAR(n)` | See below |
| True/false | `BOOLEAN` | `true`, `false`, `NULL` |
| Calendar date | `DATE` | No time of day |
| Moment in time | `TIMESTAMPTZ` | See chapter 10 |
| Semi-structured | `JSONB` | Section 11 |

### 2.2 CHAR vs VARCHAR vs TEXT

- `CHAR(n)` pads values with spaces to exactly `n` characters. Rarely a good idea.
- `VARCHAR(n)` stores up to `n` characters and rejects longer values.
- `TEXT` stores any length. In PostgreSQL there is **no performance difference** between the three; `CHAR(n)` is actually slightly slower because of padding.

```sql
CREATE TABLE codes (
    fixed   CHAR(5),
    limited VARCHAR(5),
    free    TEXT
);
INSERT INTO codes VALUES ('ab', 'ab', 'ab');
SELECT length(fixed) AS char_len, octet_length(fixed) AS char_bytes,
       length(limited) AS varchar_len, length(free) AS text_len
FROM codes;
```

```output
CREATE TABLE
INSERT 0 1
 char_len | char_bytes | varchar_len | text_len
----------+------------+-------------+----------
        2 |          5 |           2 |        2
(1 row)
```

`CHAR(5)` reports length 2 because trailing padding is ignored by `length`, but it is stored with 5 bytes. Now try to overflow `VARCHAR(5)`:

```sql
INSERT INTO codes (limited) VALUES ('abcdefgh');
```

```output
ERROR:  value too long for type character varying(5)
```

**Rule of thumb:** use `TEXT`; add `VARCHAR(n)` only when the length limit is a real business rule (and prefer a `CHECK` for anything more complex).

**Common mistake:** choosing `VARCHAR(255)` out of MySQL habit. It adds a pointless limit and no speed.

**Your turn:** which type would you pick for a country code like `'US'` that is always exactly two letters, and how would you enforce it?

<details>
<summary>Answer</summary>

`TEXT` (or `CHAR(2)`) plus a check that enforces the rule:

```sql
CREATE TABLE countries (
    code TEXT PRIMARY KEY CHECK (length(code) = 2),
    name TEXT NOT NULL
);
INSERT INTO countries VALUES ('US', 'United States');
INSERT INTO countries VALUES ('USA', 'Oops');
```

```output
CREATE TABLE
INSERT 0 1
ERROR:  new row for relation "countries" violates check constraint "countries_code_check"
DETAIL:  Failing row contains (USA, Oops).
```

</details>

## 3. NOT NULL and DEFAULT (Beginner)

### 3.1 Analogy: a form with required fields

On a paper form, some boxes are marked "required" and some come pre-filled ("Country: USA"). `NOT NULL` is the red asterisk; `DEFAULT` is the pre-filled value used when you leave the box out.

```sql
CREATE TABLE members (
    member_id INT PRIMARY KEY,
    name      TEXT NOT NULL,
    tier      TEXT NOT NULL DEFAULT 'basic',
    joined    DATE NOT NULL DEFAULT CURRENT_DATE
);
INSERT INTO members (member_id, name) VALUES (1, 'Mia');
SELECT member_id, name, tier, joined = CURRENT_DATE AS joined_today FROM members;
```

```output
CREATE TABLE
INSERT 0 1
 member_id | name | tier  | joined_today
-----------+------+-------+--------------
         1 | Mia  | basic | t
(1 row)
```

`NOT NULL` stops explicit `NULL`s and also omitted columns that have no default:

```sql
INSERT INTO members (member_id, name) VALUES (2, NULL);
```

```output
ERROR:  null value in column "name" of relation "members" violates not-null constraint
DETAIL:  Failing row contains (2, null, basic, 2026-12-06).
```

You can ask for the default explicitly with the `DEFAULT` keyword, which is handy in `UPDATE`:

```sql
UPDATE members SET tier = DEFAULT WHERE member_id = 1;
```

```output
UPDATE 1
```

**Common mistake:** assuming an empty string `''` counts as missing. It is a real value and passes `NOT NULL`. Add `CHECK (name <> '')` if empty text is invalid.

**Your turn:** add a row to `members` with an explicit `tier` of `'gold'`, leaving `joined` to its default.

<details>
<summary>Answer</summary>

```sql
INSERT INTO members (member_id, name, tier) VALUES (2, 'Noah', 'gold');
SELECT member_id, name, tier FROM members ORDER BY member_id;
```

```output
INSERT 0 1
 member_id | name | tier
-----------+------+-------
         1 | Mia  | basic
         2 | Noah | gold
(2 rows)
```

</details>

## 4. PRIMARY KEY and UNIQUE (Beginner)

### 4.1 Analogy: passport numbers

Every passport has a number no one else shares; that is a **primary key**. A **unique constraint** is like "each email address may be used by only one account": a rule against duplicates that is not necessarily *the* identifier.

| | PRIMARY KEY | UNIQUE |
|---|---|---|
| Duplicates allowed | No | No |
| `NULL` allowed | No | Yes |
| Per table | Exactly one | Many |
| Backed by | Unique index | Unique index |

```sql
CREATE TABLE accounts_demo (
    acct_id INT PRIMARY KEY,
    email   TEXT UNIQUE
);
INSERT INTO accounts_demo VALUES (1, 'a@example.com');
INSERT INTO accounts_demo VALUES (2, 'a@example.com');
```

```output
CREATE TABLE
INSERT 0 1
ERROR:  duplicate key value violates unique constraint "accounts_demo_email_key"
DETAIL:  Key (email)=(a@example.com) already exists.
```

### 4.2 UNIQUE and NULL

`NULL` means "unknown", and two unknowns are not known to be equal. So a unique column accepts **any number of `NULL`s** by default:

```sql
INSERT INTO accounts_demo VALUES (3, NULL), (4, NULL);
SELECT * FROM accounts_demo ORDER BY acct_id;
```

```output
INSERT 0 2
 acct_id |     email
---------+---------------
       1 | a@example.com
       3 |
       4 |
(3 rows)
```

PostgreSQL 15 added `UNIQUE NULLS NOT DISTINCT` if you want at most one `NULL`:

```sql
CREATE TABLE one_null_demo (
    code TEXT UNIQUE NULLS NOT DISTINCT
);
INSERT INTO one_null_demo VALUES (NULL);
INSERT INTO one_null_demo VALUES (NULL);
```

```output
CREATE TABLE
INSERT 0 1
ERROR:  duplicate key value violates unique constraint "one_null_demo_code_key"
DETAIL:  Key (code)=(null) already exists.
```

### 4.3 Composite keys

A key can span several columns; the *combination* must be unique. `order_items` could use `(order_id, product_id)` if each product appeared once per order:

```sql
CREATE TABLE enrolments (
    student_id INT,
    course_id  INT,
    PRIMARY KEY (student_id, course_id)
);
INSERT INTO enrolments VALUES (1, 10), (1, 11), (2, 10);
INSERT INTO enrolments VALUES (1, 10);
```

```output
CREATE TABLE
INSERT 0 3
ERROR:  duplicate key value violates unique constraint "enrolments_pkey"
DETAIL:  Key (student_id, course_id)=(1, 10) already exists.
```

**Common mistake:** putting two separate `UNIQUE` constraints on two columns when you meant one composite one. `UNIQUE (a)` and `UNIQUE (b)` forbid repeats of each column individually; `UNIQUE (a, b)` only forbids repeated pairs.

**Your turn:** make `gadgets.name` unique using `ALTER TABLE` and name the constraint `gadgets_name_uniq`.

<details>
<summary>Answer</summary>

```sql
ALTER TABLE gadgets ADD CONSTRAINT gadgets_name_uniq UNIQUE (name);
INSERT INTO gadgets VALUES (2, 'Torch', 12.00);
```

```output
ALTER TABLE
ERROR:  duplicate key value violates unique constraint "gadgets_name_uniq"
DETAIL:  Key (name)=(Torch) already exists.
```

</details>

## 5. CHECK constraints (Beginner)

### 5.1 Analogy: the bouncer at the door

A `CHECK` is a bouncer with a rule ("over 18 only"). Any row that fails the boolean expression is turned away, on `INSERT` and on `UPDATE`.

```sql
CREATE TABLE salaries_demo (
    emp_id INT PRIMARY KEY,
    salary NUMERIC(10, 2) NOT NULL CHECK (salary > 0),
    bonus  NUMERIC(10, 2) DEFAULT 0,
    CONSTRAINT bonus_not_huge CHECK (bonus <= salary)
);
INSERT INTO salaries_demo VALUES (1, 50000, 1000);
INSERT INTO salaries_demo VALUES (2, -5, 0);
```

```output
CREATE TABLE
INSERT 0 1
ERROR:  new row for relation "salaries_demo" violates check constraint "bonus_not_huge"
DETAIL:  Failing row contains (2, -5.00, 0.00).
```

Naming a constraint (`CONSTRAINT bonus_not_huge`) gives readable errors:

```sql
INSERT INTO salaries_demo VALUES (3, 1000, 5000);
```

```output
ERROR:  new row for relation "salaries_demo" violates check constraint "bonus_not_huge"
DETAIL:  Failing row contains (3, 1000.00, 5000.00).
```

### 5.2 CHECK and NULL

A `CHECK` rejects a row only when the expression is **false**. If it evaluates to `NULL` (unknown), the row passes. This surprises many people:

```sql
INSERT INTO salaries_demo VALUES (4, 2000, NULL);
SELECT emp_id, bonus FROM salaries_demo ORDER BY emp_id;
```

```output
INSERT 0 1
 emp_id |  bonus
--------+---------
      1 | 1000.00
      4 |
(2 rows)
```

`bonus <= salary` with `bonus = NULL` is `NULL`, so the row is accepted. Add `NOT NULL` when the value must exist.

> [!IMPORTANT]
> A `CHECK` can only look at the row being written. It cannot query other tables (use a foreign key, trigger or exclusion constraint instead).

**Common mistake:** adding a `CHECK` to a big existing table without checking the existing data; the `ALTER` fails if any row violates it (see chapter 14 for `NOT VALID`).

**Your turn:** write a `CHECK` that makes `products.price` between 0 and 100000, adding it inside a transaction and rolling back.

<details>
<summary>Answer</summary>

```sql
BEGIN;
ALTER TABLE products ADD CONSTRAINT products_price_range CHECK (price BETWEEN 0 AND 100000);
INSERT INTO products VALUES (6, 'Gold bar', 'Luxury', 999999);
ROLLBACK;
```

```output
BEGIN
ALTER TABLE
ERROR:  new row for relation "products" violates check constraint "products_price_range"
DETAIL:  Failing row contains (6, Gold bar, Luxury, 999999.00).
ROLLBACK
```

</details>

## 6. FOREIGN KEY and ON DELETE actions (Intermediate)

### 6.1 Analogy: a library card pointing at a borrower

A loan record that mentions borrower #7 is only meaningful if borrower #7 exists. A **foreign key** enforces "this value must exist in that other table". The shared dataset already has them, for example `orders.customer_id REFERENCES customers`.

```sql
DELETE FROM customers WHERE customer_id = 1;
```

```output
ERROR:  update or delete on table "customers" violates foreign key constraint "orders_customer_id_fkey" on table "orders"
DETAIL:  Key (customer_id)=(1) is still referenced from table "orders".
```

Ann has orders, so PostgreSQL refuses to orphan them. Inserting a child with no parent fails too:

```sql
INSERT INTO orders VALUES (99, 42, '2024-07-01', 'shipped');
```

```output
ERROR:  insert or update on table "orders" violates foreign key constraint "orders_customer_id_fkey"
DETAIL:  Key (customer_id)=(42) is not present in table "customers".
```

### 6.2 ON DELETE actions

You choose what happens to children when the parent is deleted:

| Action | Meaning | Analogy |
|--------|---------|---------|
| `NO ACTION` (default) | Error at the end of the statement if children remain (can be deferred) | "You cannot demolish a building with tenants" |
| `RESTRICT` | Error immediately; cannot be deferred | Same, but checked at once |
| `CASCADE` | Delete the children too | Closing a school expels its students |
| `SET NULL` | Keep children, clear the reference | Teachers keep working but "department: none" |
| `SET DEFAULT` | Set the child's column to its default | Reassign to a default owner |

```sql
CREATE TABLE clubs (club_id INT PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE players (
    player_id INT PRIMARY KEY,
    club_id   INT REFERENCES clubs (club_id) ON DELETE SET NULL,
    name      TEXT NOT NULL
);
INSERT INTO clubs VALUES (1, 'Rovers');
INSERT INTO players VALUES (1, 1, 'Kim'), (2, 1, 'Lee');
DELETE FROM clubs WHERE club_id = 1;
SELECT player_id, club_id, name FROM players ORDER BY player_id;
```

```output
CREATE TABLE
CREATE TABLE
INSERT 0 1
INSERT 0 2
DELETE 1
 player_id | club_id | name
-----------+---------+------
         1 |         | Kim
         2 |         | Lee
(2 rows)
```

`NO ACTION` vs `RESTRICT`: with `NO ACTION` the check runs at the end of the statement (and can be deferred to the end of the transaction); with `RESTRICT` it fires at once. For a normal, non-deferred constraint they behave almost identically.

> [!TIP]
> Foreign keys do **not** create an index on the referencing column. Index `orders.customer_id` yourself if you join or delete on it often (section 09).

**Common mistake:** using `ON DELETE CASCADE` everywhere. One careless `DELETE` on a parent can silently wipe a large tree of data. Prefer `RESTRICT` or soft deletes for important business records.

**Your turn:** which action fits "when a department is deleted, employees keep their jobs but have no department"?

<details>
<summary>Answer</summary>

`ON DELETE SET NULL` (and the column must be nullable, as `employees.dept_id` is).

</details>

## 7. Identity columns and SERIAL (Intermediate)

### 7.1 Analogy: the ticket dispenser

A deli ticket machine hands out 1, 2, 3 ... so nobody has to invent numbers. A **sequence** is that machine; an **identity column** is a column wired to its own machine.

Modern PostgreSQL way:

```sql
CREATE TABLE tickets_demo (
    id    INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title TEXT
);
INSERT INTO tickets_demo (title) VALUES ('first'), ('second');
SELECT * FROM tickets_demo ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 2
 id | title
----+--------
  1 | first
  2 | second
(2 rows)
```

Old way: `SERIAL` is shorthand that creates a sequence and sets `DEFAULT nextval(...)`.

```sql
CREATE TABLE serial_demo (id SERIAL PRIMARY KEY, title TEXT);
\d serial_demo
```

```output
CREATE TABLE
                            Table "public.serial_demo"
 Column |  Type   | Collation | Nullable |                 Default
--------+---------+-----------+----------+-----------------------------------------
 id     | integer |           | not null | nextval('serial_demo_id_seq'::regclass)
 title  | text    |           |          |
Indexes:
    "serial_demo_pkey" PRIMARY KEY, btree (id)
```

### 7.2 SERIAL versus IDENTITY

| | `SERIAL` | `GENERATED ... AS IDENTITY` |
|---|---|---|
| Standard SQL | No (PostgreSQL extension) | Yes (SQL:2003) |
| Sequence ownership | Tied by a dependency, but loosely | Owned by the column; dropped with it |
| Protects against manual ids | No, you can insert any value | `ALWAYS` rejects manual values unless `OVERRIDING SYSTEM VALUE` |
| Permissions | Sequence needs separate `GRANT` | Handled with the table |
| Recommended | Legacy code | New code |

`GENERATED BY DEFAULT AS IDENTITY` allows manual values like `SERIAL` does, but still has the cleaner ownership.

```sql
INSERT INTO tickets_demo (id, title) VALUES (50, 'manual');
```

```output
ERROR:  cannot insert a non-DEFAULT value into column "id"
DETAIL:  Column "id" is an identity column defined as GENERATED ALWAYS.
HINT:  Use OVERRIDING SYSTEM VALUE to override.
```

To override deliberately (data migrations):

```sql
INSERT INTO tickets_demo (id, title) OVERRIDING SYSTEM VALUE VALUES (50, 'manual');
SELECT * FROM tickets_demo ORDER BY id;
```

```output
INSERT 0 1
 id | title
----+--------
  1 | first
  2 | second
 50 | manual
(3 rows)
```

> [!WARNING]
> Sequences are **not transactional** and are never rolled back. Rolled-back inserts and failed inserts leave gaps (1, 2, 4, ...). Do not rely on identity values being gap-free, e.g. for invoice numbers required by law.

```sql
CREATE TABLE gap_demo (id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, v TEXT);
INSERT INTO gap_demo (v) VALUES ('a');
BEGIN;
INSERT INTO gap_demo (v) VALUES ('rolled back');
ROLLBACK;
INSERT INTO gap_demo (v) VALUES ('b');
SELECT * FROM gap_demo ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 1
BEGIN
INSERT 0 1
ROLLBACK
INSERT 0 1
 id | v
----+---
  1 | a
  3 | b
(2 rows)
```

**Common mistake:** manually inserting `id` values into a `BY DEFAULT`/`SERIAL` table and later hitting duplicate key errors because the sequence has not caught up.

**Your turn:** create a table `ticket_log` with an identity primary key that **allows** manual ids (`BY DEFAULT`), and insert one row without an id.

<details>
<summary>Answer</summary>

```sql
CREATE TABLE ticket_log (
    id  INT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    msg TEXT
);
INSERT INTO ticket_log (msg) VALUES ('hello');
SELECT * FROM ticket_log;
```

```output
CREATE TABLE
INSERT 0 1
 id |  msg
----+-------
  1 | hello
(1 row)
```

</details>

## 8. ALTER TABLE (Intermediate)

### 8.1 Analogy: renovating while people live inside

`ALTER TABLE` changes a table that already holds data, like adding a room to an occupied house. Common operations:

| Task | Syntax |
|------|--------|
| Add column | `ALTER TABLE t ADD COLUMN c INT` |
| Drop column | `ALTER TABLE t DROP COLUMN c` |
| Rename | `ALTER TABLE t RENAME COLUMN a TO b` |
| Change type | `ALTER TABLE t ALTER COLUMN c TYPE BIGINT [USING expr]` |
| Default | `ALTER COLUMN c SET DEFAULT 0` / `DROP DEFAULT` |
| Nullability | `ALTER COLUMN c SET NOT NULL` / `DROP NOT NULL` |
| Constraints | `ADD CONSTRAINT name ...` / `DROP CONSTRAINT name` |

```sql
BEGIN;
ALTER TABLE gadgets ADD COLUMN in_stock BOOLEAN NOT NULL DEFAULT true;
ALTER TABLE gadgets RENAME COLUMN name TO gadget_name;
SELECT * FROM gadgets;
ROLLBACK;
```

```output
BEGIN
ALTER TABLE
ALTER TABLE
 gadget_id | gadget_name | price | in_stock
-----------+-------------+-------+----------
         1 | Torch       |  9.50 | t
(1 row)

ROLLBACK
```

### 8.2 Adding a column with a default on a big table

Before PostgreSQL 11, `ADD COLUMN ... DEFAULT 0` rewrote the whole table (slow, blocking). Since 11, a **constant** default is stored in the catalog and applied lazily, so the command is nearly instant regardless of table size. A **volatile** default (such as `random()` or `clock_timestamp()`) still forces a rewrite. You can prove it by watching the table's physical file id (`relfilenode`), which changes on a rewrite:

```sql
BEGIN;
CREATE TABLE rewrite_demo AS SELECT g AS id FROM generate_series(1, 1000) AS g;
CREATE TEMP TABLE fn_before ON COMMIT DROP AS
    SELECT relfilenode FROM pg_class WHERE relname = 'rewrite_demo';

ALTER TABLE rewrite_demo ADD COLUMN flag INT NOT NULL DEFAULT 0;
SELECT (SELECT relfilenode FROM pg_class WHERE relname = 'rewrite_demo')
     = (SELECT relfilenode FROM fn_before) AS same_file_after_constant_default;

ALTER TABLE rewrite_demo ADD COLUMN r DOUBLE PRECISION NOT NULL DEFAULT random();
SELECT (SELECT relfilenode FROM pg_class WHERE relname = 'rewrite_demo')
     = (SELECT relfilenode FROM fn_before) AS same_file_after_volatile_default;
ROLLBACK;
```

```output
BEGIN
SELECT 1000
SELECT 1
ALTER TABLE
 same_file_after_constant_default
----------------------------------
 t
(1 row)

ALTER TABLE
 same_file_after_volatile_default
----------------------------------
 f
(1 row)

ROLLBACK
```

### 8.3 Changing a column type with USING

When PostgreSQL cannot convert automatically (text to integer), tell it how with `USING`:

```sql
CREATE TABLE import_raw (id INT, qty_text TEXT);
INSERT INTO import_raw VALUES (1, '10'), (2, '25');
ALTER TABLE import_raw ALTER COLUMN qty_text TYPE INT;
```

```output
CREATE TABLE
INSERT 0 2
ERROR:  column "qty_text" cannot be cast automatically to type integer
HINT:  You might need to specify "USING qty_text::integer".
```

```sql
ALTER TABLE import_raw ALTER COLUMN qty_text TYPE INT USING qty_text::int;
SELECT id, qty_text + 1 AS plus_one FROM import_raw ORDER BY id;
```

```output
ALTER TABLE
 id | plus_one
----+----------
  1 |       11
  2 |       26
(2 rows)
```

> [!CAUTION]
> Changing a column type usually rewrites the whole table and holds an `ACCESS EXCLUSIVE` lock while doing so. On a large production table plan it as a migration (chapter 14).

**Common mistake:** dropping a column in production "to clean up" without checking the application and views. `DROP COLUMN` is instant but irreversible; views depending on the column block it unless you use `CASCADE`.

**Your turn:** add a `CHECK` that `payments.amount` is positive, inside a transaction, then try to insert a zero payment before rolling back.

<details>
<summary>Answer</summary>

```sql
BEGIN;
ALTER TABLE payments ADD CONSTRAINT payments_amount_positive CHECK (amount > 0);
INSERT INTO payments VALUES (99, 1, 0, '2024-07-01');
ROLLBACK;
```

```output
BEGIN
ALTER TABLE
ERROR:  new row for relation "payments" violates check constraint "payments_amount_positive"
DETAIL:  Failing row contains (99, 1, 0.00, 2024-07-01).
ROLLBACK
```

</details>

## 9. DELETE, TRUNCATE and DROP (Intermediate)

### 9.1 Analogy: three ways to clear a bookshelf

- `DELETE`: take books off one at a time, optionally only the red ones (`WHERE`). Slow for many books, but selective and undoable inside a transaction.
- `TRUNCATE`: sweep the entire shelf in one move. Fast, no `WHERE`.
- `DROP`: remove the shelf itself from the room.

| | `DELETE` | `TRUNCATE` | `DROP TABLE` |
|---|---|---|---|
| Removes | Chosen rows | All rows | Rows and the table |
| `WHERE` | Yes | No | No |
| Fires row triggers | Yes | No (statement-level `TRUNCATE` triggers only) | No |
| Speed on big tables | Slow (row by row, creates dead rows) | Very fast | Very fast |
| Rollback-able | Yes | Yes (in PostgreSQL) | Yes (in PostgreSQL) |
| Resets identity counter | No | Only with `RESTART IDENTITY` | Not applicable |
| Lock | Row locks | `ACCESS EXCLUSIVE` | `ACCESS EXCLUSIVE` |

```sql
CREATE TABLE scratch (id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, v TEXT);
INSERT INTO scratch (v) VALUES ('a'), ('b'), ('c');
DELETE FROM scratch WHERE v = 'a';
INSERT INTO scratch (v) VALUES ('d');
SELECT * FROM scratch ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 3
DELETE 1
INSERT 0 1
 id | v
----+---
  2 | b
  3 | c
  4 | d
(3 rows)
```

The `DELETE` did not reset the counter, so the new row got id 4. After `TRUNCATE ... RESTART IDENTITY` numbering starts again:

```sql
TRUNCATE scratch RESTART IDENTITY;
INSERT INTO scratch (v) VALUES ('fresh');
SELECT * FROM scratch;
```

```output
TRUNCATE TABLE
INSERT 0 1
 id |   v
----+-------
  1 | fresh
(1 row)
```

`TRUNCATE` refuses to run on a table referenced by a foreign key unless you truncate the child too or add `CASCADE`:

```sql
TRUNCATE customers;
```

```output
ERROR:  cannot truncate a table referenced in a foreign key constraint
DETAIL:  Table "orders" references "customers".
HINT:  Truncate table "orders" at the same time, or use TRUNCATE ... CASCADE.
```

**Common mistake:** running `DELETE FROM big_table` to empty it (slow, bloats the table) when `TRUNCATE` is what you meant; or the reverse, truncating when you only wanted some rows.

**Your turn:** drop the `scratch` table only if it exists.

<details>
<summary>Answer</summary>

```sql
DROP TABLE IF EXISTS scratch;
```

```output
DROP TABLE
```

</details>

## 10. Money and time: NUMERIC, floats and TIMESTAMPTZ (Intermediate)

### 10.1 Analogy: a ruler versus a calculator

Floating-point numbers are like measuring with a ruler: fine for lengths, but never exactly 0.1 cm. `NUMERIC` is like counting cents with a calculator: exact decimal arithmetic.

```sql
SELECT 0.1::float8 + 0.2::float8 = 0.3::float8 AS float_equal,
       0.1::numeric + 0.2::numeric = 0.3::numeric AS numeric_equal,
       (0.1::float8 + 0.2::float8)::text AS float_sum;
```

```output
 float_equal | numeric_equal |      float_sum
-------------+---------------+---------------------
 f           | t             | 0.30000000000000004
(1 row)
```

| Type | Exact? | Use for money? |
|------|--------|----------------|
| `NUMERIC(p, s)` | Yes | **Yes** (slower than floats but correct) |
| `INTEGER`/`BIGINT` in cents | Yes | Yes, if you control rounding and format yourself |
| `REAL`, `DOUBLE PRECISION` | No | Never |
| `MONEY` | Yes (fixed 2 decimals, locale dependent) | Discouraged: tied to a locale and fixed scale |

`NUMERIC(10, 2)` rounds extra decimals and rejects overflow:

```sql
SELECT 12.345::numeric(10, 2) AS rounded, 5::numeric(4, 2) AS ok;
```

```output
 rounded |  ok
---------+------
   12.35 | 5.00
(1 row)
```

```sql
SELECT 1000::numeric(4, 2);
```

```output
ERROR:  numeric field overflow
DETAIL:  A field with precision 4, scale 2 must round to an absolute value less than 10^2.
```

### 10.2 TIMESTAMP versus TIMESTAMPTZ

A flight departs at "10:00". In which city? A **timestamp without time zone** records only the wall-clock reading ("10:00") and forgets where. **`TIMESTAMPTZ`** records the exact instant (stored in UTC internally) and shows it in each viewer's time zone.

```sql
SET TIME ZONE 'UTC';
CREATE TEMP TABLE tz_demo (plain TIMESTAMP, aware TIMESTAMPTZ);
INSERT INTO tz_demo VALUES ('2024-06-01 12:00:00+02', '2024-06-01 12:00:00+02');
SELECT plain, aware FROM tz_demo;
SET TIME ZONE 'America/New_York';
SELECT plain, aware FROM tz_demo;
```

```output
SET
CREATE TABLE
INSERT 0 1
        plain        |         aware
---------------------+------------------------
 2024-06-01 12:00:00 | 2024-06-01 10:00:00+00
(1 row)

SET
        plain        |         aware
---------------------+------------------------
 2024-06-01 12:00:00 | 2024-06-01 06:00:00-04
(1 row)
```

The plain column dropped the `+02` offset and never changes; the `TIMESTAMPTZ` column is the same instant, displayed in the session's zone. **Choose `TIMESTAMPTZ` by default** for event times (created, paid, shipped). Use `DATE` for pure calendar dates (birthdays, `order_date`) and plain `TIMESTAMP` only for genuinely zone-less values such as a recurring "store opens at 09:00".

**Common mistake:** storing local time in `TIMESTAMP` and later serving users in other zones or crossing a daylight saving change.

**Your turn:** what is the result of `SELECT 0.1::float8 * 3 = 0.3::float8;` and why?

<details>
<summary>Answer</summary>

```sql
SELECT 0.1::float8 * 3 = 0.3::float8 AS equal, 0.1::numeric * 3 = 0.3::numeric AS numeric_equal;
```

```output
 equal | numeric_equal
-------+---------------
 f     | t
(1 row)
```

The binary float representation of 0.1 is slightly off, and the error shows up after multiplication; `NUMERIC` is exact.

</details>

## 11. Transactional DDL (Advanced)

### 11.1 Analogy: rehearsing a renovation on a blueprint

In many databases DDL commits immediately; the wall is knocked down the moment you say so. In PostgreSQL, DDL is **transactional**: you can run a whole series of schema changes inside `BEGIN ... COMMIT`, and if anything goes wrong, `ROLLBACK` undoes all of it as if nothing happened. That lets you write **atomic migrations**: either every step applies, or none does.

```sql
BEGIN;
CREATE TABLE tx_ddl_demo (id INT);
ALTER TABLE customers ADD COLUMN vip BOOLEAN DEFAULT false;
SELECT count(*) AS vip_count FROM customers WHERE vip;
ROLLBACK;

SELECT to_regclass('tx_ddl_demo') AS table_still_exists;
SELECT count(*) AS vip_column_exists
FROM information_schema.columns
WHERE table_name = 'customers' AND column_name = 'vip';
```

```output
BEGIN
CREATE TABLE
ALTER TABLE
 vip_count
-----------
         0
(1 row)

ROLLBACK
 table_still_exists
--------------------

(1 row)

 vip_column_exists
-------------------
                 0
(1 row)
```

Both the new table and the new column vanished. A few operations cannot run inside a transaction block, notably `CREATE INDEX CONCURRENTLY`, `VACUUM`, `CREATE DATABASE` and `ALTER SYSTEM`.

> [!NOTE]
> Other databases (MySQL, Oracle) implicitly commit before and after most DDL statements, so a half-applied migration cannot be rolled back there.

**Common mistake:** assuming a failed multi-statement migration script left nothing behind. Without an enclosing transaction (or `psql --single-transaction`), statements before the failure stay applied.

**Your turn:** inside a transaction, drop the `payments` table, confirm it is gone with `to_regclass`, then roll back and confirm it is back.

<details>
<summary>Answer</summary>

```sql
BEGIN;
DROP TABLE payments;
SELECT to_regclass('payments') AS inside_tx;
ROLLBACK;
SELECT to_regclass('payments') AS after_rollback;
```

```output
BEGIN
DROP TABLE
 inside_tx
-----------

(1 row)

ROLLBACK
 after_rollback
----------------
 payments
(1 row)
```

</details>

## 12. Deferrable constraints (Advanced)

### 12.1 Analogy: checking the whole checkout at the end

A normal constraint is a shop assistant who inspects every item the moment you place it on the counter. A **deferrable** constraint lets you pile everything up and gets inspected once, at the till (the `COMMIT`). Useful when intermediate states are temporarily invalid even though the final state is fine.

Modes:

- `NOT DEFERRABLE` (default): checked immediately.
- `DEFERRABLE INITIALLY IMMEDIATE`: immediate unless you run `SET CONSTRAINTS name DEFERRED`.
- `DEFERRABLE INITIALLY DEFERRED`: checked at commit unless you ask for `IMMEDIATE`.

Applies to `UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY` and `EXCLUDE` (not `CHECK` or `NOT NULL`).

**Use case 1: swapping unique values.** Swap two seat numbers. First with an ordinary (non-deferrable) unique constraint:

```sql
CREATE TABLE seats (
    person TEXT PRIMARY KEY,
    seat   INT NOT NULL UNIQUE
);
INSERT INTO seats VALUES ('Ann', 1), ('Bo', 2);
UPDATE seats SET seat = 3 - seat;
```

```output
CREATE TABLE
INSERT 0 2
ERROR:  duplicate key value violates unique constraint "seats_seat_key"
DETAIL:  Key (seat)=(2) already exists.
```

An ordinary unique constraint is checked row by row, so Ann briefly holds seat 2 while Bo still has it. Now a deferrable one, swapped in two separate statements:

```sql
CREATE TABLE seats2 (
    person TEXT PRIMARY KEY,
    seat   INT NOT NULL,
    CONSTRAINT seats2_seat_uniq UNIQUE (seat) DEFERRABLE INITIALLY IMMEDIATE
);
INSERT INTO seats2 VALUES ('Ann', 1), ('Bo', 2);
UPDATE seats2 SET seat = 2 WHERE person = 'Ann';
```

```output
CREATE TABLE
INSERT 0 2
ERROR:  duplicate key value violates unique constraint "seats2_seat_uniq"
DETAIL:  Key (seat)=(2) already exists.
```

Still immediate by default (a deferrable constraint is checked at the end of each statement), so the first step fails. Defer the check to commit and the intermediate clash is allowed:

```sql
BEGIN;
SET CONSTRAINTS seats2_seat_uniq DEFERRED;
UPDATE seats2 SET seat = 2 WHERE person = 'Ann';
UPDATE seats2 SET seat = 1 WHERE person = 'Bo';
COMMIT;
SELECT * FROM seats2 ORDER BY person;
```

```output
BEGIN
SET CONSTRAINTS
UPDATE 1
UPDATE 1
COMMIT
 person | seat
--------+------
 Ann    |    2
 Bo     |    1
(2 rows)
```

> [!NOTE]
> Even a `DEFERRABLE INITIALLY IMMEDIATE` unique constraint is checked at the end of the statement rather than per row, so a single-statement swap `UPDATE seats2 SET seat = 3 - seat` would also succeed. Deferral matters when the clash spans several statements.

**Use case 2: inserting circular or out-of-order references.** With a deferred foreign key you may insert the child before the parent inside one transaction:

```sql
CREATE TABLE parents (id INT PRIMARY KEY);
CREATE TABLE kids (
    id        INT PRIMARY KEY,
    parent_id INT REFERENCES parents (id) DEFERRABLE INITIALLY DEFERRED
);
BEGIN;
INSERT INTO kids VALUES (1, 100);
INSERT INTO parents VALUES (100);
COMMIT;
SELECT * FROM kids;
```

```output
CREATE TABLE
CREATE TABLE
BEGIN
INSERT 0 1
INSERT 0 1
COMMIT
 id | parent_id
----+-----------
  1 |       100
(1 row)
```

If the parent never arrives, the error appears at `COMMIT`, not at the insert:

```sql
BEGIN;
INSERT INTO kids VALUES (2, 999);
COMMIT;
```

```output
BEGIN
INSERT 0 1
ERROR:  insert or update on table "kids" violates foreign key constraint "kids_parent_id_fkey"
DETAIL:  Key (parent_id)=(999) is not present in table "parents".
```

> [!NOTE]
> A foreign key that is `NOT DEFERRABLE` with action `NO ACTION` is still checked at the end of the *statement*; only `DEFERRABLE` moves the check to the end of the *transaction*.

**Common mistake:** relying on a deferred constraint to hide a logic bug; errors then surface late, far from the offending statement.

**Your turn:** what happens if you call `SET CONSTRAINTS ALL DEFERRED` in a transaction touching a `NOT DEFERRABLE` constraint?

<details>
<summary>Answer</summary>

Nothing changes for that constraint: only constraints declared `DEFERRABLE` are affected, and `NOT DEFERRABLE` ones are still checked immediately (PostgreSQL does not raise an error for them with `ALL`).

</details>

## 13. Generated columns, domains and EXCLUDE (Advanced)

### 13.1 Generated columns: a spreadsheet formula cell

A **stored generated column** is computed from other columns of the same row and written to disk automatically. You cannot write to it directly, and it can only use immutable functions of the same row's columns. PostgreSQL 16 supports `STORED` only (not virtual).

```sql
CREATE TABLE lines_demo (
    item_id    INT PRIMARY KEY,
    quantity   INT NOT NULL,
    unit_price NUMERIC(10, 2) NOT NULL,
    line_total NUMERIC(12, 2) GENERATED ALWAYS AS (quantity * unit_price) STORED
);
INSERT INTO lines_demo (item_id, quantity, unit_price) VALUES (1, 3, 9.99), (2, 1, 250.00);
SELECT * FROM lines_demo ORDER BY item_id;
```

```output
CREATE TABLE
INSERT 0 2
 item_id | quantity | unit_price | line_total
---------+----------+------------+------------
       1 |        3 |       9.99 |      29.97
       2 |        1 |     250.00 |     250.00
(2 rows)
```

```sql
INSERT INTO lines_demo VALUES (3, 1, 1.00, 999);
```

```output
ERROR:  cannot insert a non-DEFAULT value into column "line_total"
DETAIL:  Column "line_total" is a generated column.
```

Practice task: a generated `line_total` on a copy of `order_items` (the price comes from `products`, which a generated column cannot read, so copy it in first):

```sql
CREATE TABLE order_items_copy AS
SELECT oi.item_id, oi.order_id, oi.product_id, oi.quantity, p.price AS unit_price
FROM order_items oi JOIN products p USING (product_id);

ALTER TABLE order_items_copy
    ADD COLUMN line_total NUMERIC(12, 2) GENERATED ALWAYS AS (quantity * unit_price) STORED;

SELECT item_id, quantity, unit_price, line_total FROM order_items_copy ORDER BY item_id LIMIT 4;
```

```output
SELECT 11
ALTER TABLE
 item_id | quantity | unit_price | line_total
---------+----------+------------+------------
       1 |        1 |    1000.00 |    1000.00
       2 |        2 |      25.00 |      50.00
       3 |       10 |       5.00 |      50.00
       4 |        1 |     300.00 |     300.00
(4 rows)
```

### 13.2 Domains: a reusable type with rules attached

A **domain** is a named type with built-in constraints, like a stamp that says "positive money, two decimals" you can reuse on many columns. Change the rule once and every column follows.

```sql
CREATE DOMAIN positive_money AS NUMERIC(10, 2) CHECK (VALUE > 0);
CREATE TABLE invoices_demo (inv_id INT PRIMARY KEY, total positive_money NOT NULL);
INSERT INTO invoices_demo VALUES (1, 49.90);
INSERT INTO invoices_demo VALUES (2, -5);
```

```output
CREATE DOMAIN
CREATE TABLE
INSERT 0 1
ERROR:  value for domain positive_money violates check constraint "positive_money_check"
```

### 13.3 EXCLUDE constraints: no overlaps allowed

`UNIQUE` says "no equal values". An **exclusion constraint** generalises it: "no two rows may *conflict* by this operator", the classic example being overlapping time ranges (double-booked rooms). It uses a GiST index.

```sql
CREATE TABLE bookings_demo (
    booking_id INT PRIMARY KEY,
    during     TSRANGE NOT NULL,
    EXCLUDE USING gist (during WITH &&)
);
INSERT INTO bookings_demo VALUES (1, '[2024-07-01 09:00, 2024-07-01 11:00)');
INSERT INTO bookings_demo VALUES (2, '[2024-07-01 10:00, 2024-07-01 12:00)');
```

```output
CREATE TABLE
INSERT 0 1
ERROR:  conflicting key value violates exclusion constraint "bookings_demo_during_excl"
DETAIL:  Key (during)=(["2024-07-01 10:00:00","2024-07-01 12:00:00")) conflicts with existing key (during)=(["2024-07-01 09:00:00","2024-07-01 11:00:00")).
```

The second range overlaps (`&&`) the first, so it is rejected. A booking starting exactly at 11:00 is fine because the first range is half-open (`)`).

> [!TIP]
> To mix equality and overlap (same room only) you need the `btree_gist` extension: `EXCLUDE USING gist (room_id WITH =, during WITH &&)`.

**Common mistake:** trying to read other columns from other tables in a generated column or a `CHECK`. Neither can; use triggers or a view/materialized view instead.

**Your turn:** add a generated column `full_label` to a scratch table `labels(first TEXT, last TEXT)` that equals `first || ' ' || last`.

<details>
<summary>Answer</summary>

```sql
CREATE TABLE labels (
    first      TEXT,
    last       TEXT,
    full_label TEXT GENERATED ALWAYS AS (first || ' ' || last) STORED
);
INSERT INTO labels (first, last) VALUES ('Ada', 'Lovelace');
SELECT * FROM labels;
```

```output
CREATE TABLE
INSERT 0 1
 first |   last   |  full_label
-------+----------+--------------
 Ada   | Lovelace | Ada Lovelace
(1 row)
```

</details>

## 14. ALTER TABLE locks and safe migrations (Advanced)

### 14.1 Analogy: closing the whole road versus one lane

Most `ALTER TABLE` forms take the strongest lock, `ACCESS EXCLUSIVE`, which blocks even plain `SELECT`s. It is like closing the entire road for roadwork: fine if quick, a disaster if the work drags on. Worse, a waiting `ALTER` queues behind a long-running query and then every new query queues behind the `ALTER`, causing a pile-up.

You can see the lock a statement takes:

```sql
BEGIN;
ALTER TABLE gadgets ADD COLUMN note TEXT;
SELECT mode FROM pg_locks
WHERE relation = 'gadgets'::regclass AND mode LIKE '%Exclusive%';
ROLLBACK;
```

```output
BEGIN
ALTER TABLE
        mode
---------------------
 AccessExclusiveLock
(1 row)

ROLLBACK
```

### 14.2 A safe-migration checklist

1. **Set `lock_timeout`** so the `ALTER` gives up instead of blocking everyone: `SET lock_timeout = '3s';` and retry.
2. **Prefer metadata-only changes**: `ADD COLUMN` (nullable or with a constant default) is instant.
3. **Add constraints in two steps** with `NOT VALID` then `VALIDATE`. `NOT VALID` skips scanning existing rows (brief lock); `VALIDATE CONSTRAINT` scans with a weaker lock that allows reads and writes.
4. **Build indexes with `CREATE INDEX CONCURRENTLY`** (section 09).
5. **Change types by expand/contract**: add a new column, backfill in batches, switch the application, drop the old column.
6. **Keep transactions short**; a migration that holds its lock while doing slow work is the real danger.

```sql
ALTER TABLE gadgets ADD CONSTRAINT gadgets_price_pos CHECK (price > 0) NOT VALID;
BEGIN;
ALTER TABLE gadgets VALIDATE CONSTRAINT gadgets_price_pos;
SELECT mode FROM pg_locks
WHERE relation = 'gadgets'::regclass AND mode LIKE '%Exclusive%';
COMMIT;
```

```output
ALTER TABLE
BEGIN
ALTER TABLE
           mode
--------------------------
 ShareUpdateExclusiveLock
(1 row)

COMMIT
```

`VALIDATE` holds only `SHARE UPDATE EXCLUSIVE`, which does not block normal reads or writes.

**Common mistake:** running `ALTER TABLE ... ALTER COLUMN TYPE` on a 500 GB table during business hours.

**Your turn:** list the two steps to add a foreign key to a huge table with minimal blocking.

<details>
<summary>Answer</summary>

`ALTER TABLE child ADD CONSTRAINT fk FOREIGN KEY (parent_id) REFERENCES parent (id) NOT VALID;` followed by `ALTER TABLE child VALIDATE CONSTRAINT fk;`.

</details>

## 15. Solving this section's programming problems

### 1. Create a Projects Table With a Primary Key, Unique Name and Non-Negative Budget Check

**Hints.**
- Put the rules next to each column: `PRIMARY KEY`, `UNIQUE NOT NULL`, `CHECK (budget >= 0)`.
- The auto-generated check name `projects_budget_check` comes from `table_column_check`; you do not need to name it yourself.
- Remember `>= 0` (zero is allowed), not `> 0`.

**Edge cases.** A `NULL` budget would pass the check (chapter 5.2). Add `NOT NULL` if a budget must exist. The real error also prints a `DETAIL` line with the failing row.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE projects (
    project_id INT PRIMARY KEY,
    name       TEXT NOT NULL UNIQUE,
    budget     NUMERIC CHECK (budget >= 0)
);
INSERT INTO projects VALUES (1, 'Apollo', 5000);
INSERT INTO projects VALUES (2, 'Zeus', -10);
```

```output
CREATE TABLE
INSERT 0 1
ERROR:  new row for relation "projects" violates check constraint "projects_budget_check"
DETAIL:  Failing row contains (2, Zeus, -10).
```

</details>

### 2. Verify That ON DELETE CASCADE Removes Child Rows

**Hints.**
- Declare the foreign key inline: `dept_id INT REFERENCES dept (id) ON DELETE CASCADE`.
- Delete the parent only; never delete the teams yourself.
- Count with `count(*) AS remaining_teams`.

**Edge cases.** Without `CASCADE` the delete fails. With `CASCADE`, grandchildren of `team` that also cascade are removed too.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE dept (id INT PRIMARY KEY);
CREATE TABLE team (
    team_id INT PRIMARY KEY,
    dept_id INT REFERENCES dept (id) ON DELETE CASCADE
);
INSERT INTO dept VALUES (1);
INSERT INTO team VALUES (10, 1), (11, 1);
DELETE FROM dept WHERE id = 1;
SELECT count(*) AS remaining_teams FROM team;
```

```output
CREATE TABLE
CREATE TABLE
INSERT 0 1
INSERT 0 2
DELETE 1
 remaining_teams
-----------------
               0
(1 row)
```

</details>

### 3. Add a Loyalty Points Column With a Default to the Customers Table

**Hints.**
- `ALTER TABLE customers ADD COLUMN loyalty_points INT NOT NULL DEFAULT 0;`
- Existing rows receive the default automatically (no `UPDATE` needed).
- Wrap in `BEGIN; ... ROLLBACK;`.

**Edge cases.** `NOT NULL` without a `DEFAULT` would fail on a table that already has rows. Because the default is a constant, PostgreSQL 11+ does not rewrite the table.

<details>
<summary>Reference solution</summary>

```sql
BEGIN;
ALTER TABLE customers ADD COLUMN loyalty_points INT NOT NULL DEFAULT 0;
SELECT name, loyalty_points FROM customers ORDER BY customer_id;
ROLLBACK;
```

```output
BEGIN
ALTER TABLE
 name | loyalty_points
------+----------------
 Ann  |              0
 Ben  |              0
 Cara |              0
 Dan  |              0
 Eli  |              0
(5 rows)

ROLLBACK
```

</details>

### 4. Use an Identity Column and Observe That Explicit Values Are Rejected

**Hints.**
- `GENERATED ALWAYS AS IDENTITY` is what rejects manual ids.
- Insert titles with a column list that omits `id`.
- The rejected insert still burns nothing: the failure happens before a sequence value is taken.

**Edge cases.** Use `OVERRIDING SYSTEM VALUE` to force a value, or `GENERATED BY DEFAULT` to allow it.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE tickets (
    id    INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title TEXT
);
INSERT INTO tickets (title) VALUES ('a'), ('b'), ('c');
SELECT id, title FROM tickets ORDER BY id;
INSERT INTO tickets (id, title) VALUES (99, 'manual');
```

```output
CREATE TABLE
INSERT 0 3
 id | title
----+-------
  1 | a
  2 | b
  3 | c
(3 rows)

ERROR:  cannot insert a non-DEFAULT value into column "id"
DETAIL:  Column "id" is an identity column defined as GENERATED ALWAYS.
HINT:  Use OVERRIDING SYSTEM VALUE to override.
```

</details>

### Practice tasks

- **`CHECK` on `payments.amount`:** see the answer in chapter 8 (`ADD CONSTRAINT ... CHECK (amount > 0)`).
- **`ALTER COLUMN ... TYPE ... USING`:** see chapter 8.3; remember `USING` supplies the conversion expression.
- **Generated `line_total` on a copy of `order_items`:** see chapter 13.1; the copy needs a `unit_price` column because generated columns cannot read other tables.

## 16. Interview Q&A

### Easy

**1. What is the difference between DDL, DML, DQL and DCL?**
DDL defines structure (`CREATE`, `ALTER`, `DROP`, `TRUNCATE`), DML changes rows (`INSERT`, `UPDATE`, `DELETE`, `MERGE`), DQL reads data (`SELECT`), DCL controls access (`GRANT`, `REVOKE`). A fifth family, TCL, controls transactions (`BEGIN`, `COMMIT`, `ROLLBACK`).
*Probe:* "Where does `TRUNCATE` belong?" It is DDL in most classifications but behaves like a fast `DELETE` without `WHERE`.

**2. What constraints does PostgreSQL support (`PRIMARY KEY`, `UNIQUE`, `NOT NULL`, `CHECK`, `FOREIGN KEY`, `EXCLUDE`)?**
All six. `PRIMARY KEY` = unique + not null (one per table); `UNIQUE` forbids duplicates (multiple `NULL`s allowed); `NOT NULL` forbids missing values; `CHECK` forbids rows failing a boolean expression; `FOREIGN KEY` enforces referential integrity; `EXCLUDE` forbids rows that conflict under an operator (for example overlapping ranges).
*Probe:* "Does `CHECK` reject a `NULL`?" No, `NULL` makes the check unknown and the row passes.

**3. What is the difference between `CHAR`, `VARCHAR` and `TEXT`?**
`CHAR(n)` is fixed width and blank padded; `VARCHAR(n)` is variable with a maximum length; `TEXT` is unlimited. In PostgreSQL all use the same storage mechanism, so there is no speed benefit for `VARCHAR(n)` or `CHAR(n)`. Use `TEXT` unless a length limit is a real rule.
*Probe:* "Is `VARCHAR(255)` faster than `TEXT`?" No.

**4. What is the difference between `DELETE`, `TRUNCATE` and `DROP`?**
`DELETE` removes selected rows (with `WHERE`), fires row triggers, and leaves dead rows to be vacuumed. `TRUNCATE` instantly empties the whole table (no `WHERE`), optionally resets identities. `DROP` removes the table definition and data. All three can be rolled back in PostgreSQL.
*Probe:* "Is `TRUNCATE` transactional?" Yes in PostgreSQL, unlike some other databases.

### Medium

**1. What is the difference between `SERIAL` and `GENERATED ... AS IDENTITY`?**
`SERIAL` is a PostgreSQL shortcut that creates a sequence and a `nextval` default. `IDENTITY` is the SQL-standard feature with tighter ownership, simpler permissions, and `ALWAYS` mode that blocks manual values. Prefer identity for new tables.
*Probe:* "How do you override an `ALWAYS` identity?" `OVERRIDING SYSTEM VALUE`.

**2. What are the `ON DELETE` actions (`CASCADE`, `SET NULL`, `RESTRICT`, `NO ACTION`)?**
`CASCADE` deletes child rows; `SET NULL` nulls the child's reference; `RESTRICT` blocks the delete immediately; `NO ACTION` (default) blocks it at the end of the statement and can be deferred. `SET DEFAULT` is the fifth option.
*Probe:* "Difference between `RESTRICT` and `NO ACTION`?" Timing: `NO ACTION` may be deferred, `RESTRICT` may not.

**3. Can a unique constraint contain `NULL` values? How many `NULL`s are allowed?**
Yes, and any number, because `NULL = NULL` is unknown rather than true. PostgreSQL 15+ offers `UNIQUE NULLS NOT DISTINCT` to allow only one.
*Probe:* "How do you enforce uniqueness ignoring case or only for active rows?" Unique expression index (`lower(email)`) or partial unique index (`WHERE active`).

**4. When should you use `NUMERIC` vs `INTEGER` vs `DOUBLE PRECISION` for money?**
`NUMERIC(p, s)` for exact decimal money; `INTEGER`/`BIGINT` for minor units (cents) if you manage scale yourself; never `DOUBLE PRECISION` because binary floats cannot represent most decimals exactly (`0.1 + 0.2 <> 0.3`).
*Probe:* "Why not the `MONEY` type?" Fixed scale and locale-dependent formatting.

**5. What happens when you `ALTER TABLE ... ADD COLUMN ... DEFAULT` on a large table in PostgreSQL 11+?**
With a constant (non-volatile) default, the default is stored in the catalog and the change is metadata-only and near-instant, with only a very brief `ACCESS EXCLUSIVE` lock. A volatile default (`random()`, `clock_timestamp()`) still rewrites the table. Before version 11 any default rewrote the table.
*Probe:* "How can you tell if a rewrite happened?" `relfilenode` changes (chapter 8.2).

**6. What is `TIMESTAMP` vs `TIMESTAMPTZ`, and which should you usually choose?**
`TIMESTAMP` stores a wall-clock reading with no zone; `TIMESTAMPTZ` stores an absolute instant (UTC internally) and converts to the session time zone for display. Choose `TIMESTAMPTZ` for real events; `DATE` for calendar dates.
*Probe:* "Does `TIMESTAMPTZ` store the time zone?" No, only the instant; the zone is a display setting.

### Hard

**1. Is DDL transactional in PostgreSQL? What does that allow?**
Yes. `CREATE`, `ALTER`, `DROP`, `TRUNCATE` all roll back, which allows atomic, testable migrations and rehearsals with `BEGIN; ...; ROLLBACK;`. Exceptions include `CREATE INDEX CONCURRENTLY`, `VACUUM`, `CREATE DATABASE`.
*Probe:* "What do other databases do?" Many commit implicitly at each DDL statement.

**2. What are deferrable constraints (`DEFERRABLE INITIALLY DEFERRED`) and when are they useful?**
Constraints (`UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY`, `EXCLUDE`) whose check is postponed to commit. Useful for swapping unique values, loading circular foreign keys, and bulk reshuffles where intermediate states are invalid. `SET CONSTRAINTS ... IMMEDIATE/DEFERRED` toggles per transaction.
*Probe:* "Why not make everything deferred?" Errors appear late and deferred unique checks cost extra.

**3. What locks does `ALTER TABLE` take and how can you migrate a large table safely?**
Most forms take `ACCESS EXCLUSIVE`, blocking all reads and writes; some (`VALIDATE CONSTRAINT`, `ADD FOREIGN KEY`, some storage parameter changes) take weaker locks. Safe approach: `lock_timeout` with retries, metadata-only changes, `NOT VALID` then `VALIDATE`, `CREATE INDEX CONCURRENTLY`, expand/contract for type changes, short transactions.
*Probe:* "Why can a quick `ALTER` still cause an outage?" Lock queueing behind a long-running transaction blocks everything that follows.

**4. What are generated columns and domain types?**
A generated column (`GENERATED ALWAYS AS (expr) STORED`) is computed from the same row's other columns and stored; it cannot be written directly or read other tables. A domain is a user-defined type built on a base type with optional `DEFAULT`, `NOT NULL` and `CHECK`, reusable across columns.
*Probe:* "Virtual generated columns?" Not in PostgreSQL 16 (only `STORED`).

## 17. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Syntax |
|------|--------|
| Primary key | `id INT PRIMARY KEY` or `PRIMARY KEY (a, b)` |
| Unique | `UNIQUE (col)`, `UNIQUE NULLS NOT DISTINCT` |
| Check | `CHECK (qty > 0)` |
| Foreign key | `REFERENCES parent (id) ON DELETE CASCADE\|SET NULL\|RESTRICT` |
| Identity | `id INT GENERATED ALWAYS AS IDENTITY` |
| Add column | `ALTER TABLE t ADD COLUMN c INT NOT NULL DEFAULT 0` |
| Change type | `ALTER COLUMN c TYPE BIGINT USING c::bigint` |
| Two-step constraint | `ADD CONSTRAINT ... NOT VALID;` then `VALIDATE CONSTRAINT ...` |
| Empty a table | `TRUNCATE t RESTART IDENTITY` |
| Defer a check | `SET CONSTRAINTS name DEFERRED` |
| Generated column | `x NUMERIC GENERATED ALWAYS AS (a * b) STORED` |

**Common mistakes**

- Using floats for money, or `TIMESTAMP` for real event times.
- Believing `UNIQUE` columns cannot hold several `NULL`s, or that `CHECK` rejects `NULL`.
- Expecting identity values to be gap-free.
- `ON DELETE CASCADE` on important business tables.
- Forgetting to index foreign key columns.
- Running a blocking `ALTER TABLE` without `lock_timeout`.
- Running a multi-step migration without a transaction.

**Further reading**

- [Data types](https://www.postgresql.org/docs/current/datatype.html)
- [Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [Identity columns and CREATE TABLE](https://www.postgresql.org/docs/current/sql-createtable.html)
- [ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html)
- [Explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html)
- [Generated columns](https://www.postgresql.org/docs/current/ddl-generated-columns.html)
- [CREATE DOMAIN](https://www.postgresql.org/docs/current/sql-createdomain.html)
- [Date/time types](https://www.postgresql.org/docs/current/datatype-datetime.html)

Next: [08 - DML, Upserts and Transactions](../08-dml-upserts-and-transactions/tutorial.md)
