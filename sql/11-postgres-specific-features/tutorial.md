# 11 - PostgreSQL-Specific Features: Complete Tutorial

> [!NOTE]
> **Audience:** learners who know basic SQL and want to use what makes PostgreSQL special (JSONB, arrays, full-text search, partitioning, extensions), and anyone preparing for a PostgreSQL interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** examples run on the shared dataset or on tiny inline tables; extensions used (`pg_trgm`, `hstore`, `unaccent`, `pgcrypto`, `uuid-ossp`, `postgres_fdw`) ship with the standard `postgres:16` image.
> Practice questions for this section live in the [README](README.md).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql`. Some blocks create objects that later blocks reuse.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with chapter 12 below.

## Table of contents

- [0. Setup](#0-setup)
- [1. JSON versus JSONB and the basic operators (Beginner)](#1-json-versus-jsonb-and-the-basic-operators-beginner)
- [2. Changing, expanding and building JSONB (Intermediate)](#2-changing-expanding-and-building-jsonb-intermediate)
- [3. Arrays (Beginner)](#3-arrays-beginner)
- [4. generate_series (Beginner)](#4-generate_series-beginner)
- [5. ENUM types and DISTINCT ON (Intermediate)](#5-enum-types-and-distinct-on-intermediate)
- [6. Indexing JSONB (Intermediate)](#6-indexing-jsonb-intermediate)
- [7. Full-text search (Intermediate)](#7-full-text-search-intermediate)
- [8. Table inheritance and declarative partitioning (Advanced)](#8-table-inheritance-and-declarative-partitioning-advanced)
- [9. Extensions (Advanced)](#9-extensions-advanced)
- [10. LISTEN/NOTIFY, advisory locks and foreign data wrappers (Advanced)](#10-listennotify-advisory-locks-and-foreign-data-wrappers-advanced)
- [11. JSONB or normal columns? (Advanced)](#11-jsonb-or-normal-columns-advanced)
- [12. Solving this section's programming problems](#12-solving-this-sections-programming-problems)
- [13. Interview Q&A](#13-interview-qa)
- [14. Cheat sheet, common mistakes and further reading](#14-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md) (`\i schema.sql`). Re-running `schema.sql` drops and recreates the seven tables and resets all data. Tables created by this tutorial (such as `customer_profiles`) are not touched by it, so use a practice database and `DROP` them when you are done.

> [!NOTE]
> Extensions are installed per database with `CREATE EXTENSION name;`. Creating most of them needs superuser rights (or a trusted extension and `CREATE` privilege), which you have in the practice container.

## 1. JSON versus JSONB and the basic operators (Beginner)

### 1.1 Analogy: a photocopy versus a filed form

`JSON` stores the **exact text** you typed, like a photocopy: spaces, key order and duplicate keys are all kept, and it is re-parsed every time you query it. `JSONB` stores a **parsed binary form**, like a filed form: whitespace and key order are discarded, the last duplicate key wins, and queries are fast and indexable. Use `JSONB` almost always; use `JSON` only if you must preserve the original text.

```sql
SELECT '{"b": 1,  "a": 2, "a": 3}'::json  AS as_json,
       '{"b": 1,  "a": 2, "a": 3}'::jsonb AS as_jsonb;
```

```output
          as_json          |     as_jsonb
---------------------------+------------------
 {"b": 1,  "a": 2, "a": 3} | {"a": 3, "b": 1}
(1 row)
```

| | `JSON` | `JSONB` |
|---|--------|---------|
| Storage | Text copy | Decomposed binary |
| Insert speed | Faster (no conversion) | Slightly slower |
| Query speed | Slow (re-parse) | Fast |
| Indexing | No GIN support | GIN, expression indexes |
| Key order / duplicates | Preserved | Normalised |

### 1.2 The operators

We will use a small table of customer profiles.

```sql
CREATE TABLE customer_profiles (
    customer_id INT PRIMARY KEY REFERENCES customers (customer_id),
    profile     JSONB NOT NULL
);

INSERT INTO customer_profiles VALUES
(1, '{"plan":"pro","tags":["vip","newsletter"],"address":{"city":"New York","zip":"10001"},"age":34}'),
(2, '{"plan":"free","tags":["newsletter"],"address":{"city":"Chicago"}}'),
(3, '{"plan":"free","tags":[],"address":{"city":"New York","zip":"10002"},"age":null}');
```

| Operator | Meaning | Returns |
|----------|---------|---------|
| `->` | Get field (by key) or element (by index) | `jsonb` |
| `->>` | Same, as text | `text` |
| `#>` / `#>>` | Get nested value by path array | `jsonb` / `text` |
| `@>` | Left contains right | `boolean` |
| `?` | Does the top-level key (or string array element) exist? | `boolean` |
| `?\|`, `?&` | Any / all of these keys exist | `boolean` |

```sql
SELECT customer_id,
       profile -> 'plan'                 AS plan_json,
       profile ->> 'plan'                AS plan_text,
       profile -> 'address' ->> 'city'   AS city,
       profile #>> '{address,zip}'       AS zip,
       profile -> 'tags' -> 0            AS first_tag
FROM customer_profiles
ORDER BY customer_id;
```

```output
 customer_id | plan_json | plan_text |   city   |  zip  |  first_tag
-------------+-----------+-----------+----------+-------+--------------
           1 | "pro"     | pro       | New York | 10001 | "vip"
           2 | "free"    | free      | Chicago  |       | "newsletter"
           3 | "free"    | free      | New York | 10002 |
(3 rows)
```

Filtering uses containment and key existence:

```sql
SELECT customer_id FROM customer_profiles WHERE profile @> '{"plan":"free"}' ORDER BY 1;
SELECT customer_id FROM customer_profiles WHERE profile ? 'age' ORDER BY 1;
SELECT customer_id FROM customer_profiles WHERE profile -> 'tags' ? 'vip' ORDER BY 1;
SELECT customer_id FROM customer_profiles WHERE profile ?| ARRAY['zzz', 'plan'] ORDER BY 1;
```

```output
 customer_id
-------------
           2
           3
(2 rows)

 customer_id
-------------
           1
           3
(2 rows)

 customer_id
-------------
           1
(1 row)

 customer_id
-------------
           1
           2
           3
(3 rows)
```

Notice that customer 3 has `"age": null`. That is a JSON `null`, which is a value, not a missing key:

```sql
SELECT customer_id,
       profile -> 'age'  IS NULL AS arrow_is_null,
       profile ->> 'age' IS NULL AS text_is_null,
       profile -> 'age'          AS raw
FROM customer_profiles
ORDER BY customer_id;
```

```output
 customer_id | arrow_is_null | text_is_null | raw
-------------+---------------+--------------+------
           1 | f             | f            | 34
           2 | t             | t            |
           3 | f             | t            | null
(3 rows)
```

> [!WARNING]
> **Common mistake:** `->>` returns **text**. Comparing it with a number fails, or sorts alphabetically ("9" > "10"). Cast first: `(profile ->> 'age')::int`.

```sql
SELECT customer_id FROM customer_profiles WHERE profile ->> 'age' > 30;
```

```output
ERROR:  operator does not exist: text > integer at character 67
```

**Your turn:** return the customer ids whose profile has the plan `pro` **and** the tag `vip`, using a single `@>`.

<details>
<summary>Answer</summary>

```sql
SELECT customer_id
FROM customer_profiles
WHERE profile @> '{"plan":"pro","tags":["vip"]}';
```

```output
 customer_id
-------------
           1
(1 row)
```

