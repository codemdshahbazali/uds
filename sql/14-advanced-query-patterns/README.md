# 14 - Advanced Query Patterns

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Classic interview patterns: top-N per group, gaps and islands, pivoting, deduplication, cohorts and percentiles. Programming questions use the [shared dataset](../00-setup-and-sample-database/README.md) unless an inline table is given.

## Conceptual and interview questions

### Medium
1. How do you get the top N rows per group?
2. How do you pivot rows into columns without `crosstab`?
3. What is the gaps-and-islands problem?
4. How do you find duplicate rows and delete all but one?
5. How do you compute a median in PostgreSQL?

### Hard
1. How would you compute a retention or cohort report?
2. When is `DISTINCT ON` better than `ROW_NUMBER()` for latest-per-group?
3. How would you compute sessionization of events with a 30-minute inactivity gap?
4. How do you do pagination and sorting over a joined result efficiently?
5. How do you fill missing time buckets in a report?

## Programming questions

### 1. Return the Top Two Products by Revenue in Each Category Excluding Cancelled Orders
**Difficulty:** Hard

**Question**
Revenue of a product is the sum of `quantity * price` over order lines whose order is not `cancelled`.

For each `category` return the two products with the highest revenue, with their `revenue` and `rank` within the category.

Order by `category`, then `rank`.

**Tables used:** `order_items`, `orders`, `products`

**Input:** revenue per product: Laptop 2000, Mouse 150, Desk 300, Chair 450, Notebook 175.

**Expected output**
| category | product_name | revenue | rank |
|----------|--------------|---------|------|
| Electronics | Laptop | 2000.00 | 1 |
| Electronics | Mouse | 150.00 | 2 |
| Furniture | Chair | 450.00 | 1 |
| Furniture | Desk | 300.00 | 2 |
| Stationery | Notebook | 175.00 | 1 |

### 2. Find Each Streak of Consecutive Login Days per User
**Difficulty:** Hard

**Question**
For each user find every run of consecutive login dates (gaps and islands).

Return `user_id`, `streak_start`, `streak_end` and `days`. Order by `streak_start`.

**Tables used:** inline table
```sql
CREATE TABLE logins (user_id INT, login_date DATE);
INSERT INTO logins VALUES
(1,'2024-01-01'),(1,'2024-01-02'),(1,'2024-01-03'),
(1,'2024-01-05'),(1,'2024-01-06'),(1,'2024-01-10');
```

**Input:** user 1 logged in on 1, 2, 3, 5, 6 and 10 January.

**Expected output**
| user_id | streak_start | streak_end | days |
|---------|--------------|------------|------|
| 1 | 2024-01-01 | 2024-01-03 | 3 |
| 1 | 2024-01-05 | 2024-01-06 | 2 |
| 1 | 2024-01-10 | 2024-01-10 | 1 |

### 3. Pivot Order Counts by Status Into Columns for Each Month
**Difficulty:** Medium

**Question**
Return one row per month (`YYYY-MM`) with the columns `delivered`, `shipped` and `cancelled` showing how many orders had each status.

Use conditional aggregation (`FILTER` or `CASE`). Order by month.

**Tables used:** `orders`

**Input:** eight orders across April, May and June 2024.

**Expected output**
| month | delivered | shipped | cancelled |
|-------|-----------|---------|-----------|
| 2024-04 | 3 | 0 | 0 |
| 2024-05 | 1 | 1 | 1 |
| 2024-06 | 2 | 0 | 0 |

### 4. Delete Duplicate Contacts Keeping Only the Row With the Lowest ID
**Difficulty:** Medium

**Question**
Delete duplicate rows so that each `email` appears once, keeping the row with the smallest `id`.

Then return the remaining `id` and `email`, ordered by `id`.

**Tables used:** inline table
```sql
CREATE TABLE contacts (id INT, email TEXT);
INSERT INTO contacts VALUES (1,'a@x.com'),(2,'b@x.com'),(3,'a@x.com'),(4,'a@x.com');
```

**Input:** `a@x.com` appears three times.

**Expected output**
| id | email |
|----|-------|
| 1 | a@x.com |
| 2 | b@x.com |

### 5. Find Customers Whose First Order Came Within 90 Days of Signing Up
**Difficulty:** Hard

**Question**
For each customer compute the number of days between `signup_date` and the date of their first order.

Return `name` and `days_to_first_order` for customers where this is at most 90 days.

Order by `name`.

**Tables used:** `customers`, `orders`

**Input:** first orders came after 87 days (Ann), 81 (Ben), 82 (Cara) and 92 (Dan); Eli has no orders.

**Expected output**
| name | days_to_first_order |
|------|---------------------|
| Ann | 87 |
| Ben | 81 |
| Cara | 82 |

### 6. Compute the Median Salary of All Employees
**Difficulty:** Medium

**Question**
Use `percentile_cont` to return the median salary rounded to two decimals.

**Tables used:** `employees`

**Input:** sorted salaries: 50000, 60000, 70000, 80000, 80000, 90000, 110000, 120000, 120000, 150000.

**Expected output**
| median_salary |
|---------------|
| 85000.00 |

## Practice tasks
- Sessionize events using `LAG` with a 30-minute gap.
- Build a 7-day rolling revenue report with a date series.
- Produce a cohort retention table by signup month.
