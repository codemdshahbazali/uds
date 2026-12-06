# 00 - Setup and Sample Database

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Install PostgreSQL 16+ and load the shared dataset used by every other section.

## Setup with Docker
```bash
docker run --name pg-practice -e POSTGRES_PASSWORD=postgres -p 5432:5432 -d postgres:16
docker cp schema.sql pg-practice:/schema.sql
docker exec -it pg-practice psql -U postgres -f /schema.sql
docker exec -it pg-practice psql -U postgres
```

## Setup with a native install
```bash
psql -U postgres -c "CREATE DATABASE practice;"
psql -U postgres -d practice -f schema.sql
```

## Useful `psql` commands
| Command | Purpose |
|---------|---------|
| `\l` | list databases |
| `\dt` | list tables |
| `\d table_name` | describe a table |
| `\x` | toggle expanded output |
| `\timing` | show query time |
| `\i file.sql` | run a file |
| `\q` | quit |

## Shared schema
Script: [schema.sql](schema.sql)

| Table | Columns |
|-------|---------|
| `departments` | `dept_id`, `dept_name` |
| `employees` | `emp_id`, `name`, `dept_id`, `manager_id`, `salary`, `hire_date` |
| `customers` | `customer_id`, `name`, `city`, `email`, `signup_date` |
| `products` | `product_id`, `product_name`, `category`, `price` |
| `orders` | `order_id`, `customer_id`, `order_date`, `status` |
| `order_items` | `item_id`, `order_id`, `product_id`, `quantity` |
| `payments` | `payment_id`, `order_id`, `amount`, `payment_date` |

Notes on the data:
- `employees.manager_id` is a self-reference; Alice, Eve, Heidi and Judy have no manager.
- Judy has no department, and the Marketing department has no employees.
- Cara has no email, and Eli has no orders.
- Order 4 is `cancelled` and has no payment; order 5 is `shipped`.

### employees
| emp_id | name | dept_id | manager_id | salary | hire_date |
|--------|------|---------|------------|--------|-----------|
| 1 | Alice | 1 | NULL | 150000 | 2018-01-15 |
| 2 | Bob | 1 | 1 | 120000 | 2019-03-01 |
| 3 | Carol | 1 | 1 | 120000 | 2020-06-15 |
| 4 | Dave | 1 | 2 | 90000 | 2021-09-01 |
| 5 | Eve | 2 | NULL | 110000 | 2017-05-20 |
| 6 | Frank | 2 | 5 | 80000 | 2019-11-11 |
| 7 | Grace | 2 | 5 | 80000 | 2022-02-01 |
| 8 | Heidi | 3 | NULL | 70000 | 2020-01-10 |
| 9 | Ivan | 3 | 8 | 60000 | 2023-04-04 |
| 10 | Judy | NULL | NULL | 50000 | 2023-08-08 |

### customers
| customer_id | name | city | email | signup_date |
|-------------|------|------|-------|-------------|
| 1 | Ann | New York | ann@example.com | 2024-01-05 |
| 2 | Ben | Chicago | ben@example.com | 2024-01-20 |
| 3 | Cara | New York | NULL | 2024-02-10 |
| 4 | Dan | Boston | dan@example.com | 2024-03-01 |
| 5 | Eli | Chicago | eli@example.com | 2024-03-15 |

### products
| product_id | product_name | category | price |
|------------|--------------|----------|-------|
| 1 | Laptop | Electronics | 1000.00 |
| 2 | Mouse | Electronics | 25.00 |
| 3 | Desk | Furniture | 300.00 |
| 4 | Chair | Furniture | 150.00 |
| 5 | Notebook | Stationery | 5.00 |

### orders
| order_id | customer_id | order_date | status |
|----------|-------------|------------|--------|
| 1 | 1 | 2024-04-01 | delivered |
| 2 | 1 | 2024-04-15 | delivered |
| 3 | 2 | 2024-04-10 | delivered |
| 4 | 3 | 2024-05-02 | cancelled |
| 5 | 1 | 2024-05-20 | shipped |
| 6 | 2 | 2024-05-25 | delivered |
| 7 | 4 | 2024-06-01 | delivered |
| 8 | 3 | 2024-06-10 | delivered |

### order_items
| item_id | order_id | product_id | quantity |
|---------|----------|------------|----------|
| 1 | 1 | 1 | 1 |
| 2 | 1 | 2 | 2 |
| 3 | 2 | 5 | 10 |
| 4 | 3 | 3 | 1 |
| 5 | 3 | 4 | 2 |
| 6 | 4 | 2 | 1 |
| 7 | 5 | 1 | 1 |
| 8 | 6 | 2 | 4 |
| 9 | 6 | 5 | 5 |
| 10 | 7 | 4 | 1 |
| 11 | 8 | 5 | 20 |

### payments
| payment_id | order_id | amount | payment_date |
|------------|----------|--------|--------------|
| 1 | 1 | 1050.00 | 2024-04-02 |
| 2 | 2 | 50.00 | 2024-04-16 |
| 3 | 3 | 600.00 | 2024-04-11 |
| 4 | 5 | 1000.00 | 2024-05-21 |
| 5 | 6 | 125.00 | 2024-05-26 |
| 6 | 7 | 150.00 | 2024-06-02 |
| 7 | 8 | 100.00 | 2024-06-11 |

## Conceptual questions
1. What is the difference between a database, a schema and a table in PostgreSQL?
2. What is the difference between `psql` and a GUI client such as pgAdmin?
3. What is a primary key and how does it differ from a unique constraint?
4. What is a foreign key and what does it guarantee?
5. What does the `search_path` setting do?
6. What is the difference between a relational and a document database?
7. What is the order of execution of a SELECT query (`FROM`, `WHERE`, `GROUP BY`, ...)?

## Programming questions

### 1. Verify the Sample Database Loaded Correctly by Counting Rows in Every Table
**Difficulty:** Easy

**Question**
After loading `schema.sql`, write one query that returns the table name and the number of rows for `departments`, `employees`, `customers`, `products`, `orders`, `order_items` and `payments`.

Order the result by table name.

**Tables used:** all shared tables

**Input:** the loaded dataset

**Expected output**
| table_name | row_count |
|------------|-----------|
| customers | 5 |
| departments | 4 |
| employees | 10 |
| order_items | 11 |
| orders | 8 |
| payments | 7 |
| products | 5 |

### 2. List the Names and Column Counts of All Tables in the Public Schema
**Difficulty:** Easy

**Question**
Using `information_schema.columns`, return each table in the `public` schema together with how many columns it has.

Order by table name.

**Tables used:** `information_schema.columns`

**Input:** the loaded dataset

**Expected output**
| table_name | column_count |
|------------|--------------|
| customers | 5 |
| departments | 2 |
| employees | 6 |
| order_items | 4 |
| orders | 4 |
| payments | 4 |
| products | 4 |
