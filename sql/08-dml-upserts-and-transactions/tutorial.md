# 08 - DML, Upserts and Transactions: Complete Tutorial

> [!NOTE]
> **Audience:** learners who can write a `SELECT` and want to change data safely, and anyone preparing for transaction and concurrency interview questions.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** examples run on the shared dataset or on small scratch tables created here. Concurrency examples use two `psql` windows.
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql`. Blocks labeled **Session A** and **Session B** must be run in two separate `psql` windows, in the order shown.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with chapter 12.

## Table of contents

- [0. Setup](#0-setup)
- [1. INSERT: adding rows (Beginner)](#1-insert-adding-rows-beginner)
- [2. UPDATE, DELETE and RETURNING (Beginner)](#2-update-delete-and-returning-beginner)
- [3. UPDATE ... FROM and DELETE ... USING (Intermediate)](#3-update--from-and-delete--using-intermediate)
- [4. Transactions and ACID (Intermediate)](#4-transactions-and-acid-intermediate)
- [5. Upserts with ON CONFLICT (Intermediate)](#5-upserts-with-on-conflict-intermediate)
- [6. MERGE (Intermediate)](#6-merge-intermediate)
- [7. Savepoints (Intermediate)](#7-savepoints-intermediate)
- [8. Isolation levels and anomalies (Advanced)](#8-isolation-levels-and-anomalies-advanced)
- [9. Row locks: FOR UPDATE, NOWAIT and SKIP LOCKED (Advanced)](#9-row-locks-for-update-nowait-and-skip-locked-advanced)
- [10. Deadlocks (Advanced)](#10-deadlocks-advanced)
- [11. MVCC, dead tuples and VACUUM (Advanced)](#11-mvcc-dead-tuples-and-vacuum-advanced)
- [12. Solving this section's programming problems](#12-solving-this-sections-programming-problems)
- [13. Interview Q&A](#13-interview-qa)
- [14. Cheat sheet, common mistakes and further reading](#14-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md) (`\i schema.sql`). Changes to the shared tables below are wrapped in `BEGIN; ... ROLLBACK;`; other examples use scratch tables.

> [!TIP]
> Re-running `schema.sql` resets the shared tables but not scratch tables. For a completely clean start run `DROP SCHEMA public CASCADE; CREATE SCHEMA public;` and then load `schema.sql` again.

## 1. INSERT: adding rows (Beginner)

### 1.1 Analogy: filing a new card

`INSERT` is putting a new index card into a drawer. Name the columns you are filling; the rest take their defaults.

```sql
CREATE TABLE tasks (
    task_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title   TEXT NOT NULL,
    status  TEXT NOT NULL DEFAULT 'todo'
);
INSERT INTO tasks (title) VALUES ('write report');
INSERT INTO tasks (title, status) VALUES ('email Bob', 'doing'), ('book room', 'todo');
SELECT * FROM tasks ORDER BY task_id;
```

```output
CREATE TABLE
INSERT 0 1
INSERT 0 2
 task_id |    title     | status
---------+--------------+--------
       1 | write report | todo
       2 | email Bob    | doing
       3 | book room    | todo
(3 rows)
```

You can also insert the result of a query (copying data between tables):

```sql
CREATE TABLE early_staff (LIKE employees);
INSERT INTO early_staff SELECT * FROM employees WHERE hire_date < '2019-01-01';
SELECT emp_id, name FROM early_staff ORDER BY emp_id;
```

```output
CREATE TABLE
INSERT 0 2
 emp_id | name
--------+-------
      1 | Alice
      5 | Eve
(2 rows)
```

**Common mistake:** `INSERT INTO t VALUES (...)` without a column list. It works until someone adds a column, then breaks or silently misaligns. Always list the columns.

**Your turn:** insert a task titled `'plan trip'` with status `'doing'`.

<details>
<summary>Answer</summary>

```sql
INSERT INTO tasks (title, status) VALUES ('plan trip', 'doing');
SELECT count(*) AS total FROM tasks;
```

```output
INSERT 0 1
 total
-------
     4
(1 row)
```

</details>

## 2. UPDATE, DELETE and RETURNING (Beginner)

### 2.1 Analogy: editing and shredding cards

`UPDATE` rewrites fields on cards that match a condition; `DELETE` shreds matching cards. Both act on **every row** if you omit `WHERE`.

```sql
UPDATE tasks SET status = 'done' WHERE title = 'email Bob';
DELETE FROM tasks WHERE status = 'todo' AND title = 'book room';
SELECT * FROM tasks ORDER BY task_id;
```

```output
UPDATE 1
DELETE 1
 task_id |    title     | status
---------+--------------+--------
       1 | write report | todo
       2 | email Bob    | done
       4 | plan trip    | doing
(3 rows)
```

### 2.2 RETURNING: get the rows you just changed

`RETURNING` (a PostgreSQL feature) hands back the affected rows from `INSERT`, `UPDATE` or `DELETE`, saving a second query. It is especially useful for generated values and for audit trails:

```sql
INSERT INTO tasks (title) VALUES ('water plants') RETURNING task_id, title, status;
```

```output
 task_id |    title     | status
---------+--------------+--------
       5 | water plants | todo
(1 row)

INSERT 0 1
```

```sql
UPDATE tasks SET status = 'done' WHERE title = 'water plants' RETURNING task_id, status;
```

```output
 task_id | status
---------+--------
       5 | done
(1 row)

UPDATE 1
```

```sql
DELETE FROM tasks WHERE status = 'done' RETURNING task_id, title;
```

```output
 task_id |    title
---------+--------------
       2 | email Bob
       5 | water plants
(2 rows)

DELETE 2
```

### 2.3 DELETE versus TRUNCATE

`DELETE` removes chosen rows one by one (supports `WHERE` and `RETURNING`, fires row triggers, leaves dead rows for `VACUUM`). `TRUNCATE` discards all rows at once by swapping the underlying file, so it is far faster on big tables, takes an `ACCESS EXCLUSIVE` lock, has no `WHERE`, and does not fire row triggers. Both are transactional in PostgreSQL. `TRUNCATE ... RESTART IDENTITY` also resets sequences.

> [!WARNING]
> `UPDATE` or `DELETE` without `WHERE` hits every row. A safe habit: write the `WHERE` first, or run `BEGIN;` and check the `UPDATE n` count before `COMMIT`.

```sql
BEGIN;
UPDATE employees SET salary = 0;
SELECT count(*) AS zero_salaries FROM employees WHERE salary = 0;
ROLLBACK;
SELECT count(*) AS zero_salaries FROM employees WHERE salary = 0;
```

```output
BEGIN
UPDATE 10
 zero_salaries
