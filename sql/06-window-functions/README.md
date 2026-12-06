# 06 - Window Functions

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Ranking, offsets, running totals and frames. Programming questions use the [shared dataset](../00-setup-and-sample-database/README.md).

## Conceptual and interview questions

### Easy
1. What is a window function and how does it differ from an aggregate with `GROUP BY`?
2. What do `PARTITION BY` and `ORDER BY` do inside `OVER`?
3. What is the difference between `ROW_NUMBER`, `RANK` and `DENSE_RANK`?
4. What do `LAG` and `LEAD` return?

### Medium
1. How do you compute a running total?
2. What is a window frame? Compare `ROWS`, `RANGE` and `GROUPS`.
3. What is the default frame when `ORDER BY` is present?
4. What do `NTILE`, `FIRST_VALUE`, `LAST_VALUE` and `NTH_VALUE` do?
5. Why can't you use a window function in `WHERE`, and how do you filter on its result?

### Hard
1. Why does `LAST_VALUE` often give surprising results with the default frame?
2. What is the performance cost of window functions and how do indexes help?
3. How would you compute a moving average over the last 3 rows?
4. Can you reuse a window definition (`WINDOW w AS (...)`)?

## Programming questions

### 1. Rank Employees by Salary Within Each Department Showing Ties
**Difficulty:** Medium

**Question**
For every employee with a department, return `dept_id`, `name`, `salary` and `salary_rank`.

Rank within each department by salary from highest to lowest. Employees with equal salary share a rank and the next rank is skipped (`RANK`).

Order by `dept_id`, `salary_rank`, then `name`.

**Tables used:** `employees`

**Input:** Bob and Carol both earn 120000; Frank and Grace both earn 80000.

**Expected output**
| dept_id | name | salary | salary_rank |
|---------|------|--------|-------------|
| 1 | Alice | 150000.00 | 1 |
| 1 | Bob | 120000.00 | 2 |
| 1 | Carol | 120000.00 | 2 |
| 1 | Dave | 90000.00 | 4 |
| 2 | Eve | 110000.00 | 1 |
| 2 | Frank | 80000.00 | 2 |
| 2 | Grace | 80000.00 | 2 |
| 3 | Heidi | 70000.00 | 1 |
| 3 | Ivan | 60000.00 | 2 |

### 2. Calculate the Running Total of Payments by Payment Date
**Difficulty:** Medium

**Question**
Return `payment_date`, `amount` and `running_total`, the cumulative sum of `amount` ordered by `payment_date` (all payments have distinct dates).

Order by `payment_date`.

**Tables used:** `payments`

**Input:** seven payments from 2024-04-02 to 2024-06-11.

**Expected output**
| payment_date | amount | running_total |
|--------------|--------|---------------|
| 2024-04-02 | 1050.00 | 1050.00 |
| 2024-04-11 | 600.00 | 1650.00 |
| 2024-04-16 | 50.00 | 1700.00 |
| 2024-05-21 | 1000.00 | 2700.00 |
| 2024-05-26 | 125.00 | 2825.00 |
| 2024-06-02 | 150.00 | 2975.00 |
| 2024-06-11 | 100.00 | 3075.00 |

### 3. Show Month-over-Month Payment Revenue Change
**Difficulty:** Hard

**Question**
Total the payments per month (formatted `YYYY-MM`).

For each month also return the previous month's revenue (`prev_revenue`) and the `change` (current minus previous).

The first month has `NULL` for both. Order by month.

**Tables used:** `payments`

**Input:** monthly revenue is 1700, 1125 and 250.

**Expected output**
| month | revenue | prev_revenue | change |
|-------|---------|--------------|--------|
| 2024-04 | 1700.00 | NULL | NULL |
| 2024-05 | 1125.00 | 1700.00 | -575.00 |
| 2024-06 | 250.00 | 1125.00 | -875.00 |

### 4. Find the Employees Earning the Second Highest Salary in Each Department
**Difficulty:** Hard

**Question**
For employees with a department, find those whose salary is the second highest distinct salary in their department (use `DENSE_RANK`).

Return `dept_id`, `name` and `salary`.

Order by `dept_id`, then `name`.

**Tables used:** `employees`

**Input:** Engineering salaries 150000, 120000, 120000, 90000; Sales 110000, 80000, 80000; HR 70000, 60000.

**Expected output**
| dept_id | name | salary |
|---------|------|--------|
| 1 | Bob | 120000.00 |
| 1 | Carol | 120000.00 |
| 2 | Frank | 80000.00 |
| 2 | Grace | 80000.00 |
| 3 | Ivan | 60000.00 |

## Practice tasks
- Compute a 3-row moving average of payment amounts.
- Split employees into 4 salary quartiles with `NTILE(4)`.