</details>

## 2. Changing, expanding and building JSONB (Intermediate)

### 2.1 Analogy: editing a form with a pencil, flattening it into rows

`JSONB` values are immutable; "editing" produces a new value that you write back. Common functions:

- `jsonb_set(target, path, new_value)` replaces (or creates) a value at a path.
- `a || b` merges objects (right side wins); `jsonb - 'key'` removes a key.
- `jsonb_array_elements`, `jsonb_each`, `jsonb_object_keys` flatten JSON into rows.
- `jsonb_build_object`, `jsonb_agg`, `to_jsonb` build JSON from rows.

```sql
SELECT customer_id,
       jsonb_set(profile, '{address,zip}', '"99999"')   AS new_zip,
       profile || '{"plan":"enterprise"}'               AS merged,
       profile - 'tags'                                 AS without_tags
FROM customer_profiles
WHERE customer_id = 2;
```

```output
 customer_id |                                         new_zip                                          |                                     merged                                     |                   without_tags
-------------+------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------+--------------------------------------------------
           2 | {"plan": "free", "tags": ["newsletter"], "address": {"zip": "99999", "city": "Chicago"}} | {"plan": "enterprise", "tags": ["newsletter"], "address": {"city": "Chicago"}} | {"plan": "free", "address": {"city": "Chicago"}}
(1 row)
```

To persist a change write it back with `UPDATE` (here undone with `ROLLBACK`):

```sql
BEGIN;
UPDATE customer_profiles
SET profile = jsonb_set(profile, '{plan}', '"pro"')
WHERE customer_id = 2;
SELECT profile ->> 'plan' AS plan FROM customer_profiles WHERE customer_id = 2;
ROLLBACK;
```

```output
BEGIN
UPDATE 1
 plan
------
 pro
(1 row)

ROLLBACK
```

Flatten an array into one row per tag, joining back to the customer:

```sql
SELECT c.name, t.tag
FROM customer_profiles cp
JOIN customers c ON c.customer_id = cp.customer_id
CROSS JOIN LATERAL jsonb_array_elements_text(cp.profile -> 'tags') AS t(tag)
ORDER BY c.name, t.tag;
```

```output
 name |    tag
------+------------
 Ann  | newsletter
 Ann  | vip
 Ben  | newsletter
(3 rows)
```

Build JSON from relational data:

```sql
SELECT jsonb_build_object('city', city, 'customers', jsonb_agg(name ORDER BY name)) AS city_doc
FROM customers
GROUP BY city
ORDER BY city;
```

```output
                      city_doc
----------------------------------------------------
 {"city": "Boston", "customers": ["Dan"]}
 {"city": "Chicago", "customers": ["Ben", "Eli"]}
 {"city": "New York", "customers": ["Ann", "Cara"]}
(3 rows)
```

> [!WARNING]
> **Common mistake:** `jsonb_set` needs a **JSON** value as the third argument. Strings must be double-quoted inside single quotes (`'"pro"'`); `'pro'` is invalid JSON and raises an error. Also, `jsonb_set` returns `NULL` if the target is `NULL`.

**Your turn:** for customer 1, produce the profile with the `age` key removed and `"vip_since":"2024"` added.

<details>
<summary>Answer</summary>

```sql
SELECT (profile - 'age') || '{"vip_since":"2024"}' AS updated
FROM customer_profiles
WHERE customer_id = 1;
```

```output
                                                       updated
----------------------------------------------------------------------------------------------------------------------
 {"plan": "pro", "tags": ["vip", "newsletter"], "address": {"zip": "10001", "city": "New York"}, "vip_since": "2024"}
(1 row)
```

</details>

## 3. Arrays (Beginner)

### 3.1 Analogy: a bag of labels on one row

An array column is like putting **several luggage tags on one suitcase** rather than creating a separate tags table. Any type can be an array: `INT[]`, `TEXT[]`. Arrays are **1-based**. Literals use `ARRAY['a','b']` or the string form `'{a,b}'`.

```sql
CREATE TABLE articles_tags (id INT PRIMARY KEY, title TEXT, tags TEXT[]);
INSERT INTO articles_tags VALUES
(1, 'Intro to SQL',     '{sql,beginner}'),
(2, 'Index internals',  ARRAY['postgres','index','sql']),
(3, 'Python tips',      '{python}');

SELECT title, tags[1] AS first_tag, array_length(tags, 1) AS n_tags
FROM articles_tags
ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 3
      title      | first_tag | n_tags
-----------------+-----------+--------
 Intro to SQL    | sql       |      2
 Index internals | postgres  |      3
 Python tips     | python    |      1
(3 rows)
```

Key operators:

| Operator / function | Meaning |
|---------------------|---------|
| `'x' = ANY(arr)` | Some element equals x |
| `arr @> ARRAY[..]` | Array contains all of these |
| `arr <@ ARRAY[..]` | Array is contained in |
| `arr && ARRAY[..]` | Arrays overlap (share at least one element) |
| `unnest(arr)` | One row per element |
| `array_agg(col)` | Aggregate rows into an array |

```sql
SELECT id FROM articles_tags WHERE 'sql' = ANY(tags) ORDER BY id;
SELECT id FROM articles_tags WHERE tags @> ARRAY['sql','index'] ORDER BY id;
SELECT id FROM articles_tags WHERE tags && ARRAY['python','beginner'] ORDER BY id;
```

```output
 id
----
  1
  2
(2 rows)

 id
----
  2
(1 row)

 id
----
  1
  3
(2 rows)
```

Turn arrays into rows and rows back into arrays:

```sql
SELECT tag, count(*) AS uses
FROM articles_tags, unnest(tags) AS tag
GROUP BY tag
ORDER BY uses DESC, tag;

SELECT city, array_agg(name ORDER BY name) AS customers
FROM customers
GROUP BY city
ORDER BY city;
```

```output
   tag    | uses
----------+------
 sql      |    2
 beginner |    1
 index    |    1
 postgres |    1
 python   |    1
(5 rows)

   city   | customers
----------+------------
 Boston   | {Dan}
 Chicago  | {Ben,Eli}
 New York | {Ann,Cara}
(3 rows)
```

> [!WARNING]
> **Common mistake:** arrays start at 1, not 0, and an out-of-range index returns `NULL` instead of an error. Also, `= ANY(...)` is not index-assisted by default; use `@>` with a GIN index for large tables.

**Your turn:** find the articles that do **not** contain the tag `sql`.

<details>
<summary>Answer</summary>

```sql
SELECT id, title FROM articles_tags WHERE NOT ('sql' = ANY(tags)) ORDER BY id;
```

```output
 id |    title
----+-------------
  3 | Python tips
(1 row)
```

</details>

## 4. generate_series (Beginner)

### 4.1 Analogy: a ruler you can print on demand

`generate_series(start, stop[, step])` is a **ruler with marks printed on demand**. It returns a set of rows: integers, timestamps or dates (with an interval step). Its best use: build a complete calendar and `LEFT JOIN` real data to it so empty days still appear.

```sql
SELECT generate_series(1, 10, 3) AS n;
```

```output
 n
----
  1
  4
  7
 10
(4 rows)
```

```sql
SELECT d::date AS day
FROM generate_series('2024-06-01'::date, '2024-06-04'::date, '1 day') AS d;
```

```output
    day
------------
 2024-06-01
 2024-06-02
 2024-06-03
 2024-06-04
(4 rows)
```

Gap filling (the pattern for problem 3): generate the days, left join the facts, and count a column from the right-hand table so missing days give 0.

