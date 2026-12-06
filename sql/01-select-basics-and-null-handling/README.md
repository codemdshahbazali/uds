# 01 - SELECT Basics and NULL Handling

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Retrieving rows, aliases, `DISTINCT`, pagination and three-valued logic. Programming questions use the [shared dataset](../00-setup-and-sample-database/README.md).

## Conceptual and interview questions

### Easy
1. What is the logical order of execution of a `SELECT` statement?
2. What does `SELECT DISTINCT` do and when is it expensive?
3. What is the difference between `LIMIT` and `OFFSET`?
4. What is `NULL` and how is it different from an empty string or zero?
5. Why does `WHERE col = NULL` return no rows? What should you use?
6. What is a column alias and where can it be used (`WHERE`, `ORDER BY`)?

### Medium
1. What is three-valued logic? What is the result of `NULL AND FALSE` and `NULL OR TRUE`?
2. What is the difference between `COUNT(*)` and `COUNT(column)`?
3. How do `IS DISTINCT FROM` and `<>` differ when `NULL` is involved?
4. How does `ORDER BY` treat `NULL` values by default, and how do you change it (`NULLS FIRST/LAST`)?
5. What is the difference between `SELECT *` and listing columns, and why is `SELECT *` discouraged in production?

### Hard
1. Why can `OFFSET` pagination get slower on deep pages?
2. Is the row order of a query without `ORDER BY` guaranteed?
3. What is `DISTINCT ON` in PostgreSQL and how does it differ from `DISTINCT`?

## Programming questions

### 1. List the Distinct Cities Where Customers Live in Alphabetical Order
**Difficulty:** Easy

**Question**
Return each city that appears in the `customers` table exactly once, even when several customers live there.

Sort the cities alphabetically.

**Tables used:** `customers`

**Input:** the five customers; New York appears twice and Chicago appears twice.

**Expected output**
| city |
|------|
| Boston |
| Chicago |
| New York |

### 2. Find Employees Who Are Not Assigned to Any Department
**Difficulty:** Easy

**Question**
Return the `emp_id` and `name` of every employee whose `dept_id` is `NULL`.

Order the result by `emp_id`.

**Tables used:** `employees`

**Input:** ten employees; only Judy has no department.

**Expected output**
| emp_id | name |
|--------|------|
| 10 | Judy |

### 3. Show Each Customer's Email, Replacing Missing Emails With the Text 'unknown'
**Difficulty:** Easy

**Question**
Return `name` and an `email` column for every customer.

If a customer's email is `NULL`, the `email` column must contain the text `unknown`.

Order by `customer_id`.

**Tables used:** `customers`

**Input:** Cara has no email.

**Expected output**
| name | email |
|------|-------|
| Ann | ann@example.com |
| Ben | ben@example.com |
| Cara | unknown |
| Dan | dan@example.com |
| Eli | eli@example.com |

### 4. Return the Third and Fourth Most Expensive Products
**Difficulty:** Medium

**Question**
Rank products by `price` from highest to lowest, with `product_id` as a tie-breaker.

Skip the first two products and return the next two using `LIMIT` and `OFFSET`.

Return `product_name` and `price`.

**Tables used:** `products`

**Input:** prices are 1000, 300, 150, 25 and 5.

**Expected output**
| product_name | price |
|--------------|-------|
| Chair | 150.00 |
| Mouse | 25.00 |

### 5. Count All Employees and Count Only Employees Who Have a Manager in One Query
**Difficulty:** Medium

**Question**
Return a single row with two columns: `total_employees` (all rows) and `with_manager` (rows where `manager_id` is not `NULL`).

Do not use a `WHERE` clause.

**Tables used:** `employees`

**Input:** four employees have no manager (Alice, Eve, Heidi, Judy).

**Expected output**
| total_employees | with_manager |
|-----------------|--------------|
| 10 | 6 |

## Practice tasks
- Use `DISTINCT ON` to get each customer's most recent order.
- Sort employees by `manager_id` with `NULL` values last.
