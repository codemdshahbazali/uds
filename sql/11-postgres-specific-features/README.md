# 11 - PostgreSQL-Specific Features

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

`JSONB`, arrays, enums, full-text search, `generate_series`, partitioning and extensions.

## Conceptual and interview questions

### Easy
1. What is the difference between `JSON` and `JSONB`?
2. What do the operators `->`, `->>`, `@>` and `?` do on `JSONB`?
3. How do you declare and query an array column?
4. What does `generate_series` do?

### Medium
1. How do you index a `JSONB` column (GIN, `jsonb_path_ops`)?
2. When would you use an `ENUM` type instead of a lookup table or a `CHECK` constraint?
3. How does PostgreSQL full-text search work (`tsvector`, `tsquery`, text search configurations)?
4. What does `DISTINCT ON` do?
5. What are table inheritance and declarative partitioning?

### Hard
1. What partitioning strategies exist (range, list, hash) and what is partition pruning?
2. What are common extensions (`pg_trgm`, `uuid-ossp`, `pgcrypto`, `hstore`, `postgis`) and what do they solve?
3. What are `LISTEN`/`NOTIFY` and advisory locks?
4. What are foreign data wrappers?
5. When should you store data as `JSONB` instead of normal columns?

## Programming questions

### 1. Extract User and Amount From JSONB Events That Have the Tag 'b'
**Difficulty:** Medium

**Question**
Return `user_name` (text) and `amount` (numeric) for events whose `payload` tags array contains `"b"`.

Order by `id`.

**Tables used:** inline table
```sql
CREATE TABLE events (id INT, payload JSONB);
INSERT INTO events VALUES
(1, '{"user":"ann","tags":["a","b"],"amount":10}'),
(2, '{"user":"ben","tags":["b"],"amount":25}'),
(3, '{"user":"cara","tags":[],"amount":40}');
```

**Input:** three events; only the first two contain the tag `b`.

**Expected output**
| user_name | amount |
|-----------|--------|
| ann | 10 |
| ben | 25 |

### 2. Find Posts Tagged With Both 'sql' and 'postgres'
**Difficulty:** Medium

**Question**
Return the `id` of every post whose `tags` array contains both `sql` and `postgres`.

Order by `id`.

**Tables used:** inline table
```sql
CREATE TABLE posts (id INT, tags TEXT[]);
INSERT INTO posts VALUES
(1, '{sql,postgres}'),
(2, '{python}'),
(3, '{postgres,index,sql}');
```

**Input:** three posts.

**Expected output**
| id |
|----|
| 1 |
| 3 |

### 3. Fill Missing Days Between June 1 and June 3, 2024 With a Zero Payment Count
**Difficulty:** Hard

**Question**
Generate one row for each date from `2024-06-01` to `2024-06-03` and return the date with the number of payments made on it.

Dates without payments must show 0. Order by date.

**Tables used:** `payments`

**Input:** the only payment in that range is on 2024-06-02.

**Expected output**
| day | payment_count |
|-----|---------------|
| 2024-06-01 | 0 |
| 2024-06-02 | 1 |
| 2024-06-03 | 0 |

### 4. Search Documents Using Full-Text Search and English Stemming
**Difficulty:** Hard

**Question**
Return the `id` of documents that match the search term `search` using `to_tsvector` and `to_tsquery` with the `english` configuration, so that `search` also matches `Searching`.

Order by `id`.

**Tables used:** inline table
```sql
CREATE TABLE docs (id INT, body TEXT);
INSERT INTO docs VALUES
(1, 'PostgreSQL supports full text search'),
(2, 'Indexes make queries fast'),
(3, 'Searching text in PostgreSQL is powerful');
```

**Input:** three documents.

**Expected output**
| id |
|----|
| 1 |
| 3 |

## Practice tasks
- Add a GIN index on `events.payload` and check the plan.
- Partition a copy of `payments` by month using range partitioning.
- Use `pg_trgm` for fuzzy customer name search.