---------------
            10
(1 row)

ROLLBACK
 zero_salaries
---------------
             0
(1 row)
```

**Common mistake:** assuming the second `SELECT` of a changed row happens inside the same snapshot as your edit; `RETURNING` is the reliable way to see what *your* statement changed.

**Your turn:** delete the task `'plan trip'` and return its `task_id`.

<details>
<summary>Answer</summary>

```sql
DELETE FROM tasks WHERE title = 'plan trip' RETURNING task_id;
```

```output
 task_id
---------
       4
(1 row)

DELETE 1
```

</details>

## 3. UPDATE ... FROM and DELETE ... USING (Intermediate)

### 3.1 Analogy: looking something up on another list while editing

Sometimes the rule for changing a row lives in another table: "give a raise to everyone in the Sales department". `UPDATE ... FROM` lets you join to other tables inside the `UPDATE`.

```sql
BEGIN;
UPDATE employees e
SET salary = e.salary * 1.05
FROM departments d
WHERE d.dept_id = e.dept_id AND d.dept_name = 'HR'
RETURNING e.name, e.salary;
ROLLBACK;
```

```output
BEGIN
 name  |  salary
-------+----------
 Heidi | 73500.00
 Ivan  | 63000.00
(2 rows)

UPDATE 2
ROLLBACK
```

The same change as a **correlated subquery** (no join syntax, but you must repeat the lookup for every column you set):

```sql
BEGIN;
UPDATE employees e
SET salary = e.salary * 1.05
WHERE e.dept_id = (SELECT d.dept_id FROM departments d WHERE d.dept_name = 'HR')
RETURNING e.name, e.salary;
ROLLBACK;
```

```output
BEGIN
 name  |  salary
-------+----------
 Heidi | 73500.00
 Ivan  | 63000.00
(2 rows)

UPDATE 2
ROLLBACK
```

| | `UPDATE ... FROM` | Correlated subquery |
|---|---|---|
| Style | Join (PostgreSQL extension) | Standard SQL |
| Columns from the other table | Easy, any number | One subquery per column |
| Multiple matches in the other table | One arbitrary match is applied (no error) | Error if a scalar subquery returns more than one row |
| Rows with no match | Left untouched (inner join semantics) | Set to `NULL` if the subquery is in `SET` |

`DELETE ... USING` is the delete counterpart:

```sql
BEGIN;
DELETE FROM order_items oi USING orders o
WHERE oi.order_id = o.order_id AND o.status = 'cancelled'
RETURNING oi.item_id;
ROLLBACK;
```

```output
BEGIN
 item_id
---------
       6
(1 row)

DELETE 1
ROLLBACK
```

> [!CAUTION]
> With `UPDATE ... FROM`, if several `FROM` rows match one target row, only one of them is used and you do not know which. Make the join condition unique.

**Common mistake:** writing `UPDATE ... FROM` and forgetting the join condition: every target row joins to every `FROM` row.

**Your turn:** use `UPDATE ... FROM` to set every employee in Engineering to the salary `100000`, returning names (in a transaction you roll back).

<details>
<summary>Answer</summary>

```sql
BEGIN;
UPDATE employees e SET salary = 100000
FROM departments d
WHERE d.dept_id = e.dept_id AND d.dept_name = 'Engineering'
RETURNING e.name, e.salary;
ROLLBACK;
```

```output
BEGIN
 name  |  salary
-------+-----------
 Alice | 100000.00
 Bob   | 100000.00
 Carol | 100000.00
 Dave  | 100000.00
(4 rows)

UPDATE 4
ROLLBACK
```

</details>

## 4. Transactions and ACID (Intermediate)

### 4.1 Analogy: a bank transfer

Moving 30 from account 1 to account 2 is two steps (subtract, add). If the power fails between them, money vanishes. A **transaction** groups steps into one all-or-nothing unit: `BEGIN` starts, `COMMIT` makes everything permanent, `ROLLBACK` undoes everything.

```sql
CREATE TABLE wallet (
    id      INT PRIMARY KEY,
    balance INT NOT NULL CHECK (balance >= 0)
);
INSERT INTO wallet VALUES (1, 100), (2, 50);
BEGIN;
UPDATE wallet SET balance = balance - 30 WHERE id = 1;
UPDATE wallet SET balance = balance + 30 WHERE id = 2;
SELECT * FROM wallet ORDER BY id;
ROLLBACK;
SELECT * FROM wallet ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 2
BEGIN
UPDATE 1
UPDATE 1
 id | balance
----+---------
  1 |      70
  2 |      80
(2 rows)

ROLLBACK
 id | balance
----+---------
  1 |     100
  2 |      50
(2 rows)
```

Inside the transaction you see your changes; after `ROLLBACK` they are gone. Without `BEGIN`, `psql` runs in **autocommit** mode: every statement is its own transaction.

### 4.2 ACID

| Letter | Meaning | How PostgreSQL delivers it |
|--------|---------|----------------------------|
| **A**tomicity | All steps happen or none | Rollback via MVCC row versions |
| **C**onsistency | Data moves from one valid state to another | Constraints (`CHECK`, `FOREIGN KEY`, ...) enforced |
| **I**solation | Concurrent transactions do not see each other's half-done work | MVCC snapshots and locks |
| **D**urability | Committed data survives a crash | Write-ahead log (WAL) flushed at commit |

### 4.3 When a statement fails

An error inside a transaction **aborts the whole transaction**. Until you `ROLLBACK`, every further command is rejected:

```sql
BEGIN;
UPDATE wallet SET balance = balance - 30 WHERE id = 1;
UPDATE wallet SET balance = balance - 500 WHERE id = 1;
SELECT 1;
ROLLBACK;
SELECT balance FROM wallet WHERE id = 1;
```

```output
BEGIN
UPDATE 1
ERROR:  new row for relation "wallet" violates check constraint "wallet_balance_check"
DETAIL:  Failing row contains (1, -430).
ERROR:  current transaction is aborted, commands ignored until end of transaction block
ROLLBACK
 balance
