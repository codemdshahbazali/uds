# 07 - DDL, Constraints and Data Types

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Creating and altering tables, constraints and PostgreSQL data types. Questions that change the schema should be run inside `BEGIN; ... ROLLBACK;` or on throwaway tables.

## Conceptual and interview questions

### Easy
1. What is the difference between DDL, DML, DQL and DCL?
2. What constraints does PostgreSQL support (`PRIMARY KEY`, `UNIQUE`, `NOT NULL`, `CHECK`, `FOREIGN KEY`, `EXCLUDE`)?
3. What is the difference between `CHAR`, `VARCHAR` and `TEXT`?
4. What is the difference between `DELETE`, `TRUNCATE` and `DROP`?

### Medium
1. What is the difference between `SERIAL` and `GENERATED ... AS IDENTITY`?
2. What are the `ON DELETE` actions (`CASCADE`, `SET NULL`, `RESTRICT`, `NO ACTION`)?
3. Can a unique constraint contain `NULL` values? How many `NULL`s are allowed?
4. When should you use `NUMERIC` vs `INTEGER` vs `DOUBLE PRECISION` for money?
5. What happens when you `ALTER TABLE ... ADD COLUMN ... DEFAULT` on a large table in PostgreSQL 11+?
6. What is `TIMESTAMP` vs `TIMESTAMPTZ`, and which should you usually choose?

### Hard
1. Is DDL transactional in PostgreSQL? What does that allow?
2. What are deferrable constraints (`DEFERRABLE INITIALLY DEFERRED`) and when are they useful?
3. What locks does `ALTER TABLE` take and how can you migrate a large table safely?
4. What are generated columns and domain types?

## Programming questions

### 1. Create a Projects Table With a Primary Key, Unique Name and Non-Negative Budget Check
**Difficulty:** Easy

**Question**
Create `projects(project_id, name, budget)` with: `project_id` as primary key, `name` unique and not null, and `budget` constrained to be zero or greater.

Insert one valid row `(1, 'Apollo', 5000)`, then try to insert `(2, 'Zeus', -10)`.

**Tables used:** inline table

**Input**
```sql
INSERT INTO projects VALUES (1, 'Apollo', 5000);
INSERT INTO projects VALUES (2, 'Zeus', -10);
```

**Expected output**
| statement | result |
|-----------|--------|
| first insert | `INSERT 0 1` |
| second insert | `ERROR: new row for relation "projects" violates check constraint "projects_budget_check"` followed by `DETAIL: Failing row contains (2, Zeus, -10).` |

### 2. Verify That ON DELETE CASCADE Removes Child Rows
**Difficulty:** Medium

**Question**
Create `dept(id PRIMARY KEY)` and `team(team_id, dept_id)` where `team.dept_id` references `dept(id)` with `ON DELETE CASCADE`.

Insert dept 1 and two teams in it, delete dept 1, then count the rows left in `team`.

**Tables used:** inline tables

**Input**
| dept.id |
|---------|
| 1 |

| team_id | dept_id |
|---------|---------|
| 10 | 1 |
| 11 | 1 |

**Expected output**
| remaining_teams |
|-----------------|
| 0 |

### 3. Add a Loyalty Points Column With a Default to the Customers Table
**Difficulty:** Medium

**Question**
Alter `customers` to add `loyalty_points INT NOT NULL DEFAULT 0`.

Then return `name` and `loyalty_points` for all customers ordered by `customer_id`. Run it inside a transaction and roll back afterwards.

**Tables used:** `customers`

**Input:** five existing customers.

**Expected output**
| name | loyalty_points |
|------|----------------|
| Ann | 0 |
| Ben | 0 |
| Cara | 0 |
| Dan | 0 |
| Eli | 0 |

### 4. Use an Identity Column and Observe That Explicit Values Are Rejected
**Difficulty:** Medium

**Question**
Create `tickets(id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, title TEXT)`.

Insert three titles without providing `id`, then select all rows ordered by `id`.

Finally try `INSERT INTO tickets (id, title) VALUES (99, 'manual')`.

**Tables used:** inline table

**Input:** titles `'a'`, `'b'`, `'c'`.

**Expected output**
| id | title |
|----|-------|
| 1 | a |
| 2 | b |
| 3 | c |

The manual insert fails with `ERROR: cannot insert a non-DEFAULT value into column "id"`, followed by `DETAIL: Column "id" is an identity column defined as GENERATED ALWAYS.` and `HINT: Use OVERRIDING SYSTEM VALUE to override.`

## Practice tasks
- Add a `CHECK` constraint so `payments.amount` must be positive.
- Change a column type with `ALTER COLUMN ... TYPE ... USING`.
- Create a generated column `line_total` on a copy of `order_items`.
