# 05 - Subqueries, CTEs and Set Operations

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Scalar and correlated subqueries, `WITH`, recursive CTEs and `UNION`/`INTERSECT`/`EXCEPT`. Programming questions use the [shared dataset](../00-setup-and-sample-database/README.md) unless an inline table is given.

## Conceptual and interview questions

### Easy
1. What is a subquery and where can it appear (`SELECT`, `FROM`, `WHERE`)?
2. What is the difference between a scalar subquery and a table subquery?
3. What is a CTE (`WITH`) and why use one?
4. What is the difference between `UNION` and `UNION ALL`?

### Medium
1. What is a correlated subquery and how does it differ from an uncorrelated one?
2. Compare `IN`, `EXISTS` and `JOIN` for membership checks.
3. Why can `NOT IN` return no rows when the subquery contains `NULL`?
4. What do `INTERSECT` and `EXCEPT` do, and how do they treat duplicates?
5. Are CTEs materialized in PostgreSQL? What do `MATERIALIZED` / `NOT MATERIALIZED` do?

### Hard
1. How does a recursive CTE work (anchor, recursive term, termination)?
2. How do you avoid infinite loops in a recursive CTE over cyclic data?
3. When can a CTE act as an optimization fence, and how did this change in PostgreSQL 12?
4. What are data-modifying CTEs (`WITH ... INSERT ... RETURNING`)?

## Programming questions

### 1. Find Employees Who Earn More Than the Company-Wide Average Salary
**Difficulty:** Easy

**Question**
Compute the average salary across all employees with a subquery.

Return `name` and `salary` for employees paid strictly more than that average.

Order by `salary` descending, then `name`.

**Tables used:** `employees`

**Input:** the average salary is 93,000.

**Expected output**
| name | salary |
|------|--------|
| Alice | 150000.00 |
| Bob | 120000.00 |
| Carol | 120000.00 |
| Eve | 110000.00 |

### 2. Find Customers Who Have Bought at Least One Furniture Product
**Difficulty:** Medium

**Question**
Return the distinct customer `name` values for customers who have an order containing a product in the `Furniture` category.

Use `EXISTS`.

Order by `name`.

**Tables used:** `customers`, `orders`, `order_items`, `products`

**Input:** Ben bought a Desk and Chairs in order 3; Dan bought a Chair in order 7.

**Expected output**
| name |
|------|
| Ben |
| Dan |

### 3. List Alice and Everyone Who Reports to Her Directly or Indirectly With Their Depth
**Difficulty:** Hard

**Question**
Use a recursive CTE starting at Alice (`emp_id = 1`, depth 0).

Return `name` and `depth` for Alice and for every employee below her in the management chain, where direct reports have depth 1.

Order by `depth`, then `name`.

**Tables used:** `employees`

**Input:** Bob and Carol report to Alice; Dave reports to Bob.

**Expected output**
| name | depth |
|------|-------|
| Alice | 0 |
| Bob | 1 |
| Carol | 1 |
| Dave | 2 |

### 4. Find Customers Who Ordered in May 2024 but Not in April 2024
**Difficulty:** Medium

**Question**
Use `EXCEPT` to return the `customer_id` values that have an order dated in May 2024 and none dated in April 2024.

Any order status counts.

**Tables used:** `orders`

**Input:** April orders belong to customers 1 and 2; May orders belong to customers 3, 1 and 2.

**Expected output**
| customer_id |
|-------------|
| 3 |

### 5. Return IDs That Exist in One Table but Not in Another When the Second Table Contains NULL
**Difficulty:** Hard

**Question**
`a` contains ids 1, 2 and 3. `b` contains id 1 and a `NULL`.

Return the ids from `a` that do not exist in `b`. A naive `NOT IN` returns no rows, so write a query that returns the correct result.

Order by `id`.

**Tables used:** inline tables
```sql
CREATE TABLE a (id INT);
CREATE TABLE b (id INT);
INSERT INTO a VALUES (1), (2), (3);
INSERT INTO b VALUES (1), (NULL);
```

**Input**
| a.id |
|------|
| 1 |
| 2 |
| 3 |

| b.id |
|------|
| 1 |
| NULL |

**Expected output**
| id |
|----|
| 2 |
| 3 |

## Practice tasks
- Rewrite question 2 using `JOIN` and `DISTINCT` and compare plans.
- Build the full management path (`Alice > Bob > Dave`) in a recursive CTE.