---------
     100
(1 row)
```

Atomicity at work: the first successful update was undone as well.

**Common mistake:** forgetting `COMMIT` and leaving a session "idle in transaction", which holds locks and blocks other sessions and `VACUUM`. Always end transactions promptly.

**Your turn:** transfer 20 from wallet 2 to wallet 1 and commit; show the balances.

<details>
<summary>Answer</summary>

```sql
BEGIN;
UPDATE wallet SET balance = balance - 20 WHERE id = 2;
UPDATE wallet SET balance = balance + 20 WHERE id = 1;
COMMIT;
SELECT * FROM wallet ORDER BY id;
```

```output
BEGIN
UPDATE 1
UPDATE 1
COMMIT
 id | balance
----+---------
  1 |     120
  2 |      30
(2 rows)
```

</details>

## 5. Upserts with ON CONFLICT (Intermediate)

### 5.1 Analogy: signing in at a visitors' book

"If this visitor already has a line, update it; otherwise add a new line." An **upsert** is insert-or-update in one atomic statement. It needs a unique index or constraint to detect the "already exists" case.

```sql
CREATE TABLE stock_demo (product_id INT PRIMARY KEY, stock INT NOT NULL);
INSERT INTO stock_demo VALUES (1, 10), (2, 5);

INSERT INTO stock_demo VALUES (1, 3)
ON CONFLICT (product_id) DO NOTHING;
SELECT * FROM stock_demo ORDER BY product_id;
```

```output
CREATE TABLE
INSERT 0 2
INSERT 0 0
 product_id | stock
------------+-------
          1 |    10
          2 |     5
(2 rows)
```

`DO NOTHING` silently skips the conflicting row (the tag shows `INSERT 0 0`). `DO UPDATE` changes the existing row instead. The pseudo-table `EXCLUDED` holds the row you tried to insert:

```sql
INSERT INTO stock_demo VALUES (1, 3), (3, 7)
ON CONFLICT (product_id) DO UPDATE SET stock = stock_demo.stock + EXCLUDED.stock
RETURNING product_id, stock;
```

```output
 product_id | stock
------------+-------
          1 |    13
          3 |     7
(2 rows)

INSERT 0 2
```

Row 1 existed, so its stock became 10 + 3; row 3 was new and was inserted with 7. Both were handled in one statement, safely under concurrency (two sessions upserting the same key will not both insert).

Add a `WHERE` to update only in some cases:

```sql
INSERT INTO stock_demo VALUES (2, 1)
ON CONFLICT (product_id) DO UPDATE SET stock = EXCLUDED.stock
WHERE stock_demo.stock < EXCLUDED.stock;
SELECT * FROM stock_demo ORDER BY product_id;
```

```output
INSERT 0 0
 product_id | stock
------------+-------
          1 |    13
          2 |     5
          3 |     7
(3 rows)
```

The conflicting row had stock 5, which is not less than 1, so nothing changed.

> [!NOTE]
> An `ON CONFLICT DO UPDATE` cannot hit the same target row twice in one statement ("command cannot affect row a second time"). Aggregate duplicate input rows first.

**Common mistake:** doing "SELECT, then INSERT or UPDATE" in application code. Two sessions can both see "missing" and both insert, causing duplicate-key errors. Use `ON CONFLICT`.

**Your turn:** upsert `(4, 20)` so a new product is inserted but an existing one is left unchanged.

<details>
<summary>Answer</summary>

```sql
INSERT INTO stock_demo VALUES (4, 20) ON CONFLICT (product_id) DO NOTHING;
SELECT * FROM stock_demo ORDER BY product_id;
```

```output
INSERT 0 1
 product_id | stock
------------+-------
          1 |    13
          2 |     5
          3 |     7
          4 |    20
(4 rows)
```

</details>

## 6. MERGE (Intermediate)

### 6.1 Analogy: reconciling two ledgers

`MERGE` (PostgreSQL 15+, SQL standard) compares a target table against a source and, per row, decides to update, delete or insert. Think of reconciling a delivery note against your stock book line by line.

```sql
MERGE INTO stock_demo s
USING (VALUES (1, 3), (5, 8)) AS v (product_id, qty)
ON s.product_id = v.product_id
WHEN MATCHED THEN UPDATE SET stock = s.stock + v.qty
WHEN NOT MATCHED THEN INSERT (product_id, stock) VALUES (v.product_id, v.qty);
SELECT * FROM stock_demo ORDER BY product_id;
```

```output
MERGE 2
 product_id | stock
------------+-------
          1 |    16
          2 |     5
          3 |     7
          4 |    20
          5 |     8
(5 rows)
```

`WHEN MATCHED ... DELETE` and conditions such as `WHEN MATCHED AND v.qty = 0 THEN DELETE` are also allowed.

| | `ON CONFLICT` | `MERGE` |
|---|---|---|
| Needs unique index | Yes | No (any `ON` condition) |
| Concurrency | Atomic: guaranteed insert-or-update, no spurious failures | Can raise unique violation or no-match races under concurrent inserts |
| Actions | Insert, then update or nothing | Insert, update, delete, do nothing, with conditions |
| `RETURNING` | Yes | Not in PostgreSQL 16 (added in 17) |

**Common mistake:** assuming `MERGE` is a drop-in, race-free replacement for `ON CONFLICT`. For high-concurrency single-key upserts `ON CONFLICT` is the safer tool.

**Your turn:** write a `MERGE` that deletes products from `stock_demo` whose incoming quantity is 0, using source `(5, 0)`.

<details>
<summary>Answer</summary>

```sql
MERGE INTO stock_demo s
USING (VALUES (5, 0)) AS v (product_id, qty)
ON s.product_id = v.product_id
WHEN MATCHED AND v.qty = 0 THEN DELETE;
SELECT product_id FROM stock_demo ORDER BY product_id;
```

```output
MERGE 1
 product_id
------------
          1
          2
          3
          4
