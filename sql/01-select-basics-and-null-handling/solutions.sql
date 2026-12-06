-- 1. List the Distinct Cities Where Customers Live in Alphabetical Order
-- Difficulty: Easy

-- Question Return each city that appears in the customers table exactly once, even when several customers live there.

-- Sort the cities alphabetically.

-- Tables used: customers

-- Input: the five customers; New York appears twice and Chicago appears twice.

-- Expected output

-- city
-- Boston
-- Chicago
-- New York

select distinct(city)
from customers
order by city

-- 2. Find Employees Who Are Not Assigned to Any Department
-- Difficulty: Easy

-- Question Return the emp_id and name of every employee whose dept_id is NULL.

-- Order the result by emp_id.

-- Tables used: employees

-- Input: ten employees; only Judy has no department.

-- Expected output

-- emp_id	name
-- 10	Judy

select emp_id, name
from employees
where dept_id IS null

-- 3. Show Each Customer's Email, Replacing Missing Emails With the Text 'unknown'
-- Difficulty: Easy

-- Question Return name and an email column for every customer.

-- If a customer's email is NULL, the email column must contain the text unknown.

-- Order by customer_id.

-- Tables used: customers

-- Input: Cara has no email.

-- Expected output

-- name	email
-- Ann	ann@example.com
-- Ben	ben@example.com
-- Cara	unknown
-- Dan	dan@example.com
-- Eli	eli@example.com

select name, coalesce(email, 'Unknown')
from customers

-- 4. Return the Third and Fourth Most Expensive Products
-- Difficulty: Medium

-- Question Rank products by price from highest to lowest, with product_id as a tie-breaker.

-- Skip the first two products and return the next two using LIMIT and OFFSET.

-- Return product_name and price.

-- Tables used: products

-- Input: prices are 1000, 300, 150, 25 and 5.

-- Expected output

-- product_name	price
-- Chair	150.00
-- Mouse	25.00
select product_name , price 
from public.products 
order by price desc, product_id 
limit 2  offset 2;