```sql
SELECT to_char(m, 'YYYY-MM') AS month, count(p.payment_id) AS payments
FROM generate_series('2024-04-01'::date, '2024-07-01'::date, '1 month') AS m
LEFT JOIN payments p ON date_trunc('month', p.payment_date) = m
GROUP BY m
ORDER BY m;
```

```output
  month  | payments
---------+----------
 2024-04 |        3
 2024-05 |        2
 2024-06 |        2
 2024-07 |        0
(4 rows)
```

It is also handy for creating test data, which we use later:

```sql
SELECT g AS id, 'user' || g AS username FROM generate_series(1, 3) AS g;
```

```output
 id | username
----+----------
  1 | user1
  2 | user2
  3 | user3
(3 rows)
```

> [!WARNING]
> **Common mistake:** using `count(*)` in a gap-filling query. The calendar row always exists, so `count(*)` gives 1 for empty days; count a column of the joined table instead. Also remember that with `date` arguments `generate_series` returns `timestamptz`, so cast with `::date` when you need dates.

**Your turn:** produce the even numbers from 2 to 10.

<details>
<summary>Answer</summary>

```sql
SELECT generate_series(2, 10, 2) AS even;
```

```output
 even
------
    2
    4
    6
    8
   10
(5 rows)
```

</details>

## 5. ENUM types and DISTINCT ON (Intermediate)

### 5.1 Analogy: a dropdown menu with a fixed order

An `ENUM` is a **dropdown list**: a column can only hold one of the declared labels, stored in 4 bytes, and values sort in the order they were declared (not alphabetically).

```sql
CREATE TYPE ticket_status AS ENUM ('open', 'in_progress', 'closed');
CREATE TABLE tickets (id SERIAL PRIMARY KEY, title TEXT, status ticket_status NOT NULL DEFAULT 'open');
INSERT INTO tickets (title, status) VALUES
('Login bug', 'closed'), ('Slow report', 'open'), ('Typo', 'in_progress'), ('Crash', 'open');

SELECT title, status FROM tickets ORDER BY status, id;
```

```output
CREATE TYPE
CREATE TABLE
INSERT 0 4
    title    |   status
-------------+-------------
 Slow report | open
 Crash       | open
 Typo        | in_progress
 Login bug   | closed
(4 rows)
```

```sql
INSERT INTO tickets (title, status) VALUES ('Weird', 'bogus');
```

```output
ERROR:  invalid input value for enum ticket_status: "bogus" at character 54
```

Add a label (existing rows are unaffected; you cannot easily remove or reorder labels):

```sql
ALTER TYPE ticket_status ADD VALUE 'reopened' AFTER 'closed';
SELECT enum_range(NULL::ticket_status);
```

```output
ALTER TYPE
             enum_range
------------------------------------
 {open,in_progress,closed,reopened}
(1 row)
```

| Option | Good for | Drawbacks |
|--------|----------|-----------|
| `ENUM` | Small, stable, ordered sets (status, size) | Hard to remove or rename labels, PostgreSQL-specific, no extra attributes |
| Lookup table + foreign key | Values that change, need extra columns (display name, active flag) | Join needed, more tables |
| `CHECK (col IN (...))` | Very small fixed lists, simplest portable option (as in `orders.status`) | Changing the list means altering the constraint |

### 5.2 DISTINCT ON: one row per group, your choice of which

`DISTINCT ON (expr)` keeps the **first row of each group** according to `ORDER BY`, like picking the newest photo from each album. The `ORDER BY` must start with the `DISTINCT ON` expressions; the following sort keys decide which row wins.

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

> [!WARNING]
> **Common mistake:** omitting the tie-breaking `ORDER BY` columns. Without them the "first" row per group is arbitrary. Also `DISTINCT ON` is PostgreSQL-only; the portable alternative is `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...) = 1`.

**Your turn:** list the most expensive product in each category.

<details>
<summary>Answer</summary>

```sql
SELECT DISTINCT ON (category) category, product_name, price
FROM products
ORDER BY category, price DESC;
```

```output
  category   | product_name |  price
-------------+--------------+---------
 Electronics | Laptop       | 1000.00
 Furniture   | Desk         |  300.00
 Stationery  | Notebook     |    5.00
(3 rows)
```

</details>

## 6. Indexing JSONB (Intermediate)

### 6.1 Analogy: an index of words at the back of a book

A GIN (Generalised Inverted Index) on `JSONB` is the **keyword index at the back of a book**: it maps each key and value to the rows that contain it, so `@>` and `?` searches skip the full scan. Two operator classes exist:

| Operator class | Supports | Size and speed |
|----------------|----------|----------------|
| `jsonb_ops` (default) | `@>`, `?`, `?\|`, `?&`, `@?`, `@@` | Bigger index |
| `jsonb_path_ops` | `@>`, `@?`, `@@` only | Smaller and faster for containment |

A B-tree **expression index** is better when you always filter on one scalar field, such as `payload ->> 'user'`.

We need a larger table, because on a three-row table the planner correctly prefers a sequential scan.

```sql
CREATE TABLE events_big AS
SELECT g AS id,
       jsonb_build_object('user', 'u' || (g % 1000),
                          'tags', jsonb_build_array('t' || (g % 50)),
                          'amount', g % 100) AS payload
FROM generate_series(1, 50000) AS g;

ANALYZE events_big;

EXPLAIN (COSTS OFF) SELECT * FROM events_big WHERE payload @> '{"user":"u7"}';
```

```output
SELECT 50000
ANALYZE
                   QUERY PLAN
------------------------------------------------
 Seq Scan on events_big
   Filter: (payload @> '{"user": "u7"}'::jsonb)
(2 rows)
```

```sql
CREATE INDEX events_big_gin ON events_big USING GIN (payload);
ANALYZE events_big;

EXPLAIN (COSTS OFF) SELECT * FROM events_big WHERE payload @> '{"user":"u7"}';
```

```output
CREATE INDEX
ANALYZE
                        QUERY PLAN
----------------------------------------------------------
 Bitmap Heap Scan on events_big
   Recheck Cond: (payload @> '{"user": "u7"}'::jsonb)
   ->  Bitmap Index Scan on events_big_gin
         Index Cond: (payload @> '{"user": "u7"}'::jsonb)
(4 rows)
```

Now the `jsonb_path_ops` variant and the operator it cannot serve:

```sql
DROP INDEX events_big_gin;
CREATE INDEX events_big_gin ON events_big USING GIN (payload jsonb_path_ops);

EXPLAIN (COSTS OFF) SELECT * FROM events_big WHERE payload @> '{"user":"u7"}';
EXPLAIN (COSTS OFF) SELECT * FROM events_big WHERE payload ? 'no_such_key';
```

```output
DROP INDEX
CREATE INDEX
                        QUERY PLAN
----------------------------------------------------------
 Bitmap Heap Scan on events_big
   Recheck Cond: (payload @> '{"user": "u7"}'::jsonb)
   ->  Bitmap Index Scan on events_big_gin
         Index Cond: (payload @> '{"user": "u7"}'::jsonb)
(4 rows)

                QUERY PLAN
-------------------------------------------
 Seq Scan on events_big
   Filter: (payload ? 'no_such_key'::text)
(2 rows)
```

The expression index for one scalar field:

```sql
CREATE INDEX events_big_user ON events_big ((payload ->> 'user'));
ANALYZE events_big;

EXPLAIN (COSTS OFF) SELECT * FROM events_big WHERE payload ->> 'user' = 'u7';
```