(4 rows)
```

</details>

## 7. Savepoints (Intermediate)

### 7.1 Analogy: a save point in a video game

A **savepoint** is a checkpoint inside a transaction. If something goes wrong later, you roll back to the checkpoint without throwing away the earlier work.

```sql
CREATE TABLE sp_demo (id INT PRIMARY KEY, note TEXT);
BEGIN;
INSERT INTO sp_demo VALUES (1, 'kept');
SAVEPOINT before_risky;
INSERT INTO sp_demo VALUES (1, 'duplicate');
ROLLBACK TO SAVEPOINT before_risky;
INSERT INTO sp_demo VALUES (2, 'also kept');
COMMIT;
SELECT * FROM sp_demo ORDER BY id;
```

```output
CREATE TABLE
BEGIN
INSERT 0 1
SAVEPOINT
ERROR:  duplicate key value violates unique constraint "sp_demo_pkey"
DETAIL:  Key (id)=(1) already exists.
ROLLBACK
INSERT 0 1
COMMIT
 id |   note
----+-----------
  1 | kept
  2 | also kept
(2 rows)
```

The failed insert aborted the transaction, but `ROLLBACK TO SAVEPOINT` revived it. Use `RELEASE SAVEPOINT name` to discard a checkpoint you no longer need. Savepoints power batch loaders that skip bad rows, and PL/pgSQL `EXCEPTION` blocks use them internally.

**Common mistake:** creating a savepoint per row in a very large loop. Each one is a subtransaction with overhead.

**Your turn:** after the transaction above, what does the table contain if you had forgotten `ROLLBACK TO SAVEPOINT` and run `COMMIT` directly?

<details>
<summary>Answer</summary>

`COMMIT` on an aborted transaction performs a rollback, so the table would contain nothing (even the `'kept'` row would be lost).

</details>

## 8. Isolation levels and anomalies (Advanced)

### 8.1 Analogy: reading a newspaper while it is being reprinted

Isolation decides what you see while other people change data. Concurrency anomalies:

- **Dirty read:** you read data another transaction has not committed (and may roll back).
- **Non-repeatable read:** you read a row twice and get different values because someone committed a change in between.
- **Phantom read:** you run the same query twice and a different *set* of rows comes back because someone inserted or deleted matching rows.
- **Serialization anomaly:** the result is impossible in any one-at-a-time ordering of the transactions.

| Level | Dirty read | Non-repeatable read | Phantom read | Serialization anomaly |
|-------|-----------|---------------------|--------------|-----------------------|
| `READ UNCOMMITTED` (behaves as Read Committed in PostgreSQL) | No | Possible | Possible | Possible |
| `READ COMMITTED` (default) | No | Possible | Possible | Possible |
| `REPEATABLE READ` | No | No | No (in PostgreSQL) | Possible |
| `SERIALIZABLE` | No | No | No | No |

PostgreSQL never allows dirty reads. Its `REPEATABLE READ` is snapshot isolation, so it also prevents phantoms (stricter than the SQL standard requires).

### 8.2 Non-repeatable read under READ COMMITTED

Setup (any session):

```sql
CREATE TABLE wallet2 (id INT PRIMARY KEY, balance INT NOT NULL);
INSERT INTO wallet2 VALUES (1, 100), (2, 50);
```

```output
CREATE TABLE
INSERT 0 2
```

**Session A**

```sql
-- Session A
BEGIN;
SELECT balance FROM wallet2 WHERE id = 1;
```

```output
BEGIN
 balance
---------
     100
(1 row)
```

**Session B**

```sql
-- Session B
UPDATE wallet2 SET balance = 999 WHERE id = 1;
```

```output
UPDATE 1
```

**Session A** (same transaction, still open)

```sql
-- Session A
SELECT balance FROM wallet2 WHERE id = 1;
COMMIT;
```

```output
 balance
---------
     999

COMMIT
```

Each statement in a `READ COMMITTED` transaction gets a fresh snapshot, so Session A saw the committed 999: the same query returned different answers inside one transaction.

### 8.3 REPEATABLE READ: one snapshot for the whole transaction

Repeat with Session A using `REPEATABLE READ` (first reset the balance to 100 with an `UPDATE`):

**Session A**

```sql
-- Session A
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT balance FROM wallet2 WHERE id = 1;
```

```output
BEGIN
 balance
---------
     100
(1 row)
```

**Session B**

```sql
-- Session B
UPDATE wallet2 SET balance = 999 WHERE id = 1;
```

```output
UPDATE 1
```

**Session A**

```sql
-- Session A
SELECT balance FROM wallet2 WHERE id = 1;
UPDATE wallet2 SET balance = balance + 1 WHERE id = 1;
ROLLBACK;
```

```output
 balance
---------
     100
(1 row)

ERROR:  could not serialize access due to concurrent update
ROLLBACK
```

Session A keeps seeing 100 (its snapshot), but when it tries to modify a row that changed after its snapshot, PostgreSQL aborts it. The application must **retry** the whole transaction. `SERIALIZABLE` adds detection of subtler read/write conflicts and also needs retry logic.

### 8.4 Phantoms

Under `READ COMMITTED`, a second `count(*)` after another session inserts a matching row changes; under `REPEATABLE READ` it does not:

**Session A**

```sql
-- Session A
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT count(*) FROM wallet2;
```

```output
BEGIN
 count
-------
     2
(1 row)
```

**Session B**

```sql
-- Session B
INSERT INTO wallet2 VALUES (3, 10);
```

```output
INSERT 0 1
```

**Session A**

```sql
-- Session A
SELECT count(*) FROM wallet2;
COMMIT;
SELECT count(*) FROM wallet2;
```

```output
 count
-------
     2
(1 row)

COMMIT
 count
-------
     3
