# 12 - Security, Roles and Administration

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Roles, privileges, row-level security, backups and operations. Run these as a superuser on a practice database.

## Conceptual and interview questions

### Easy
1. What is a role in PostgreSQL? How do users and groups relate to roles?
2. What do `GRANT` and `REVOKE` do?
3. What is the principle of least privilege?
4. What do `pg_dump` and `pg_restore` do?

### Medium
1. What are the common table privileges (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `REFERENCES`)?
2. What is column-level privilege control?
3. What is row-level security (RLS) and which roles bypass it?
4. What is `pg_hba.conf` and what is it used for?
5. What is the difference between logical and physical backups?

### Hard
1. What is point-in-time recovery (PITR) and how does WAL archiving enable it?
2. What is streaming replication and how does it differ from logical replication?
3. What does a connection pooler such as PgBouncer solve?
4. What is SQL injection and how do parameterized queries prevent it?
5. What are default privileges (`ALTER DEFAULT PRIVILEGES`) and the `PUBLIC` role?

## Programming questions

### 1. Create a Read-Only Role and Show That Writes Are Denied
**Difficulty:** Medium

**Question**
Create the role `analyst` (no login) and grant it `SELECT` on `customers` only.

Switch to the role with `SET ROLE analyst` and run a `SELECT count(*) FROM customers`, then try to insert a customer.

**Tables used:** `customers`

**Input:** five customers.

**Expected output**
| statement | result |
|-----------|--------|
| `SELECT count(*) FROM customers` | `5` |
| `INSERT INTO customers ...` | `ERROR: permission denied for table customers` |

### 2. Hide the Email Column From a Role Using Column Privileges
**Difficulty:** Medium

**Question**
Revoke all privileges on `customers` from `analyst`, then grant `SELECT` only on the columns `customer_id` and `name`.

As `analyst`, select `name` and then select `email`.

**Tables used:** `customers`

**Input:** the `analyst` role from the previous question.

**Expected output**
| statement | result |
|-----------|--------|
| `SELECT name FROM customers ORDER BY customer_id` | `Ann, Ben, Cara, Dan, Eli` |
| `SELECT email FROM customers` | `ERROR: permission denied for table customers` |

### 3. Restrict a Role to Non-Cancelled Orders With Row-Level Security
**Difficulty:** Hard

**Question**
Grant `SELECT` on `orders` to `analyst`, enable row-level security on `orders`, and create a policy allowing `analyst` to see only rows where `status <> 'cancelled'`.

As `analyst`, count the visible orders.

**Tables used:** `orders`

**Input:** eight orders, one of which is cancelled.

**Expected output**
| visible_orders |
|----------------|
| 7 |

### 4. Export Only the Customers Table Data as INSERT Statements
**Difficulty:** Medium

**Question**
Write the `pg_dump` command for database `practice` that outputs only the data of the `customers` table as `INSERT` statements.

**Tables used:** `customers`

**Input:** `pg_dump -U postgres -d practice` with the right options.

**Expected output**

Command: `pg_dump -U postgres -d practice --table=customers --data-only --column-inserts`

The output contains five lines like:
```
INSERT INTO public.customers (customer_id, name, city, email, signup_date) VALUES (1, 'Ann', 'New York', 'ann@example.com', '2024-01-05');
```

## Practice tasks
- Create a group role and add members to it.
- Restore a dump into a fresh database with `pg_restore`.
- Use `ALTER DEFAULT PRIVILEGES` so new tables are readable by `analyst`.