```output
CREATE INDEX
ANALYZE
                          QUERY PLAN
---------------------------------------------------------------
 Bitmap Heap Scan on events_big
   Recheck Cond: ((payload ->> 'user'::text) = 'u7'::text)
   ->  Bitmap Index Scan on events_big_user
         Index Cond: ((payload ->> 'user'::text) = 'u7'::text)
(4 rows)
```

> [!WARNING]
> **Common mistake:** creating the GIN index and then querying with `->>`: `WHERE payload ->> 'user' = 'u7'` cannot use a GIN index on `payload`. The query form must match the index: `@>` for GIN, the same expression for an expression index.

**Your turn:** add a GIN index (default operator class) on `payload` named `events_big_gin_all` and confirm that the `?` query now uses an index.

<details>
<summary>Answer</summary>

```sql
CREATE INDEX events_big_gin_all ON events_big USING GIN (payload);
ANALYZE events_big;
EXPLAIN (COSTS OFF) SELECT * FROM events_big WHERE payload ? 'no_such_key';
```

```output
CREATE INDEX
ANALYZE
                     QUERY PLAN
-----------------------------------------------------
 Bitmap Heap Scan on events_big
   Recheck Cond: (payload ? 'no_such_key'::text)
   ->  Bitmap Index Scan on events_big_gin_all
         Index Cond: (payload ? 'no_such_key'::text)
(4 rows)
```

</details>

## 7. Full-text search (Intermediate)

### 7.1 Analogy: a librarian who understands word families

`LIKE '%search%'` matches letters. **Full-text search** matches *meaning-ish*: it reduces words to their stem (`searching`, `searched` become `search`), drops stop words (`the`, `is`) and compares **lexemes**. Two data types do the work:

- `tsvector`: a document turned into sorted lexemes with positions.
- `tsquery`: the search expression with `&` (and), `|` (or), `!` (not) and `<->` (followed by).

A **text search configuration** (such as `english` or `simple`) chooses the dictionary: stemming rules and stop words. `simple` does no stemming.

```sql
SELECT to_tsvector('english', 'The quick brown foxes jumped over the lazy dogs') AS doc,
       to_tsquery('english', 'jumping & fox') AS query;
```

```output
                          doc                          |     query
-------------------------------------------------------+----------------
 'brown':3 'dog':9 'fox':4 'jump':5 'lazi':8 'quick':2 | 'jump' & 'fox'
(1 row)
```

The match operator is `@@`:

```sql
SELECT to_tsvector('english', 'foxes jumped') @@ to_tsquery('english', 'fox & jump') AS english_match,
       to_tsvector('simple',  'foxes jumped') @@ to_tsquery('simple',  'fox & jump') AS simple_match;
```

```output
 english_match | simple_match
---------------+--------------
 t             | f
(1 row)
```

Three ways to build a query from user input:

```sql
SELECT plainto_tsquery('english', 'quick brown fox')           AS plain,
       phraseto_tsquery('english', 'quick brown fox')          AS phrase,
       websearch_to_tsquery('english', '"quick fox" -dog or cat') AS web;
```

```output
           plain           |            phrase             |                web
---------------------------+-------------------------------+------------------------------------
 'quick' & 'brown' & 'fox' | 'quick' <-> 'brown' <-> 'fox' | 'quick' <-> 'fox' & !'dog' | 'cat'
(1 row)
```

A realistic setup stores a generated `tsvector` column, indexes it with GIN and ranks results:

```sql
CREATE TABLE articles (
    id    INT PRIMARY KEY,
    title TEXT,
    body  TEXT,
    tsv   tsvector GENERATED ALWAYS AS
          (setweight(to_tsvector('english', title), 'A') ||
           setweight(to_tsvector('english', body),  'B')) STORED
);
CREATE INDEX articles_tsv_idx ON articles USING GIN (tsv);

INSERT INTO articles (id, title, body) VALUES
(1, 'Searching in Postgres', 'Full text search uses tsvector and tsquery.'),
(2, 'Indexes', 'A GIN index makes text search fast.'),
(3, 'Cooking pasta', 'Boil water and add salt.');

SELECT id, title, round(ts_rank(tsv, q)::numeric, 3) AS rank
FROM articles, websearch_to_tsquery('english', 'text search') AS q
WHERE tsv @@ q
ORDER BY rank DESC, id;
```

```output
CREATE TABLE
CREATE INDEX
INSERT 0 3
 id |         title         | rank
----+-----------------------+-------
  1 | Searching in Postgres | 0.760
  2 | Indexes               | 0.396
(2 rows)
```

> [!WARNING]
> **Common mistake:** `to_tsvector(body)` without a configuration depends on `default_text_search_config`, and an expression index must use the **two-argument** form (`to_tsvector('english', body)`), with the same expression in the query, or the index is not used. Also feeding raw user text to `to_tsquery` raises syntax errors; use `websearch_to_tsquery`.

**Your turn:** find the articles that mention `boil` using `plainto_tsquery`.

<details>
<summary>Answer</summary>

```sql
SELECT id, title FROM articles WHERE tsv @@ plainto_tsquery('english', 'boiling');
```

```output
 id |     title
----+---------------
  3 | Cooking pasta
(1 row)
```

</details>

## 8. Table inheritance and declarative partitioning (Advanced)

### 8.1 Analogy: a filing cabinet with one drawer per month

A huge table is like one enormous drawer. **Partitioning** splits it into several drawers (partitions) while you still talk to one table. A query that filters on the partition key opens only the relevant drawers; skipping the others is called **partition pruning**. Benefits: faster scans of recent data, easy removal of old data (`DROP`/`DETACH` a partition instead of a huge `DELETE`), smaller indexes, maintenance per partition.

**Table inheritance** is the older mechanism: a child table `INHERITS` a parent and gets its columns; querying the parent also reads the children.

```sql
CREATE TABLE vehicles (id INT, name TEXT);
CREATE TABLE cars (doors INT) INHERITS (vehicles);
INSERT INTO vehicles VALUES (1, 'generic');
INSERT INTO cars VALUES (2, 'sedan', 4);

SELECT tableoid::regclass AS source, id, name FROM vehicles ORDER BY id;
SELECT id, name FROM ONLY vehicles;
```

```output
CREATE TABLE
CREATE TABLE
INSERT 0 1
INSERT 0 1
  source  | id |  name
----------+----+---------
 vehicles |  1 | generic
 cars     |  2 | sedan
(2 rows)

 id |  name
----+---------
  1 | generic
(1 row)
```

Inheritance has no automatic routing of inserts, and unique constraints and foreign keys do not span children. It is rarely used today; prefer declarative partitioning (PostgreSQL 10+).

### 8.2 Strategies

| Strategy | Rule | Typical use |
|----------|------|-------------|
| `RANGE` | Each partition holds a range of the key | Dates, ids (time series) |
| `LIST` | Each partition holds listed values | Region, tenant, status |
| `HASH` | `hash(key) mod N` picks the partition | Even spread when there is no natural range |