(1 row)
```

Inside the snapshot the count stays 2; after commit Session A sees the new row. (With `READ COMMITTED` the first re-count would already show 3.)

> [!TIP]
> Set the level per transaction: `BEGIN ISOLATION LEVEL SERIALIZABLE;`, or `SHOW default_transaction_isolation;` to check the default.

**Common mistake:** assuming the default isolation prevents lost updates in "read, compute in application, write back" code. Use `SELECT ... FOR UPDATE`, atomic `UPDATE ... SET x = x + 1`, or `REPEATABLE READ`/`SERIALIZABLE` with retries.

**Your turn:** which of the four anomalies can still occur at `REPEATABLE READ` in PostgreSQL?

<details>
<summary>Answer</summary>

Only serialization anomalies such as write skew (two transactions each read overlapping data and write disjoint rows, producing a result no serial order could). `SERIALIZABLE` prevents them.

</details>

## 9. Row locks: FOR UPDATE, NOWAIT and SKIP LOCKED (Advanced)

### 9.1 Analogy: reserving a library book

`SELECT ... FOR UPDATE` puts a "reserved" slip on the rows you read. Others can still read them, but anyone trying to update, delete or also lock them must wait until you commit or roll back. It closes the gap between "read the balance" and "write the new balance".

Reset the balances first (any session):

```sql
UPDATE wallet SET balance = CASE id WHEN 1 THEN 100 ELSE 50 END;
```

```output
UPDATE 2
```

**Session A**

```sql
-- Session A
BEGIN;
SELECT balance FROM wallet WHERE id = 1 FOR UPDATE;
```

```output
BEGIN
 balance
---------
     100
(1 row)
```

**Session B** (this update waits; no output appears yet)

```sql
-- Session B
BEGIN;
UPDATE wallet SET balance = balance - 30 WHERE id = 1;
```

**Session A**

```sql
-- Session A
UPDATE wallet SET balance = balance + 5 WHERE id = 1;
COMMIT;
```

```output
UPDATE 1
COMMIT
```

Session B now unblocks and applies its change on top of A's committed value:

```output
BEGIN
UPDATE 1
```

**Session B**

```sql
-- Session B
COMMIT;
SELECT balance FROM wallet WHERE id = 1;
```

```output
COMMIT
 balance
---------
      75
(1 row)
```

(Starting from 100: 100 + 5 - 30 = 75, so no update was lost.)

### 9.2 NOWAIT and SKIP LOCKED

- `FOR UPDATE NOWAIT`: raise an error immediately instead of waiting.
- `FOR UPDATE SKIP LOCKED`: silently skip rows that are locked. This turns a table into a **job queue** where many workers each grab different rows without blocking each other.

```sql
CREATE TABLE jobs (
    job_id  INT PRIMARY KEY,
    payload TEXT,
    done    BOOLEAN NOT NULL DEFAULT false
);
INSERT INTO jobs (job_id, payload) VALUES (1, 'email'), (2, 'resize'), (3, 'report');
```

```output
CREATE TABLE
INSERT 0 3
```

**Worker A**

```sql
-- Session A
BEGIN;
SELECT job_id, payload FROM jobs WHERE NOT done ORDER BY job_id FOR UPDATE SKIP LOCKED LIMIT 1;
```

```output
BEGIN
 job_id | payload
--------+---------
      1 | email
(1 row)
```

**Worker B** (job 1 is locked, so it gets job 2 immediately)

```sql
-- Session B
BEGIN;
SELECT job_id, payload FROM jobs WHERE NOT done ORDER BY job_id FOR UPDATE SKIP LOCKED LIMIT 1;
```

```output
BEGIN
 job_id | payload
--------+---------
      2 | resize
(1 row)
```

**Worker B** with `NOWAIT` instead fails fast:

```sql
-- Session B
SELECT job_id FROM jobs WHERE NOT done ORDER BY job_id FOR UPDATE NOWAIT;
ROLLBACK;
```

```output
ERROR:  could not obtain lock on row in relation "jobs"
ROLLBACK
```

Each worker finishes with `UPDATE jobs SET done = true WHERE job_id = ...; COMMIT;`. If a worker crashes, its transaction rolls back and the lock disappears, so the job returns to the queue automatically.

> [!NOTE]
> Row locks are stored in the row itself (not in a lock table), so locking many rows does not exhaust memory. Writers never block readers in PostgreSQL's MVCC; plain `SELECT` takes no row lock.

**Common mistake:** `SELECT ... FOR UPDATE` without `ORDER BY` in a multi-row case. Sessions can lock rows in different orders and deadlock (chapter 10).

**Your turn:** which clause would you add so a worker takes the oldest unprocessed job and ignores locked ones?

<details>
<summary>Answer</summary>

`ORDER BY job_id FOR UPDATE SKIP LOCKED LIMIT 1` (as above).

</details>

## 10. Deadlocks (Advanced)

### 10.1 Analogy: two cars at a narrow bridge

Car A holds the left lane and needs the right; car B holds the right lane and needs the left. Neither can proceed. In a database, two transactions each hold a lock the other needs.

PostgreSQL waits `deadlock_timeout` (default 1 second), detects the cycle, and **aborts one transaction** so the other can finish. Reproduce it with the `wallet` table. Reset the balances first (any session):

```sql
UPDATE wallet SET balance = CASE id WHEN 1 THEN 100 ELSE 50 END;
```

```output
UPDATE 2
```

**Session A**

```sql
-- Session A
BEGIN;
UPDATE wallet SET balance = balance - 10 WHERE id = 1;
```

```output
BEGIN
UPDATE 1
```

**Session B**

```sql
-- Session B
BEGIN;
UPDATE wallet SET balance = balance - 5 WHERE id = 2;
```

```output
BEGIN
UPDATE 1
```

**Session A** (waits for B's lock on row 2)

```sql
-- Session A
UPDATE wallet SET balance = balance + 10 WHERE id = 2;
```

**Session B** (now each waits for the other; after about a second PostgreSQL steps in)

```sql
-- Session B
UPDATE wallet SET balance = balance + 5 WHERE id = 1;
```

```output
ERROR:  deadlock detected
DETAIL:  Process 6919 waits for ShareLock on transaction 1921; blocked by process 6905.
Process 6905 waits for ShareLock on transaction 1922; blocked by process 6919.
HINT:  See server log for query details.
CONTEXT:  while updating tuple (0,1) in relation "wallet"
```

(Process ids and transaction numbers will differ on your machine.) Session B was chosen as the victim; Session A's pending update now completes (`UPDATE 1`). Finish up:

**Session B**: `ROLLBACK;` **Session A**:

```sql
-- Session A
COMMIT;
SELECT * FROM wallet ORDER BY id;
```

```output
COMMIT
 id | balance
----+---------
  1 |      90
  2 |      60
