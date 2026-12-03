-- Shared practice dataset (PostgreSQL 16+). Load with: \i schema.sql
DROP TABLE IF EXISTS payments, order_items, orders, products, customers, employees, departments CASCADE;

CREATE TABLE departments (
    dept_id   INT PRIMARY KEY,
    dept_name TEXT NOT NULL UNIQUE
);

CREATE TABLE employees (
    emp_id     INT PRIMARY KEY,
    name       TEXT NOT NULL,
    dept_id    INT REFERENCES departments (dept_id),
    manager_id INT REFERENCES employees (emp_id),
    salary     NUMERIC(10, 2) NOT NULL,
    hire_date  DATE NOT NULL
);

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    name        TEXT NOT NULL,
    city        TEXT NOT NULL,
    email       TEXT,
    signup_date DATE NOT NULL
);

CREATE TABLE products (
    product_id   INT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category     TEXT NOT NULL,
    price        NUMERIC(10, 2) NOT NULL
);

CREATE TABLE orders (
    order_id    INT PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers (customer_id),
    order_date  DATE NOT NULL,
    status      TEXT NOT NULL CHECK (status IN ('shipped', 'delivered', 'cancelled'))
);

CREATE TABLE order_items (
    item_id    INT PRIMARY KEY,
    order_id   INT NOT NULL REFERENCES orders (order_id),
    product_id INT NOT NULL REFERENCES products (product_id),
    quantity   INT NOT NULL CHECK (quantity > 0)
);

CREATE TABLE payments (
    payment_id   INT PRIMARY KEY,
    order_id     INT NOT NULL REFERENCES orders (order_id),
    amount       NUMERIC(10, 2) NOT NULL,
    payment_date DATE NOT NULL
);

INSERT INTO departments VALUES
(1, 'Engineering'), (2, 'Sales'), (3, 'HR'), (4, 'Marketing');

INSERT INTO employees VALUES
(1,  'Alice', 1, NULL, 150000, '2018-01-15'),
(2,  'Bob',   1, 1,    120000, '2019-03-01'),
(3,  'Carol', 1, 1,    120000, '2020-06-15'),
(4,  'Dave',  1, 2,     90000, '2021-09-01'),
(5,  'Eve',   2, NULL, 110000, '2017-05-20'),
(6,  'Frank', 2, 5,     80000, '2019-11-11'),
(7,  'Grace', 2, 5,     80000, '2022-02-01'),
(8,  'Heidi', 3, NULL,  70000, '2020-01-10'),
(9,  'Ivan',  3, 8,     60000, '2023-04-04'),
(10, 'Judy',  NULL, NULL, 50000, '2023-08-08');

INSERT INTO customers VALUES
(1, 'Ann',  'New York', 'ann@example.com', '2024-01-05'),
(2, 'Ben',  'Chicago',  'ben@example.com', '2024-01-20'),
(3, 'Cara', 'New York', NULL,              '2024-02-10'),
(4, 'Dan',  'Boston',   'dan@example.com', '2024-03-01'),
(5, 'Eli',  'Chicago',  'eli@example.com', '2024-03-15');

INSERT INTO products VALUES
(1, 'Laptop',   'Electronics', 1000.00),
(2, 'Mouse',    'Electronics',   25.00),
(3, 'Desk',     'Furniture',    300.00),
(4, 'Chair',    'Furniture',    150.00),
(5, 'Notebook', 'Stationery',     5.00);

INSERT INTO orders VALUES
(1, 1, '2024-04-01', 'delivered'),
(2, 1, '2024-04-15', 'delivered'),
(3, 2, '2024-04-10', 'delivered'),
(4, 3, '2024-05-02', 'cancelled'),
(5, 1, '2024-05-20', 'shipped'),
(6, 2, '2024-05-25', 'delivered'),
(7, 4, '2024-06-01', 'delivered'),
(8, 3, '2024-06-10', 'delivered');

INSERT INTO order_items VALUES
(1,  1, 1, 1),
(2,  1, 2, 2),
(3,  2, 5, 10),
(4,  3, 3, 1),
(5,  3, 4, 2),
(6,  4, 2, 1),
(7,  5, 1, 1),
(8,  6, 2, 4),
(9,  6, 5, 5),
(10, 7, 4, 1),
(11, 8, 5, 20);

INSERT INTO payments VALUES
(1, 1, 1050.00, '2024-04-02'),
(2, 2,   50.00, '2024-04-16'),
(3, 3,  600.00, '2024-04-11'),
(4, 5, 1000.00, '2024-05-21'),
(5, 6,  125.00, '2024-05-26'),
(6, 7,  150.00, '2024-06-02'),
(7, 8,  100.00, '2024-06-11');