```sql
CREATE TABLE payments_part (
    payment_id   INT,
    order_id     INT NOT NULL,
    amount       NUMERIC(10, 2) NOT NULL,
    payment_date DATE NOT NULL,
    PRIMARY KEY (payment_id, payment_date)
) PARTITION BY RANGE (payment_date);

CREATE TABLE payments_2024_04 PARTITION OF payments_part FOR VALUES FROM ('2024-04-01') TO ('2024-05-01');
CREATE TABLE payments_2024_05 PARTITION OF payments_part FOR VALUES FROM ('2024-05-01') TO ('2024-06-01');
CREATE TABLE payments_2024_06 PARTITION OF payments_part FOR VALUES FROM ('2024-06-01') TO ('2024-07-01');
CREATE TABLE payments_other   PARTITION OF payments_part DEFAULT;

INSERT INTO payments_part SELECT payment_id, order_id, amount, payment_date FROM payments;

SELECT tableoid::regclass AS partition, count(*) AS rows, sum(amount) AS total
FROM payments_part
GROUP BY 1
ORDER BY 1;
```

```output
CREATE TABLE
CREATE TABLE
CREATE TABLE
CREATE TABLE
CREATE TABLE
INSERT 0 7
    partition     | rows |  total
------------------+------+---------
 payments_2024_04 |    3 | 1700.00
 payments_2024_05 |    2 | 1125.00
 payments_2024_06 |    2 |  250.00
(3 rows)
```

The range is lower bound inclusive, upper bound exclusive. Pruning in action:

```sql
EXPLAIN (COSTS OFF)
SELECT * FROM payments_part WHERE payment_date >= '2024-06-01' AND payment_date < '2024-07-01';
```

```output
                                        QUERY PLAN
------------------------------------------------------------------------------------------
 Seq Scan on payments_2024_06 payments_part
   Filter: ((payment_date >= '2024-06-01'::date) AND (payment_date < '2024-07-01'::date))
(2 rows)
```

Only `payments_2024_06` appears: the others were pruned at plan time. Without a filter on the key, every partition is scanned:

```sql
EXPLAIN (COSTS OFF) SELECT * FROM payments_part WHERE order_id = 3;
```

```output
                     QUERY PLAN
----------------------------------------------------
 Append
   ->  Seq Scan on payments_2024_04 payments_part_1
         Filter: (order_id = 3)
   ->  Seq Scan on payments_2024_05 payments_part_2
         Filter: (order_id = 3)
   ->  Seq Scan on payments_2024_06 payments_part_3
         Filter: (order_id = 3)
   ->  Seq Scan on payments_other payments_part_4
         Filter: (order_id = 3)
(9 rows)
```

List and hash partitions follow the same pattern:

```sql
CREATE TABLE sales_region (id INT, region TEXT) PARTITION BY LIST (region);
CREATE TABLE sales_eu PARTITION OF sales_region FOR VALUES IN ('de', 'fr');
CREATE TABLE sales_us PARTITION OF sales_region FOR VALUES IN ('us', 'ca');

CREATE TABLE sales_hash (id INT) PARTITION BY HASH (id);
CREATE TABLE sales_hash_0 PARTITION OF sales_hash FOR VALUES WITH (MODULUS 2, REMAINDER 0);
CREATE TABLE sales_hash_1 PARTITION OF sales_hash FOR VALUES WITH (MODULUS 2, REMAINDER 1);
INSERT INTO sales_hash SELECT g FROM generate_series(1, 10) AS g;

SELECT tableoid::regclass AS partition, count(*) FROM sales_hash GROUP BY 1 ORDER BY 1;
INSERT INTO sales_region VALUES (1, 'jp');
```

```output
CREATE TABLE
CREATE TABLE
CREATE TABLE
CREATE TABLE
CREATE TABLE
CREATE TABLE
INSERT 0 10
  partition   | count
--------------+-------
 sales_hash_0 |     2
 sales_hash_1 |     8
(2 rows)

ERROR:  no partition of relation "sales_region" found for row
```

Housekeeping commands you should know: `ALTER TABLE parent DETACH PARTITION child;` (keep the data as a normal table), `ATTACH PARTITION`, and `DROP TABLE child;` for instant archival.