(2 rows)
```

**How to prevent deadlocks**

1. Always touch rows in a **consistent order** (for example `ORDER BY id`, or lowest account id first in a transfer).
2. Keep transactions short.
3. Take stronger locks early (`SELECT ... FOR UPDATE` in a known order).
4. Be ready to **retry** the victim transaction; the error code is `40P01`.

**Common mistake:** treating a deadlock error as a database bug. It is an application ordering bug; the database is correctly refusing to wait forever.

**Your turn:** transfers A to B and B to A run at the same time. How do you make them deadlock-proof?

<details>
<summary>Answer</summary>

Lock the two accounts in a fixed order in both transactions, for example `SELECT ... FROM wallet WHERE id IN (1, 2) ORDER BY id FOR UPDATE;` before updating either.

</details>

## 11. MVCC, dead tuples and VACUUM (Advanced)

### 11.1 Analogy: a ledger where you never erase, only cross out and rewrite

MVCC (multi-version concurrency control) means PostgreSQL never overwrites a row in place. An `UPDATE` writes a **new version** of the row and marks the old version as expired; a `DELETE` just marks the version as expired. Each version records which transactions may see it (`xmin` = creating transaction, `xmax` = deleting/updating transaction). Readers use a snapshot and see only versions valid for them, so readers never block writers.

The hidden column `ctid` shows a version's physical position (page, slot). Watch it change on update:

```sql
CREATE TABLE mvcc_demo (id INT PRIMARY KEY, v INT);
INSERT INTO mvcc_demo VALUES (1, 10);
SELECT ctid, id, v FROM mvcc_demo;
UPDATE mvcc_demo SET v = 11 WHERE id = 1;
SELECT ctid, id, v FROM mvcc_demo;
```

```output
CREATE TABLE
INSERT 0 1
 ctid  | id | v
-------+----+----
 (0,1) |  1 | 10
(1 row)

UPDATE 1
 ctid  | id | v
-------+----+----
 (0,2) |  1 | 11
(1 row)
```

The row moved from slot `(0,1)` to `(0,2)`: the old version still sits on the page as a **dead tuple** once no transaction can see it any more.

### 11.2 Dead tuples, bloat and VACUUM

Dead tuples waste space and slow scans ("bloat"). `VACUUM` scans the table, marks dead tuples' space reusable, updates the visibility map and freezes old transaction ids. Plain `VACUUM` does not shrink the file (it only returns space to the table for reuse); `VACUUM FULL` rewrites the table and shrinks it but takes an `ACCESS EXCLUSIVE` lock. **Autovacuum** runs `VACUUM` and `ANALYZE` in the background automatically.

Watch table size (in 8 kB pages) as we create and clean up garbage:

```sql
CREATE TABLE bloat_demo (id INT, n INT);
INSERT INTO bloat_demo SELECT g, 0 FROM generate_series(1, 10000) AS g;
SELECT pg_relation_size('bloat_demo') / 8192 AS pages;
UPDATE bloat_demo SET n = n + 1;
UPDATE bloat_demo SET n = n + 1;
SELECT pg_relation_size('bloat_demo') / 8192 AS pages_after_updates;
VACUUM bloat_demo;
SELECT pg_relation_size('bloat_demo') / 8192 AS pages_after_vacuum;
VACUUM FULL bloat_demo;
SELECT pg_relation_size('bloat_demo') / 8192 AS pages_after_vacuum_full;
```

```output
CREATE TABLE
INSERT 0 10000
 pages
-------
    45
(1 row)

UPDATE 10000
UPDATE 10000
 pages_after_updates
---------------------
                 133
(1 row)

VACUUM
 pages_after_vacuum
--------------------
                133
(1 row)

VACUUM
 pages_after_vacuum_full
-------------------------
                      45
(1 row)
```

Two updates tripled the size, plain `VACUUM` left the file the same size (the space is reusable, not returned to the OS), and `VACUUM FULL` shrank it back. Exact page counts depend on the PostgreSQL version and row width, but the pattern (grow, stay, shrink) is the point.

> [!IMPORTANT]
> A long-running or forgotten open transaction prevents `VACUUM` from removing dead tuples newer than its snapshot, so one idle-in-transaction session can bloat a whole database.

**Common mistake:** running `VACUUM FULL` routinely on a busy table; it blocks all access. Tune autovacuum instead and reserve `VACUUM FULL` (or `pg_repack`) for rare cleanups.

**Your turn:** after `DELETE FROM bloat_demo WHERE id > 5000`, does `pg_relation_size` shrink immediately? What would?

<details>
<summary>Answer</summary>

No: deleted rows become dead tuples inside the same pages. Plain `VACUUM` marks the space reusable (it may truncate empty pages at the very end of the file); `VACUUM FULL` rewrites the file compactly.

```sql
DELETE FROM bloat_demo WHERE id > 5000;
SELECT pg_relation_size('bloat_demo') / 8192 AS pages_after_delete;
```

```output
DELETE 5000
 pages_after_delete
--------------------
                 45
(1 row)
```

</details>

## 12. Solving this section's programming problems

### 1. Insert or Add to Stock Using an Upsert

**Hints.**
- You need a unique target for `ON CONFLICT`: the primary key `product_id`.
- On conflict, add the incoming quantity: `stock = inventory.stock + EXCLUDED.stock`.
- The README says a new product is "simply inserted", so also try a second upsert for `(3, 4)`.

**Edge cases.** Qualify the existing column with the table name (`inventory.stock`); an unqualified `stock` is ambiguous. `DO NOTHING` would not add to stock.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE inventory (product_id INT PRIMARY KEY, stock INT NOT NULL);
INSERT INTO inventory VALUES (1, 10), (2, 5);

INSERT INTO inventory VALUES (1, 3)
ON CONFLICT (product_id) DO UPDATE SET stock = inventory.stock + EXCLUDED.stock;

SELECT product_id, stock FROM inventory ORDER BY product_id;
```

```output
CREATE TABLE
INSERT 0 2
INSERT 0 1
 product_id | stock
------------+-------
          1 |    13
          2 |     5
(2 rows)
```

</details>

### 2. Give Sales Employees a 10 Percent Raise and Return the New Salaries

