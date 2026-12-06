# 10 - Views, Functions and Triggers

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Views, materialized views, SQL and PL/pgSQL functions, and triggers. Questions that create objects should be run inside `BEGIN; ... ROLLBACK;` or on a practice database.

## Conceptual and interview questions

### Easy
1. What is a view and what are its benefits?
2. What is the difference between a view and a materialized view?
3. What is a function and how does it differ from a procedure?
4. What is a trigger?

### Medium
1. Can you update data through a view? What makes a view updatable?
2. How do you refresh a materialized view and what does `CONCURRENTLY` require?
3. What are `BEFORE` and `AFTER` triggers, and row-level vs statement-level triggers?
4. What are `OLD` and `NEW` in a trigger function?
5. What do `IMMUTABLE`, `STABLE` and `VOLATILE` mean for a function?

### Hard
1. What is `SECURITY DEFINER` and what risks does it carry?
2. What are the performance risks of triggers and of functions called per row?
3. When would you choose a trigger over application logic or a constraint?
4. How does the planner inline simple SQL functions?

## Programming questions

### 1. Create a View of Total Paid Amount per Customer
**Difficulty:** Medium

**Question**
Create the view `customer_paid_totals(customer_id, name, total_paid)` that sums the payments of each customer (through `orders`).

Then select everything from it ordered by `customer_id`.

**Tables used:** `customers`, `orders`, `payments`

**Input:** Eli has no payments so does not appear.

**Expected output**
| customer_id | name | total_paid |
|-------------|------|------------|
| 1 | Ann | 2100.00 |
| 2 | Ben | 725.00 |
| 3 | Cara | 100.00 |
| 4 | Dan | 150.00 |

### 2. Write a SQL Function That Returns the Total Value of an Order
**Difficulty:** Medium

**Question**
Create `order_total(p_order_id INT)` returning `NUMERIC`, the sum of `quantity * price` of the order's items.

Call it for orders 3 and 6.

**Tables used:** `order_items`, `products`

**Input:** order 3 has a Desk and 2 Chairs; order 6 has 4 Mice and 5 Notebooks.

**Expected output**
| order_id | order_total |
|----------|-------------|
| 3 | 600.00 |
| 6 | 125.00 |

### 3. Show That a Materialized View Stays Stale Until It Is Refreshed
**Difficulty:** Hard

**Question**
Create the materialized view `monthly_revenue(month, revenue)` from `payments`, with `month` formatted `YYYY-MM`.

Insert `(8, 7, 10.00, '2024-06-15')` into `payments` and select the June row. Then `REFRESH MATERIALIZED VIEW monthly_revenue` and select the June row again.

**Tables used:** `payments`

**Input:** June revenue before the insert is 250.00.

**Expected output**
| moment | month | revenue |
|--------|-------|---------|
| before refresh | 2024-06 | 250.00 |
| after refresh | 2024-06 | 260.00 |

### 4. Log Every Salary Change With a Trigger
**Difficulty:** Hard

**Question**
Create `salary_audit(emp_id, old_salary, new_salary)` and an `AFTER UPDATE OF salary` row trigger on `employees` that inserts a row whenever the salary changes.

Run `UPDATE employees SET salary = 95000 WHERE emp_id = 4;` then select from `salary_audit`.

**Tables used:** `employees`, inline table `salary_audit`

**Input:** Dave currently earns 90000.

**Expected output**
| emp_id | old_salary | new_salary |
|--------|------------|------------|
| 4 | 90000.00 | 95000.00 |

## Practice tasks
- Write a `BEFORE INSERT` trigger that rejects payments larger than the order total.
- Write a PL/pgSQL function that returns a table of a customer's orders.
