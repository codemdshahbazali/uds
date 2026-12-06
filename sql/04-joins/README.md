# 04 - Joins

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Combining tables with inner, outer, cross and self joins. Programming questions use the [shared dataset](../00-setup-and-sample-database/README.md).

## Conceptual and interview questions

### Easy
1. What is the difference between `INNER JOIN` and `LEFT JOIN`?
2. What does a `CROSS JOIN` return?
3. What is a self join and when is it used?
4. What is the difference between `ON` and `USING`?
5. What happens to rows with no match in a `FULL OUTER JOIN`?

### Medium
1. Why does a `WHERE` condition on the right table turn a `LEFT JOIN` into an inner join, and where should the filter go?
2. How do you find rows in one table that have no match in another (anti-join)? Compare `LEFT JOIN ... IS NULL`, `NOT EXISTS` and `NOT IN`.
3. What is a semi-join and how does `EXISTS` implement it?
4. How do `NULL` values behave in join conditions?
5. What happens when you join on a non-unique column (row multiplication)?

### Hard
1. What are the nested loop, hash and merge join algorithms, and when does the planner pick each?
2. What is a `LATERAL` join and when is it needed?
3. How would you join to find the most recent related row per parent row?

## Programming questions

### 1. List Every Customer With Their Number of Orders Including Customers Who Have Never Ordered
**Difficulty:** Easy

**Question**
Return `name` and `order_count` for all customers.

Customers with no orders must appear with a count of 0.

Order by `customer_id`.

**Tables used:** `customers`, `orders`

**Input:** Eli has no orders.

**Expected output**
| name | order_count |
|------|-------------|
| Ann | 3 |
| Ben | 2 |
| Cara | 2 |
| Dan | 1 |
| Eli | 0 |

### 2. Find Customers Who Have Never Placed an Order
**Difficulty:** Easy

**Question**
Return the `customer_id` and `name` of every customer that has no row in `orders`.

Use an anti-join (`NOT EXISTS` or `LEFT JOIN ... IS NULL`).

**Tables used:** `customers`, `orders`

**Input:** the five customers and eight orders.

**Expected output**
| customer_id | name |
|-------------|------|
| 5 | Eli |

### 3. Show Each Employee Together With the Name of Their Manager
**Difficulty:** Medium

**Question**
Return `employee` (the employee's name) and `manager` (the manager's name).

Employees without a manager must still appear, with `NULL` as the manager.

Order by employee `emp_id`.

**Tables used:** `employees` (self join)

**Input:** four employees have `manager_id` equal to `NULL`.

**Expected output**
| employee | manager |
|----------|---------|
| Alice | NULL |
| Bob | Alice |
| Carol | Alice |
| Dave | Bob |
| Eve | NULL |
| Frank | Eve |
| Grace | Eve |
| Heidi | NULL |
| Ivan | Heidi |
| Judy | NULL |

### 4. Count Employees in Every Department Including Departments With No Employees
**Difficulty:** Medium

**Question**
Return `dept_name` and `employee_count` for every department.

A department with no employees must show 0.

Order by `dept_id`.

**Tables used:** `departments`, `employees`

**Input:** Marketing has no employees; Judy has no department and must not be counted anywhere.

**Expected output**
| dept_name | employee_count |
|-----------|----------------|
| Engineering | 4 |
| Sales | 3 |
| HR | 2 |
| Marketing | 0 |

### 5. Show the Customer, Product and Line Total for Every Item of Order 6
**Difficulty:** Medium

**Question**
Join `orders`, `customers`, `order_items` and `products`.

For order 6 return `customer` (name), `product_name` and `line_total` (`quantity * price`).

Order by `item_id`.

**Tables used:** `orders`, `customers`, `order_items`, `products`

**Input:** order 6 belongs to Ben and has a Mouse (quantity 4) and a Notebook (quantity 5).

**Expected output**
| customer | product_name | line_total |
|----------|--------------|------------|
| Ben | Mouse | 100.00 |
| Ben | Notebook | 25.00 |

## Practice tasks
- Use `LATERAL` to fetch each customer's latest order.
- Find pairs of employees in the same department with a self join.