**Hints.**
- `UPDATE employees e SET ... FROM departments d WHERE d.dept_id = e.dept_id AND d.dept_name = 'Sales'`.
- `RETURNING` cannot be ordered, so wrap the update in a CTE: `WITH raised AS (UPDATE ... RETURNING e.emp_id, e.name, e.salary) SELECT name, salary FROM raised ORDER BY emp_id`.
- Wrap everything in `BEGIN; ... ROLLBACK;`.

**Edge cases.** `salary * 1.10` on `NUMERIC(10,2)` keeps two decimals. Judy has no department and is not touched because `FROM` joins are inner joins.

<details>
<summary>Reference solution</summary>

```sql
BEGIN;
WITH raised AS (
    UPDATE employees e
    SET salary = e.salary * 1.10
    FROM departments d
    WHERE d.dept_id = e.dept_id AND d.dept_name = 'Sales'
    RETURNING e.emp_id, e.name, e.salary
)
SELECT name, salary FROM raised ORDER BY emp_id;
ROLLBACK;
```

```output
BEGIN
 name  |  salary
-------+-----------
 Eve   | 121000.00
 Frank |  88000.00
 Grace |  88000.00
(3 rows)

ROLLBACK
```

</details>

### 3. Show That a Rolled Back Transfer Leaves Balances Unchanged

**Hints.**
- Two `UPDATE` statements inside one `BEGIN`.
- `ROLLBACK`, select, then repeat with `COMMIT`.
- Check balances after each end.

**Edge cases.** Add a `CHECK (balance >= 0)` to see an overdraft abort the whole transfer. Do not forget to `COMMIT` in the second run or the change is lost on disconnect.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE accounts (id INT PRIMARY KEY, balance INT NOT NULL);
INSERT INTO accounts VALUES (1, 100), (2, 50);

BEGIN;
UPDATE accounts SET balance = balance - 30 WHERE id = 1;
UPDATE accounts SET balance = balance + 30 WHERE id = 2;
ROLLBACK;
SELECT id, balance FROM accounts ORDER BY id;

BEGIN;
UPDATE accounts SET balance = balance - 30 WHERE id = 1;
UPDATE accounts SET balance = balance + 30 WHERE id = 2;
COMMIT;
SELECT id, balance FROM accounts ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 2
BEGIN
UPDATE 1
UPDATE 1
ROLLBACK
 id | balance
----+---------
  1 |     100
  2 |      50
(2 rows)

BEGIN
UPDATE 1
UPDATE 1
COMMIT
 id | balance
----+---------
  1 |      70
  2 |      80
(2 rows)
```

</details>

### 4. Delete the Items of Cancelled Orders and Return What Was Removed

**Hints.**
- `DELETE FROM order_items oi USING orders o WHERE oi.order_id = o.order_id AND o.status = 'cancelled'`.
- Add `RETURNING oi.item_id, oi.order_id`.
- Roll back so the shared data is untouched.

**Edge cases.** A `WHERE oi.order_id IN (SELECT order_id FROM orders WHERE status = 'cancelled')` form works too. Neither form touches `orders` rows, so the foreign key is not violated.

<details>
<summary>Reference solution</summary>

```sql
BEGIN;
DELETE FROM order_items oi
USING orders o
WHERE oi.order_id = o.order_id AND o.status = 'cancelled'
RETURNING oi.item_id, oi.order_id;
ROLLBACK;
```

```output
BEGIN
 item_id | order_id
---------+----------
       6 |        4
(1 row)

