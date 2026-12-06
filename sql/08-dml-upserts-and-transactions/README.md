# 08 - DML, Upserts and Transactions

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

`INSERT`, `UPDATE`, `DELETE`, `MERGE`, `RETURNING`, ACID, MVCC and locking. Questions that change shared data should run inside `BEGIN; ... ROLLBACK;`.

## Conceptual and interview questions

### Easy
1. What does ACID stand for?
2. What do `BEGIN`, `COMMIT` and `ROLLBACK` do?
3. What does `RETURNING` do?
4. What is the difference between `DELETE` and `TRUNCATE`?

### Medium
1. What is `INSERT ... ON CONFLICT` (upsert) and what are `DO NOTHING` vs `DO UPDATE`?
2. What are the transaction isolation levels in PostgreSQL and which anomalies does each prevent?
3. What is a dirty read, non-repeatable read and phantom read?
4. What is `SELECT ... FOR UPDATE` and `SKIP LOCKED`?
5. How does `UPDATE ... FROM` differ from a correlated subquery update?

### Hard
1. What is MVCC and how does PostgreSQL keep multiple row versions?
2. Why does an `UPDATE` create dead tuples and what does `VACUUM` do?
3. How do deadlocks happen and how does PostgreSQL resolve them?
4. What does `MERGE` (PostgreSQL 15+) do and how does it differ from `ON CONFLICT`?
5. What are savepoints and when are they useful?

## Programming questions

### 1. Insert or Add to Stock Using an Upsert
**Difficulty:** Medium

**Question**
Create `inventory(product_id PRIMARY KEY, stock)` with rows `(1, 10)` and `(2, 5)`.

Run an upsert for `(1, 3)` so an existing product has the quantity added, and a new product is simply inserted.

Then select all rows ordered by `product_id`.

**Tables used:** inline table

**Input**
| product_id | stock |
|------------|-------|
| 1 | 10 |
| 2 | 5 |

Upsert row: `(1, 3)`.

**Expected output**
| product_id | stock |
|------------|-------|
| 1 | 13 |
| 2 | 5 |

### 2. Give Sales Employees a 10 Percent Raise and Return the New Salaries
**Difficulty:** Medium

**Question**
Use `UPDATE ... FROM departments` to raise the salary of every employee in the `Sales` department by 10 percent.

Return `name` and the new `salary` using `RETURNING` inside a CTE, ordered by `emp_id`. Roll back afterwards.

**Tables used:** `employees`, `departments`

**Input:** Eve earns 110000; Frank and Grace earn 80000.

**Expected output**
| name | salary |
|------|--------|
| Eve | 121000.00 |
| Frank | 88000.00 |
| Grace | 88000.00 |

### 3. Show That a Rolled Back Transfer Leaves Balances Unchanged
**Difficulty:** Medium

**Question**
Create `accounts(id, balance)` with `(1, 100)` and `(2, 50)`.

In a transaction move 30 from account 1 to account 2, then `ROLLBACK` and select the balances.

Repeat the transfer with `COMMIT` and select again.

**Tables used:** inline table

**Input**
| id | balance |
|----|---------|
| 1 | 100 |
| 2 | 50 |

**Expected output**

After `ROLLBACK`:
| id | balance |
|----|---------|
| 1 | 100 |
| 2 | 50 |

After `COMMIT`:
| id | balance |
|----|---------|
| 1 | 70 |
| 2 | 80 |

### 4. Delete the Items of Cancelled Orders and Return What Was Removed
**Difficulty:** Medium

**Question**
Delete every `order_items` row that belongs to an order with status `cancelled`.

Use `RETURNING` to return the `item_id` and `order_id` of the deleted rows. Roll back afterwards.

**Tables used:** `order_items`, `orders`

**Input:** only order 4 is cancelled and it has item 6.

**Expected output**
| item_id | order_id |
|---------|----------|
| 6 | 4 |

## Practice tasks
- Rewrite question 1 with `MERGE`.
- Reproduce a deadlock using two `psql` sessions.
- Use `SELECT ... FOR UPDATE SKIP LOCKED` to build a simple job queue.
