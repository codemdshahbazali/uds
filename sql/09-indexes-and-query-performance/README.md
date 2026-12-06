# 09 - Indexes and Query Performance

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Index types, `EXPLAIN ANALYZE`, sargability and pagination. Questions that create indexes should be run on a practice database.

## Conceptual and interview questions

### Easy
1. What is an index and what trade-offs does it have?
2. What is the default index type in PostgreSQL?
3. What does `EXPLAIN` show and how does `EXPLAIN ANALYZE` differ?
4. What is the difference between a sequential scan and an index scan?

### Medium
1. When are B-tree, Hash, GIN, GiST and BRIN indexes appropriate?
2. How does column order in a composite index affect which queries can use it?
3. What are partial indexes and expression indexes?
4. What is a covering index (`INCLUDE`) and an index-only scan?
5. What does it mean for a predicate to be sargable? Give a non-sargable example.
6. Why might the planner ignore an index?

### Hard
1. What are table statistics, `ANALYZE` and `default_statistics_target`?
2. What are bitmap index scans and when are they chosen?
3. What are `VACUUM`, autovacuum and table bloat?
4. Why is keyset pagination faster than `OFFSET` pagination?
5. What does `CREATE INDEX CONCURRENTLY` do?

## Programming questions

### 1. Make an Equality Lookup on a 100,000-Row Table Use an Index Scan
**Difficulty:** Medium

**Question**
Create `big_orders` with 100,000 rows, run `EXPLAIN` on a lookup of one `id`, add a B-tree index, run `ANALYZE`, and run `EXPLAIN` again.

**Tables used:** inline table
```sql
CREATE TABLE big_orders AS
SELECT g AS id, g % 1000 AS customer_id FROM generate_series(1, 100000) AS g;
EXPLAIN SELECT * FROM big_orders WHERE id = 5000;
```

**Input:** 100,000 rows with unique `id`.

**Expected output**
| plan | top node |
|------|----------|
| before the index | `Seq Scan on big_orders` |
| after `CREATE INDEX idx_big_orders_id ON big_orders (id); ANALYZE big_orders;` | `Index Scan using idx_big_orders_id on big_orders` |

### 2. Create a Partial Index for Shipped Orders and Confirm Its Definition
**Difficulty:** Medium

**Question**
Create an index named `idx_orders_shipped` on `orders(order_date)` that only covers rows with `status = 'shipped'`.

Then read its definition from `pg_indexes`.

**Tables used:** `orders`, `pg_indexes`

**Input:** none beyond the shared dataset.

**Expected output**
| indexdef |
|----------|
| `CREATE INDEX idx_orders_shipped ON public.orders USING btree (order_date) WHERE (status = 'shipped'::text)` |

### 3. List the Indexes on the Orders Table After Adding a Composite Index
**Difficulty:** Easy

**Question**
Create a composite index `idx_orders_customer_date` on `orders(customer_id, order_date)`.

Return the `indexname` of every index on `orders` from `pg_indexes`.

Order by `indexname`.

**Tables used:** `orders`, `pg_indexes`

**Input:** the primary key index already exists (`orders_pkey`). If you created `idx_orders_shipped` in the previous problem, drop it first (`DROP INDEX idx_orders_shipped;`); otherwise it is listed too.

**Expected output**
| indexname |
|-----------|
| idx_orders_customer_date |
| orders_pkey |

### 4. Fetch the Next Page of Orders After Order 3 Using Keyset Pagination
**Difficulty:** Medium

**Question**
The previous page ended at `order_id = 3`.

Return the next three orders after it, with `order_id` and `order_date`, without using `OFFSET`.

**Tables used:** `orders`

**Input:** last seen `order_id = 3`, page size 3.

**Expected output**
| order_id | order_date |
|----------|------------|
| 4 | 2024-05-02 |
| 5 | 2024-05-20 |
| 6 | 2024-05-25 |

### 5. Rewrite a Non-Sargable Month Filter as an Index-Friendly Range
**Difficulty:** Medium

**Question**
This query cannot use an index on `order_date`:
```sql
SELECT order_id FROM orders
WHERE EXTRACT(YEAR FROM order_date) = 2024 AND EXTRACT(MONTH FROM order_date) = 5;
```
Rewrite it as a range condition that returns the same rows.

Order by `order_id`.

**Tables used:** `orders`

**Input:** orders dated in May 2024.

**Expected output**
| order_id |
|----------|
| 4 |
| 5 |
| 6 |

## Practice tasks
- Create a covering index with `INCLUDE` and look for an `Index Only Scan`.
- Compare `OFFSET 90000` and keyset pagination on `big_orders` with `EXPLAIN ANALYZE`.