DELETE 1
ROLLBACK
```

</details>

### Practice tasks

- **Rewrite question 1 with `MERGE`:** see chapter 6 (`MERGE INTO ... USING (VALUES ...) ... WHEN MATCHED THEN UPDATE ... WHEN NOT MATCHED THEN INSERT`).
- **Reproduce a deadlock using two `psql` sessions:** follow chapter 10 step by step.
- **Job queue with `FOR UPDATE SKIP LOCKED`:** follow chapter 9.2 and have each worker mark its job `done` before committing.

## 13. Interview Q&A

### Easy

**1. What does ACID stand for?**
Atomicity (all or nothing), Consistency (constraints keep data valid), Isolation (concurrent transactions do not interfere), Durability (committed data survives crashes, via the WAL).
*Probe:* "Which part does the WAL provide?" Durability (and crash recovery); atomicity comes from MVCC row versions plus commit status.

**2. What do `BEGIN`, `COMMIT` and `ROLLBACK` do?**
`BEGIN` opens a transaction, `COMMIT` makes its changes permanent and visible, `ROLLBACK` discards them. Without `BEGIN`, `psql` and most drivers autocommit each statement. An error inside a transaction puts it in an aborted state until `ROLLBACK`.
*Probe:* "What happens if the connection drops mid-transaction?" It is rolled back.

**3. What does `RETURNING` do?**
Returns columns from the rows affected by `INSERT`, `UPDATE` or `DELETE` in the same statement, avoiding a second query and race conditions. Common for generated ids and audit.
*Probe:* "Can you use it inside a CTE?" Yes: `WITH x AS (UPDATE ... RETURNING ...) SELECT ...`.

**4. What is the difference between `DELETE` and `TRUNCATE`?**
`DELETE` removes selected rows one by one, supports `WHERE` and `RETURNING`, fires row triggers and leaves dead tuples; `TRUNCATE` removes all rows instantly, no `WHERE`, `ACCESS EXCLUSIVE` lock, optional `RESTART IDENTITY`, no row triggers. Both are transactional in PostgreSQL.
*Probe:* "Which is faster for emptying a 100M-row table and why?" `TRUNCATE`: it replaces the file rather than touching each row.

### Medium

**1. What is `INSERT ... ON CONFLICT` (upsert) and what are `DO NOTHING` vs `DO UPDATE`?**
An atomic insert-or-update keyed on a unique index. `DO NOTHING` skips conflicting rows; `DO UPDATE SET ...` updates the existing row, with `EXCLUDED` referring to the proposed row and an optional `WHERE`.
*Probe:* "Why not SELECT then INSERT?" Race condition between sessions; `ON CONFLICT` is safe under concurrency.

**2. What are the transaction isolation levels in PostgreSQL and which anomalies does each prevent?**
`READ COMMITTED` (default; no dirty reads), `REPEATABLE READ` (also no non-repeatable reads or phantoms; snapshot isolation), `SERIALIZABLE` (no anomalies at all, may abort with serialization failure). `READ UNCOMMITTED` is accepted but behaves as `READ COMMITTED`.
*Probe:* "What must the application do at `REPEATABLE READ`/`SERIALIZABLE`?" Retry on SQLSTATE `40001`.

**3. What is a dirty read, non-repeatable read and phantom read?**
Dirty: reading uncommitted data. Non-repeatable: re-reading a row yields a different committed value. Phantom: re-running a query yields a different set of rows. See the demos in chapter 8.
*Probe:* "Can dirty reads happen in PostgreSQL?" Never.

**4. What is `SELECT ... FOR UPDATE` and `SKIP LOCKED`?**
`FOR UPDATE` locks the selected rows so others cannot update, delete or lock them until your transaction ends. `SKIP LOCKED` skips already locked rows instead of waiting, ideal for work queues; `NOWAIT` errors instead of waiting.
*Probe:* "Does `FOR UPDATE` block plain `SELECT`s?" No, readers are not blocked.

**5. How does `UPDATE ... FROM` differ from a correlated subquery update?**
`UPDATE ... FROM` joins other tables (PostgreSQL extension), makes it easy to set several columns from the joined row, and updates only matching rows. A correlated subquery is standard SQL, needs one subquery per column and errors if it returns more than one row. If several `FROM` rows match, `UPDATE ... FROM` silently picks one.
*Probe:* "What if the subquery returns no row in a `SET` clause?" The column becomes `NULL`.

### Hard

**1. What is MVCC and how does PostgreSQL keep multiple row versions?**
Multi-version concurrency control: each row version carries `xmin`/`xmax` transaction ids; updates create a new version in the same heap, and a snapshot decides which version a transaction sees. Readers do not block writers and vice versa. Old versions are cleaned by `VACUUM`.
*Probe:* "Where are old versions stored?" In the table's own heap pages (unlike undo logs in Oracle/InnoDB).

**2. Why does an `UPDATE` create dead tuples and what does `VACUUM` do?**
Because an update writes a new version and leaves the old one for transactions that may still need it. When no snapshot can see it, it is dead. `VACUUM` reclaims that space for reuse, updates the visibility map and freezes old xids; autovacuum does this automatically. `VACUUM FULL` rewrites the table.
*Probe:* "What blocks vacuum from cleaning?" Long-running or idle-in-transaction sessions and replication slots holding old snapshots.

**3. How do deadlocks happen and how does PostgreSQL resolve them?**
Two or more transactions wait on each other's locks in a cycle. After `deadlock_timeout` (1 s) PostgreSQL detects the cycle and aborts one transaction with SQLSTATE `40P01`. Avoid by consistent lock ordering and short transactions; retry the victim.
*Probe:* "Can you have a deadlock with only one table?" Yes, as in chapter 10.

**4. What does `MERGE` (PostgreSQL 15+) do and how does it differ from `ON CONFLICT`?**
`MERGE` joins a source to a target and runs `WHEN MATCHED` / `WHEN NOT MATCHED` actions (update, delete, insert, do nothing) with conditions. It needs no unique index, but under concurrency can raise errors (such as unique violations) where `ON CONFLICT` guarantees atomic insert-or-update. `RETURNING` for `MERGE` arrived in PostgreSQL 17.
*Probe:* "Which would you use for a single-key counter upsert under heavy load?" `ON CONFLICT`.

**5. What are savepoints and when are they useful?**
Named checkpoints within a transaction: `SAVEPOINT`, `ROLLBACK TO SAVEPOINT`, `RELEASE SAVEPOINT`. Useful to recover from an expected error (bad row in a batch) without aborting the whole transaction; also used by ORMs and PL/pgSQL `EXCEPTION` blocks.
*Probe:* "Cost?" Each savepoint opens a subtransaction; too many degrade performance.

## 14. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Syntax |
|------|--------|
| Insert and get id | `INSERT INTO t (a) VALUES (1) RETURNING id` |
| Upsert, skip | `INSERT ... ON CONFLICT (k) DO NOTHING` |
| Upsert, update | `INSERT ... ON CONFLICT (k) DO UPDATE SET c = EXCLUDED.c` |
| Update with join | `UPDATE t SET ... FROM u WHERE t.k = u.k` |
| Delete with join | `DELETE FROM t USING u WHERE t.k = u.k` |
| Transaction | `BEGIN; ...; COMMIT;` / `ROLLBACK;` |
| Savepoint | `SAVEPOINT s; ... ROLLBACK TO s;` |
| Isolation | `BEGIN ISOLATION LEVEL REPEATABLE READ;` |
| Lock rows | `SELECT ... FOR UPDATE [NOWAIT \| SKIP LOCKED]` |
| Merge | `MERGE INTO t USING s ON ... WHEN MATCHED ... WHEN NOT MATCHED ...` |
| Clean up | `VACUUM (ANALYZE) t;` |

**Common mistakes**

- `UPDATE`/`DELETE` without `WHERE`.
- "Read, then write" in application code with no lock, losing updates.
- Leaving transactions open (idle in transaction).
- Locking rows in inconsistent order, causing deadlocks.
- Not retrying after serialization failures (`40001`) or deadlocks (`40P01`).
- Expecting `TRUNCATE` or `VACUUM FULL` to be harmless on a busy table.
- Treating `MERGE` as identical to `ON CONFLICT`.

**Further reading**

- [INSERT (ON CONFLICT)](https://www.postgresql.org/docs/current/sql-insert.html)
- [UPDATE](https://www.postgresql.org/docs/current/sql-update.html) and [DELETE](https://www.postgresql.org/docs/current/sql-delete.html)
- [MERGE](https://www.postgresql.org/docs/current/sql-merge.html)
- [Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
- [Explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html)
- [Concurrency control (MVCC)](https://www.postgresql.org/docs/current/mvcc.html)
- [Routine vacuuming](https://www.postgresql.org/docs/current/routine-vacuuming.html)
- [Savepoints](https://www.postgresql.org/docs/current/sql-savepoint.html)

Next: [09 - Indexes and Query Performance](../09-indexes-and-query-performance/tutorial.md)
