-- 1. Verify the Sample Database Loaded Correctly by Counting Rows in Every Table
-- Difficulty: Easy
--
-- Question After loading schema.sql, write one query that returns the table name and the number of rows for departments, employees, customers, products, orders, order_items and payments.
--
-- Order the result by table name.
--
-- Tables used: all shared tables
--
-- Input: the loaded dataset
--
-- Expected output
--
-- table_name	row_count
-- customers	5
-- departments	4
-- employees	10
-- order_items	11
-- orders	8
-- payments	7
-- products	5

select 'department' as table_name, count(*) as row_count
from departments

union all

select 'customers' as table_name, count(*) as row_count
from customers

union all

select 'employees' as table_name, count(*) as row_count
from employees

-- 2. List the Names and Column Counts of All Tables in the Public Schema
-- Difficulty: Easy
--
-- Question Using information_schema.columns, return each table in the public schema together with how many columns it has.
--
-- Order by table name.
--
-- Tables used: information_schema.columns
--
-- Input: the loaded dataset
--
-- Expected output
--
-- table_name	column_count
-- customers	5
-- departments	2
-- employees	6
-- order_items	4
-- orders	4
-- payments	4
-- products	4

select 'employees' as table_name, count(*) from information_schema.columns 
where table_name = 'employees'

union all

select 'customers' as table_name, count(*) from information_schema.columns 
where table_name = 'customers'