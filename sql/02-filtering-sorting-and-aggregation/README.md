# 02 - Filtering, Sorting and Aggregation

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

`WHERE`, pattern matching, `GROUP BY`, `HAVING` and aggregate functions. Programming questions use the [shared dataset](../00-setup-and-sample-database/README.md).

## Conceptual and interview questions

### Easy
1. What is the difference between `WHERE` and `HAVING`?
2. What does `GROUP BY` do and what must appear in the `SELECT` list?
3. What are the common aggregate functions?
4. What is the difference between `LIKE` and `ILIKE`?
5. How do `BETWEEN` and `IN` work? Is `BETWEEN` inclusive?

### Medium
1. What is the difference between `COUNT(*)`, `COUNT(col)` and `COUNT(DISTINCT col)`?
2. How do aggregates handle `NULL` values?
3. What does the `FILTER (WHERE ...)` clause do on an aggregate?
4. Can you use a column alias in `HAVING`? In `GROUP BY`?
5. What are `GROUPING SETS`, `ROLLUP` and `CUBE`?

### Hard
1. Why does `SELECT dept_id, name, MAX(salary) ... GROUP BY dept_id` fail, and how can you fix it?
2. How does PostgreSQL execute a `GROUP BY` (hash aggregate vs sort + group aggregate)?
3. What is the difference between `string_agg` and `array_agg`, and how do you order their output?

## Programming questions

### 1. Count Orders for Each Order Status
**Difficulty:** Easy

**Question**
Return each order `status` together with the number of orders that have it.

Order the result by `status` alphabetically.

**Tables used:** `orders`

**Input:** eight orders: six delivered, one shipped and one cancelled.

**Expected output**
| status | order_count |
|--------|-------------|
| cancelled | 1 |
| delivered | 6 |
| shipped | 1 |

### 2. Find Departments Whose Average Salary Is Greater Than 85,000
**Difficulty:** Medium

**Question**
For each department (grouped by `dept_id`), compute the average salary rounded to two decimals.

Return only departments whose average salary is strictly greater than 85,000, and ignore employees without a department.

Order by `dept_id`.

**Tables used:** `employees`

**Input:** Engineering averages 120000, Sales 90000 and HR 65000.

**Expected output**
| dept_id | avg_salary |
|---------|------------|
| 1 | 120000.00 |
| 2 | 90000.00 |

### 3. Find Customers Whose City Contains the Text 'york' Regardless of Case
**Difficulty:** Easy

**Question**
Return the `name` of every customer whose `city` contains the substring `york`, ignoring letter case.

Order by `name`.

**Tables used:** `customers`

**Input:** Ann and Cara live in New York.

**Expected output**
| name |
|------|
| Ann |
| Cara |

### 4. Calculate Total Revenue per Product Category Excluding Cancelled Orders
**Difficulty:** Medium

**Question**
Revenue of an order line is `quantity * price`.

Sum the revenue of all order lines whose order is not `cancelled`, grouped by product `category`.

Order by revenue from highest to lowest.

**Tables used:** `order_items`, `orders`, `products`

**Input:** order 4 (a cancelled order) contains one Mouse and must be ignored.

**Expected output**
| category | revenue |
|----------|---------|
| Electronics | 2150.00 |
| Furniture | 750.00 |
| Stationery | 175.00 |

### 5. List Customers Who Placed at Least Two Orders With Their Order Counts
**Difficulty:** Medium

**Question**
Count all orders (any status) for each customer.

Return the customer `name` and `order_count` for customers with two or more orders.

Order by `order_count` descending, then `name`.

**Tables used:** `customers`, `orders`

**Input:** Ann has 3 orders, Ben 2, Cara 2, Dan 1 and Eli 0.

**Expected output**
| name | order_count |
|------|-------------|
| Ann | 3 |
| Ben | 2 |
| Cara | 2 |

## Practice tasks
- Use `ROLLUP` to get revenue per category with a grand total.
- Use `string_agg` to list the employee names in each department.