> [!WARNING]
> **Common mistake:** every `PRIMARY KEY` or `UNIQUE` constraint on a partitioned table must include the partition key columns (hence `(payment_id, payment_date)` above). Also forgetting a `DEFAULT` partition (or creating the next month's partition in time) makes inserts fail with "no partition of relation found".

**Your turn:** which partition does a payment dated `2024-05-31` land in, and one dated `2024-07-15`?

<details>
<summary>Answer</summary>

```sql
BEGIN;
INSERT INTO payments_part VALUES (100, 1, 1.00, '2024-05-31'), (101, 1, 1.00, '2024-07-15');
SELECT payment_id, tableoid::regclass AS partition FROM payments_part WHERE payment_id >= 100 ORDER BY 1;
ROLLBACK;
```

```output
BEGIN
INSERT 0 2
 payment_id |    partition
------------+------------------
        100 | payments_2024_05
        101 | payments_other
(2 rows)

ROLLBACK
```

</details>

## 9. Extensions (Advanced)

### 9.1 Analogy: apps for your database

PostgreSQL ships a small core; **extensions** are installable add-ons that bring new types, functions, operators and index types. List what the server offers and what you installed:

```sql
SELECT name, default_version
FROM pg_available_extensions
WHERE name IN ('pg_trgm', 'hstore', 'unaccent', 'uuid-ossp', 'pgcrypto', 'postgres_fdw', 'postgis')
ORDER BY name;
```

```output
     name     | default_version
--------------+-----------------
 hstore       | 1.8
 pg_trgm      | 1.6
 pgcrypto     | 1.3
 postgres_fdw | 1.1
 unaccent     | 1.1
 uuid-ossp    | 1.1
(6 rows)
```

| Extension | Solves |
|-----------|--------|
| `pg_trgm` | Fuzzy matching, typo-tolerant search, fast `LIKE '%x%'` and `ILIKE` via trigram GIN/GiST indexes |
| `uuid-ossp` | Generate UUIDs (v1, v3, v4, v5). Since PostgreSQL 13 `gen_random_uuid()` is built in |
| `pgcrypto` | Hashing, password hashing (`crypt`), encryption, random bytes |
| `hstore` | Key/value pairs in a column (largely superseded by JSONB) |
| `unaccent` | Strip accents for search |
| `postgis` | Geographic types and spatial indexes (not bundled in the image; a separate install) |
| `postgres_fdw` | Query tables in other PostgreSQL servers (chapter 10) |

### 9.2 pg_trgm: fuzzy search

A trigram is a three-letter chunk. Two strings are similar when they share many trigrams, like comparing two words by their overlapping pieces.

```sql
CREATE EXTENSION pg_trgm;

SELECT show_trgm('Cara') AS trigrams, round(similarity('Cara', 'Kara')::numeric, 3) AS sim;
```

```output
CREATE EXTENSION
          trigrams           |  sim
-----------------------------+-------
 {"  c"," ca",ara,car,"ra "} | 0.250
(1 row)
```

```sql
SELECT name, round(similarity(name, 'Caro')::numeric, 3) AS sim
FROM customers
WHERE name % 'Caro'
ORDER BY sim DESC, name;
```

```output
 name |  sim
------+-------
 Cara | 0.429
(1 row)
```

`%` means "similarity above `pg_trgm.similarity_threshold` (default 0.3)". Speed up fuzzy and substring search with a trigram index:

```sql
CREATE INDEX customers_name_trgm ON customers USING GIN (name gin_trgm_ops);
SELECT name FROM customers WHERE name ILIKE '%an%' ORDER BY name;
```

```output
CREATE INDEX
 name
------
 Ann
 Dan
(2 rows)
```

### 9.3 hstore, unaccent, uuid-ossp, pgcrypto

```sql
CREATE EXTENSION hstore;
CREATE EXTENSION unaccent;
CREATE EXTENSION "uuid-ossp";
CREATE EXTENSION pgcrypto;

SELECT 'color=>red, size=>L'::hstore -> 'size'  AS hstore_size,
       unaccent('Café Zürich')            AS plain_text,
       length(uuid_generate_v4()::text)         AS uuid_len,
       length(gen_random_uuid()::text)          AS builtin_uuid_len,
       encode(digest('abc', 'sha256'), 'hex')   AS sha256;
```

```output
CREATE EXTENSION
CREATE EXTENSION
CREATE EXTENSION
CREATE EXTENSION
 hstore_size | plain_text  | uuid_len | builtin_uuid_len |                              sha256
-------------+-------------+----------+------------------+------------------------------------------------------------------
 L           | Cafe Zurich |       36 |               36 | ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
(1 row)
```

Passwords: store a salted slow hash and verify by re-hashing with the stored value as salt.

```sql
SELECT crypt('secret', h) = h AS right_password,
       crypt('guess',  h) = h AS wrong_password
FROM (SELECT crypt('secret', gen_salt('bf')) AS h) AS t;
```

```output
 right_password | wrong_password
----------------+----------------
 t              | f
(1 row)
```

Installed extensions appear with `\dx`:

```sql
SELECT extname FROM pg_extension WHERE extname <> 'plpgsql' ORDER BY extname;
```

```output
  extname
-----------
 hstore
 pg_trgm
 pgcrypto
 unaccent
 uuid-ossp
(5 rows)
```

> [!WARNING]
> **Common mistake:** assuming an extension exists on a managed cloud database or a minimal image. `CREATE EXTENSION` fails with "extension is not available" if the files are not installed, and `postgis` is a separate package.

**Your turn:** use `pg_trgm` to find the customers whose city is similar to `Chicgo` (a typo).

<details>
<summary>Answer</summary>

```sql
SELECT DISTINCT city, round(similarity(city, 'Chicgo')::numeric, 3) AS sim
FROM customers
WHERE city % 'Chicgo'
ORDER BY sim DESC;
```

```output
  city   |  sim
---------+-------
 Chicago | 0.500
(1 row)
```

</details>

## 10. LISTEN/NOTIFY, advisory locks and foreign data wrappers (Advanced)

### 10.1 LISTEN / NOTIFY: a doorbell between sessions

`LISTEN channel` subscribes a connection to a named channel; `NOTIFY channel, 'payload'` (or `pg_notify(channel, payload)`) wakes every listener. Notifications are delivered **after the sender's transaction commits** and are lost if nobody is listening. They are cheap pub/sub for cache invalidation or "new work available" signals; use a queue table for guaranteed delivery. A trigger can call `pg_notify` to announce row changes.

```sql
LISTEN order_events;
SELECT pg_notify('order_events', 'order 9 created');
UNLISTEN order_events;
```

```output
LISTEN
 pg_notify
-----------

(1 row)

Asynchronous notification "order_events" with payload "order 9 created" received from server process with PID 6333.
UNLISTEN
```

Within `psql` an asynchronous message such as `Asynchronous notification "order_events" with payload "order 9 created" received from server process with PID ...` is printed after the next command. Payloads are limited to about 8000 bytes.

### 10.2 Advisory locks: named mutexes

Row and table locks protect data PostgreSQL knows about. **Advisory locks** are locks on an arbitrary number you choose, which the server tracks but never enforces on its own: like a "reserved" sign that all cooperating clients agree to respect. Typical use: ensure only one worker runs a nightly job.

```sql
SELECT pg_try_advisory_lock(42) AS got_it;

SELECT locktype, objid, mode FROM pg_locks WHERE locktype = 'advisory';

SELECT pg_advisory_unlock(42) AS released;
```

```output
 got_it
--------
 t
(1 row)

 locktype | objid |     mode
----------+-------+---------------
 advisory |    42 | ExclusiveLock
(1 row)

 released
----------
 t
(1 row)
```

`pg_try_advisory_lock` returns immediately (`false` if another session holds the key); `pg_advisory_lock` waits. Session-level locks last until unlocked or the session ends; the `_xact_` variants (`pg_advisory_xact_lock`) release at transaction end, which is safer with connection pools.

### 10.3 Foreign data wrappers: other data sources as local tables

A foreign data wrapper (FDW) is a **translator at a border post**: it lets you query an external source (another PostgreSQL server with `postgres_fdw`, a CSV file with `file_fdw`, MySQL, MongoDB, ...) as if it were a local table. Setup has three pieces: a server definition, a user mapping (credentials) and a foreign table. This demo points the wrapper back at our own database to stay self-contained (the `dbname` option must be a literal; in this tutorial's practice database it is `s11`, so use your own database name).

```sql
CREATE EXTENSION postgres_fdw;
CREATE SERVER loopback FOREIGN DATA WRAPPER postgres_fdw
    OPTIONS (host '127.0.0.1', dbname 's11');
CREATE USER MAPPING FOR CURRENT_USER SERVER loopback OPTIONS (user 'postgres');

CREATE FOREIGN TABLE remote_customers (customer_id INT, name TEXT, city TEXT)
    SERVER loopback OPTIONS (schema_name 'public', table_name 'customers');

SELECT * FROM remote_customers WHERE city = 'Boston';
```

```output
CREATE EXTENSION
CREATE SERVER
CREATE USER MAPPING
CREATE FOREIGN TABLE
 customer_id | name |  city
-------------+------+--------
           4 | Dan  | Boston
(1 row)
```

`EXPLAIN VERBOSE` shows the `WHERE` being sent to the remote server (predicate pushdown):

```sql
EXPLAIN (VERBOSE, COSTS OFF) SELECT * FROM remote_customers WHERE city = 'Boston';
```

```output
                                          QUERY PLAN
----------------------------------------------------------------------------------------------
 Foreign Scan on public.remote_customers
   Output: customer_id, name, city
   Remote SQL: SELECT customer_id, name, city FROM public.customers WHERE ((city = 'Boston'))
(3 rows)
```

> [!WARNING]
> **Common mistake:** treating foreign tables as local. Each query crosses the network, joins between two foreign tables may pull all rows locally, and statistics are poor. Use `IMPORT FOREIGN SCHEMA`, limit columns, and consider materialising the data. For real servers use a password in the user mapping and restrict who can create servers.

**Your turn:** what is the difference between an advisory lock and a `SELECT ... FOR UPDATE` row lock?

<details>
<summary>Answer</summary>

A `FOR UPDATE` lock is tied to actual rows and enforced automatically against writers of those rows. An advisory lock is just a number your application agrees on; PostgreSQL stores and queues it but never checks it against any data, so it works only if every client uses it.

</details>

## 11. JSONB or normal columns? (Advanced)

### 11.1 Analogy: a junk drawer versus labelled shelves

JSONB is a **flexible junk drawer** inside a tidy cabinet. It is great for the odds and ends that vary per item, and terrible for the things you reach for every day.

| Choose JSONB when | Choose normal columns when |
|-------------------|----------------------------|
| Attributes vary per row (product specs, user preferences, event payloads) | Every row has the field and you filter, join or sort on it |
| You store third-party API responses as-is | You need `NOT NULL`, `CHECK`, foreign keys and exact types |
| Schema changes constantly during early development | You need accurate planner statistics and compact storage |
| Data is read as a whole document | You update single fields often (JSONB rewrites the entire value) |

A common hybrid: stable core columns plus one `JSONB` column for extras, with a GIN or expression index on the few JSON keys you actually query. If a JSON key becomes hot, promote it to a real column (a generated column can do this: `price NUMERIC GENERATED ALWAYS AS ((data ->> 'price')::numeric) STORED`).

> [!NOTE]
> The planner keeps no per-key statistics inside JSONB, so row estimates for `payload ->> 'x' = ...` are guesses unless you add an expression index (which gets its own statistics).

## 12. Solving this section's programming problems

Each problem creates its own inline table; drop them afterwards (`DROP TABLE events, posts, docs;`).

### 1. Extract User and Amount From JSONB Events That Have the Tag 'b'

**Hints.**
- `payload ->> 'user'` gives text; `(payload ->> 'amount')::numeric` gives a number.
- The tags are a JSON array of strings; `payload -> 'tags' ? 'b'` tests whether `"b"` is an element.
- An equivalent filter is `payload @> '{"tags":["b"]}'`, which a GIN index can serve.

**Edge cases.** Event 3 has an empty array, so it never matches. A missing `tags` key makes `payload -> 'tags'` `NULL`, and `NULL ? 'b'` is `NULL`, which `WHERE` treats as false.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE events (id INT, payload JSONB);
INSERT INTO events VALUES
(1, '{"user":"ann","tags":["a","b"],"amount":10}'),
(2, '{"user":"ben","tags":["b"],"amount":25}'),
(3, '{"user":"cara","tags":[],"amount":40}');

SELECT payload ->> 'user'              AS user_name,
       (payload ->> 'amount')::numeric AS amount
FROM events
WHERE payload -> 'tags' ? 'b'
ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 3
 user_name | amount
-----------+--------
 ann       |     10
 ben       |     25
(2 rows)
```

</details>

### 2. Find Posts Tagged With Both 'sql' and 'postgres'

**Hints.**
- "Contains all of these" is the array operator `@>`.
- Compare with `ARRAY['sql','postgres']`; order inside the array does not matter.
- `&&` would be "either tag", the wrong operator here.

**Edge cases.** Duplicate or extra tags do not matter for `@>`. A `NULL` tags array never matches.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE posts (id INT, tags TEXT[]);
INSERT INTO posts VALUES
(1, '{sql,postgres}'),
(2, '{python}'),
(3, '{postgres,index,sql}');

SELECT id FROM posts WHERE tags @> ARRAY['sql', 'postgres'] ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 3
 id
----
  1
  3
(2 rows)
```

</details>

### 3. Fill Missing Days Between June 1 and June 3, 2024 With a Zero Payment Count

**Hints.**
- Generate the three dates with `generate_series(date, date, '1 day')`.
- `LEFT JOIN payments` on the date, so days without payments survive.
- `count(p.payment_id)` counts only real matches; `count(*)` would report 1 for empty days.

**Edge cases.** `generate_series` over `date` returns `timestamptz`, so cast to `date` both for display and for the join. Several payments on one day are counted correctly because of `GROUP BY`.

<details>
<summary>Reference solution</summary>

```sql
SELECT d::date AS day, count(p.payment_id) AS payment_count
FROM generate_series('2024-06-01'::date, '2024-06-03'::date, '1 day') AS d
LEFT JOIN payments p ON p.payment_date = d::date
GROUP BY d
ORDER BY d;
```

```output
    day     | payment_count
------------+---------------
 2024-06-01 |             0
 2024-06-02 |             1
 2024-06-03 |             0
(3 rows)
```

</details>

### 4. Search Documents Using Full-Text Search and English Stemming

**Hints.**
- Use `to_tsvector('english', body) @@ to_tsquery('english', 'search')`.
- Stemming reduces `Searching` and `search` to the same lexeme `search`.
- Always pass the configuration explicitly.

**Edge cases.** Document 2 contains `Indexes make queries fast`, with no search word. Stop words (`is`, `in`) are dropped and never match. Compare with `LIKE '%search%'`, which would also match `research`.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE docs (id INT, body TEXT);
INSERT INTO docs VALUES
(1, 'PostgreSQL supports full text search'),
(2, 'Indexes make queries fast'),
(3, 'Searching text in PostgreSQL is powerful');

SELECT id
FROM docs
WHERE to_tsvector('english', body) @@ to_tsquery('english', 'search')
ORDER BY id;
```

```output
CREATE TABLE
INSERT 0 3
 id
----
  1
  3
(2 rows)
```

</details>

### Practice tasks

**Add a GIN index on `events.payload` and check the plan.** Hints: create the index, then `SET enable_seqscan = off;` because three rows are too few for the planner to choose the index; `RESET enable_seqscan;` afterwards.

<details>
<summary>Solution</summary>

```sql
CREATE INDEX events_payload_gin ON events USING GIN (payload);
SET enable_seqscan = off;
EXPLAIN (COSTS OFF) SELECT * FROM events WHERE payload @> '{"tags":["b"]}';
RESET enable_seqscan;
```

```output
CREATE INDEX
SET
                        QUERY PLAN
-----------------------------------------------------------
 Bitmap Heap Scan on events
   Recheck Cond: (payload @> '{"tags": ["b"]}'::jsonb)
   ->  Bitmap Index Scan on events_payload_gin
         Index Cond: (payload @> '{"tags": ["b"]}'::jsonb)
(4 rows)

RESET
```

</details>

**Partition a copy of `payments` by month using range partitioning.** Hints: section 8 above does exactly this; remember that the primary key must contain `payment_date`, and add a `DEFAULT` partition.

**Use `pg_trgm` for fuzzy customer name search.** Hints: section 9.2; `name % 'search term'` with `similarity()` for ranking and a `gin_trgm_ops` index for speed.

## 13. Interview Q&A

### Easy

**1. What is the difference between `JSON` and `JSONB`?**
`JSON` keeps the exact input text (whitespace, key order, duplicate keys) and re-parses it on each access. `JSONB` stores a decomposed binary form: no duplicate keys (last wins), no preserved order, faster queries, and it supports GIN indexes and more operators. Use `JSONB` unless you must keep the original text. *Probe:* "What do you lose with `JSONB`?" Key order and exact formatting; inserts are slightly slower.

**2. What do the operators `->`, `->>`, `@>` and `?` do on `JSONB`?**
`->` gets a field or array element as `jsonb`; `->>` gets it as `text`; `@>` tests that the left document contains the right one (structure and values); `?` tests whether a top-level key (or string array element) exists. *Probe:* "Why does `WHERE data->>'age' > 30` fail?" `->>` returns text; cast it.

**3. How do you declare and query an array column?**
Declare with `type[]`, for example `tags TEXT[]`. Insert with `'{a,b}'` or `ARRAY['a','b']`. Query with `'a' = ANY(tags)`, containment `tags @> ARRAY['a']`, overlap `&&`, index `tags[1]` (1-based) and `unnest(tags)` to expand into rows. *Probe:* when to prefer a join table (when you need to reference, constrain or query the elements heavily).

**4. What does `generate_series` do?**
It is a set-returning function producing a sequence of integers, timestamps or dates with an optional step. It is used for calendars, gap filling with `LEFT JOIN`, and test data. *Probe:* "Fill missing days in a report" (calendar `LEFT JOIN` data, `count(col)` not `count(*)`).

### Medium

**1. How do you index a `JSONB` column (GIN, `jsonb_path_ops`)?**
`CREATE INDEX ON t USING GIN (col);` supports `@>`, `?`, `?|`, `?&` and jsonpath operators. `USING GIN (col jsonb_path_ops)` is smaller and faster but only supports containment and jsonpath, not key-existence operators. For one scalar key use a B-tree expression index `((col ->> 'key'))`, and the query must use the same expression. *Probe:* why the planner ignores the index on a small table (a sequential scan is cheaper).

**2. When would you use an `ENUM` type instead of a lookup table or a `CHECK` constraint?**
Use `ENUM` for a small, stable, ordered set where compact storage and natural ordering help (status, size). Use a lookup table when values change often or carry attributes (labels, flags, translations); use `CHECK` for a short list when you want portability and easy change. Enum labels can be added but not removed or reordered easily. *Probe:* how to rename a value (`ALTER TYPE ... RENAME VALUE`).

**3. How does PostgreSQL full-text search work (`tsvector`, `tsquery`, text search configurations)?**
A document is parsed into tokens, normalised through a configuration's dictionaries (lowercasing, stop-word removal, stemming) into a `tsvector` of lexemes with positions. A search string becomes a `tsquery` with `&`, `|`, `!`, `<->`. The `@@` operator matches them; `ts_rank` orders results; a GIN index on the `tsvector` (often a stored generated column) makes it fast. The configuration (`english`, `simple`, ...) decides stemming and stop words and must be the same for indexing and querying. *Probe:* difference from `LIKE` and from `pg_trgm`.

**4. What does `DISTINCT ON` do?**
`SELECT DISTINCT ON (a) ... ORDER BY a, b DESC` returns the first row per distinct `a` as determined by the `ORDER BY`. It is a concise "latest or top-1 per group" tool. It is PostgreSQL-specific; the portable form uses `ROW_NUMBER()`. *Probe:* what happens without a full `ORDER BY` (arbitrary row).

**5. What are table inheritance and declarative partitioning?**
Inheritance lets a child table inherit a parent's columns and have parent queries include children; constraints, indexes and routing are manual. Declarative partitioning (PostgreSQL 10+) defines a partitioned parent with a partition key and partitions as children; inserts route automatically, the planner prunes, and constraints are partly shared. Partitioning is the recommended way to split large tables. *Probe:* limits (primary key must include the key; no global unique index across partitions).

### Hard

**1. What partitioning strategies exist (range, list, hash) and what is partition pruning?**
Range (continuous intervals, time series), list (explicit values), hash (modulus and remainder for even distribution). Pruning is the planner (at plan time with constants, at execution time with parameters) discarding partitions that cannot match the filter on the partition key, shown in `EXPLAIN` by missing partitions. It depends on `enable_partition_pruning` and on filtering the key without wrapping it in an unsuitable expression. *Probe:* how to retire old data (`DETACH`/`DROP PARTITION`) and why too many partitions slow planning.

**2. What are common extensions (`pg_trgm`, `uuid-ossp`, `pgcrypto`, `hstore`, `postgis`) and what do they solve?**
`pg_trgm`: fuzzy match and fast `LIKE/ILIKE` via trigram indexes. `uuid-ossp`: UUID generation (built-in `gen_random_uuid()` covers v4 since 13). `pgcrypto`: hashing, `crypt` password hashing, encryption. `hstore`: key/value column, mostly replaced by JSONB. `postgis`: geospatial types, functions and GiST indexes. Install with `CREATE EXTENSION`, per database. *Probe:* "Which would you use for typo-tolerant search?" `pg_trgm`.

**3. What are `LISTEN`/`NOTIFY` and advisory locks?**
`LISTEN`/`NOTIFY` is lightweight pub/sub between sessions: notifications are delivered on commit, are not persisted and can be missed by disconnected clients. Advisory locks are application-defined locks on numbers (session or transaction scoped, shared or exclusive) that PostgreSQL tracks but does not tie to data; used for job singletons and custom mutexes. *Probe:* pitfalls: session-level advisory locks with connection pooling can leak; prefer `pg_advisory_xact_lock`.

**4. What are foreign data wrappers?**
An implementation of the SQL/MED standard: a wrapper plus `CREATE SERVER`, `CREATE USER MAPPING` and `CREATE FOREIGN TABLE` (or `IMPORT FOREIGN SCHEMA`) exposes external data as tables. `postgres_fdw` queries other PostgreSQL servers (with predicate and some join/aggregate pushdown), `file_fdw` reads files, and community wrappers cover MySQL, MongoDB and more. *Probe:* performance and security caveats (network round trips, credentials in user mappings).

**5. When should you store data as `JSONB` instead of normal columns?**
When attributes are sparse, vary per row, come from external payloads or change frequently, and you mostly read the document whole or filter via a few indexed keys. Use columns for fields that are always present, joined, constrained, aggregated or frequently updated individually. The hybrid (core columns plus a `JSONB` extras column) is common. *Probe:* costs of `JSONB`: no per-key statistics, whole-value rewrite on update, no foreign keys inside.

## 14. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Syntax |
|------|--------|
| Field as text | `col ->> 'key'`, nested `col #>> '{a,b}'` |
| Contains / key exists | `col @> '{"k":"v"}'`, `col ? 'k'` |
| Update JSONB | `jsonb_set(col, '{k}', '"v"')`, `col \|\| '{"k":1}'`, `col - 'k'` |
| Array contains / overlap | `arr @> ARRAY[..]`, `arr && ARRAY[..]` |
| Array to rows / rows to array | `unnest(arr)`, `array_agg(x)` |
| Calendar | `generate_series(d1::date, d2::date, '1 day')` |
| Latest per group | `SELECT DISTINCT ON (g) ... ORDER BY g, ts DESC` |
| JSONB index | `CREATE INDEX ON t USING GIN (col [jsonb_path_ops])` |
| Full-text match | `to_tsvector('english', col) @@ websearch_to_tsquery('english', 'terms')` |
| Range partition | `PARTITION BY RANGE (col)`, `PARTITION OF t FOR VALUES FROM (a) TO (b)` |
| Install extension | `CREATE EXTENSION pg_trgm;` |
| Pub/sub | `LISTEN ch;`, `NOTIFY ch, 'msg';` |

**Common mistakes**

- Comparing `->>` results with numbers without casting.
- Confusing JSON `null` with SQL `NULL`.
- Querying `->>` and expecting a GIN index on the whole column to help.
- Using `count(*)` rather than `count(joined_col)` when gap filling.
- Using `to_tsvector` without a configuration, or a different configuration in index and query.
- Partitioned tables with a primary key that omits the partition key, or no partition for incoming dates.
- Assuming `ENUM` labels can be dropped freely.
- Treating `NOTIFY` as a durable queue.

**Further reading**

- [JSON types](https://www.postgresql.org/docs/current/datatype-json.html)
- [JSON functions and operators](https://www.postgresql.org/docs/current/functions-json.html)
- [GIN indexes](https://www.postgresql.org/docs/current/gin.html)
- [Arrays](https://www.postgresql.org/docs/current/arrays.html)
- [Set returning functions (`generate_series`)](https://www.postgresql.org/docs/current/functions-srf.html)
- [Enumerated types](https://www.postgresql.org/docs/current/datatype-enum.html)
- [Full text search](https://www.postgresql.org/docs/current/textsearch.html)
- [Table partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html)
- [Additional supplied modules (extensions)](https://www.postgresql.org/docs/current/contrib.html)
- [NOTIFY](https://www.postgresql.org/docs/current/sql-notify.html) and [explicit locking and advisory locks](https://www.postgresql.org/docs/current/explicit-locking.html)
- [Foreign data](https://www.postgresql.org/docs/current/ddl-foreign-data.html)

Next: [12 - Security, Roles and Administration](../12-security-roles-and-administration/tutorial.md)
