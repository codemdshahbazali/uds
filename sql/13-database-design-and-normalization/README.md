# 13 - Database Design and Normalization

> New to this topic? Start with the step-by-step [tutorial](tutorial.md), then come back to practice here.

Normal forms, keys, relationships and modelling trade-offs.

## Conceptual and interview questions

### Easy
1. What is normalization and why do it?
2. What are 1NF, 2NF and 3NF?
3. What is the difference between a primary key, candidate key and foreign key?
4. What are one-to-one, one-to-many and many-to-many relationships?

### Medium
1. What is BCNF and how does it differ from 3NF?
2. What are update, insert and delete anomalies?
3. What is a surrogate key vs a natural key? Compare trade-offs.
4. How do you model a many-to-many relationship?
5. When is denormalization justified?

### Hard
1. How would you model hierarchical data (adjacency list, materialized path, closure table, `ltree`)?
2. How would you model soft deletes, audit history and slowly changing dimensions?
3. How do you choose between `UUID` and `BIGINT` identity keys?
4. How do you design for multi-tenancy (schema per tenant vs tenant column)?
5. What is a star schema and how does it differ from a normalized OLTP schema?

## Programming questions

### 1. Normalize a Flat Order Sheet Into Third Normal Form
**Difficulty:** Medium

**Question**
The table `order_sheet` stores everything in one place.

Split it into `customers`, `products`, `orders` and `order_lines` so that no fact is repeated. List the rows of each resulting table.

**Tables used:** inline data

**Input**
| order_id | customer_name | customer_city | product_name | product_price | quantity |
|----------|---------------|---------------|--------------|---------------|----------|
| 1 | Ann | New York | Laptop | 1000 | 1 |
| 1 | Ann | New York | Mouse | 25 | 2 |
| 2 | Ben | Chicago | Mouse | 25 | 1 |

**Expected output**

`customers`
| customer_id | name | city |
|-------------|------|------|
| 1 | Ann | New York |
| 2 | Ben | Chicago |

`products`
| product_id | name | price |
|------------|------|-------|
| 1 | Laptop | 1000 |
| 2 | Mouse | 25 |

`orders`
| order_id | customer_id |
|----------|-------------|
| 1 | 1 |
| 2 | 2 |

`order_lines`
| order_id | product_id | quantity |
|----------|------------|----------|
| 1 | 1 | 1 |
| 1 | 2 | 2 |
| 2 | 2 | 1 |

### 2. Model Students and Courses and Prevent Duplicate Enrollments
**Difficulty:** Medium

**Question**
Create `students(student_id PK, name)`, `courses(course_id PK, title)` and a junction table `enrollments` with foreign keys to both and a composite primary key.

Insert student 1 in course 10 twice.

**Tables used:** inline tables

**Input**
```sql
INSERT INTO enrollments VALUES (1, 10);
INSERT INTO enrollments VALUES (1, 10);
```

**Expected output**
| statement | result |
|-----------|--------|
| first insert | `INSERT 0 1` |
| second insert | `ERROR: duplicate key value violates unique constraint "enrollments_pkey"` |

### 3. Identify the Normal Form Violation in a Composite-Key Table
**Difficulty:** Medium

**Question**
`grades(student_id, course_id, student_name, grade)` has the composite primary key `(student_id, course_id)`.

State which normal form is violated, why, and how to fix it.

**Tables used:** inline description

**Input**
| student_id | course_id | student_name | grade |
|------------|-----------|--------------|-------|
| 1 | 10 | Ann | A |
| 1 | 11 | Ann | B |

**Expected output**
- Violated form: 2NF.
- Reason: `student_name` depends only on `student_id`, which is part of the key (partial dependency), so the name repeats.
- Fix: move `student_name` to `students(student_id, student_name)` and keep `grades(student_id, course_id, grade)`.

### 4. Prevent an Employee From Being Their Own Manager
**Difficulty:** Medium

**Question**
Add a constraint named `no_self_manager` to `employees` so that `manager_id` can never equal `emp_id`.

Then try `UPDATE employees SET manager_id = 1 WHERE emp_id = 1`. Run it inside a transaction and roll back.

**Tables used:** `employees`

**Input:** Alice is employee 1.

**Expected output**
`ERROR: new row for relation "employees" violates check constraint "no_self_manager"`

## Practice tasks
- Design a schema for a library (books, authors, members, loans).
- Model a category tree with a closure table.
- Convert the shared dataset into a star schema.
