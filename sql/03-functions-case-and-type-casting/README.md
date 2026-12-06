# 03 - Functions, CASE and Type Casting

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Conditional logic, `NULL` helpers, date functions and casting. Programming questions use the [shared dataset](../00-setup-and-sample-database/README.md) unless an inline table is given.

## Conceptual and interview questions

### Easy
1. What is the difference between the simple and searched forms of `CASE`?
2. What does `COALESCE` do?
3. What does `NULLIF` do and why is it useful for division?
4. How do you concatenate strings in PostgreSQL (`||`, `concat`, `concat_ws`)?
5. How do you cast a value (`::` vs `CAST`)?

### Medium
1. What is the difference between `date_trunc` and `EXTRACT`?
2. What is the difference between `DATE`, `TIMESTAMP` and `TIMESTAMPTZ`?
3. What does `AGE()` return and how do you get full years from it?
4. How does `concat` treat `NULL` compared with the `||` operator?
5. How do `INTERVAL` arithmetic and `date + integer` work?

### Hard
1. How does `TIMESTAMPTZ` store values and how does the session `TimeZone` affect output?
2. What is the difference between `NUMERIC`, `REAL` and `DOUBLE PRECISION`, and when does rounding bite?
3. How does implicit vs explicit casting affect index usage?

## Programming questions

### 1. Classify Each Employee Into a Salary Band of High, Medium or Low
**Difficulty:** Easy

**Question**
Return `name` and a `salary_band` column.

Use `High` for salaries of 100,000 or more, `Medium` for salaries from 70,000 up to 99,999.99, and `Low` for anything below 70,000.

Order by `emp_id`.

**Tables used:** `employees`

**Input:** the ten employees.

**Expected output**
| name | salary_band |
|------|-------------|
| Alice | High |
| Bob | High |
| Carol | High |
| Dave | Medium |
| Eve | High |
| Frank | Medium |
| Grace | Medium |
| Heidi | Medium |
| Ivan | Low |
| Judy | Low |

### 2. Calculate Each Employee's Completed Years of Service as of 31 December 2024
**Difficulty:** Medium

**Question**
Return `name` and `years_of_service`, the number of full years between `hire_date` and `2024-12-31`.

Order by `emp_id`.

**Tables used:** `employees`

**Input:** hire dates range from 2017 to 2023.

**Expected output**
| name | years_of_service |
|------|------------------|
| Alice | 6 |
| Bob | 5 |
| Carol | 4 |
| Dave | 3 |
| Eve | 7 |
| Frank | 5 |
| Grace | 2 |
| Heidi | 4 |
| Ivan | 1 |
| Judy | 1 |

### 3. Count Orders per Calendar Month Formatted as YYYY-MM
**Difficulty:** Medium

**Question**
Return the month of each `order_date` formatted as `YYYY-MM` and the number of orders placed in that month.

Order by month.

**Tables used:** `orders`

**Input:** three orders in April, three in May and two in June 2024.

**Expected output**
| month | order_count |
|-------|-------------|
| 2024-04 | 3 |
| 2024-05 | 3 |
| 2024-06 | 2 |

### 4. Compute Click-Through Rate Without Triggering a Division by Zero Error
**Difficulty:** Medium

**Question**
For the table below, return `campaign` and `ctr_percent`, defined as `100 * clicks / views` rounded to two decimals.

When `views` is zero the result must be `NULL`, not an error.

Order by `campaign`.

**Tables used:** inline table
```sql
CREATE TABLE campaigns (campaign TEXT, clicks INT, views INT);
INSERT INTO campaigns VALUES ('A', 10, 200), ('B', 5, 0), ('C', 0, 50);
```

**Input**
| campaign | clicks | views |
|----------|--------|-------|
| A | 10 | 200 |
| B | 5 | 0 |
| C | 0 | 50 |

**Expected output**
| campaign | ctr_percent |
|----------|-------------|
| A | 5.00 |
| B | NULL |
| C | 0.00 |

## Practice tasks
- Format `order_date` as `Mon DD, YYYY` with `to_char`.
- Return the last day of the month for each order date.
