# 13 - Database Design and Normalization: Complete Tutorial

> [!NOTE]
> **Audience:** learners who can already query and create tables (sections 00-07) and now want to design schemas the way interviewers expect.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** the examples use the shared dataset plus small scratch tables created in their own schemas, so nothing here damages the shared tables.
> Practice questions for this section live in the [README](README.md).

## How to use this tutorial

1. Read the chapters in order. Design is a skill built in layers: keys, then relationships, then normal forms, then trade-offs.
2. Run every `sql` block yourself in `psql`. Many blocks create tables that later blocks reuse.
3. Try each **Your turn** exercise before opening the answer.
4. Design questions rarely have one right answer. Practise saying *why* you chose a design, because that is what interviewers listen for.

## Table of contents

- [0. Setup: a scratch schema](#0-setup-a-scratch-schema)
- [1. Thinking in entities and relationships (Beginner)](#1-thinking-in-entities-and-relationships-beginner)
- [2. Keys: primary, candidate, foreign (Beginner)](#2-keys-primary-candidate-foreign-beginner)
- [3. Relationships: one-to-one, one-to-many, many-to-many (Beginner)](#3-relationships-one-to-one-one-to-many-many-to-many-beginner)
- [4. Why normalize: the three anomalies (Beginner)](#4-why-normalize-the-three-anomalies-beginner)
- [5. Normal forms 1NF, 2NF and 3NF: a worked example (Intermediate)](#5-normal-forms-1nf-2nf-and-3nf-a-worked-example-intermediate)
- [6. BCNF (Intermediate)](#6-bcnf-intermediate)
- [7. Junction tables and constraints as design tools (Intermediate)](#7-junction-tables-and-constraints-as-design-tools-intermediate)
- [8. Surrogate versus natural keys, UUID versus BIGINT (Intermediate)](#8-surrogate-versus-natural-keys-uuid-versus-bigint-intermediate)
- [9. Denormalization and star schemas (Advanced)](#9-denormalization-and-star-schemas-advanced)
- [10. Hierarchical data (Advanced)](#10-hierarchical-data-advanced)
- [11. Soft deletes, audit history and slowly changing dimensions (Advanced)](#11-soft-deletes-audit-history-and-slowly-changing-dimensions-advanced)
- [12. Multi-tenancy (Advanced)](#12-multi-tenancy-advanced)
- [13. Solving this section's programming problems](#13-solving-this-sections-programming-problems)
- [14. Interview Q&A](#14-interview-qa)
- [15. Cheat sheet, common mistakes and further reading](#15-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup: a scratch schema

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md). Re-running `schema.sql` resets the shared tables, but it does not remove the scratch schemas created below; drop them with `DROP SCHEMA design CASCADE;` when you want a clean slate.

Design experiments create many tables with generic names such as `customers` and `products`. To avoid clashing with the shared tables we create them inside their own schemas and put that schema first on the `search_path`:

```sql
CREATE SCHEMA design;
SET search_path = design, public;
```

```output
CREATE SCHEMA
SET
```

> [!NOTE]
> `SET search_path` lasts only for the current session. If you reconnect, run it again. Shared tables are always reachable with an explicit prefix such as `public.employees`.

## 1. Thinking in entities and relationships (Beginner)

### 1.1 Analogy: nouns and verbs of a story

Read a description of a business out loud: "Customers place orders. An order contains products." The **nouns** (customer, order, product) become **entities**, which usually become tables. The **verbs** ("place", "contain") become **relationships**, which become foreign keys or junction tables. The **adjectives** (name, city, price) become **attributes**, which become columns.

An ER (entity-relationship) sketch of the shared shop, with crow's-foot style cardinality in words:

```text
 customers 1 ----< orders 1 ----< order_items >---- 1 products
                     |
                     1
                     |
                     ^
                  payments

 departments 1 ----< employees >---- 0..1 employees (manager_id, self-reference)
```

`1 ----<` reads "one on the left, many on the right". The same sketch as a table:

| Parent (one) | Child (many) | Linked by |
|--------------|--------------|-----------|
| `customers` | `orders` | `orders.customer_id` |
| `orders` | `order_items` | `order_items.order_id` |
| `products` | `order_items` | `order_items.product_id` |
| `orders` | `payments` | `payments.order_id` |
| `departments` | `employees` | `employees.dept_id` |
| `employees` | `employees` | `employees.manager_id` |

PostgreSQL remembers the arrows. This query reads them straight from the catalog:

```sql
SELECT conrelid::regclass AS child_table, confrelid::regclass AS parent_table, conname
FROM pg_constraint
WHERE contype = 'f' AND connamespace = 'public'::regnamespace
ORDER BY 1::text, conname;
```

```output
 child_table | parent_table |           conname
-------------+--------------+-----------------------------
 employees   | departments  | employees_dept_id_fkey
 employees   | employees    | employees_manager_id_fkey
 order_items | orders       | order_items_order_id_fkey
 order_items | products     | order_items_product_id_fkey
 orders      | customers    | orders_customer_id_fkey
 payments    | orders       | payments_order_id_fkey
(6 rows)
```

### 1.2 A short design recipe

1. List the nouns; each is a candidate table.
2. Decide what uniquely identifies one instance of each noun (its key).
3. For every pair of nouns decide the cardinality (one-to-one, one-to-many, many-to-many).
4. Put each fact in exactly one place (normalization, chapters 4-6).
5. Add constraints so the database rejects impossible data (chapter 7).
6. Only then consider performance-driven exceptions (chapter 9).

**Common mistake:** designing columns before understanding the entities. A column such as `customer_city` inside `orders` is a sign that "customer" was never recognised as its own entity.

**Your turn:** which foreign key constraints does `order_items` own? Query the catalog.

<details>
<summary>Answer</summary>

```sql
SELECT conname FROM pg_constraint
WHERE conrelid = 'public.order_items'::regclass AND contype = 'f'
ORDER BY conname;
```

```output
           conname
-----------------------------
 order_items_order_id_fkey
 order_items_product_id_fkey
(2 rows)
```

Two arrows leave `order_items`: that is the signature of a junction table.

</details>

## 2. Keys: primary, candidate, foreign (Beginner)

### 2.1 Analogy: ways to identify a person

A person can be identified by passport number, national ID or e-mail address. Each of these alone is enough to pinpoint one person: they are **candidate keys**. The organisation picks one as the official identifier on its forms: the **primary key**. A visa stamp in your passport that refers to a passport issued by another country is a **foreign key**: it points at an identifier owned by someone else.

| Term | Definition |
|------|------------|
| Super key | Any set of columns that is unique per row (may contain extra columns). |
| Candidate key | A *minimal* super key: remove any column and uniqueness is lost. |
| Primary key | The one candidate key chosen as the main identifier: unique and never `NULL`. One per table. |
| Alternate key | A candidate key not chosen as primary; enforce it with `UNIQUE NOT NULL`. |
| Foreign key | Column(s) that must match a primary or unique key in another table (or be `NULL`). |

```sql
CREATE TABLE staff_demo (
    staff_id    INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    passport_no TEXT NOT NULL UNIQUE,
    email       TEXT NOT NULL UNIQUE,
    full_name   TEXT NOT NULL
);
INSERT INTO staff_demo (passport_no, email, full_name)
VALUES ('P1','a@x.com','Ann'), ('P2','b@x.com','Ben');
SELECT * FROM staff_demo;
```

```output
CREATE TABLE
INSERT 0 2
 staff_id | passport_no |  email  | full_name
----------+-------------+---------+-----------
        1 | P1          | a@x.com | Ann
        2 | P2          | b@x.com | Ben
(2 rows)
```

Here `staff_id`, `passport_no` and `email` are all candidate keys; `staff_id` was chosen as primary. The others are alternate keys. A duplicate in any of them is rejected:

```sql
INSERT INTO staff_demo (passport_no, email, full_name) VALUES ('P1','c@x.com','Cy');
```

```output
ERROR:  duplicate key value violates unique constraint "staff_demo_passport_no_key"
DETAIL:  Key (passport_no)=(P1) already exists.
```

A **composite key** uses several columns, for example `(order_id, product_id)` on a junction table. Foreign keys can be composite too.

**Common mistake:** declaring only the surrogate primary key and forgetting to add `UNIQUE` on the natural identifier. You then get duplicate "real" rows that differ only by their generated id.

**Your turn:** list the indexes PostgreSQL created for `staff_demo`. How many are there and why?

<details>
<summary>Answer</summary>

```sql
SELECT indexname FROM pg_indexes
WHERE schemaname = 'design' AND tablename = 'staff_demo' ORDER BY 1;
```

```output
         indexname
----------------------------
 staff_demo_email_key
 staff_demo_passport_no_key
 staff_demo_pkey
(3 rows)
```

Three: every primary key and every `UNIQUE` constraint is enforced by its own unique index.

</details>

## 3. Relationships: one-to-one, one-to-many, many-to-many (Beginner)

### 3.1 Analogy: families and libraries

- **One-to-one:** a person and their passport. Each person has at most one, each passport belongs to exactly one person.
- **One-to-many:** a mother and her children. A child has one mother; a mother can have many children.
- **Many-to-many:** students and courses. A student takes many courses; a course has many students.

### 3.2 One-to-many: the foreign key lives on the "many" side

Each order has one customer; a customer has many orders. `orders.customer_id` points to `customers`:

```sql
SELECT c.name, count(o.order_id) AS orders
FROM public.customers c LEFT JOIN public.orders o USING (customer_id)
GROUP BY c.name ORDER BY c.name;
```

```output
 name | orders
------+--------
 Ann  |      3
 Ben  |      2
 Cara |      2
 Dan  |      1
 Eli  |      0
(5 rows)
```

Eli has zero children: one-to-many allows "zero or more".

### 3.3 Many-to-many: needs a third table

A product appears on many orders and an order contains many products. You cannot store that with one column, so a **junction table** (`order_items`) holds one row per pairing:

```sql
SELECT p.product_name, count(DISTINCT oi.order_id) AS in_orders
FROM public.products p LEFT JOIN public.order_items oi USING (product_id)
GROUP BY p.product_name ORDER BY p.product_name;
```

```output
 product_name | in_orders
--------------+-----------
 Chair        |         2
 Desk         |         1
 Laptop       |         2
 Mouse        |         3
 Notebook     |         3
(5 rows)
```

### 3.4 One-to-one: primary key that is also a foreign key

To make a one-to-one link, make the child's primary key *be* the foreign key. Then each parent can have at most one child row:

```sql
CREATE TABLE employee_badge (
    emp_id   INT PRIMARY KEY REFERENCES public.employees (emp_id),
    badge_no TEXT NOT NULL UNIQUE
);
INSERT INTO employee_badge VALUES (1, 'B-001');
INSERT INTO employee_badge VALUES (1, 'B-002');
```

```output
CREATE TABLE
INSERT 0 1
ERROR:  duplicate key value violates unique constraint "employee_badge_pkey"
DETAIL:  Key (emp_id)=(1) already exists.
```

Use one-to-one tables to split rarely used or sensitive columns, to model optional subtypes, or to keep very wide rows small.

| Relationship | How to model it |
|--------------|-----------------|
| One-to-one | Child PK is also FK to parent (or FK plus `UNIQUE`) |
| One-to-many | FK on the "many" table |
| Many-to-many | Junction table with two FKs and a composite PK |

**Common mistake:** putting the foreign key on the wrong side. If you add `order_id` to `customers`, a customer could have only one order.

**Your turn:** list the employees who have no badge, ordered by name.

<details>
<summary>Answer</summary>

```sql
SELECT e.name
FROM public.employees e LEFT JOIN employee_badge b USING (emp_id)
WHERE b.emp_id IS NULL
ORDER BY e.name;
```

```output
 name
-------
 Bob
 Carol
 Dave
 Eve
 Frank
 Grace
 Heidi
 Ivan
 Judy
(9 rows)
```

This is the anti-join pattern (section 04): a missing match shows up as `NULL`.

</details>

## 4. Why normalize: the three anomalies (Beginner)

### 4.1 Analogy: the contact list with three copies of one phone number

If your friend's phone number is written in three places in your notebook, changing it means finding all three. Miss one and your notebook now disagrees with itself. **Normalization** is the discipline of storing each fact exactly once. A badly structured table suffers from three **anomalies**.

We use the flat sheet from README problem 1, stored in a scratch schema:

```sql
CREATE SCHEMA norm;
SET search_path = norm, design, public;

CREATE TABLE order_sheet (
    order_id      INT,
    customer_name TEXT,
    customer_city TEXT,
    product_name  TEXT,
    product_price NUMERIC(10,2),
    quantity      INT
);
INSERT INTO order_sheet VALUES
(1,'Ann','New York','Laptop',1000,1),
(1,'Ann','New York','Mouse',25,2),
(2,'Ben','Chicago','Mouse',25,1);
```

```output
CREATE SCHEMA
SET
CREATE TABLE
INSERT 0 3
```

| order_id | customer_name | customer_city | product_name | product_price | quantity |
|----------|---------------|---------------|--------------|---------------|----------|
| 1 | Ann | New York | Laptop | 1000 | 1 |
| 1 | Ann | New York | Mouse | 25 | 2 |
| 2 | Ben | Chicago | Mouse | 25 | 1 |

### 4.2 Update anomaly

The Mouse price is stored twice. A careless update changes only one copy; the table now contradicts itself. We wrap the experiment in a transaction and roll it back:

```sql
BEGIN;
UPDATE order_sheet SET product_price = 30
WHERE order_id = 1 AND product_name = 'Mouse';
SELECT product_name, product_price, count(*)
FROM order_sheet GROUP BY 1,2 ORDER BY 1,2;
ROLLBACK;
```

```output
BEGIN
UPDATE 1
 product_name | product_price | count
--------------+---------------+-------
 Laptop       |       1000.00 |     1
 Mouse        |         25.00 |     1
 Mouse        |         30.00 |     1
(3 rows)

ROLLBACK
```

What is the price of a Mouse? The database cannot say.

### 4.3 Delete anomaly

Delete Ben's only order and you also lose the fact that Ben lives in Chicago:

```sql
BEGIN;
DELETE FROM order_sheet WHERE order_id = 2;
SELECT DISTINCT customer_name FROM order_sheet ORDER BY 1;
ROLLBACK;
```

```output
BEGIN
DELETE 1
 customer_name
---------------
 Ann
(1 row)

ROLLBACK
```

### 4.4 Insert anomaly

You cannot record a new product (say a Desk for 300) or a new customer who has not ordered yet, because every row needs an order. Either you refuse the data or you insert half-empty rows with `NULL` order fields.

| Anomaly | Cause | Symptom |
|---------|-------|---------|
| Update | A fact stored in many rows | Partial update leaves contradictions |
| Delete | Two facts in one row | Removing one fact destroys the other |
| Insert | A fact cannot exist without an unrelated one | Cannot add data, or must add `NULL` junk |

**Common mistake:** thinking redundancy is only a storage-space problem. The real cost is *inconsistency*.

**Your turn:** write a query that detects a customer recorded with two different cities in the sheet.

<details>
<summary>Answer</summary>

```sql
SELECT customer_name FROM order_sheet
GROUP BY customer_name
HAVING count(DISTINCT customer_city) > 1;
```

```output
 customer_name
---------------
(0 rows)
```

Zero rows means the sheet is currently consistent; after a typo such as `Chicago ` it would return that customer. Such repair queries are a symptom of missing normalization.

</details>

## 5. Normal forms 1NF, 2NF and 3NF: a worked example (Intermediate)

### 5.1 Analogy: tidying a toolbox in three passes

Pass one: put one tool per compartment (no lists in a cell). Pass two: file each tool with the thing that fully identifies it. Pass three: stop filing things under the neighbour of the owner. Each pass removes one kind of redundancy.

A **functional dependency** `A -> B` means: knowing A determines B. `customer_id -> city` says each customer has one city. Normal forms are rules about functional dependencies:

| Form | Rule (informally) |
|------|-------------------|
| 1NF | Every column holds one atomic value; no repeating groups; rows are identifiable by a key. |
| 2NF | 1NF, and every non-key column depends on the **whole** key (no partial dependency). Only matters for composite keys. |
| 3NF | 2NF, and no non-key column depends on another non-key column (no **transitive** dependency). |

Memory aid: every non-key attribute must depend on "the key (1NF), the whole key (2NF), and nothing but the key (3NF)".

### 5.2 Step 0: the unnormalized sheet

This is how a business user might write the data in a spreadsheet, with a *list* inside one cell:

| order_id | customer_name | customer_city | items |
|----------|---------------|---------------|-------|
| 1 | Ann | New York | Laptop (1000) x1, Mouse (25) x2 |
| 2 | Ben | Chicago | Mouse (25) x1 |

You cannot filter "orders containing a Mouse" without string parsing. This violates 1NF.

### 5.3 Step 1: 1NF, one value per cell

Give each item its own row. The table is exactly `order_sheet` from chapter 4, with the composite key `(order_id, product_name)`:

| order_id | customer_name | customer_city | product_name | product_price | quantity |
|----------|---------------|---------------|--------------|---------------|----------|
| 1 | Ann | New York | Laptop | 1000 | 1 |
| 1 | Ann | New York | Mouse | 25 | 2 |
| 2 | Ben | Chicago | Mouse | 25 | 1 |

Dependencies in this table (key is `(order_id, product_name)`):

- `order_id -> customer_name, customer_city` (partial: depends on only half the key)
- `product_name -> product_price` (partial)
- `customer_name -> customer_city` (non-key determines non-key: transitive, in terms of the order)
- `(order_id, product_name) -> quantity` (full dependency: this one is fine)

### 5.4 Step 2: 2NF, remove partial dependencies

Split so every column depends on the whole key of its table:

```text
orders_2nf      (order_id PK, customer_name, customer_city)
products_2nf    (product_name PK, product_price)
order_lines_2nf (order_id, product_name, quantity)   PK (order_id, product_name)
```

The Mouse price now lives once. But `customer_city` still repeats for every order of the same customer, and `customer_name` is a poor identifier (two Anns?).

### 5.5 Step 3: 3NF, remove transitive dependencies

In `orders_2nf`, `order_id -> customer_name -> customer_city`: the city depends on the customer, not on the order. Give customers their own table and use surrogate ids for stable references:

```text
 customers 1 ----< orders 1 ----< order_lines >---- 1 products

 customers   (customer_id PK, name, city)
 products    (product_id PK, name UNIQUE, price)
 orders      (order_id PK, customer_id FK -> customers)
 order_lines (order_id FK, product_id FK, quantity)  PK (order_id, product_id)
```

The verified DDL:

```sql
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    name        TEXT NOT NULL,
    city        TEXT NOT NULL
);
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    name       TEXT NOT NULL UNIQUE,
    price      NUMERIC(10,2) NOT NULL CHECK (price >= 0)
);
CREATE TABLE orders (
    order_id    INT PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers (customer_id)
);
CREATE TABLE order_lines (
    order_id   INT NOT NULL REFERENCES orders (order_id),
    product_id INT NOT NULL REFERENCES products (product_id),
    quantity   INT NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (order_id, product_id)
);
```

```output
CREATE TABLE
CREATE TABLE
CREATE TABLE
CREATE TABLE
```

Because `norm` is first on the `search_path`, these tables live in `norm` and do not touch the shared `public.customers` and friends. Filling them from the sheet is README problem 1 (chapter 13). After loading, the update anomaly is gone: changing a price touches exactly one row.

```sql
-- after running the migration from problem 1:
UPDATE products SET price = 30 WHERE name = 'Mouse';
SELECT name, price FROM products ORDER BY product_id;
```

```output
UPDATE 1
  name  |  price
--------+---------
 Laptop | 1000.00
 Mouse  |   30.00
(2 rows)
```

> [!NOTE]
> That block depends on problem 1's inserts (chapter 13). Run the migration first, then this update.

**Common mistake:** believing 2NF applies to every table. A table whose primary key is a single column is automatically in 2NF if it is in 1NF, because a partial dependency needs a *part* of a key.

**Your turn:** `products_x(product_id, name, category, category_manager)` where each category has one manager. Which form is violated and what is the fix?

<details>
<summary>Answer</summary>

3NF is violated: `category_manager` depends on `category`, a non-key column (transitive dependency `product_id -> category -> category_manager`). Move the manager to its own table:

```sql
CREATE TABLE categories (category TEXT PRIMARY KEY, manager TEXT NOT NULL);
CREATE TABLE products_3nf (
    product_id INT PRIMARY KEY,
    name       TEXT NOT NULL,
    category   TEXT NOT NULL REFERENCES categories (category)
);
```

```output
CREATE TABLE
CREATE TABLE
```

</details>

## 6. BCNF (Intermediate)

### 6.1 Analogy: a rule that every decision-maker must be a boss

3NF has a loophole: a dependency `X -> Y` is tolerated when `Y` is part of some candidate key, even if `X` is not a key. **Boyce-Codd Normal Form (BCNF)** closes it: for every non-trivial dependency `X -> Y`, `X` must be a super key. BCNF is a slightly stricter 3NF.

Example: students pick a course and are taught by a teacher. Each teacher teaches exactly one course (`teacher -> course`), but a course may have several teachers. The key is `(student, course)`. `course` is part of the key, so 3NF tolerates `teacher -> course` even though `teacher` is not a key. BCNF does not.

```sql
SET search_path = design, public;
CREATE TABLE student_teacher (
    student TEXT NOT NULL,
    course  TEXT NOT NULL,
    teacher TEXT NOT NULL,
    PRIMARY KEY (student, course)
);
INSERT INTO student_teacher VALUES
('Ann','Math','Dr. Lee'), ('Ben','Math','Dr. Lee'), ('Ann','Art','Dr. Kim');

-- Dr. Lee's course is renamed, but only Ann's row is updated:
UPDATE student_teacher SET course = 'Algebra'
WHERE student = 'Ann' AND course = 'Math';
SELECT * FROM student_teacher ORDER BY student, course;
```

```output
SET
CREATE TABLE
INSERT 0 3
UPDATE 1
 student | course  | teacher
---------+---------+---------
 Ann     | Algebra | Dr. Lee
 Ann     | Art     | Dr. Kim
 Ben     | Math    | Dr. Lee
(3 rows)
```

Dr. Lee now teaches both Algebra and Math: an update anomaly in a table that satisfies 3NF. Decompose along the offending dependency:

```sql
CREATE TABLE teacher_course (
    teacher TEXT PRIMARY KEY,
    course  TEXT NOT NULL
);
CREATE TABLE student_teacher_bcnf (
    student TEXT NOT NULL,
    teacher TEXT NOT NULL REFERENCES teacher_course (teacher),
    PRIMARY KEY (student, teacher)
);
INSERT INTO teacher_course VALUES ('Dr. Lee','Math'), ('Dr. Kim','Art');
INSERT INTO student_teacher_bcnf VALUES ('Ann','Dr. Lee'), ('Ben','Dr. Lee'), ('Ann','Dr. Kim');

SELECT s.student, t.course, s.teacher
FROM student_teacher_bcnf s JOIN teacher_course t USING (teacher)
ORDER BY 1, 2;
```

```output
CREATE TABLE
CREATE TABLE
INSERT 0 2
INSERT 0 3
 student | course | teacher
---------+--------+---------
 Ann     | Art    | Dr. Kim
 Ann     | Math   | Dr. Lee
 Ben     | Math   | Dr. Lee
(3 rows)
```

The original data is recovered by a join, and the course of a teacher is stored once.

> [!NOTE]
> BCNF decomposition can lose the ability to enforce a dependency with a plain constraint (here, "a student takes a course from only one teacher" is no longer declarative). 3NF can always preserve dependencies; BCNF cannot always. That is the trade-off interviewers like to hear.

**Common mistake:** assuming "3NF implies BCNF". They differ only when a table has overlapping composite candidate keys, which is rare; most 3NF tables are already BCNF.

**Your turn:** `addr(street, city, zip)` has `(street, city) -> zip` and `zip -> city`. Is it in 3NF? In BCNF?

<details>
<summary>Answer</summary>

Candidate keys: `(street, city)` and `(street, zip)`. The dependency `zip -> city` has `zip` as a non-super-key determinant, so the table is **not in BCNF**. It **is in 3NF** because `city` is a prime attribute (part of the candidate key `(street, city)`). Decompose into `zips(zip, city)` and `addr(street, zip)`.

</details>

## 7. Junction tables and constraints as design tools (Intermediate)

### 7.1 Analogy: an attendance register

A class attendance register is a list of pairs "student X attended course Y". It is the only place that records the pairing, and nobody may sign the same line twice. That register is a junction table with a composite primary key.

```sql
CREATE TABLE students (student_id INT PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE courses  (course_id  INT PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE enrollments (
    student_id  INT  NOT NULL REFERENCES students (student_id),
    course_id   INT  NOT NULL REFERENCES courses (course_id),
    enrolled_on DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (student_id, course_id)
);
INSERT INTO students VALUES (1,'Ann'), (2,'Ben');
INSERT INTO courses  VALUES (10,'Databases'), (11,'Algorithms');
INSERT INTO enrollments (student_id, course_id) VALUES (1, 10);
```

```output
CREATE TABLE
CREATE TABLE
CREATE TABLE
INSERT 0 2
INSERT 0 2
INSERT 0 1
```

Both constraints protect the data. The composite key rejects duplicate pairings; the foreign keys reject unknown courses:

```sql
INSERT INTO enrollments (student_id, course_id) VALUES (1, 10);
INSERT INTO enrollments (student_id, course_id) VALUES (1, 99);
```

```output
ERROR:  duplicate key value violates unique constraint "enrollments_pkey"
DETAIL:  Key (student_id, course_id)=(1, 10) already exists.
ERROR:  insert or update on table "enrollments" violates foreign key constraint "enrollments_course_id_fkey"
DETAIL:  Key (course_id)=(99) is not present in table "courses".
```

Attributes of the *relationship itself* (enrolment date, grade) belong on the junction table, because they describe the pair, not either side. Query both directions with two joins:

```sql
INSERT INTO enrollments (student_id, course_id) VALUES (2, 10), (2, 11), (1, 11);
SELECT s.name, c.title
FROM enrollments e
JOIN students s USING (student_id)
JOIN courses  c USING (course_id)
ORDER BY s.name, c.title;
```

```output
INSERT 0 3
 name |   title
------+------------
 Ann  | Algorithms
 Ann  | Databases
 Ben  | Algorithms
 Ben  | Databases
(4 rows)
```

### 7.2 Constraints encode business rules

The more rules live in the database, the fewer bugs live in the applications: `NOT NULL` (mandatory), `UNIQUE` (no duplicates), `CHECK` (row-level rule), `FOREIGN KEY` (referential integrity), `PRIMARY KEY` (identity). README problem 4 uses a `CHECK` on the shared `employees` table; see the walkthrough in chapter 13.

**Common mistake:** a junction table with a surrogate `id` primary key but no unique constraint on the pair. The same pairing can then be inserted many times.

**Your turn:** create `product_tag(product_id, tag)` so a product cannot carry the same tag twice, then try to insert `(1,'sale')` twice.

<details>
<summary>Answer</summary>

```sql
CREATE TABLE product_tag (
    product_id INT NOT NULL REFERENCES public.products,
    tag        TEXT NOT NULL,
    PRIMARY KEY (product_id, tag)
);
INSERT INTO product_tag VALUES (1,'sale'), (1,'new');
INSERT INTO product_tag VALUES (1,'sale');
```

```output
CREATE TABLE
INSERT 0 2
ERROR:  duplicate key value violates unique constraint "product_tag_pkey"
DETAIL:  Key (product_id, tag)=(1, sale) already exists.
```

</details>

## 8. Surrogate versus natural keys, UUID versus BIGINT (Intermediate)

### 8.1 Analogy: your name versus your employee badge number

A natural key is data that already means something in the real world (a country's ISO code, an e-mail address, an ISBN). A surrogate key is an invented identifier with no meaning (badge number 4711). Names change; badge numbers do not.

| | Natural key | Surrogate key |
|-|-------------|---------------|
| Meaning | Real-world data | None, generated |
| Stability | May change (name, e-mail, even country codes) | Never changes |
| Size | Often wider (text, composite) | Small (4 or 8 bytes) |
| Readability | Self-describing | Needs a join to understand |
| Risk | Not as unique as you thought | Duplicate "real" rows unless you add `UNIQUE` |

A natural key whose value changes forces updates in every referencing table. `ON UPDATE CASCADE` makes that survivable:

```sql
CREATE TABLE country (
    iso_code CHAR(2) PRIMARY KEY,
    name     TEXT NOT NULL
);
CREATE TABLE city (
    city_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    country CHAR(2) NOT NULL REFERENCES country (iso_code) ON UPDATE CASCADE,
    name    TEXT NOT NULL,
    UNIQUE (country, name)
);
INSERT INTO country VALUES ('US','United States'), ('FR','France');
INSERT INTO city (country, name) VALUES ('US','Boston'), ('FR','Paris');
UPDATE country SET iso_code = 'UK' WHERE iso_code = 'FR';
SELECT * FROM city ORDER BY city_id;
```

```output
CREATE TABLE
CREATE TABLE
INSERT 0 2
INSERT 0 2
UPDATE 1
 city_id | country |  name
---------+---------+--------
       1 | US      | Boston
       2 | UK      | Paris
(2 rows)
```

(Changing France to `UK` is deliberately silly; it just shows that even a "stable" natural key can change and ripple through every child table. A surrogate `country_id` would have avoided the cascade.) Notice the best-of-both-worlds pattern in `city`: a surrogate primary key plus a `UNIQUE` natural key.

### 8.2 UUID versus BIGINT identity

```sql
SELECT pg_column_size(1::int) AS int4,
       pg_column_size(1::bigint) AS int8,
       pg_column_size(gen_random_uuid()) AS uuid;
```

```output
 int4 | int8 | uuid
------+------+------
    4 |    8 |   16
(1 row)
```

`gen_random_uuid()` is built in since PostgreSQL 13. It produces a 36-character text form but only 16 bytes of storage:

```sql
CREATE TABLE doc (doc_id UUID PRIMARY KEY DEFAULT gen_random_uuid(), title TEXT);
INSERT INTO doc (title) VALUES ('a') RETURNING title, length(doc_id::text) AS id_len;
```

```output
 title | id_len
-------+--------
 a     |     36
(1 row)
INSERT 0 1
```

| Criterion | `BIGINT GENERATED ... AS IDENTITY` | `UUID` |
|-----------|------------------------------------|--------|
| Size | 8 bytes | 16 bytes (every FK and index entry doubles too) |
| Insert locality | Sequential: appends to the right edge of the B-tree | Random v4: scattered page splits, worse cache use |
| Generation | Central sequence (a coordination point) | Anywhere: client, microservice, offline device |
| Guessability | Sequential ids leak volume and can be enumerated | Opaque |
| Merging databases | Collisions | Safe |
| Readability | Easy | Painful |

Rule of thumb: default to `BIGINT` identity for a single-database OLTP system; choose UUIDs when ids are generated outside the database, must be unguessable, or data from many sources is merged. Time-ordered UUIDs (UUIDv7, supported natively from PostgreSQL 18 or via extensions or the application) combine uniqueness with insert locality.

**Common mistake:** using `INT` for an identity column in a table that may exceed 2.1 billion rows. Changing the type later rewrites the table and every foreign key.

**Your turn:** how many bytes do `smallint`, `int` and `bigint` take?

<details>
<summary>Answer</summary>

```sql
SELECT pg_column_size(1::smallint) AS int2,
       pg_column_size(1::int) AS int4,
       pg_column_size(1::bigint) AS int8;
```

```output
 int2 | int4 | int8
------+------+------
    2 |    4 |    8
(1 row)
```

</details>

## 9. Denormalization and star schemas (Advanced)

### 9.1 Analogy: a restaurant menu versus the recipe book

The recipe book (normalized OLTP) stores each ingredient once and is perfect for the kitchen that changes recipes. The printed menu (denormalized) repeats dish names, prices and descriptions on every page, because customers need a fast read. Denormalization deliberately duplicates data to make **reads** cheaper at the cost of harder **writes**.

Denormalization is justified when:

- measured read performance is a real problem and indexes or better queries do not fix it;
- the data is read far more than it is written, or is historical (an invoice must keep the price at the time of sale);
- the duplicate can be kept correct automatically (trigger, generated column, materialized view, or a job);
- the workload is analytical (reporting, warehousing).

Always normalize first, then denormalize with evidence. A common targeted form is a stored aggregate:

```sql
CREATE TABLE order_totals AS
SELECT o.order_id, sum(oi.quantity * p.price) AS total
FROM public.orders o
JOIN public.order_items oi USING (order_id)
JOIN public.products p USING (product_id)
GROUP BY o.order_id;
SELECT * FROM order_totals ORDER BY order_id LIMIT 3;
```

```output
SELECT 8
 order_id |  total
----------+---------
        1 | 1050.00
        2 |   50.00
        3 |  600.00
(3 rows)
```

This copy goes stale when an order line changes. A materialized view (section 10) or a trigger keeps it honest.

### 9.2 Star schema

A **star schema** is the standard analytical design: one wide, narrow-columned **fact table** of measurable events in the middle, surrounded by denormalized **dimension tables** that describe them.

```text
                 dim_date
                    |
 dim_customer --- fact_sales --- dim_product
   (who)        (quantity, amount)   (what)
```

| | Normalized OLTP | Star schema |
|-|-----------------|-------------|
| Goal | Correct, concurrent writes | Fast, simple aggregation |
| Shape | Many narrow tables, 3NF | One fact + few wide dimensions |
| Joins per query | Many | Few (fact to dimensions only) |
| Redundancy | Minimised | Accepted in dimensions |
| History | Current state | Often full history (chapter 11) |

Build a star from the shared dataset (README practice task 3):

```sql
CREATE TABLE dim_product  AS SELECT product_id, product_name, category FROM public.products;
CREATE TABLE dim_customer AS SELECT customer_id, name AS customer_name, city FROM public.customers;
CREATE TABLE dim_date AS
SELECT d::date AS date_key, to_char(d, 'YYYY-MM') AS month, extract(year FROM d)::int AS year
FROM generate_series('2024-04-01'::date, '2024-06-30'::date, '1 day') AS d;
CREATE TABLE fact_sales AS
SELECT oi.item_id, o.order_date AS date_key, o.customer_id, oi.product_id,
       oi.quantity, oi.quantity * p.price AS amount
FROM public.order_items oi
JOIN public.orders o USING (order_id)
JOIN public.products p USING (product_id)
WHERE o.status <> 'cancelled';

SELECT d.month, pr.category, c.city, sum(f.amount) AS revenue
FROM fact_sales f
JOIN dim_date d USING (date_key)
JOIN dim_product pr USING (product_id)
JOIN dim_customer c USING (customer_id)
GROUP BY d.month, pr.category, c.city
ORDER BY 1, 2, 3;
```

```output
SELECT 5
SELECT 5
SELECT 91
SELECT 10
  month  |  category   |   city   | revenue
---------+-------------+----------+---------
 2024-04 | Electronics | New York | 1050.00
 2024-04 | Furniture   | Chicago  |  600.00
 2024-04 | Stationery  | New York |   50.00
 2024-05 | Electronics | Chicago  |  100.00
 2024-05 | Electronics | New York | 1000.00
 2024-05 | Stationery  | Chicago  |   25.00
 2024-06 | Furniture   | Boston   |  150.00
 2024-06 | Stationery  | New York |  100.00
(8 rows)
```

Each analytical question is "fact joined to some dimensions, grouped by dimension attributes". Note that `amount` stores the price at the time of sale in the fact table, a deliberate denormalization.

**Common mistake:** denormalizing "just in case" before measuring. You pay the write-consistency cost for a benefit nobody needed.

**Your turn:** total revenue per product category from `fact_sales`.

<details>
<summary>Answer</summary>

```sql
SELECT pr.category, sum(f.amount) AS revenue
FROM fact_sales f JOIN dim_product pr USING (product_id)
GROUP BY pr.category ORDER BY pr.category;
```

```output
  category   | revenue
-------------+---------
 Electronics | 2150.00
 Furniture   |  750.00
 Stationery  |  175.00
(3 rows)
```

</details>

## 10. Hierarchical data (Advanced)

### 10.1 Analogy: a family tree or a folder structure

Trees (categories, org charts, comment threads, folders) do not fit naturally into flat tables. Four common patterns:

| Pattern | Stores | Read subtree | Move subtree | Integrity |
|---------|--------|--------------|--------------|-----------|
| Adjacency list | `parent_id` per row | Recursive CTE | Cheap (one row) | Strong (FK) |
| Materialized path | Path string per row | `LIKE 'path%'` | Rewrite descendants | Weak |
| Closure table | All ancestor/descendant pairs | Simple join | Rewrite pairs | Strong (FKs) |
| `ltree` | Native path type with operators and GiST index | `<@` operator | Rewrite descendants | Weak |

### 10.2 Adjacency list

The simplest design is what `employees.manager_id` already does. Each row points at its parent. Reading a whole tree needs a recursive CTE (section 05):

```sql
CREATE TABLE category (
    category_id INT PRIMARY KEY,
    name        TEXT NOT NULL,
    parent_id   INT REFERENCES category (category_id)
);
INSERT INTO category VALUES
(1,'Electronics',NULL), (2,'Computers',1), (3,'Laptops',2), (4,'Phones',1), (5,'Furniture',NULL);

WITH RECURSIVE tree AS (
    SELECT category_id, name, parent_id, 0 AS depth, name::text AS path
    FROM category WHERE parent_id IS NULL
    UNION ALL
    SELECT c.category_id, c.name, c.parent_id, t.depth + 1, t.path || ' > ' || c.name
    FROM category c JOIN tree t ON c.parent_id = t.category_id
)
SELECT category_id, repeat('  ', depth) || name AS indented, path
FROM tree ORDER BY path;
```

```output
CREATE TABLE
INSERT 0 5
 category_id |  indented   |               path
-------------+-------------+-----------------------------------
           1 | Electronics | Electronics
           2 |   Computers | Electronics > Computers
           3 |     Laptops | Electronics > Computers > Laptops
           4 |   Phones    | Electronics > Phones
           5 | Furniture   | Furniture
(5 rows)
```

Strengths: trivial writes, a foreign key guarantees the parent exists. Weakness: subtree queries need recursion.

### 10.3 Closure table

Store every ancestor-descendant pair (including each node paired with itself at depth 0). Subtree and ancestor queries become plain joins. Build it once from the adjacency list:

```sql
CREATE TABLE category_closure (
    ancestor   INT NOT NULL REFERENCES category (category_id),
    descendant INT NOT NULL REFERENCES category (category_id),
    depth      INT NOT NULL,
    PRIMARY KEY (ancestor, descendant)
);
INSERT INTO category_closure
WITH RECURSIVE r AS (
    SELECT category_id AS ancestor, category_id AS descendant, 0 AS depth FROM category
    UNION ALL
    SELECT r.ancestor, c.category_id, r.depth + 1
    FROM r JOIN category c ON c.parent_id = r.descendant
)
SELECT * FROM r;

-- all descendants of Electronics
SELECT d.name FROM category_closure cc
JOIN category d ON d.category_id = cc.descendant
WHERE cc.ancestor = 1 AND cc.depth > 0 ORDER BY d.name;

-- breadcrumb: ancestors of Laptops, nearest first
SELECT a.name FROM category_closure cc
JOIN category a ON a.category_id = cc.ancestor
WHERE cc.descendant = 3 AND cc.depth > 0 ORDER BY cc.depth;
```

```output
CREATE TABLE
INSERT 0 9
   name
-----------
 Computers
 Laptops
 Phones
(3 rows)

    name
-------------
 Computers
 Electronics
(2 rows)
```

Adding a leaf copies the parent's ancestors, one row each, plus the self row:

```sql
INSERT INTO category VALUES (6,'Tablets',4);
INSERT INTO category_closure
SELECT ancestor, 6, depth + 1 FROM category_closure WHERE descendant = 4
UNION ALL SELECT 6, 6, 0;
SELECT count(*) AS closure_rows FROM category_closure;
```

```output
INSERT 0 1
INSERT 0 3
 closure_rows
--------------
           12
(1 row)
```

The cost is storage: roughly nodes times average depth rows.

### 10.4 Materialized path and ltree

A materialized path stores the route from the root in the row itself:

```sql
CREATE TABLE category_path AS
WITH RECURSIVE t AS (
    SELECT category_id, name, '/' || category_id || '/' AS path
    FROM category WHERE parent_id IS NULL
    UNION ALL
    SELECT c.category_id, c.name, t.path || c.category_id || '/'
    FROM category c JOIN t ON c.parent_id = t.category_id
)
SELECT * FROM t;
SELECT name, path FROM category_path WHERE path LIKE '/1/%' ORDER BY path;
```

```output
SELECT 6
    name     |  path
-------------+---------
 Electronics | /1/
 Computers   | /1/2/
 Laptops     | /1/2/3/
 Phones      | /1/4/
 Tablets     | /1/4/6/
(5 rows)
```

The `ltree` extension (bundled with PostgreSQL contrib) gives paths a real type, operators and GiST/B-tree indexes:

```sql
CREATE EXTENSION IF NOT EXISTS ltree;
CREATE TABLE category_lt (name TEXT, path ltree);
INSERT INTO category_lt VALUES
('Electronics','electronics'), ('Computers','electronics.computers'),
('Laptops','electronics.computers.laptops'), ('Phones','electronics.phones'),
('Furniture','furniture');
CREATE INDEX ON category_lt USING gist (path);
SELECT name, path, nlevel(path) AS depth
FROM category_lt WHERE path <@ 'electronics' ORDER BY path;
```

```output
CREATE EXTENSION
CREATE TABLE
INSERT 0 5
CREATE INDEX
    name     |             path              | depth
-------------+-------------------------------+-------
 Electronics | electronics                   |     1
 Computers   | electronics.computers         |     2
 Laptops     | electronics.computers.laptops |     3
 Phones      | electronics.phones            |     2
(4 rows)
```

How to choose: adjacency list when the tree is small or mostly written; closure table when you need fast, constrained subtree queries and can afford the extra rows; `ltree` or materialized path when reads dominate and moves are rare.

**Common mistake:** a path without a delimiter, so `LIKE '1%'` also matches `/10/`. Anchor paths with delimiters on both sides, as above. Also, an adjacency list can contain cycles; guard recursive CTEs (section 05).

**Your turn:** use the closure table to list the ancestors of Tablets, nearest first.

<details>
<summary>Answer</summary>

```sql
SELECT a.name FROM category_closure cc
JOIN category a ON a.category_id = cc.ancestor
WHERE cc.descendant = 6 AND cc.depth > 0 ORDER BY cc.depth;
```

```output
    name
-------------
 Phones
 Electronics
(2 rows)
```

</details>

## 11. Soft deletes, audit history and slowly changing dimensions (Advanced)

### 11.1 Soft deletes

Analogy: a recycle bin. Instead of destroying a row, mark it deleted with a timestamp so it can be restored and history survives.

The catch is uniqueness: a deleted customer must not block a new customer from reusing the e-mail. A **partial unique index** enforces uniqueness only among live rows:

```sql
CREATE TABLE customer_sd (
    customer_id INT PRIMARY KEY,
    email       TEXT NOT NULL,
    deleted_at  TIMESTAMPTZ
);
CREATE UNIQUE INDEX customer_sd_email_live ON customer_sd (email) WHERE deleted_at IS NULL;

INSERT INTO customer_sd VALUES (1, 'ann@example.com', NULL);
UPDATE customer_sd SET deleted_at = now() WHERE customer_id = 1;
INSERT INTO customer_sd VALUES (2, 'ann@example.com', NULL);
INSERT INTO customer_sd VALUES (3, 'ann@example.com', NULL);
CREATE VIEW customer_live AS
SELECT customer_id, email FROM customer_sd WHERE deleted_at IS NULL;
SELECT * FROM customer_live;
```

```output
CREATE TABLE
CREATE INDEX
INSERT 0 1
UPDATE 1
INSERT 0 1
ERROR:  duplicate key value violates unique constraint "customer_sd_email_live"
DETAIL:  Key (email)=(ann@example.com) already exists.
CREATE VIEW
 customer_id |      email
-------------+-----------------
           2 | ann@example.com
(1 row)
```

Customer 1 was deleted, so customer 2 could reuse the address; customer 3 collided with live customer 2. The view hides deleted rows so application code cannot forget `WHERE deleted_at IS NULL`. Downsides: every query must filter, indexes grow, and personal data stays (a problem for privacy laws; archive or purge on a schedule).

### 11.2 Audit history

Analogy: a bank statement. You see not only the balance but every change that produced it. The simplest approach is an append-only audit table written at the same time as the change. Here a single data-modifying CTE captures the old and new price in one atomic statement:

```sql
CREATE TABLE price_audit (
    audit_id   BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    product_id INT NOT NULL,
    old_price  NUMERIC(10,2),
    new_price  NUMERIC(10,2) NOT NULL,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE TABLE price_demo AS SELECT product_id, price FROM public.products;
ALTER TABLE price_demo ADD PRIMARY KEY (product_id);

WITH old AS (SELECT product_id, price FROM price_demo WHERE product_id = 2),
     upd AS (
        UPDATE price_demo p SET price = 30
        FROM old WHERE p.product_id = old.product_id
        RETURNING p.product_id, old.price AS old_price, p.price AS new_price)
INSERT INTO price_audit (product_id, old_price, new_price)
SELECT * FROM upd;
SELECT product_id, old_price, new_price FROM price_audit;
```

```output
CREATE TABLE
SELECT 5
ALTER TABLE
INSERT 0 1
 product_id | old_price | new_price
------------+-----------+-----------
          2 |     25.00 |     30.00
(1 row)
```

In production the same record is usually written by a trigger (section 10) so no application path can skip it.

### 11.3 Slowly changing dimensions (SCD)

Dimension attributes change slowly (a customer moves city). How should reports treat old facts?

| Type | Behaviour | Keeps history? |
|------|-----------|----------------|
| SCD 1 | Overwrite the value | No |
| SCD 2 | Insert a new row with validity dates | Yes, full |
| SCD 3 | Keep a "previous value" column | One step back |

SCD 2 gives each version its own surrogate key and a validity range, so a fact joins to the version that was true at the time:

```sql
CREATE TABLE dim_customer_scd (
    customer_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id INT  NOT NULL,
    city        TEXT NOT NULL,
    valid_from  DATE NOT NULL,
    valid_to    DATE NOT NULL DEFAULT '9999-12-31',
    is_current  BOOLEAN NOT NULL DEFAULT true
);
INSERT INTO dim_customer_scd (customer_id, city, valid_from) VALUES (1, 'New York', '2024-01-05');

BEGIN;
UPDATE dim_customer_scd SET valid_to = '2024-07-01', is_current = false
WHERE customer_id = 1 AND is_current;
INSERT INTO dim_customer_scd (customer_id, city, valid_from) VALUES (1, 'Boston', '2024-07-01');
COMMIT;

SELECT customer_sk, city, valid_from, valid_to, is_current
FROM dim_customer_scd ORDER BY customer_sk;

-- where did customer 1 live on 1 May 2024?
SELECT city FROM dim_customer_scd
WHERE customer_id = 1
  AND DATE '2024-05-01' >= valid_from AND DATE '2024-05-01' < valid_to;
```

```output
CREATE TABLE
INSERT 0 1
BEGIN
UPDATE 1
INSERT 0 1
COMMIT
 customer_sk |   city   | valid_from |  valid_to  | is_current
-------------+----------+------------+------------+------------
           1 | New York | 2024-01-05 | 2024-07-01 | f
           2 | Boston   | 2024-07-01 | 9999-12-31 | t
(2 rows)

   city
----------
 New York
(1 row)
```

Use a half-open range (`>= valid_from AND < valid_to`) so a day belongs to exactly one version. PostgreSQL range types with an exclusion constraint can forbid overlapping versions (section 11).

**Common mistake:** soft-deleting without thinking about unique constraints and foreign keys; restored rows can collide with newer live rows.

**Your turn:** restore customer 1 (set `deleted_at` to `NULL`). What happens and why?

<details>
<summary>Answer</summary>

```sql
UPDATE customer_sd SET deleted_at = NULL WHERE customer_id = 1;
```

```output
ERROR:  duplicate key value violates unique constraint "customer_sd_email_live"
DETAIL:  Key (email)=(ann@example.com) already exists.
```

Customer 2 now owns the live address, so restoring customer 1 would create two live rows with the same e-mail. The partial index protects the invariant; the application must resolve the conflict.

</details>

## 12. Multi-tenancy (Advanced)

### 12.1 Analogy: an apartment building versus separate houses

A SaaS application serves many customers (tenants). Do they share one set of tables (an apartment building where a column says which flat a row belongs to), or does each get their own tables (separate houses)?

| Approach | Isolation | Operations | Scales to |
|----------|-----------|------------|-----------|
| Tenant column (`tenant_id` on every table) | Logical; one missed `WHERE` leaks data | One schema to migrate and monitor | Thousands to millions of tenants |
| Schema per tenant | Stronger; separate namespaces and privileges | Migrations run N times; catalog bloat | Tens to low thousands |
| Database per tenant | Strongest; independent backup and restore | Heaviest; connection overhead | A few large tenants |

### 12.2 Tenant column with composite foreign keys

Put `tenant_id` first in primary keys and **include it in foreign keys** so a row can never reference another tenant's row:

```sql
CREATE TABLE tenant (tenant_id INT PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE project (
    tenant_id  INT NOT NULL REFERENCES tenant,
    project_id INT NOT NULL,
    name       TEXT NOT NULL,
    PRIMARY KEY (tenant_id, project_id)
);
CREATE TABLE task (
    tenant_id  INT NOT NULL,
    task_id    INT NOT NULL,
    project_id INT NOT NULL,
    title      TEXT NOT NULL,
    PRIMARY KEY (tenant_id, task_id),
    FOREIGN KEY (tenant_id, project_id) REFERENCES project (tenant_id, project_id)
);
INSERT INTO tenant VALUES (1,'Acme'), (2,'Globex');
INSERT INTO project VALUES (1,1,'Website'), (2,1,'Billing');
INSERT INTO task VALUES (1,1,1,'Design homepage');
INSERT INTO task VALUES (1,2,2,'Cross-tenant link');
```

```output
CREATE TABLE
CREATE TABLE
CREATE TABLE
INSERT 0 2
INSERT 0 2
INSERT 0 1
ERROR:  insert or update on table "task" violates foreign key constraint "task_tenant_id_project_id_fkey"
DETAIL:  Key (tenant_id, project_id)=(1, 2) is not present in table "project".
```

Tenant 1 tried to attach a task to project 2, which belongs to Globex (tenant 2): the database refuses. For defence in depth, add **row-level security** policies keyed on `tenant_id` (see section 12) and make every index start with `tenant_id`.

### 12.3 Schema per tenant

Each tenant gets a schema containing the same tables, selected with `search_path`:

```sql
CREATE SCHEMA tenant_acme;
CREATE TABLE tenant_acme.invoice (invoice_id INT PRIMARY KEY, total NUMERIC(10,2));
SET search_path = tenant_acme;
SHOW search_path;
```

```output
CREATE SCHEMA
CREATE TABLE
SET
 search_path
-------------
 tenant_acme
(1 row)
```

The application sets the path per connection or request. The trade-off is operational: every migration must be applied to every schema, and thousands of schemas bloat the catalog.

**Common mistake:** relying only on application `WHERE tenant_id = ...` filters. One forgotten filter is a data breach. Combine composite keys, row-level security and tests.

**Your turn:** insert a task for tenant 2 in its own project 1.

<details>
<summary>Answer</summary>

```sql
SET search_path = design, public;
INSERT INTO task VALUES (2, 1, 1, 'Invoice run');
```

```output
SET
INSERT 0 1
```

The pair `(2, 1)` exists in `project`, so the composite foreign key accepts the row.

</details>

## 13. Solving this section's programming problems

### 1. Normalize a Flat Order Sheet Into Third Normal Form

**Hints.**
- Chapter 5 already designed the four target tables; create them in the `norm` schema first (`SET search_path = norm, design, public;`).
- Fill the parent tables first (`customers`, `products`), then `orders`, then `order_lines`, so foreign keys always find their parent.
- Generate surrogate ids with `row_number() OVER (ORDER BY ...)` over the distinct entities.
- Join back to the sheet on the natural attributes (name) to translate names into ids.

**Edge cases.** Two customers called Ann in different cities would be distinct customers here because we group by name and city. A product whose price differs between rows would produce two products; real migrations must clean such conflicts first. Also order matters: loading `orders` before `customers` violates the foreign key.

<details>
<summary>Reference solution</summary>

```sql
SET search_path = norm, design, public;

INSERT INTO customers
SELECT row_number() OVER (ORDER BY min(order_id)), customer_name, customer_city
FROM order_sheet GROUP BY customer_name, customer_city;

INSERT INTO products
SELECT row_number() OVER (ORDER BY min(order_id), product_name), product_name, product_price
FROM order_sheet GROUP BY product_name, product_price;

INSERT INTO orders
SELECT DISTINCT s.order_id, c.customer_id
FROM order_sheet s JOIN customers c ON c.name = s.customer_name AND c.city = s.customer_city;

INSERT INTO order_lines
SELECT s.order_id, p.product_id, s.quantity
FROM order_sheet s JOIN products p ON p.name = s.product_name;

SELECT * FROM customers ORDER BY customer_id;
SELECT * FROM products ORDER BY product_id;
SELECT * FROM orders ORDER BY order_id;
SELECT * FROM order_lines ORDER BY order_id, product_id;
```

```output
SET
INSERT 0 2
INSERT 0 2
INSERT 0 2
INSERT 0 3
 customer_id | name |   city
-------------+------+----------
           1 | Ann  | New York
           2 | Ben  | Chicago
(2 rows)

 product_id |  name  |  price
------------+--------+---------
          1 | Laptop | 1000.00
          2 | Mouse  |   25.00
(2 rows)

 order_id | customer_id
----------+-------------
        1 |           1
        2 |           2
(2 rows)

 order_id | product_id | quantity
----------+------------+----------
        1 |          1 |        1
        1 |          2 |        2
        2 |          2 |        1
(3 rows)
```

The four tables match the README's expected output. A join rebuilds the original sheet, proving nothing was lost:

```sql
SELECT o.order_id, c.name AS customer_name, c.city AS customer_city,
       p.name AS product_name, p.price AS product_price, l.quantity
FROM order_lines l
JOIN orders o USING (order_id)
JOIN customers c USING (customer_id)
JOIN products p USING (product_id)
ORDER BY o.order_id, p.product_id;
```

```output
 order_id | customer_name | customer_city | product_name | product_price | quantity
----------+---------------+---------------+--------------+---------------+----------
        1 | Ann           | New York      | Laptop       |       1000.00 |        1
        1 | Ann           | New York      | Mouse        |         25.00 |        2
        2 | Ben           | Chicago       | Mouse        |         25.00 |        1
(3 rows)
```

</details>

### 2. Model Students and Courses and Prevent Duplicate Enrollments

**Hints.**
- Many-to-many means a junction table with two foreign keys.
- A composite `PRIMARY KEY (student_id, course_id)` makes a pairing unique.
- The constraint name `enrollments_pkey` is generated by PostgreSQL from the table name.

**Edge cases.** The README table is named `enrollments`; chapter 7 already used that name, so this solution uses scratch names to stay runnable (`students2`, `courses2`, `enrollments2`), and the generated constraint name follows the table (`enrollments2_pkey`). With the exact README names you get `enrollments_pkey`, as shown in chapter 7. Without a composite key the second insert would silently succeed.

<details>
<summary>Reference solution</summary>

```sql
CREATE TABLE students2 (student_id INT PRIMARY KEY, name TEXT);
CREATE TABLE courses2  (course_id INT PRIMARY KEY, title TEXT);
CREATE TABLE enrollments2 (
    student_id INT REFERENCES students2,
    course_id  INT REFERENCES courses2,
    PRIMARY KEY (student_id, course_id)
);
INSERT INTO students2 VALUES (1, 'Ann');
INSERT INTO courses2  VALUES (10, 'DB');
INSERT INTO enrollments2 VALUES (1, 10);
INSERT INTO enrollments2 VALUES (1, 10);
```

```output
CREATE TABLE
CREATE TABLE
CREATE TABLE
INSERT 0 1
INSERT 0 1
INSERT 0 1
ERROR:  duplicate key value violates unique constraint "enrollments2_pkey"
DETAIL:  Key (student_id, course_id)=(1, 10) already exists.
```

The third `INSERT 0 1` is the first enrollment (the two before it add the student and the course) and the fourth statement fails with the duplicate-key error, as the README expects.

</details>

### 3. Identify the Normal Form Violation in a Composite-Key Table

**Hints.**
- List the dependencies: which columns are determined by the whole key and which by only part of it?
- `student_name` is determined by `student_id` alone.
- A dependency on part of a composite key is a partial dependency: 2NF.

**Edge cases.** `grade` depends on both columns (the whole key), so it stays. The table is in 1NF (atomic values, key defined) so the violation is exactly 2NF.

<details>
<summary>Reference solution</summary>

- Violated form: **2NF**. `student_name` depends only on `student_id`, a part of the key `(student_id, course_id)`. Evidence: updating one copy leaves the other stale.
- Fix: move the name to `students` and keep grades keyed by the pair.

```sql
CREATE TABLE grades (
    student_id INT, course_id INT, student_name TEXT, grade TEXT,
    PRIMARY KEY (student_id, course_id)
);
INSERT INTO grades VALUES (1,10,'Ann','A'), (1,11,'Ann','B');
UPDATE grades SET student_name = 'Anne' WHERE student_id = 1 AND course_id = 10;
SELECT * FROM grades ORDER BY course_id;

CREATE TABLE grades_students (student_id INT PRIMARY KEY, student_name TEXT NOT NULL);
CREATE TABLE grades_fixed (
    student_id INT REFERENCES grades_students,
    course_id  INT,
    grade      TEXT NOT NULL,
    PRIMARY KEY (student_id, course_id)
);
```

```output
CREATE TABLE
INSERT 0 2
UPDATE 1
 student_id | course_id | student_name | grade
------------+-----------+--------------+-------
          1 |        10 | Anne         | A
          1 |        11 | Ann          | B
(2 rows)

CREATE TABLE
CREATE TABLE
```

The `SELECT` demonstrates the update anomaly: the student is now called both Anne and Ann. After the fix, the name is stored once.

</details>

### 4. Prevent an Employee From Being Their Own Manager

**Hints.**
- `ALTER TABLE ... ADD CONSTRAINT no_self_manager CHECK (manager_id <> emp_id)`.
- Wrap everything in `BEGIN; ... ROLLBACK;` so the shared table is left untouched (DDL is transactional in PostgreSQL).

**Edge cases.** For top-level managers `manager_id` is `NULL`. `NULL <> emp_id` evaluates to `NULL`, and a `CHECK` passes when its result is `NULL`, so existing rows (Alice, Eve, ...) are accepted. Only a row where the comparison is definitely false is rejected.

<details>
<summary>Reference solution</summary>

```sql
BEGIN;
ALTER TABLE public.employees
    ADD CONSTRAINT no_self_manager CHECK (manager_id <> emp_id);
UPDATE public.employees SET manager_id = 1 WHERE emp_id = 1;
ROLLBACK;
```

```output
BEGIN
ALTER TABLE
ERROR:  new row for relation "employees" violates check constraint "no_self_manager"
DETAIL:  Failing row contains (1, Alice, 1, 1, 150000.00, 2018-01-15).
ROLLBACK
```

The error line matches the README. After the rollback the constraint no longer exists:

```sql
SELECT conname FROM pg_constraint WHERE conname = 'no_self_manager';
```

```output
 conname
---------
(0 rows)
```

</details>

### Practice tasks

- **Library schema.** Entities: `authors`, `books`, `members`, `loans`. `books` to `authors` is many-to-many (junction `book_authors`); `loans(loan_id, book_copy_id, member_id, loaned_on, returned_on)` is a one-to-many from both members and copies. Add `CHECK (returned_on >= loaned_on)` and a partial unique index on `(book_copy_id) WHERE returned_on IS NULL` so a copy cannot be on loan twice.
- **Category tree with a closure table.** Chapter 10.3 builds it; practise moving a subtree (delete the old ancestor pairs for the subtree, then insert pairs for the new ancestors).
- **Star schema from the shared dataset.** Chapter 9.2 builds one; add a `dim_employee` and a department dimension, or extend `dim_date` with weekday and quarter.

## 14. Interview Q&A

### Easy

**1. What is normalization and why do it?**
Organising tables so each fact is stored once, by splitting tables along functional dependencies. It prevents update, insert and delete anomalies and saves space. The cost is more joins. *Probe:* "Give an example of an anomaly." (Use the flat order sheet: changing a price in one of two rows.)

**2. What are 1NF, 2NF and 3NF?**
1NF: atomic values, no repeating groups. 2NF: 1NF plus no partial dependency of a non-key column on part of a composite key. 3NF: 2NF plus no transitive dependency (non-key depends on non-key). Mnemonic: "the key, the whole key, and nothing but the key". *Probe:* hand you a table and ask which form it violates (problem 3).

**3. What is the difference between a primary key, candidate key and foreign key?**
A candidate key is any minimal set of columns that uniquely identifies a row. The primary key is the one chosen candidate: unique and `NOT NULL`, one per table. A foreign key is a column set that references a primary or unique key in another table to guarantee referential integrity. *Probe:* "Can a table have several candidate keys? Can a foreign key be `NULL`?" (Yes to both; a `NULL` foreign key means "no parent".)

**4. What are one-to-one, one-to-many and many-to-many relationships?**
One-to-one: each row matches at most one row on the other side (PK that is also FK). One-to-many: FK on the many side. Many-to-many: junction table with two FKs and a composite PK. *Probe:* "Where do the attributes of the relationship go?" (On the junction table.)

### Medium

**1. What is BCNF and how does it differ from 3NF?**
BCNF requires that for every non-trivial functional dependency `X -> Y`, `X` is a super key. 3NF additionally tolerates `Y` being a prime attribute. They differ only with overlapping candidate keys. BCNF may lose dependency preservation. *Probe:* the teacher/course/student example in chapter 6.

**2. What are update, insert and delete anomalies?**
Update: a repeated fact changed in only some rows. Insert: a fact cannot be stored without an unrelated fact. Delete: removing one fact removes another that shared its row. All three disappear after normalization.

**3. What is a surrogate key vs a natural key? Compare trade-offs.**
Natural: real-world data that identifies the row; self-describing but may change, be wide or not truly unique. Surrogate: generated, meaningless, small and stable but needs a `UNIQUE` constraint on the natural identity and hides meaning behind joins. A good default is a surrogate PK plus a natural `UNIQUE` key. *Probe:* "What if the natural key changes?" (`ON UPDATE CASCADE` cost versus never changing a surrogate.)

**4. How do you model a many-to-many relationship?**
A junction table whose primary key is the pair of foreign keys, with relationship attributes (date, quantity, role) as extra columns. Add foreign keys with the delete behaviour you want. *Probe:* "Should the junction table get its own surrogate id?" (Only if other tables reference individual pairings; otherwise the composite key suffices.)

**5. When is denormalization justified?**
When measured read performance requires it, reads vastly outnumber writes, the duplicated data is historical (price at order time) or analytical, and you can keep the copy consistent (trigger, generated column, materialized view). Normalize first, then denormalize with evidence. *Probe:* "How would you keep a stored order total correct?"

### Hard

**1. How would you model hierarchical data (adjacency list, materialized path, closure table, `ltree`)?**
Adjacency list: `parent_id` self-FK, trivial writes, recursive CTE for subtrees. Materialized path: path string per row, fast subtree reads with `LIKE`, costly moves, no integrity. Closure table: all ancestor/descendant pairs, plain-join queries and real FKs, extra storage. `ltree`: native path type with `<@`, `@>` and index support. Pick by read/write ratio and need for integrity (chapter 10). *Probe:* "How do you move a subtree in each?"

**2. How would you model soft deletes, audit history and slowly changing dimensions?**
Soft delete: `deleted_at` column, a view of live rows and partial unique indexes on live rows. Audit: append-only history table written by trigger or a data-modifying CTE. SCD: type 1 overwrite, type 2 new row with `valid_from`/`valid_to` and a surrogate key, type 3 previous-value column. *Probe:* "What breaks unique constraints under soft delete?"

**3. How do you choose between `UUID` and `BIGINT` identity keys?**
`BIGINT` identity: 8 bytes, sequential inserts, readable, ideal for a single database. `UUID`: 16 bytes, generated anywhere without coordination, opaque and mergeable, but random v4 values fragment B-tree indexes; prefer time-ordered UUIDs if you need them. *Probe:* "Why does a UUID key make every foreign key and index larger?"

**4. How do you design for multi-tenancy (schema per tenant vs tenant column)?**
Tenant column: one schema, `tenant_id` leading every key and included in composite FKs, plus row-level security; scales to many tenants. Schema per tenant: stronger isolation and per-tenant restore but migrations multiply and the catalog grows. Database per tenant for the largest or most regulated tenants. *Probe:* "How do you stop a missing `WHERE tenant_id` from leaking data?" (Row-level security and composite FKs.)

**5. What is a star schema and how does it differ from a normalized OLTP schema?**
A fact table of measurements surrounded by denormalized dimension tables, optimised for aggregation with few joins. OLTP schemas are 3NF, optimised for many small concurrent writes and consistency. Star schemas accept redundancy and often keep history with SCD 2. *Probe:* "What is the grain of your fact table?" (Always state it: one row per order line here.)

## 15. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Concept | One-liner |
|---------|-----------|
| 1NF | Atomic values, no repeating groups |
| 2NF | No non-key column depends on part of a composite key |
| 3NF | No non-key column depends on another non-key column |
| BCNF | Every determinant is a super key |
| One-to-many | FK on the many side |
| Many-to-many | Junction table, composite PK, two FKs |
| One-to-one | PK that is also FK (or FK + `UNIQUE`) |
| Surrogate key | `BIGINT GENERATED ALWAYS AS IDENTITY` plus `UNIQUE` on the natural key |
| Soft delete | `deleted_at` + partial unique index + view |
| SCD 2 | New row, `valid_from`, `valid_to`, surrogate key |
| Tree | Adjacency list, path, closure table or `ltree` |
| Tenant isolation | `tenant_id` in keys and FKs plus row-level security |

**Common mistakes**

- Storing lists in a column (`'Laptop, Mouse'`) instead of rows.
- Normalizing to the extreme without regard to the queries, or denormalizing before measuring.
- Forgetting `UNIQUE` on natural identifiers when using surrogate keys.
- Junction tables without a unique pair.
- Missing foreign keys "for performance" (you lose integrity and still need the index).
- `INT` identity columns on tables that may outgrow 2.1 billion rows.
- Path columns without delimiters.
- Relying on application filters alone for tenant isolation.

**Further reading**

- [Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [Identity columns](https://www.postgresql.org/docs/current/ddl-identity-columns.html)
- [Schemas](https://www.postgresql.org/docs/current/ddl-schemas.html)
- [Partial indexes](https://www.postgresql.org/docs/current/indexes-partial.html)
- [WITH queries (recursive CTEs)](https://www.postgresql.org/docs/current/queries-with.html)
- [ltree](https://www.postgresql.org/docs/current/ltree.html)
- [Row security policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

Next: [14 - Advanced Query Patterns](../14-advanced-query-patterns/tutorial.md)
