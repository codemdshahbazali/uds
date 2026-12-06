# 09 - Indexes and Query Performance: Complete Tutorial

> [!NOTE]
> **Audience:** learners who can write joins and aggregates and now want to make queries fast, and anyone preparing for indexing and `EXPLAIN` interview questions.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** the shared dataset is too small to show index benefits, so this tutorial builds one 100,000-row scratch table in chapter 0.
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one (indexes created in one chapter still exist in the next).
2. Run every `sql` block yourself in `psql` and compare the plan with the output shown.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with chapter 13.

> [!IMPORTANT]
> Costs, timings and sometimes even plan choices depend on your machine, PostgreSQL version and settings. Most plans below use `COSTS OFF` so you can focus on the **shape** (which node types appear). Do not expect identical numbers; do expect the same node names.

## Table of contents

- [0. Setup](#0-setup)
- [1. What an index is (Beginner)](#1-what-an-index-is-beginner)
- [2. Reading EXPLAIN and EXPLAIN ANALYZE (Beginner)](#2-reading-explain-and-explain-analyze-beginner)
- [3. Sequential, index, bitmap and index-only scans (Beginner)](#3-sequential-index-bitmap-and-index-only-scans-beginner)
- [4. Composite indexes and column order (Intermediate)](#4-composite-indexes-and-column-order-intermediate)
- [5. Partial and expression indexes (Intermediate)](#5-partial-and-expression-indexes-intermediate)
- [6. Covering indexes and index-only scans (Intermediate)](#6-covering-indexes-and-index-only-scans-intermediate)
- [7. Sargable predicates (Intermediate)](#7-sargable-predicates-intermediate)
- [8. Why the planner ignores an index (Intermediate)](#8-why-the-planner-ignores-an-index-intermediate)
- [9. Index types beyond B-tree (Advanced)](#9-index-types-beyond-b-tree-advanced)
- [10. Statistics, ANALYZE and the planner (Advanced)](#10-statistics-analyze-and-the-planner-advanced)
- [11. VACUUM, bloat and CREATE INDEX CONCURRENTLY (Advanced)](#11-vacuum-bloat-and-create-index-concurrently-advanced)
- [12. Keyset versus OFFSET pagination (Advanced)](#12-keyset-versus-offset-pagination-advanced)
- [13. Solving this section's programming problems](#13-solving-this-sections-programming-problems)
- [14. Interview Q&A](#14-interview-qa)
- [15. Cheat sheet, common mistakes and further reading](#15-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md) (`\i schema.sql`). Then build a bigger scratch table so that indexes matter. Each row has a sequential id, one of 1,000 customers, a date, a level (1 percent are errors), a note and an email:

```sql
CREATE TABLE big_log (
    id          INT,
    customer_id INT,
    log_date    DATE,
    level       TEXT,
    note        TEXT,
    email       TEXT
);
INSERT INTO big_log
SELECT g,
       g % 1000,
       DATE '2024-01-01' + (g % 365),
       CASE WHEN g % 100 = 0 THEN 'error' ELSE 'ok' END,
       'message ' || g,
       'User' || (g % 5000) || '@Example.com'
FROM generate_series(1, 100000) AS g;
ANALYZE big_log;
SELECT count(*) AS rows FROM big_log;
```

```output
CREATE TABLE
INSERT 0 100000
ANALYZE
  rows
--------
 100000
(1 row)
```

`ANALYZE` collects the statistics the planner needs (chapter 10). Note that `big_log` deliberately has **no primary key and no indexes yet**.

> [!TIP]
> Re-running `schema.sql` resets the shared tables but not `big_log`. To start completely fresh run `DROP SCHEMA public CASCADE; CREATE SCHEMA public;` and load `schema.sql` again.

## 1. What an index is (Beginner)

### 1.1 Analogy: the index at the back of a book

To find "photosynthesis" in a 1,000-page book you do not read every page; you look in the alphabetical index at the back, which says "pages 212, 340". A database index is the same: a separate, sorted structure that maps column values to row locations, so PostgreSQL can jump straight to the rows instead of reading the whole table.

The default type is the **B-tree** (balanced tree). It keeps values sorted, so it serves equality (`=`), ranges (`<`, `BETWEEN`), sorting (`ORDER BY`) and prefix matches.

```sql
CREATE INDEX idx_big_log_id ON big_log (id);
SELECT pg_size_pretty(pg_relation_size('big_log')) AS table_size,
       pg_size_pretty(pg_relation_size('idx_big_log_id')) AS index_size;
```

```output
CREATE INDEX
 table_size | index_size
------------+------------
 8224 kB    | 2208 kB
(1 row)
```

### 1.2 The trade-offs

| Benefit | Cost |
|---------|------|
| Fast lookups, ranges, sorts and joins on the indexed columns | Extra disk space (the index is a second copy of the key columns) |
| Enforces uniqueness (`UNIQUE`, primary key) | Every `INSERT`, `UPDATE` of an indexed column and `DELETE` must also maintain the index |
| Can avoid reading the table at all (index-only scans) | Too many indexes slow writes and bloat storage |

A primary key or unique constraint automatically creates a unique B-tree index. A foreign key does **not** create an index on the referencing column; add one yourself if you filter or join on it.

```sql
SELECT indexname, indexdef FROM pg_indexes WHERE tablename = 'big_log' ORDER BY indexname;
```

```output
   indexname    |                            indexdef
----------------+----------------------------------------------------------------
 idx_big_log_id | CREATE INDEX idx_big_log_id ON public.big_log USING btree (id)
(1 row)
```

**Common mistake:** indexing every column "just in case". Each extra index is paid for on every write. Index what your queries actually filter, join and sort on.

**Your turn:** list the indexes that exist on the shared `departments` table.

<details>
<summary>Answer</summary>

```sql
SELECT indexname FROM pg_indexes WHERE tablename = 'departments' ORDER BY indexname;
```

```output
         indexname
---------------------------
 departments_dept_name_key
 departments_pkey
(2 rows)
```

One index for the primary key and one for the `UNIQUE` constraint on `dept_name`.

</details>

## 2. Reading EXPLAIN and EXPLAIN ANALYZE (Beginner)

### 2.1 Analogy: asking a taxi driver for the route before the trip

`EXPLAIN` shows the **plan** PostgreSQL intends to use, without running the query: the route and an estimated cost. `EXPLAIN ANALYZE` actually **runs** the query and adds what really happened: actual rows and time. Compare the estimate to the truth to find problems.

```sql
EXPLAIN SELECT * FROM big_log WHERE customer_id = 7;
```

```output
                         QUERY PLAN
------------------------------------------------------------
 Seq Scan on big_log  (cost=0.00..2278.00 rows=99 width=48)
   Filter: (customer_id = 7)
(2 rows)
```

How to read it (the numbers on your machine will differ slightly):

- `Seq Scan on big_log`: the node type, read the whole table. Plans are trees; the innermost, most-indented nodes run first.
- `cost=0.00..1986.00`: estimated start-up cost and total cost in abstract units (not milliseconds). Only comparisons between plans matter.
- `rows=100`: the planner's estimate of rows produced.
- `width=...`: estimated average row size in bytes.
- `Filter:` a condition applied to every row read (as opposed to `Index Cond`, used to navigate an index).

Now run it for real, leaving out timing so the output is stable:

```sql
EXPLAIN (ANALYZE, TIMING OFF, SUMMARY OFF) SELECT * FROM big_log WHERE customer_id = 7;
```

```output
                                      QUERY PLAN
--------------------------------------------------------------------------------------
 Seq Scan on big_log  (cost=0.00..2278.00 rows=99 width=48) (actual rows=100 loops=1)
   Filter: (customer_id = 7)
   Rows Removed by Filter: 99900
(3 rows)
```

`actual rows=100` matches the estimate, and `Rows Removed by Filter: 99900` shows the waste: 100,000 rows read to return 100. A plain `EXPLAIN ANALYZE` also prints timings, which vary per run:

```sql
-- timings vary
EXPLAIN ANALYZE SELECT * FROM big_log WHERE customer_id = 7;
```

```output
 Seq Scan on big_log  (cost=... rows=100 width=...) (actual time=0.0... rows=100 loops=1)
   Filter: (customer_id = 7)
   Rows Removed by Filter: 99900
 Planning Time: ... ms
 Execution Time: ... ms
```

Look at three things: do the `rows=` estimates match `actual rows=`? Is the scan type sensible? Which node has most of the `actual time`? Add `BUFFERS` (`EXPLAIN (ANALYZE, BUFFERS)`) to see how many 8 kB pages were read from cache or disk.

> [!WARNING]
> `EXPLAIN ANALYZE` really executes the statement. For `INSERT`, `UPDATE` or `DELETE` wrap it in a transaction and roll back: `BEGIN; EXPLAIN ANALYZE UPDATE ...; ROLLBACK;`.

**Common mistake:** comparing cost numbers as if they were milliseconds, or trusting `EXPLAIN` alone when the estimates are wrong. Check `EXPLAIN ANALYZE` for estimate versus actual rows.

**Your turn:** show the plan (without costs) for `SELECT * FROM big_log WHERE id = 5000;` and name the top node.

<details>
<summary>Answer</summary>

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE id = 5000;
```

```output
                 QUERY PLAN
--------------------------------------------
 Index Scan using idx_big_log_id on big_log
   Index Cond: (id = 5000)
(2 rows)
```

An `Index Scan` using `idx_big_log_id`, because chapter 1 created that index.

</details>

## 3. Sequential, index, bitmap and index-only scans (Beginner)

### 3.1 Analogy: reading a whole book versus using the index versus marking pages

- **Seq Scan:** read every page of the book. Best when you need most of the book anyway.
- **Index Scan:** look up the index, then flip to each page one at a time. Best when you need a few rows.
- **Bitmap Index + Bitmap Heap Scan:** look up the index first, note **all** matching pages, sort them, then read each page once in order. Best for a medium number of rows, or when combining indexes.
- **Index Only Scan:** the index alone has all the columns you asked for, so the book itself is never opened.

The planner picks the cheapest based on how many rows it expects (selectivity). Watch the plan change as the range widens:

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE id < 100;
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE id < 90000;
```

```output
                 QUERY PLAN
--------------------------------------------
 Index Scan using idx_big_log_id on big_log
   Index Cond: (id < 100)
(2 rows)

       QUERY PLAN
------------------------
 Seq Scan on big_log
   Filter: (id < 90000)
(2 rows)
```

A tiny range uses the index; a range covering 90 percent of the table is faster to read sequentially. An index is not always better. Next, add an index on `customer_id` (about 100 matching rows, scattered over the table):

```sql
CREATE INDEX idx_big_log_customer ON big_log (customer_id);
ANALYZE big_log;
EXPLAIN (ANALYZE, TIMING OFF, SUMMARY OFF) SELECT * FROM big_log WHERE customer_id = 7;
```

```output
CREATE INDEX
ANALYZE
                                                  QUERY PLAN
---------------------------------------------------------------------------------------------------------------
 Bitmap Heap Scan on big_log  (cost=5.07..302.31 rows=100 width=48) (actual rows=100 loops=1)
   Recheck Cond: (customer_id = 7)
   Heap Blocks: exact=100
   ->  Bitmap Index Scan on idx_big_log_customer  (cost=0.00..5.04 rows=100 width=0) (actual rows=100 loops=1)
         Index Cond: (customer_id = 7)
(5 rows)
```

A **Bitmap Index Scan** builds a bitmap of matching row locations, then the **Bitmap Heap Scan** visits each table page once. `Recheck Cond` re-applies the condition on pages where the bitmap tracks pages rather than exact rows. Bitmap scans also let PostgreSQL combine several indexes with `AND`/`OR` (`BitmapAnd`, `BitmapOr`).

An **index-only scan** is possible when the query touches only indexed columns:

```sql
EXPLAIN (COSTS OFF) SELECT id FROM big_log WHERE id < 100;
```

```output
                   QUERY PLAN
-------------------------------------------------
 Index Only Scan using idx_big_log_id on big_log
   Index Cond: (id < 100)
(2 rows)
```

(More on index-only scans and the visibility map in chapter 6.)

**Common mistake:** concluding "the index is broken" when `EXPLAIN` shows a `Seq Scan` for a query that returns most of the table. That is the correct, faster choice.

**Your turn:** which scan type do you expect for `WHERE customer_id = 7 OR customer_id = 8`, and why?

<details>
<summary>Answer</summary>

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE customer_id = 7 OR customer_id = 8;
```

```output
                        QUERY PLAN
----------------------------------------------------------
 Bitmap Heap Scan on big_log
   Recheck Cond: ((customer_id = 7) OR (customer_id = 8))
   ->  BitmapOr
         ->  Bitmap Index Scan on idx_big_log_customer
               Index Cond: (customer_id = 7)
         ->  Bitmap Index Scan on idx_big_log_customer
               Index Cond: (customer_id = 8)
(7 rows)
```

Roughly 200 rows is a medium result, so PostgreSQL probes the same index twice and merges the two bitmaps with a `BitmapOr` before visiting the table.

</details>

## 4. Composite indexes and column order (Intermediate)

### 4.1 Analogy: a phone book sorted by last name, then first name

A phone book is sorted by last name first. Finding "Smith, John" is quick; finding everyone named "Smith" is quick; but finding everyone called "John" regardless of last name means reading the whole book. A **composite (multicolumn) index** is sorted by its first column, then within ties by the second, and so on.

```sql
CREATE INDEX idx_big_log_cust_date ON big_log (customer_id, log_date);
ANALYZE big_log;
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE customer_id = 7 AND log_date = '2024-03-01';
```

```output
CREATE INDEX
ANALYZE
                              QUERY PLAN
-----------------------------------------------------------------------
 Index Scan using idx_big_log_cust_date on big_log
   Index Cond: ((customer_id = 7) AND (log_date = '2024-03-01'::date))
(2 rows)
```

**Leftmost prefix rule.** The index helps queries that constrain the leading columns:

| Query filters on | Can use `(customer_id, log_date)` efficiently? |
|------------------|-----------------------------------------------|
| `customer_id` only | Yes |
| `customer_id` and `log_date` | Yes, best case |
| `customer_id` and a range on `log_date` | Yes, equality first then range |
| `log_date` only | Poorly: it cannot jump, it would have to scan the whole index |

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE customer_id = 7 AND log_date >= '2024-03-01';
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE log_date = '2024-03-01';
```

```output
                                  QUERY PLAN
------------------------------------------------------------------------------
 Bitmap Heap Scan on big_log
   Recheck Cond: ((customer_id = 7) AND (log_date >= '2024-03-01'::date))
   ->  Bitmap Index Scan on idx_big_log_cust_date
         Index Cond: ((customer_id = 7) AND (log_date >= '2024-03-01'::date))
(4 rows)

                QUERY PLAN
-------------------------------------------
 Seq Scan on big_log
   Filter: (log_date = '2024-03-01'::date)
(2 rows)
```

Rule of thumb for column order: put **equality** columns first, then the range or sort column, and prefer the more selective column earlier when queries filter on it alone. The same index can also serve `ORDER BY customer_id, log_date` without a separate sort.

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE customer_id = 7 ORDER BY log_date LIMIT 3;
```

```output
                       QUERY PLAN
---------------------------------------------------------
 Limit
   ->  Index Scan using idx_big_log_cust_date on big_log
         Index Cond: (customer_id = 7)
(3 rows)
```

No `Sort` node appears, because the index already returns the rows in `log_date` order within customer 7.

**Common mistake:** creating `(a, b)` and expecting it to speed up queries on `b` alone. Create a separate index on `b` if you need one. Also note that `(a, b)` makes a separate index on `a` redundant.

**Your turn:** with queries that always filter `level = 'error'` and then range-filter `log_date`, which column order would you choose for a composite index?

<details>
<summary>Answer</summary>

`(level, log_date)`: equality column first, range column second.

```sql
BEGIN;
CREATE INDEX idx_big_log_level_date ON big_log (level, log_date);
ANALYZE big_log;
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE level = 'error' AND log_date >= '2024-06-01';
ROLLBACK;
```

```output
BEGIN
CREATE INDEX
ANALYZE
                                  QUERY PLAN
------------------------------------------------------------------------------
 Index Scan using idx_big_log_level_date on big_log
   Index Cond: ((level = 'error'::text) AND (log_date >= '2024-06-01'::date))
(2 rows)

ROLLBACK
```

</details>

## 5. Partial and expression indexes (Intermediate)

### 5.1 Partial indexes: an index of only the interesting pages

If you only ever look up error rows (1 percent of the table), index just those. A **partial index** has a `WHERE` clause, so it is small, cheap to maintain and fast.

```sql
CREATE INDEX idx_big_log_errors ON big_log (log_date) WHERE level = 'error';
SELECT pg_size_pretty(pg_relation_size('idx_big_log_errors')) AS partial_size,
       pg_size_pretty(pg_relation_size('idx_big_log_cust_date')) AS full_size;
```

```output
CREATE INDEX
 partial_size | full_size
--------------+-----------
 32 kB        | 2088 kB
(1 row)
```

The planner uses it only when the query's `WHERE` clearly implies the index predicate:

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE level = 'error' AND log_date = '2024-02-10';
```

```output
                                  QUERY PLAN
-------------------------------------------------------------------------------
 Bitmap Heap Scan on big_log
   Recheck Cond: ((log_date = '2024-02-10'::date) AND (level = 'error'::text))
   ->  Bitmap Index Scan on idx_big_log_errors
         Index Cond: (log_date = '2024-02-10'::date)
(4 rows)
```

Partial **unique** indexes enforce rules like "only one active subscription per customer": `CREATE UNIQUE INDEX ON subs (customer_id) WHERE active`.

### 5.2 Expression indexes: indexing a computed value

An index on `email` does not help `WHERE lower(email) = '...'`, because the query compares a *computed* value. Index the same expression instead:

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE lower(email) = 'user42@example.com';
CREATE INDEX idx_big_log_lower_email ON big_log (lower(email));
ANALYZE big_log;
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE lower(email) = 'user42@example.com';
```

```output
                      QUERY PLAN
-------------------------------------------------------
 Seq Scan on big_log
   Filter: (lower(email) = 'user42@example.com'::text)
(2 rows)

CREATE INDEX
ANALYZE
                           QUERY PLAN
-----------------------------------------------------------------
 Bitmap Heap Scan on big_log
   Recheck Cond: (lower(email) = 'user42@example.com'::text)
   ->  Bitmap Index Scan on idx_big_log_lower_email
         Index Cond: (lower(email) = 'user42@example.com'::text)
(4 rows)
```

The expression in the query must match the index expression exactly, and the function must be `IMMUTABLE`.

**Common mistake:** writing a partial index with one predicate and querying with a slightly different one (`level <> 'ok'`); PostgreSQL cannot prove the implication and ignores the index.

**Your turn:** create a partial index that supports looking up orders by `order_date` only for `status = 'shipped'` in the shared `orders` table (hint: you will do exactly this in problem 2).

<details>
<summary>Answer</summary>

```sql
BEGIN;
CREATE INDEX idx_orders_shipped_demo ON orders (order_date) WHERE status = 'shipped';
SELECT indexdef FROM pg_indexes WHERE indexname = 'idx_orders_shipped_demo';
ROLLBACK;
```

```output
BEGIN
CREATE INDEX
                                                    indexdef
-----------------------------------------------------------------------------------------------------------------
 CREATE INDEX idx_orders_shipped_demo ON public.orders USING btree (order_date) WHERE (status = 'shipped'::text)
(1 row)

ROLLBACK
```

</details>

## 6. Covering indexes and index-only scans (Intermediate)

### 6.1 Analogy: a menu that already shows the price

If the restaurant menu lists dish and price, you never need to ask the kitchen. A **covering index** contains every column the query needs, so PostgreSQL answers from the index alone: an **index-only scan**.

`INCLUDE` adds payload columns to the index that are stored but not searchable or sorted:

```sql
CREATE INDEX idx_big_log_cust_cover ON big_log (customer_id) INCLUDE (level);
VACUUM ANALYZE big_log;
EXPLAIN (ANALYZE, TIMING OFF, SUMMARY OFF) SELECT customer_id, level FROM big_log WHERE customer_id = 7;
```

```output
CREATE INDEX
VACUUM
                                                      QUERY PLAN
-----------------------------------------------------------------------------------------------------------------------
 Index Only Scan using idx_big_log_cust_cover on big_log  (cost=0.42..6.17 rows=100 width=7) (actual rows=100 loops=1)
   Index Cond: (customer_id = 7)
   Heap Fetches: 0
(3 rows)
```

`Heap Fetches: 0` means PostgreSQL never visited the table. Why does it sometimes visit anyway? Because of MVCC (see [section 08](../08-dml-upserts-and-transactions/tutorial.md)): the index does not store row visibility, so for each entry PostgreSQL checks the table's **visibility map**, which marks pages where all rows are visible to everyone. `VACUUM` maintains it. On a heavily updated table with stale visibility maps, an `Index Only Scan` can show many `Heap Fetches` and lose its advantage.

> [!TIP]
> Use `INCLUDE` for columns you only select, and put columns you filter or sort on in the key. Wide include lists make the index large.

**Common mistake:** adding `SELECT *` to a query and wondering why the index-only scan disappears. Every selected column must be in the index.

**Your turn:** would `SELECT customer_id, note FROM big_log WHERE customer_id = 7` be an index-only scan on `idx_big_log_cust_cover`?

<details>
<summary>Answer</summary>

No: `note` is not stored in any of these indexes, so the table must be visited.

```sql
EXPLAIN (COSTS OFF) SELECT customer_id, note FROM big_log WHERE customer_id = 7;
```

```output
                    QUERY PLAN
--------------------------------------------------
 Bitmap Heap Scan on big_log
   Recheck Cond: (customer_id = 7)
   ->  Bitmap Index Scan on idx_big_log_cust_date
         Index Cond: (customer_id = 7)
(4 rows)
```

</details>

## 7. Sargable predicates (Intermediate)

### 7.1 Analogy: looking up a word in a dictionary

A dictionary is sorted by word, so you can find "zebra" instantly. But you cannot quickly find "all words whose third letter is z" without reading every entry, because the sort order does not help. A predicate is **sargable** (Search ARGument ABLE) when the database can use an index to evaluate it. Wrapping the **indexed column** in a function or arithmetic usually makes it non-sargable: the index is sorted on `log_date`, not on `EXTRACT(MONTH FROM log_date)`.

```sql
CREATE INDEX idx_big_log_date ON big_log (log_date);
ANALYZE big_log;
EXPLAIN (COSTS OFF) SELECT id FROM big_log WHERE EXTRACT(MONTH FROM log_date) = 3;
```

```output
CREATE INDEX
ANALYZE
                       QUERY PLAN
---------------------------------------------------------
 Seq Scan on big_log
   Filter: (EXTRACT(month FROM log_date) = '3'::numeric)
(2 rows)
```

The same business question as an index-friendly **range** on the bare column:

```sql
EXPLAIN (COSTS OFF) SELECT id FROM big_log WHERE log_date >= '2024-03-01' AND log_date < '2024-04-01';
```

```output
                                         QUERY PLAN
--------------------------------------------------------------------------------------------
 Bitmap Heap Scan on big_log
   Recheck Cond: ((log_date >= '2024-03-01'::date) AND (log_date < '2024-04-01'::date))
   ->  Bitmap Index Scan on idx_big_log_date
         Index Cond: ((log_date >= '2024-03-01'::date) AND (log_date < '2024-04-01'::date))
(4 rows)
```

The range uses the date index (a bitmap scan here, since about 8 percent of the table matches).

| Non-sargable | Sargable rewrite |
|--------------|------------------|
| `WHERE EXTRACT(YEAR FROM d) = 2024` | `WHERE d >= '2024-01-01' AND d < '2025-01-01'` |
| `WHERE id + 1 = 5001` | `WHERE id = 5000` |
| `WHERE lower(email) = 'x'` | Index on `lower(email)` (chapter 5.2) |
| `WHERE note LIKE '%99'` (leading wildcard) | Trigram index (`pg_trgm`) or redesign |
| `WHERE id::text = '5000'` | `WHERE id = 5000` |
| `WHERE col <> 5` | Usually unindexable; rethink the query |

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE id + 1 = 5001;
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE id = 5000;
```

```output
         QUERY PLAN
-----------------------------
 Seq Scan on big_log
   Filter: ((id + 1) = 5001)
(2 rows)

                 QUERY PLAN
--------------------------------------------
 Index Scan using idx_big_log_id on big_log
   Index Cond: (id = 5000)
(2 rows)
```

Use a half-open range (`>= start AND < next_start`) for dates and timestamps: `BETWEEN` includes both ends and double counts midnight boundaries when columns have time parts.

**Common mistake:** `WHERE CAST(order_date AS text) LIKE '2024-05%'`. It works, but it scans everything.

**Your turn:** rewrite `WHERE EXTRACT(YEAR FROM log_date) = 2024` as an index-friendly condition.

<details>
<summary>Answer</summary>

```sql
SELECT count(*) AS rows FROM big_log WHERE log_date >= '2024-01-01' AND log_date < '2025-01-01';
```

```output
  rows
--------
 100000
(1 row)
```

(All rows are in 2024 in this dataset, so the range matches everything and the planner would choose a sequential scan anyway; the rewrite matters on selective ranges.)

</details>

## 8. Why the planner ignores an index (Intermediate)

### 8.1 Analogy: a shortcut that is not shorter for this trip

If a shortcut involves ten turns and the highway goes straight there, a sensible driver takes the highway. The planner is a cost-based driver. Common reasons it skips an index:

1. **Low selectivity:** the query returns a large fraction of the table.
2. **Tiny table:** reading one page is cheaper than an index lookup.
3. **Non-sargable predicate:** the column is wrapped in a function or cast (chapter 7).
4. **Wrong column order** in a composite index (chapter 4).
5. **Stale or missing statistics:** the planner misjudges how many rows match (chapter 10).
6. **Type mismatch or implicit cast** that changes the comparison.
7. **Partial index predicate not implied** by the query.
8. **The index does not exist** or is invalid.

```sql
CREATE INDEX idx_big_log_level ON big_log (level);
ANALYZE big_log;
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE level = 'ok';
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE level = 'error';
EXPLAIN (COSTS OFF) SELECT * FROM orders WHERE order_id = 3;
```

```output
CREATE INDEX
ANALYZE
           QUERY PLAN
--------------------------------
 Seq Scan on big_log
   Filter: (level = 'ok'::text)
(2 rows)

                  QUERY PLAN
-----------------------------------------------
 Index Scan using idx_big_log_level on big_log
   Index Cond: (level = 'error'::text)
(2 rows)

        QUERY PLAN
--------------------------
 Seq Scan on orders
   Filter: (order_id = 3)
(2 rows)
```

99 percent of the rows have `level = 'ok'`, so the index would not help (a sequential scan wins); the rare value `'error'` uses the new index. The 8-row `orders` table is read directly because it fits in one page.

To test whether an index *could* be used (a diagnostic, never for production), discourage sequential scans for your session:

```sql
SET enable_seqscan = off;
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE level = 'ok';
RESET enable_seqscan;
```

```output
SET
                  QUERY PLAN
-----------------------------------------------
 Index Scan using idx_big_log_level on big_log
   Index Cond: (level = 'ok'::text)
(2 rows)

RESET
```

If the plan switches to an index and `EXPLAIN ANALYZE` shows it is slower, the planner was right.

**Common mistake:** forcing the planner with `enable_*` settings in production code instead of fixing statistics, predicates or indexes.

**Your turn:** `SELECT * FROM big_log WHERE customer_id::text = '7'` has an index on `customer_id`. Does it use it?

<details>
<summary>Answer</summary>

```sql
EXPLAIN (COSTS OFF) SELECT * FROM big_log WHERE customer_id::text = '7';
```

```output
                 QUERY PLAN
---------------------------------------------
 Seq Scan on big_log
   Filter: ((customer_id)::text = '7'::text)
(2 rows)
```

No. Casting the column to text makes the predicate non-sargable. Write `customer_id = 7`.

</details>

## 9. Index types beyond B-tree (Advanced)

PostgreSQL has several index access methods. Choose by the *operators* your queries use.

| Type | Best for | Typical operators | Notes |
|------|----------|-------------------|-------|
| **B-tree** (default) | Equality, ranges, sorting, uniqueness | `=` `<` `>` `BETWEEN` `ORDER BY` | Works for almost everything |
| **Hash** | Equality only | `=` | Rarely better than B-tree; crash-safe since PG 10 |
| **GIN** | Many values per row: arrays, `jsonb`, full-text | `@>` `?` `@@` | Inverted index; slower writes, fast containment search |
| **GiST** | Geometry, ranges, nearest neighbour, exclusion constraints | `&&` `<->` `@>` | Extensible tree (used by PostGIS, `EXCLUDE`) |
| **BRIN** | Huge, naturally ordered tables (time series) | Ranges | Tiny; stores min and max per block range |

### 9.1 BRIN: a table of contents by page range

BRIN stores only the minimum and maximum per group of pages, so it is extremely small but only works when physical order correlates with the column. Our `log_date` repeats in a cycle, so it is a poor BRIN candidate; `id` is perfect:

```sql
CREATE INDEX idx_big_log_id_brin ON big_log USING brin (id);
SELECT pg_size_pretty(pg_relation_size('idx_big_log_id')) AS btree_size,
       pg_size_pretty(pg_relation_size('idx_big_log_id_brin')) AS brin_size;
```

```output
CREATE INDEX
 btree_size | brin_size
------------+-----------
 2208 kB    | 24 kB
(1 row)
```

### 9.2 GIN: an index for "contains"

```sql
CREATE TABLE docs (doc_id INT PRIMARY KEY, tags TEXT[]);
INSERT INTO docs
SELECT g, ARRAY['tag' || (g % 50), 'tag' || (g % 7)] FROM generate_series(1, 20000) AS g;
CREATE INDEX idx_docs_tags ON docs USING gin (tags);
ANALYZE docs;
EXPLAIN (COSTS OFF) SELECT doc_id FROM docs WHERE tags @> ARRAY['tag13'];
```

```output
CREATE TABLE
INSERT 0 20000
CREATE INDEX
ANALYZE
                   QUERY PLAN
-------------------------------------------------
 Bitmap Heap Scan on docs
   Recheck Cond: (tags @> '{tag13}'::text[])
   ->  Bitmap Index Scan on idx_docs_tags
         Index Cond: (tags @> '{tag13}'::text[])
(4 rows)
```

A B-tree cannot answer "array contains" questions; GIN can. Section 11 covers `jsonb` and full-text search where GIN is the standard choice.

### 9.3 Hash and GiST in one line each

`CREATE INDEX ... USING hash (col)` supports only `=`; in practice a B-tree is almost always as good. GiST powers overlap and nearest-neighbour queries, and you already used it for the `EXCLUDE` constraint in section 07.

**Common mistake:** using a B-tree on a `jsonb` or array column and expecting `@>` to use it.

**Your turn:** which index type would you choose for a 5 TB append-only event table queried by time range?

<details>
<summary>Answer</summary>

BRIN on the timestamp column (a tiny index, effective because rows are inserted in time order), possibly combined with partitioning.

</details>

## 10. Statistics, ANALYZE and the planner (Advanced)

### 10.1 Analogy: a census the planner relies on

The planner cannot run the query to count rows, so it estimates from **statistics**: a sample of each column's distinct values, most common values and histogram of the rest. `ANALYZE` refreshes them; autovacuum does it automatically after enough rows change. Stale statistics produce bad estimates and bad plans.

```sql
SELECT attname, n_distinct, most_common_vals
FROM pg_stats
WHERE tablename = 'big_log' AND attname = 'level';
```

```output
 attname | n_distinct | most_common_vals
---------+------------+------------------
 level   |          2 | {ok,error}
(1 row)
```

`n_distinct = 2` and the most common values tell the planner that `'ok'` is common. The precision is controlled by `default_statistics_target` (default 100 histogram buckets/entries per column, sampling about 300 times that many rows):

```sql
SHOW default_statistics_target;
```

```output
 default_statistics_target
---------------------------
 100
(1 row)
```

Raise it for a single skewed column rather than globally:

```sql
ALTER TABLE big_log ALTER COLUMN customer_id SET STATISTICS 500;
ANALYZE big_log;
```

```output
ALTER TABLE
ANALYZE
```

Always compare `rows=` (estimate) with `actual rows=` in `EXPLAIN ANALYZE`; a difference of 10x or more is the classic sign of stale or insufficient statistics. For correlated columns the planner assumes independence, which `CREATE STATISTICS` (extended statistics) can fix.

**Common mistake:** loading millions of rows and querying immediately without `ANALYZE`; the planner still believes the table is nearly empty.

**Your turn:** refresh statistics for just the `orders` table.

<details>
<summary>Answer</summary>

```sql
ANALYZE orders;
```

```output
ANALYZE
```

</details>

## 11. VACUUM, bloat and CREATE INDEX CONCURRENTLY (Advanced)

### 11.1 Dead rows and bloat (recap)

As chapter 11 of [section 08](../08-dml-upserts-and-transactions/tutorial.md) explains, `UPDATE` and `DELETE` leave dead row versions behind. **Bloat** is the table and index space occupied by dead rows that has not been reused. It makes scans read more pages and indexes larger. **Autovacuum** cleans automatically; manual `VACUUM` helps after large changes; `REINDEX` rebuilds a bloated index.

```sql
SELECT relname, n_live_tup, n_dead_tup
FROM pg_stat_user_tables
WHERE relname = 'big_log';
```

```output
 relname | n_live_tup | n_dead_tup
---------+------------+------------
 big_log |     100000 |          0
(1 row)
```

### 11.2 Creating indexes without blocking writes

A normal `CREATE INDEX` takes a `SHARE` lock: reads continue, but `INSERT`/`UPDATE`/`DELETE` wait until it finishes. On a busy production table that means an outage. `CREATE INDEX CONCURRENTLY` builds the index with only light locking, scanning the table twice and waiting for older transactions. It is slower, cannot run inside a transaction block, and if it fails it leaves an **invalid** index you must drop.

```sql
CREATE INDEX CONCURRENTLY idx_big_log_note ON big_log (note);
SELECT indexrelid::regclass AS index_name, indisvalid
FROM pg_index WHERE indexrelid = 'idx_big_log_note'::regclass;
```

```output
CREATE INDEX
    index_name    | indisvalid
------------------+------------
 idx_big_log_note | t
(1 row)
```

```sql
BEGIN;
CREATE INDEX CONCURRENTLY idx_should_fail ON big_log (email);
ROLLBACK;
```

```output
BEGIN
ERROR:  CREATE INDEX CONCURRENTLY cannot run inside a transaction block
ROLLBACK
```

`DROP INDEX CONCURRENTLY` and `REINDEX CONCURRENTLY` follow the same pattern for removing and rebuilding without blocking.

**Common mistake:** ignoring an `INVALID` index after a failed concurrent build. It still slows writes but is never used. Find them with `WHERE NOT indisvalid` and drop them.

**Your turn:** drop `idx_big_log_note` without blocking writers.

<details>
<summary>Answer</summary>

```sql
DROP INDEX CONCURRENTLY idx_big_log_note;
```

```output
DROP INDEX
```

</details>

## 12. Keyset versus OFFSET pagination (Advanced)

### 12.1 Analogy: finding page 9,000 of a phone book

`OFFSET 90000 LIMIT 10` is like being told "skip 90,000 names, then read ten": you still have to count past all 90,000. **Keyset (seek) pagination** says "continue after the last name you saw": the index jumps straight there. The cost of `OFFSET` grows with the page number; keyset cost stays constant.

```sql
EXPLAIN (ANALYZE, TIMING OFF, COSTS OFF, SUMMARY OFF)
SELECT id FROM big_log ORDER BY id OFFSET 90000 LIMIT 10;
```

```output
                                    QUERY PLAN
-----------------------------------------------------------------------------------
 Limit (actual rows=10 loops=1)
   ->  Index Only Scan using idx_big_log_id on big_log (actual rows=90010 loops=1)
         Heap Fetches: 0
(3 rows)
```

The `Index Only Scan` produced `actual rows=90010`: it walked past 90,000 rows just to discard them. Now keyset, using the last id seen on the previous page (90000):

```sql
EXPLAIN (ANALYZE, TIMING OFF, COSTS OFF, SUMMARY OFF)
SELECT id FROM big_log WHERE id > 90000 ORDER BY id LIMIT 10;
```

```output
                                   QUERY PLAN
--------------------------------------------------------------------------------
 Limit (actual rows=10 loops=1)
   ->  Index Only Scan using idx_big_log_id on big_log (actual rows=10 loops=1)
         Index Cond: (id > 90000)
         Heap Fetches: 0
(4 rows)
```

Only 10 rows were read, however deep the page. Requirements: a **unique, indexed, stable sort key** (or a tuple with a tie-breaker, written as `WHERE (created, id) > (:last_created, :last_id) ORDER BY created, id`). The trade-offs: you cannot jump to "page 500" directly, and the client must remember the last key.

**Common mistake:** keyset pagination on a non-unique column (`ORDER BY log_date` alone). Rows sharing the boundary value are skipped or repeated. Add a unique tie-breaker such as `id`.

**Your turn:** write the keyset query for the page after `(log_date = '2024-03-01', id = 500)` ordered by `log_date, id`, returning 3 rows.

<details>
<summary>Answer</summary>

```sql
SELECT id, log_date FROM big_log
WHERE (log_date, id) > ('2024-03-01', 500)
ORDER BY log_date, id
LIMIT 3;
```

```output
  id  |  log_date
------+------------
  790 | 2024-03-01
 1155 | 2024-03-01
 1520 | 2024-03-01
(3 rows)
```

</details>

## 13. Solving this section's programming problems

### 1. Make an Equality Lookup on a 100,000-Row Table Use an Index Scan

**Hints.**
- Run `EXPLAIN` before creating the index and read the top line.
- `CREATE INDEX idx_big_orders_id ON big_orders (id);` then `ANALYZE big_orders;`.
- Run the same `EXPLAIN` again; the top node should change.

**Edge cases.** Without `ANALYZE` after the load, the planner may not know the table is large. A unique `id` gives an estimate of `rows=1`, so an index scan wins. Costs differ between machines; look only at the node name.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE big_orders AS
SELECT g AS id, g % 1000 AS customer_id FROM generate_series(1, 100000) AS g;
EXPLAIN SELECT * FROM big_orders WHERE id = 5000;
```

```output
SELECT 100000
                          QUERY PLAN
---------------------------------------------------------------
 Seq Scan on big_orders  (cost=0.00..1713.60 rows=506 width=8)
   Filter: (id = 5000)
(2 rows)
```

```sql
CREATE INDEX idx_big_orders_id ON big_orders (id);
ANALYZE big_orders;
EXPLAIN SELECT * FROM big_orders WHERE id = 5000;
```

```output
CREATE INDEX
ANALYZE
                                     QUERY PLAN
------------------------------------------------------------------------------------
 Index Scan using idx_big_orders_id on big_orders  (cost=0.29..8.31 rows=1 width=8)
   Index Cond: (id = 5000)
(2 rows)
```

(The `cost=` and `width=` figures may differ slightly on your machine; the top node is what matters.)

</details>

### 2. Create a Partial Index for Shipped Orders and Confirm Its Definition

**Hints.**
- `CREATE INDEX idx_orders_shipped ON orders (order_date) WHERE status = 'shipped';`
- `pg_indexes.indexdef` contains the normalised definition.
- Filter `pg_indexes` by `indexname`.

**Edge cases.** PostgreSQL rewrites the predicate as `(status = 'shipped'::text)` and schema-qualifies the table. The index is tiny because only one order qualifies. We drop it at the end so problem 3 starts from the original state.

<details>
<summary>Reference solution</summary>

```sql
CREATE INDEX idx_orders_shipped ON orders (order_date) WHERE status = 'shipped';
SELECT indexdef FROM pg_indexes WHERE indexname = 'idx_orders_shipped';
DROP INDEX idx_orders_shipped;
```

```output
CREATE INDEX
                                                  indexdef
------------------------------------------------------------------------------------------------------------
 CREATE INDEX idx_orders_shipped ON public.orders USING btree (order_date) WHERE (status = 'shipped'::text)
(1 row)

DROP INDEX
```

</details>

### 3. List the Indexes on the Orders Table After Adding a Composite Index

**Hints.**
- `CREATE INDEX idx_orders_customer_date ON orders (customer_id, order_date);`
- Query `pg_indexes` where `tablename = 'orders'`, `ORDER BY indexname`.

**Edge cases.** The primary key index `orders_pkey` is listed too. If you left `idx_orders_shipped` from problem 2 in place, it would also appear, so the README's two-row expected output assumes it was dropped (or rolled back). Run this block inside a transaction if you want to leave no trace.

<details>
<summary>Reference solution</summary>

```sql
BEGIN;
CREATE INDEX idx_orders_customer_date ON orders (customer_id, order_date);
SELECT indexname FROM pg_indexes WHERE tablename = 'orders' ORDER BY indexname;
ROLLBACK;
```

```output
BEGIN
CREATE INDEX
        indexname
--------------------------
 idx_orders_customer_date
 orders_pkey
(2 rows)

ROLLBACK
```

</details>

### 4. Fetch the Next Page of Orders After Order 3 Using Keyset Pagination

**Hints.**
- Filter on the last seen key: `WHERE order_id > 3`.
- Order by the same key and `LIMIT 3`.

**Edge cases.** The sort key must be unique and the `ORDER BY` must match the filter column. `order_id` is the primary key, so it qualifies. Note that the result skips no rows even if rows are inserted before the boundary meanwhile (unlike `OFFSET`).

<details>
<summary>Reference solution</summary>

```sql
SELECT order_id, order_date
FROM orders
WHERE order_id > 3
ORDER BY order_id
LIMIT 3;
```

```output
 order_id | order_date
----------+------------
        4 | 2024-05-02
        5 | 2024-05-20
        6 | 2024-05-25
(3 rows)
```

</details>

### 5. Rewrite a Non-Sargable Month Filter as an Index-Friendly Range

**Hints.**
- May 2024 starts on `'2024-05-01'` and ends before `'2024-06-01'`.
- Use `>=` for the lower bound and `<` for the upper (half-open).
- Keep `ORDER BY order_id`.

**Edge cases.** Avoid `BETWEEN '2024-05-01' AND '2024-05-31'` if the column ever gets a time component; you would miss rows on 31 May after midnight. The half-open form is always correct.

<details>
<summary>Reference solution</summary>

```sql
SELECT order_id
FROM orders
WHERE order_date >= '2024-05-01' AND order_date < '2024-06-01'
ORDER BY order_id;
```

```output
 order_id
----------
        4
        5
        6
(3 rows)
```

</details>

### Practice tasks

- **Covering index with `INCLUDE`:** see chapter 6; look for `Index Only Scan` and `Heap Fetches: 0` after `VACUUM`.
- **Compare `OFFSET 90000` and keyset on `big_orders`:** run the two queries from chapter 12 with `EXPLAIN (ANALYZE, TIMING OFF, COSTS OFF, SUMMARY OFF)` on `big_orders` (indexed on `id`) and compare the `actual rows` of the scan node.

## 14. Interview Q&A

### Easy

**1. What is an index and what trade-offs does it have?**
A separate sorted structure mapping column values to row locations so the database can find rows without scanning the table. Trade-offs: faster reads on indexed columns versus extra storage and slower writes (every insert, delete and indexed-column update maintains each index).
*Probe:* "Would you index a column with two distinct values?" Usually not; low selectivity means the planner prefers a sequential scan (a partial index can still help for the rare value).

**2. What is the default index type in PostgreSQL?**
B-tree. It supports `=`, ranges, sorting and uniqueness, and backs primary keys and unique constraints.
*Probe:* "Does a foreign key create an index?" No, only the referenced primary or unique key has one.

**3. What does `EXPLAIN` show and how does `EXPLAIN ANALYZE` differ?**
`EXPLAIN` shows the chosen plan tree with estimated cost and row counts without running the query. `EXPLAIN ANALYZE` executes it and adds actual rows, loops and timings so you can compare estimates to reality. Because it really runs, wrap data-changing statements in a transaction and roll back.
*Probe:* "What is the first thing you check?" Estimated versus actual rows, then which node consumes the time.

**4. What is the difference between a sequential scan and an index scan?**
A sequential scan reads every page of the table and filters rows; an index scan walks the index to find matching row locations and fetches only those rows. Index scans win for selective queries; sequential scans win when a large fraction of rows is needed.
*Probe:* "Why would the planner pick a Seq Scan even with an index?" Selectivity, tiny table, stale statistics, or non-sargable predicate.

### Medium

**1. When are B-tree, Hash, GIN, GiST and BRIN indexes appropriate?**
B-tree: general purpose (equality, range, sort). Hash: equality only. GIN: containment in arrays, `jsonb`, full-text. GiST: geometric, range overlap, nearest neighbour, exclusion constraints. BRIN: very large tables whose physical order correlates with the column (time series), tiny size.
*Probe:* "Why use BRIN over B-tree?" Orders of magnitude smaller, cheaper to maintain, at the cost of precision.

**2. How does column order in a composite index affect which queries can use it?**
The index is sorted by the first column, then the second within it. Queries that constrain a leading prefix can use it efficiently; queries on only a later column cannot jump into it. Put equality columns first, then the range or sort column.
*Probe:* "Is `(a, b)` redundant with an index on `a`?" Yes; the composite covers `a` queries too.

**3. What are partial indexes and expression indexes?**
Partial: an index with a `WHERE` clause that covers only some rows (small, fast, supports partial uniqueness). Expression: an index on a computed value such as `lower(email)`, usable only when the query uses the same expression.
*Probe:* "Why isn't my partial index used?" The query's `WHERE` does not imply the index predicate.

**4. What is a covering index (`INCLUDE`) and an index-only scan?**
A covering index holds all columns a query needs; `INCLUDE` stores extra non-key columns in the leaf pages. An index-only scan answers the query from the index without reading the table, subject to the visibility map being current (check `Heap Fetches`).
*Probe:* "Why do index-only scans still touch the table?" Pages not marked all-visible need a visibility check; `VACUUM` fixes that.

**5. What does it mean for a predicate to be sargable? Give a non-sargable example.**
Sargable means the condition can use an index seek because the indexed column appears bare. Non-sargable: `WHERE EXTRACT(YEAR FROM order_date) = 2024`, `WHERE lower(name) = 'x'` (without an expression index), `WHERE col + 1 = 10`, `LIKE '%abc'`. Rewrite as a range or index the expression.
*Probe:* "How do you fix a `lower(email)` lookup?" Create an index on `lower(email)`.

**6. Why might the planner ignore an index?**
Low selectivity, tiny table, non-sargable predicate, wrong composite column order, stale statistics, type mismatch, partial-index predicate not implied, or the index being invalid or absent. Diagnose with `EXPLAIN ANALYZE`, `ANALYZE`, and temporarily `SET enable_seqscan = off`.
*Probe:* "Would you just force the index?" No; fix statistics, predicate or schema instead.

### Hard

**1. What are table statistics, `ANALYZE` and `default_statistics_target`?**
Per-column statistics (distinct count, most common values, histogram, correlation) stored in `pg_statistic` (readable via `pg_stats`) that the planner uses for row estimates. `ANALYZE` samples the table to refresh them; autovacuum triggers it. `default_statistics_target` (default 100) sets the detail level and sample size; raise it per column for skewed data. Extended statistics handle correlated columns.
*Probe:* "Estimate says 1 row, actual 500,000: what do you do?" Run `ANALYZE`, raise the target, add extended statistics, check for non-sargable expressions.

**2. What are bitmap index scans and when are they chosen?**
The index scan collects the locations of all matching rows into an in-memory bitmap, then the heap scan reads each needed page once in physical order. Chosen for a medium number of matches (too many for a plain index scan's random I/O, too few for a seq scan), and for combining several indexes with `BitmapAnd`/`BitmapOr`. They lose the index order, so `ORDER BY` needs a separate sort.
*Probe:* "What does `Recheck Cond` mean?" When the bitmap is lossy (page-level), conditions are rechecked on each row.

**3. What are `VACUUM`, autovacuum and table bloat?**
`VACUUM` reclaims space from dead row versions (left by MVCC updates and deletes), maintains the visibility map and freezes old transaction ids. Autovacuum runs it automatically based on thresholds. Bloat is dead-space accumulation in tables and indexes causing larger scans; fix with tuned autovacuum, `REINDEX`, or occasionally `VACUUM FULL`/`pg_repack`.
*Probe:* "What stops vacuum from removing dead rows?" Long-running or idle-in-transaction sessions holding old snapshots.

**4. Why is keyset pagination faster than `OFFSET` pagination?**
`OFFSET n` must produce and discard n rows, so cost grows with depth. Keyset filters `WHERE key > last_seen ORDER BY key LIMIT k`, letting an index seek to the start and read only k rows, with constant cost. It also stays stable when rows are inserted concurrently. Drawbacks: no random page access and a need for a unique sort key.
*Probe:* "How do you paginate by a non-unique column?" Use a row comparison with a unique tie-breaker: `(created, id) > (:c, :i)`.

**5. What does `CREATE INDEX CONCURRENTLY` do?**
Builds an index without blocking writes by taking only a light lock and scanning the table twice, waiting for transactions that started earlier. It is slower, cannot run inside a transaction block, and on failure leaves an invalid index to drop. Use it on live production tables.
*Probe:* "What lock does a plain `CREATE INDEX` take?" `SHARE`: it blocks writes but not reads.

## 15. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Command |
|------|---------|
| Create index | `CREATE INDEX idx ON t (col);` |
| Composite | `CREATE INDEX idx ON t (a, b);` (equality first, then range) |
| Partial | `CREATE INDEX idx ON t (col) WHERE cond;` |
| Expression | `CREATE INDEX idx ON t (lower(col));` |
| Covering | `CREATE INDEX idx ON t (a) INCLUDE (b);` |
| Without blocking writes | `CREATE INDEX CONCURRENTLY ...` |
| Show plan | `EXPLAIN (ANALYZE, BUFFERS) query;` |
| Stable plan output | `EXPLAIN (ANALYZE, TIMING OFF, COSTS OFF, SUMMARY OFF)` |
| Refresh statistics | `ANALYZE t;` |
| Indexes on a table | `SELECT indexname, indexdef FROM pg_indexes WHERE tablename = 't';` |
| Keyset page | `WHERE id > :last ORDER BY id LIMIT n` |

**Common mistakes**

- Wrapping an indexed column in a function or cast in `WHERE`.
- Indexing every column, or never indexing foreign keys that are joined on.
- Believing an index is always faster than a sequential scan.
- Creating `(a, b)` and querying only on `b`.
- Running `EXPLAIN ANALYZE` on `UPDATE`/`DELETE` without a transaction and rollback.
- Using `OFFSET` for deep pagination.
- Forgetting `ANALYZE` after a big load.
- Leaving an invalid index after a failed `CREATE INDEX CONCURRENTLY`.

**Further reading**

- [Indexes](https://www.postgresql.org/docs/current/indexes.html)
- [Index types](https://www.postgresql.org/docs/current/indexes-types.html)
- [Multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html)
- [Partial indexes](https://www.postgresql.org/docs/current/indexes-partial.html) and [index-only scans](https://www.postgresql.org/docs/current/indexes-index-only-scans.html)
- [Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)
- [Planner statistics](https://www.postgresql.org/docs/current/planner-stats.html)
- [Routine vacuuming](https://www.postgresql.org/docs/current/routine-vacuuming.html)
- [CREATE INDEX (CONCURRENTLY)](https://www.postgresql.org/docs/current/sql-createindex.html)

Next: [10 - Views, Functions and Triggers](../10-views-functions-and-triggers/tutorial.md)
