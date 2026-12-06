# 03 - Functions, CASE and Type Casting: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who can filter and aggregate, and anyone refreshing conditional logic, dates and casting before an interview.
> **PostgreSQL version:** 16 or newer.
> **Self-contained:** every example runs on the shared dataset; the problem that needs an extra table creates it inline.
> Practice questions for this section live in the [README](README.md); the shared dataset is [schema.sql](../00-setup-and-sample-database/schema.sql).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `sql` block yourself in `psql` and compare your result with the `output` block.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md) and compare with the reference solutions in chapter 12.

## Table of contents

- [0. Setup](#0-setup)
- [1. CASE: if/else inside a query (Beginner)](#1-case-ifelse-inside-a-query-beginner)
- [2. COALESCE, NULLIF and safe division (Beginner)](#2-coalesce-nullif-and-safe-division-beginner)
- [3. String functions and concatenation (Beginner)](#3-string-functions-and-concatenation-beginner)
- [4. Type casting: :: and CAST (Beginner)](#4-type-casting--and-cast-beginner)
- [5. Numeric functions and integer division (Intermediate)](#5-numeric-functions-and-integer-division-intermediate)
- [6. Dates, timestamps and intervals (Intermediate)](#6-dates-timestamps-and-intervals-intermediate)
- [7. date_trunc, EXTRACT and to_char (Intermediate)](#7-date_trunc-extract-and-to_char-intermediate)
- [8. AGE and completed years (Intermediate)](#8-age-and-completed-years-intermediate)
- [9. TIMESTAMPTZ and time zones (Advanced)](#9-timestamptz-and-time-zones-advanced)
- [10. NUMERIC versus floating point (Advanced)](#10-numeric-versus-floating-point-advanced)
- [11. Casts and index usage (Advanced)](#11-casts-and-index-usage-advanced)
- [12. Solving this section's programming problems](#12-solving-this-sections-programming-problems)
- [13. Interview Q&A](#13-interview-qa)
- [14. Cheat sheet, common mistakes and further reading](#14-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

Load the shared dataset as described in [section 00](../00-setup-and-sample-database/tutorial.md): run `schema.sql` against a database and open `psql` on it. Re-running `schema.sql` resets all data and also removes the small `campaigns` table created in chapter 12, so you can start clean at any time.

Examples that can show `NULL` assume `\pset null '(null)'`, which they repeat. Date outputs assume the default `DateStyle` (ISO) and a `UTC` session; chapter 9 sets time zones explicitly.

## 1. CASE: if/else inside a query (Beginner)

### 1.1 Analogy: a sorting hat

`CASE` examines each row and hands back a label based on the first rule that fits, like a sorting hat checking conditions top to bottom. It is an **expression** (it returns a value), not a statement, so it can appear in `SELECT`, `WHERE`, `ORDER BY` and inside aggregates.

**Searched `CASE`** evaluates arbitrary conditions in order:

```sql
SELECT name, salary,
       CASE
           WHEN salary >= 100000 THEN 'High'
           WHEN salary >= 70000  THEN 'Medium'
           ELSE 'Low'
       END AS salary_band
FROM employees
ORDER BY emp_id
LIMIT 5;
```

```output
 name  |  salary   | salary_band
-------+-----------+-------------
 Alice | 150000.00 | High
 Bob   | 120000.00 | High
 Carol | 120000.00 | High
 Dave  |  90000.00 | Medium
 Eve   | 110000.00 | High
(5 rows)
```

Because the first matching `WHEN` wins, order matters: a salary of 150000 satisfies both of the first two conditions but receives `High`.

**Simple `CASE`** compares one expression against several values (equality only):

```sql
SELECT order_id, status,
       CASE status
           WHEN 'delivered' THEN 'done'
           WHEN 'shipped'   THEN 'on the way'
           ELSE 'stopped'
       END AS friendly
FROM orders
ORDER BY order_id
LIMIT 4;
```

```output
 order_id |  status   | friendly
----------+-----------+----------
        1 | delivered | done
        2 | delivered | done
        3 | delivered | done
        4 | cancelled | stopped
(4 rows)
```

Without `ELSE`, unmatched rows yield `NULL`:

```sql
\pset null '(null)'
SELECT name, CASE WHEN salary > 100000 THEN 'big' END AS label
FROM employees WHERE emp_id IN (1, 9);
```

```output
 name  | label
-------+--------
 Alice | big
 Ivan  | (null)
(2 rows)
```

All result branches must share a compatible type (text with text, numbers with numbers).

### 1.2 CASE inside aggregates

A `CASE` inside `sum` or `count` gives conditional totals (the portable cousin of `FILTER` from section 02):

```sql
SELECT sum(CASE WHEN status = 'delivered' THEN 1 ELSE 0 END) AS delivered,
       count(CASE WHEN status = 'cancelled' THEN 1 END)      AS cancelled
FROM orders;
```

```output
 delivered | cancelled
-----------+-----------
         6 |         1
(1 row)
```

`count` ignores `NULL`, so omitting `ELSE` counts only matching rows.

> [!WARNING]
> **Common mistake:** simple `CASE` cannot test `NULL`: `CASE manager_id WHEN NULL THEN ...` never matches because `manager_id = NULL` is never true. Use the searched form with `IS NULL`.

```sql
\pset null '(null)'
SELECT name,
       CASE manager_id WHEN NULL THEN 'wrong' ELSE 'has manager or null' END AS simple_form,
       CASE WHEN manager_id IS NULL THEN 'no manager' ELSE 'has manager' END AS searched_form
FROM employees WHERE emp_id IN (1, 2);
```

```output
 name  |     simple_form     | searched_form
-------+---------------------+---------------
 Alice | has manager or null | no manager
 Bob   | has manager or null | has manager
(2 rows)
```

**Your turn:** label each product `cheap` (under 30), `mid` (30 to 299.99) or `premium` (300 or more), ordered by `product_id`.

<details>
<summary>Answer</summary>

```sql
SELECT product_name,
       CASE WHEN price < 30 THEN 'cheap'
            WHEN price < 300 THEN 'mid'
            ELSE 'premium' END AS tier
FROM products
ORDER BY product_id;
```

</details>

## 2. COALESCE, NULLIF and safe division (Beginner)

### 2.1 COALESCE: fill the blank

Analogy: "use the mobile number, else the home number, else 'none'". `COALESCE(a, b, ...)` returns the first non-`NULL` argument.

```sql
SELECT name, COALESCE(email, 'no email') AS email FROM customers ORDER BY customer_id;
```

```output
 name |      email
------+-----------------
 Ann  | ann@example.com
 Ben  | ben@example.com
 Cara | no email
 Dan  | dan@example.com
 Eli  | eli@example.com
(5 rows)
```

### 2.2 NULLIF: create a blank on purpose

`NULLIF(a, b)` returns `NULL` if `a = b`, else `a`. Because division by `NULL` is `NULL` instead of an error, it is the standard guard against dividing by zero.

```sql
SELECT 10 / 0 AS boom;
```

```output
ERROR:  division by zero
```

```sql
\pset null '(null)'
SELECT 10 / NULLIF(0, 0) AS safe, 10 / NULLIF(5, 0) AS fine;
```

```output
  safe  | fine
--------+------
 (null) |    2
(1 row)
```

You can combine both to show a default instead of `NULL`:

```sql
SELECT COALESCE(10 / NULLIF(0, 0), 0) AS safe_default;
```

```output
 safe_default
--------------
            0
(1 row)
```

> [!WARNING]
> **Common mistake:** guarding division with `COALESCE` alone (`COALESCE(10 / 0, 0)`). The error happens while evaluating `10 / 0`, before `COALESCE` can help. Guard the divisor, not the quotient.

**Your turn:** show each product's price divided by its `product_id - 1` (a divisor that is zero for product 1) without errors, rounded to 2 decimals.

<details>
<summary>Answer</summary>

```sql
SELECT product_id, round(price / NULLIF(product_id - 1, 0), 2) AS ratio
FROM products ORDER BY product_id;
```

</details>

## 3. String functions and concatenation (Beginner)

### 3.1 Analogy: text is a ribbon you can cut and glue

Functions let you cut, trim and glue text. The essentials:

| Function | Purpose |
|----------|---------|
| `upper(s)`, `lower(s)`, `initcap(s)` | change case |
| `length(s)` | number of characters |
| `trim(s)` | strip leading and trailing spaces |
| `left(s, n)`, `right(s, n)`, `substring(s FROM i FOR n)` | cut pieces |
| `replace(s, from, to)` | substitute |
| `position(sub IN s)` | where a substring starts (0 if absent) |
| `split_part(s, delim, n)` | n-th piece of a delimited string |

```sql
SELECT upper(name) AS up, length(email) AS len, split_part(email, '@', 2) AS domain,
       left(city, 3) AS city3, replace(email, 'example', 'test') AS swapped
FROM customers WHERE customer_id = 1;
```

```output
 up  | len |   domain    | city3 |   swapped
-----+-----+-------------+-------+--------------
 ANN |  15 | example.com | New   | ann@test.com
(1 row)
```

```sql
SELECT '  padded  ' AS raw, trim('  padded  ') AS trimmed, length(trim('  padded  ')) AS len,
       position('@' IN 'ann@example.com') AS at_pos;
```

```output
    raw     | trimmed | len | at_pos
------------+---------+-----+--------
   padded   | padded  |   6 |      4
(1 row)
```

### 3.2 Concatenation: ||, concat and concat_ws

- `a || b` glues text. If either side is `NULL`, the **result is `NULL`**.
- `concat(a, b, ...)` treats `NULL` as an empty string.
- `concat_ws(sep, a, b, ...)` joins with a separator and **skips** `NULL`s (the separator is not doubled).

```sql
\pset null '(null)'
SELECT name,
       name || ' <' || email || '>'          AS with_pipes,
       concat(name, ' <', email, '>')        AS with_concat,
       concat_ws(' | ', name, email, city)   AS with_ws
FROM customers
WHERE customer_id IN (1, 3)
ORDER BY customer_id;
```

```output
 name |      with_pipes       |      with_concat      |             with_ws
------+-----------------------+-----------------------+----------------------------------
 Ann  | Ann <ann@example.com> | Ann <ann@example.com> | Ann | ann@example.com | New York
 Cara | (null)                | Cara <>               | Cara | New York
(2 rows)
```

> [!WARNING]
> **Common mistake:** building a label with `||` from a nullable column. Cara has no email, so her whole label becomes `NULL`. Use `concat`, `concat_ws` or `COALESCE(email, '')`.

Number-to-text with `||` works because PostgreSQL converts the number automatically: `'Order #' || order_id`.

**Your turn:** build a label like `Ann (New York)` for each customer.

<details>
<summary>Answer</summary>

```sql
SELECT name || ' (' || city || ')' AS label FROM customers ORDER BY customer_id;
```

</details>

## 4. Type casting: :: and CAST (Beginner)

### 4.1 Analogy: converting currencies

A value has a type (`integer`, `text`, `date`, ...). Casting converts it, like exchanging dollars for euros. PostgreSQL offers two spellings of the same thing:

- `CAST(value AS type)`: standard SQL, portable.
- `value::type`: PostgreSQL shorthand, shorter and chainable.

```sql
SELECT CAST('42' AS integer) + 1 AS a,
       '2024-06-01'::date + 30   AS b,
       123.456::numeric(10, 1)   AS c,
       42::text || '!'           AS d,
       3.99::integer             AS e;
```

```output
 a  |     b      |   c   |  d  | e
----+------------+-------+-----+---
 43 | 2024-07-01 | 123.5 | 42! | 4
(1 row)
```

Note that casting a number to `integer` **rounds** (3.99 became 4), it does not truncate.

A cast that cannot work raises an error, which is a feature: bad data is not silently accepted.

```sql
SELECT 'abc'::integer;
```

```output
ERROR:  invalid input syntax for type integer: "abc"
LINE 1: SELECT 'abc'::integer;
               ^
```

```sql
SELECT '2024-13-45'::date;
```

```output
ERROR:  date/time field value out of range: "2024-13-45"
LINE 1: SELECT '2024-13-45'::date;
               ^
HINT:  Perhaps you need a different "datestyle" setting.
```

Typed literals are another spelling: `DATE '2024-06-01'`, `INTERVAL '1 day'`.

### 4.2 Implicit versus explicit casts

PostgreSQL sometimes converts automatically (`1 + 2.5` mixes integer and numeric) but is strict about text: it will not guess that `'5'` should be a number in an expression between columns.

```sql
SELECT '5' + 1;
```

```output
 ?column?
----------
        6
(1 row)
```

```sql
SELECT 1 + 2.5 AS mixed, 1 / 2 AS int_div, 1 / 2.0 AS numeric_div;
```

```output
 mixed | int_div |      numeric_div
-------+---------+------------------------
   3.5 |       0 | 0.50000000000000000000
(1 row)
```

> [!WARNING]
> **Common mistake:** `::` binds tighter than arithmetic operators, so `price * 2::numeric` casts only the 2, not the product. Use parentheses around expressions you want to cast as a whole: `(price * 2)::numeric`.

**Your turn:** cast `'2024-12-25'` to a date and show the weekday number with `EXTRACT(DOW FROM ...)` (0 is Sunday).

<details>
<summary>Answer</summary>

```sql
SELECT EXTRACT(DOW FROM '2024-12-25'::date) AS weekday_number;
```

</details>

## 5. Numeric functions and integer division (Intermediate)

### 5.1 Analogy: a kitchen scale and rounding rules

`round(x, n)` rounds to `n` decimals, `ceil` rounds up, `floor` rounds down, `trunc` chops, `abs` removes the sign, `mod(a, b)` or `a % b` gives the remainder.

```sql
SELECT round(2.456, 2) AS r2, round(2.5) AS r0, ceil(2.1) AS up, floor(2.9) AS down,
       trunc(2.987, 1) AS cut, abs(-7) AS absolute, mod(17, 5) AS remainder;
```

```output
  r2  | r0 | up | down | cut | absolute | remainder
------+----+----+------+-----+----------+-----------
 2.46 |  3 |  3 |    2 | 2.9 |        7 |         2
(1 row)
```

### 5.2 The integer division trap

Dividing two integers gives an integer; the fraction is discarded. Make at least one side `numeric` first:

```sql
SELECT 7 / 2 AS int_div, 7 / 2.0 AS exact, 7::numeric / 2 AS also_exact, 7 % 2 AS remainder;
```

```output
 int_div |       exact        |     also_exact     | remainder
---------+--------------------+--------------------+-----------
       3 | 3.5000000000000000 | 3.5000000000000000 |         1
(1 row)
```

A percentage with integers is a classic bug:

```sql
SELECT 100 * 3 / 8     AS truncated,
       100.0 * 3 / 8   AS right,
       round(100.0 * 3 / 8, 2) AS tidy;
```

```output
 truncated |        right        | tidy
-----------+---------------------+-------
        37 | 37.5000000000000000 | 37.50
(1 row)
```

(`100 * 3 / 8` multiplies first, but `300 / 8` is still integer division, so 37.5 is truncated to 37.)

PostgreSQL's `round` on `numeric` rounds half **away from zero** (2.5 becomes 3); on floating point it follows the machine's rule (2.5 becomes 2, "banker's" style on many platforms).

```sql
SELECT round(2.5::numeric) AS numeric_round, round(2.5::double precision) AS float_round;
```

```output
 numeric_round | float_round
---------------+-------------
             3 |           2
(1 row)
```

> [!WARNING]
> **Common mistake:** `SELECT clicks / views * 100` with integer columns. The division truncates to 0 before multiplying. Write `100.0 * clicks / views`.

**Your turn:** compute each employee's salary share of the payroll as a percentage with one decimal. Hint: a window function is not needed; use a scalar subquery `(SELECT sum(salary) FROM employees)`.

<details>
<summary>Answer</summary>

```sql
SELECT name, round(100.0 * salary / (SELECT sum(salary) FROM employees), 1) AS pct
FROM employees ORDER BY emp_id;
```

</details>

## 6. Dates, timestamps and intervals (Intermediate)

### 6.1 Analogy: a calendar, a wall clock and a world clock

- `DATE`: a calendar day, no time (`2024-06-01`).
- `TIMESTAMP` (without time zone): a wall-clock reading with no zone attached ("it said 09:00 on the office clock").
- `TIMESTAMPTZ`: an exact instant on the world timeline, stored in UTC and displayed in your session's time zone.
- `INTERVAL`: a duration (`3 days`, `2 hours`, `1 month`).

```sql
SELECT current_date AS today_is_a_date,
       pg_typeof(current_date)  AS date_type,
       pg_typeof(now())         AS now_type,
       pg_typeof(localtimestamp) AS local_type;
```

```output
 today_is_a_date | date_type |         now_type         |         local_type
-----------------+-----------+--------------------------+-----------------------------
 2026-12-06      | date      | timestamp with time zone | timestamp without time zone
(1 row)
```

### 6.2 Date arithmetic

- `date + integer` adds days and returns a `date`; `date - date` returns an integer number of days.
- `date + interval` returns a `timestamp`; cast back with `::date` if you need a date.
- `timestamp - timestamp` returns an `interval`.

```sql
SELECT DATE '2024-04-01' + 30                   AS plus_30_days,
       DATE '2024-04-01' + INTERVAL '1 month'   AS plus_1_month,
       (DATE '2024-04-01' + INTERVAL '1 month')::date AS back_to_date,
       DATE '2024-06-01' - DATE '2024-04-01'    AS days_between;
```

```output
 plus_30_days |    plus_1_month     | back_to_date | days_between
--------------+---------------------+--------------+--------------
 2024-05-01   | 2024-05-01 00:00:00 | 2024-05-01   |           61
(1 row)
```

Month arithmetic is calendar-aware (January 31 plus one month gives the last day of February):

```sql
SELECT DATE '2024-01-31' + INTERVAL '1 month' AS end_of_feb;
```

```output
     end_of_feb
---------------------
 2024-02-29 00:00:00
(1 row)
```

```sql
SELECT order_id, order_date, order_date + 14 AS due_date
FROM orders ORDER BY order_id LIMIT 3;
```

```output
 order_id | order_date |  due_date
----------+------------+------------
        1 | 2024-04-01 | 2024-04-15
        2 | 2024-04-15 | 2024-04-29
        3 | 2024-04-10 | 2024-04-24
(3 rows)
```

> [!WARNING]
> **Common mistake:** expecting `date + interval` to return a `date`. It returns a `timestamp`, so comparisons or output formatting may surprise you. Cast with `::date`.

**Your turn:** how many days passed between each customer's `signup_date` and 2024-04-01?

<details>
<summary>Answer</summary>

```sql
SELECT name, DATE '2024-04-01' - signup_date AS days_before_april
FROM customers ORDER BY customer_id;
```

</details>

## 7. date_trunc, EXTRACT and to_char (Intermediate)

### 7.1 Three ways to look at a date

Analogy: a date is a photograph.

- `EXTRACT(field FROM x)` reads **one number** off the photo (year, month, day, dow, hour...).
- `date_trunc('unit', x)` **crops** the photo: it rounds down to the start of the unit and keeps a date/timestamp type.
- `to_char(x, 'pattern')` **prints** the photo as text in the format you choose.

```sql
SELECT order_date,
       EXTRACT(YEAR  FROM order_date) AS yr,
       EXTRACT(MONTH FROM order_date) AS mo,
       date_trunc('month', order_date) AS month_start,
       to_char(order_date, 'YYYY-MM')  AS ym
FROM orders WHERE order_id = 1;
```

```output
 order_date |  yr  | mo |      month_start       |   ym
------------+------+----+------------------------+---------
 2024-04-01 | 2024 |  4 | 2024-04-01 00:00:00+00 | 2024-04
(1 row)
```

Given a `date`, `date_trunc` returns a `timestamptz` (it shows `+00` in a UTC session); cast with `::date` for a plain date. `EXTRACT` returns `numeric` in PostgreSQL 14 and later.

Common `to_char` patterns: `YYYY` year, `MM` month number, `Mon` abbreviated month, `Month` full name, `DD` day, `Dy` abbreviated weekday, `HH24:MI` time.

```sql
SELECT to_char(DATE '2024-06-01', 'Mon DD, YYYY')   AS style1,
       to_char(DATE '2024-06-01', 'Dy, DD Month')    AS style2,
       to_char(1234567.891, 'FM999,999,999.00')      AS number_fmt;
```

```output
    style1    |      style2       |  number_fmt
--------------+-------------------+--------------
 Jun 01, 2024 | Sat, 01 June      | 1,234,567.89
(1 row)
```

### 7.2 Grouping by month

`date_trunc` keeps real date ordering and is the right tool for time buckets; `to_char` text such as `YYYY-MM` also sorts correctly, but `Mon YYYY` would sort alphabetically.

```sql
SELECT date_trunc('month', order_date)::date AS month, count(*) AS orders
FROM orders
GROUP BY 1
ORDER BY 1;
```

```output
   month    | orders
------------+--------
 2024-04-01 |      3
 2024-05-01 |      3
 2024-06-01 |      2
(3 rows)
```

> [!WARNING]
> **Common mistake:** grouping by `EXTRACT(MONTH ...)` alone merges April 2023 with April 2024. Include the year, or use `date_trunc('month', ...)`.

**Your turn:** count orders per weekday name (use `to_char(order_date, 'Dy')`) and show it with the number of orders.

<details>
<summary>Answer</summary>

```sql
SELECT to_char(order_date, 'Dy') AS weekday, count(*) AS orders
FROM orders GROUP BY 1 ORDER BY 2 DESC, 1;
```

</details>

## 8. AGE and completed years (Intermediate)

### 8.1 Analogy: counting birthdays

`age(later, earlier)` returns an `interval` expressed in years, months and days, like "you are 6 years, 11 months and 16 days old". With one argument it measures from today (`current_date`), so results change daily; pass an explicit date for reproducible output.

```sql
SELECT name, hire_date, age(DATE '2024-12-31', hire_date) AS tenure
FROM employees ORDER BY emp_id LIMIT 4;
```

```output
 name  | hire_date  |         tenure
-------+------------+-------------------------
 Alice | 2018-01-15 | 6 years 11 mons 16 days
 Bob   | 2019-03-01 | 5 years 9 mons 30 days
 Carol | 2020-06-15 | 4 years 6 mons 16 days
 Dave  | 2021-09-01 | 3 years 3 mons 30 days
(4 rows)
```

To get completed years, extract the year part of the interval:

```sql
SELECT name, EXTRACT(YEAR FROM age(DATE '2024-12-31', hire_date))::int AS full_years
FROM employees ORDER BY emp_id LIMIT 4;
```

```output
 name  | full_years
-------+------------
 Alice |          6
 Bob   |          5
 Carol |          4
 Dave  |          3
(4 rows)
```

### 8.2 Why not subtract the years?

`EXTRACT(YEAR FROM d1) - EXTRACT(YEAR FROM d2)` counts calendar-year boundaries, not birthdays. Someone hired on 2023-12-30 would show as 1 year of service on 2024-01-02, though only 3 days have passed.

```sql
SELECT EXTRACT(YEAR FROM DATE '2024-01-02') - EXTRACT(YEAR FROM DATE '2023-12-30') AS naive_years,
       EXTRACT(YEAR FROM age(DATE '2024-01-02', DATE '2023-12-30'))                AS real_years;
```

```output
 naive_years | real_years
-------------+------------
           1 |          0
(1 row)
```

> [!NOTE]
> `age()` uses calendar months, so the "days" part depends on month lengths. For exact days, subtract dates directly (`d2 - d1`); for approximate fractional years, divide days by 365.25.

**Your turn:** show each customer's whole months since signup as of 2024-12-31 (hint: `EXTRACT(YEAR ...)*12 + EXTRACT(MONTH ...)` of the `age`).

<details>
<summary>Answer</summary>

```sql
SELECT name,
       (EXTRACT(YEAR FROM age(DATE '2024-12-31', signup_date)) * 12
        + EXTRACT(MONTH FROM age(DATE '2024-12-31', signup_date)))::int AS months
FROM customers ORDER BY customer_id;
```

</details>

## 9. TIMESTAMPTZ and time zones (Advanced)

### 9.1 Analogy: a world clock

A `TIMESTAMPTZ` is a single moment in the universe, like a rocket launch. PostgreSQL stores it as UTC; the time-zone name is **not** stored. When you read it, the server converts the instant into your session's `TimeZone` setting, like showing the same launch on clocks in different cities.

```sql
SET TimeZone = 'UTC';
SELECT '2024-06-01 12:00:00+00'::timestamptz AS in_utc;
SET TimeZone = 'America/New_York';
SELECT '2024-06-01 12:00:00+00'::timestamptz AS in_new_york;
SET TimeZone = 'Asia/Kolkata';
SELECT '2024-06-01 12:00:00+00'::timestamptz AS in_kolkata;
```

```output
         in_utc
------------------------
 2024-06-01 12:00:00+00
(1 row)

      in_new_york
------------------------
 2024-06-01 08:00:00-04
(1 row)

        in_kolkata
---------------------------
 2024-06-01 17:30:00+05:30
(1 row)
```

The three outputs are the same instant. Input without an offset is interpreted in the session time zone:

```sql
SET TimeZone = 'America/New_York';
SELECT '2024-06-01 12:00:00'::timestamptz AS typed_in_ny,
       '2024-06-01 12:00:00'::timestamptz AT TIME ZONE 'UTC' AS same_instant_as_utc_clock;
```

```output
      typed_in_ny       | same_instant_as_utc_clock
------------------------+---------------------------
 2024-06-01 12:00:00-04 | 2024-06-01 16:00:00
(1 row)
```

`AT TIME ZONE` converts between the two types: on a `timestamptz` it yields a `timestamp` (wall clock in that zone); on a `timestamp` it yields a `timestamptz`.

### 9.2 Which type to choose

- Moments that happened (orders placed, logins, events): `TIMESTAMPTZ`.
- Calendar facts with no time or zone (birthdays, signup day): `DATE`.
- A wall-clock time that should stay the same everywhere ("store opens at 09:00"): `TIME` or `TIMESTAMP` plus a stored zone name if needed.

`TIMESTAMP` (no zone) is a common source of bugs: two servers in different zones will interpret the same text as different instants.

> [!WARNING]
> **Common mistake:** assuming `TIMESTAMPTZ` remembers the zone you inserted it with. It does not; it normalises to UTC and re-renders in the reader's session zone. Store the zone name separately if you must preserve it.

**Your turn:** which instant is `2024-06-01 08:00:00` in New York in UTC? (Hint: June is daylight time, UTC-4.)

<details>
<summary>Answer</summary>

```sql
SET TimeZone = 'UTC';
SELECT '2024-06-01 08:00:00-04'::timestamptz AS utc_instant;
```

</details>

## 10. NUMERIC versus floating point (Advanced)

### 10.1 Analogy: counting coins versus measuring with a ruler

`NUMERIC(p, s)` counts exactly, like coins: decimal digits are stored precisely, so 0.1 + 0.2 equals 0.3. It is slower but correct for money. `REAL` (about 6 digits, 4 bytes) and `DOUBLE PRECISION` (about 15 digits, 8 bytes) are binary floating point, like a ruler with tiny measuring error: fast, but many decimal fractions cannot be represented exactly.

```sql
SELECT 0.1 + 0.2 = 0.3                       AS numeric_equal,
       0.1::double precision + 0.2::double precision = 0.3::double precision AS float_equal,
       0.1::double precision + 0.2::double precision AS float_sum;
```

```output
 numeric_equal | float_equal |      float_sum
---------------+-------------+---------------------
 t             | f           | 0.30000000000000004
(1 row)
```

`REAL` loses digits sooner:

```sql
SELECT 16777217::real AS real_value, 16777217::double precision AS double_value,
       123456789.123::real AS real_decimal;
```

```output
  real_value   | double_value | real_decimal
---------------+--------------+---------------
 1.6777216e+07 |     16777217 | 1.2345679e+08
(1 row)
```

### 10.2 When rounding bites

- Summing many `float` prices accumulates tiny errors; `=` comparisons then fail. Compare with a tolerance or use `NUMERIC`.
- `NUMERIC(10, 2)` rounds on storage and on cast: inserting 1.005 stores 1.01 (half away from zero).
- Rounding each line then summing differs from summing then rounding. Decide where to round (for invoices, usually per line) and be consistent.

```sql
SELECT round(1.005::numeric, 2) AS numeric_rounding,
       round((0.1 * 3)::numeric, 20) AS exact_numeric,
       sum(x) AS float_sum,
       sum(x::numeric) AS numeric_sum
FROM (SELECT 0.1::double precision AS x FROM generate_series(1, 10)) t;
```

```output
 numeric_rounding |     exact_numeric      |     float_sum      | numeric_sum
------------------+------------------------+--------------------+-------------
             1.01 | 0.30000000000000000000 | 0.9999999999999999 |         1.0
(1 row)
```

> [!TIP]
> Rules of thumb: money and quantities that must reconcile use `NUMERIC`; measurements, scientific values and statistics tolerate `DOUBLE PRECISION`; avoid `REAL` unless storage matters. Never compare floats with `=`.

**Your turn:** compute `1.1 + 2.2` as `double precision` and test whether it equals `3.3`.

<details>
<summary>Answer</summary>

```sql
SELECT 1.1::float8 + 2.2::float8 = 3.3::float8 AS equal, 1.1::float8 + 2.2::float8 AS sum;
```

</details>

## 11. Casts and index usage (Advanced)

### 11.1 Analogy: looking up a word in a dictionary

A B-tree index is a sorted dictionary. If you search for the word as written, you open it at the right page. If you first transform every word (translate it to another language) and then compare, the dictionary's order no longer helps and you must read every entry. A function or cast applied to the **indexed column** hides the column from the index; a cast applied to the **constant** does not.

Our small tables are too small for the planner to prefer an index, so the experiment disables sequential scans inside a transaction (it rolls back, changing nothing):

```sql
BEGIN;
SET LOCAL enable_seqscan = off;
EXPLAIN (COSTS OFF) SELECT * FROM orders WHERE order_id = 3;
EXPLAIN (COSTS OFF) SELECT * FROM orders WHERE order_id = '3';
EXPLAIN (COSTS OFF) SELECT * FROM orders WHERE order_id::text = '3';
ROLLBACK;
```

```output
               QUERY PLAN
----------------------------------------
 Index Scan using orders_pkey on orders
   Index Cond: (order_id = 3)
(2 rows)

               QUERY PLAN
----------------------------------------
 Index Scan using orders_pkey on orders
   Index Cond: (order_id = 3)
(2 rows)

                QUERY PLAN
------------------------------------------
 Seq Scan on orders
   Filter: ((order_id)::text = '3'::text)
(2 rows)
```

- `order_id = 3` uses the primary-key index.
- `order_id = '3'` still does: the unknown-type literal `'3'` is converted to an integer (the cast is on the constant).
- `order_id::text = '3'` compares text, so the column must be converted row by row; the index on `order_id` cannot be used.

Implicit casts between two columns of different types cause the same problem silently. For example, joining an `integer` column to a `bigint` column is fine (the planner has an operator for it), but joining `text` to `integer` columns forces a cast on one side. Keep types consistent across tables.

### 11.2 Making function-wrapped predicates fast

Instead of wrapping the column, rewrite the condition so the column stands alone, or create an **expression index** that matches the wrapped form (section 09). Index expressions must be immutable; `date_trunc` on a plain `date` goes through a time-zone-dependent cast and is rejected, so the example casts to `timestamp` first and the query must repeat the exact same expression:

```sql
BEGIN;
SET LOCAL enable_seqscan = off;
CREATE INDEX idx_orders_month ON orders (date_trunc('month', order_date::timestamp));
EXPLAIN (COSTS OFF)
SELECT * FROM orders
WHERE date_trunc('month', order_date::timestamp) = TIMESTAMP '2024-05-01';
ROLLBACK;
```

```output
                                                                QUERY PLAN
-------------------------------------------------------------------------------------------------------------------------------------------
 Index Scan using idx_orders_month on orders
   Index Cond: (date_trunc('month'::text, (order_date)::timestamp without time zone) = '2024-05-01 00:00:00'::timestamp without time zone)
(2 rows)
```

> [!WARNING]
> **Common mistake:** `WHERE EXTRACT(YEAR FROM order_date) = 2024` or `WHERE to_char(order_date, 'YYYY') = '2024'` on a large table. Prefer a range: `WHERE order_date >= '2024-01-01' AND order_date < '2025-01-01'`.

**Your turn:** rewrite `WHERE EXTRACT(YEAR FROM order_date) = 2024 AND EXTRACT(MONTH FROM order_date) = 5` as an index-friendly range.

<details>
<summary>Answer</summary>

```sql
SELECT order_id FROM orders
WHERE order_date >= DATE '2024-05-01' AND order_date < DATE '2024-06-01'
ORDER BY order_id;
```

</details>

## 12. Solving this section's programming problems

Try each problem yourself first. Open the hints before the solution.

### 12.1 Classify Each Employee Into a Salary Band of High, Medium or Low

Question: [README problem 1](README.md#1-classify-each-employee-into-a-salary-band-of-high-medium-or-low).

**Hints**

- Use a searched `CASE`, with the highest threshold first.
- You do not need an upper bound on `Medium`: earlier branches already caught larger salaries.

**Edge cases:** a salary of exactly 100000 is `High` and exactly 70000 is `Medium` (inclusive lower bounds); a `NULL` salary would fall to `ELSE` (not possible here, since `salary` is `NOT NULL`).

<details>
<summary>Reference solution</summary>

```sql
SELECT name,
       CASE
           WHEN salary >= 100000 THEN 'High'
           WHEN salary >= 70000  THEN 'Medium'
           ELSE 'Low'
       END AS salary_band
FROM employees
ORDER BY emp_id;
```

```output
 name  | salary_band
-------+-------------
 Alice | High
 Bob   | High
 Carol | High
 Dave  | Medium
 Eve   | High
 Frank | Medium
 Grace | Medium
 Heidi | Medium
 Ivan  | Low
 Judy  | Low
(10 rows)
```

</details>

### 12.2 Calculate Each Employee's Completed Years of Service as of 31 December 2024

Question: [README problem 2](README.md#2-calculate-each-employees-completed-years-of-service-as-of-31-december-2024).

**Hints**

- `age(DATE '2024-12-31', hire_date)` gives years, months and days.
- Pull the year out with `EXTRACT(YEAR FROM ...)` and cast to `int` for a clean integer.
- Avoid subtracting calendar years.

**Edge cases:** hire dates later in the year than the reference date (such as 2023-08-08 versus 31 December) still count full years correctly with `age`; using `current_date` instead of the fixed date would make the answer change over time.

<details>
<summary>Reference solution</summary>

```sql
SELECT name,
       EXTRACT(YEAR FROM age(DATE '2024-12-31', hire_date))::int AS years_of_service
FROM employees
ORDER BY emp_id;
```

```output
 name  | years_of_service
-------+------------------
 Alice |                6
 Bob   |                5
 Carol |                4
 Dave  |                3
 Eve   |                7
 Frank |                5
 Grace |                2
 Heidi |                4
 Ivan  |                1
 Judy  |                1
(10 rows)
```

</details>

### 12.3 Count Orders per Calendar Month Formatted as YYYY-MM

Question: [README problem 3](README.md#3-count-orders-per-calendar-month-formatted-as-yyyy-mm).

**Hints**

- `to_char(order_date, 'YYYY-MM')` formats and groups at once.
- Group by the same expression (or its position) and order by it.

**Edge cases:** months with no orders do not appear (use `generate_series` plus an outer join if you need zeros); because `YYYY-MM` sorts alphabetically in chronological order, sorting by the text is safe.

<details>
<summary>Reference solution</summary>

```sql
SELECT to_char(order_date, 'YYYY-MM') AS month, count(*) AS order_count
FROM orders
GROUP BY to_char(order_date, 'YYYY-MM')
ORDER BY month;
```

```output
  month  | order_count
---------+-------------
 2024-04 |           3
 2024-05 |           3
 2024-06 |           2
(3 rows)
```

</details>

### 12.4 Compute Click-Through Rate Without Triggering a Division by Zero Error

Question: [README problem 4](README.md#4-compute-click-through-rate-without-triggering-a-division-by-zero-error).

First create the inline table from the README.

```sql
CREATE TABLE campaigns (campaign TEXT, clicks INT, views INT);
INSERT INTO campaigns VALUES ('A', 10, 200), ('B', 5, 0), ('C', 0, 50);
```

**Hints**

- `NULLIF(views, 0)` turns a zero divisor into `NULL`, so the division yields `NULL` instead of an error.
- Multiply by `100.0` (not `100`) to avoid integer division, then `round(..., 2)`.

**Edge cases:** `clicks = 0` with `views > 0` must give `0.00`, not `NULL` (campaign C); do not use `COALESCE` to hide the `NULL`, because the README wants `NULL`; a `NULL` in `views` would also produce `NULL`.

<details>
<summary>Reference solution</summary>

```sql
\pset null 'NULL'
SELECT campaign,
       round(100.0 * clicks / NULLIF(views, 0), 2) AS ctr_percent
FROM campaigns
ORDER BY campaign;
```

```output
 campaign | ctr_percent
----------+-------------
 A        |        5.00
 B        |        NULL
 C        |        0.00
(3 rows)
```

</details>

Clean up the practice table when you finish:

```sql
DROP TABLE campaigns;
```

### 12.5 Practice tasks

**Format `order_date` as `Mon DD, YYYY` with `to_char`.** Hint: the pattern is `'Mon DD, YYYY'`.

<details>
<summary>Reference solution</summary>

```sql
SELECT order_id, to_char(order_date, 'Mon DD, YYYY') AS formatted
FROM orders
ORDER BY order_id
LIMIT 3;
```

```output
 order_id |  formatted
----------+--------------
        1 | Apr 01, 2024
        2 | Apr 15, 2024
        3 | Apr 10, 2024
(3 rows)
```

</details>

**Return the last day of the month for each order date.** Hint: truncate to the month start, add one month, subtract one day.

<details>
<summary>Reference solution</summary>

```sql
SELECT order_id, order_date,
       (date_trunc('month', order_date) + INTERVAL '1 month - 1 day')::date AS month_end
FROM orders
ORDER BY order_id
LIMIT 4;
```

```output
 order_id | order_date | month_end
----------+------------+------------
        1 | 2024-04-01 | 2024-04-30
        2 | 2024-04-15 | 2024-04-30
        3 | 2024-04-10 | 2024-04-30
        4 | 2024-05-02 | 2024-05-31
(4 rows)
```

</details>

## 13. Interview Q&A

### Easy

**1. What is the difference between the simple and searched forms of `CASE`?**
Simple: `CASE expr WHEN value THEN ...` compares one expression to constants using equality only. Searched: `CASE WHEN condition THEN ...` evaluates any boolean conditions in order. The first match wins; no match and no `ELSE` gives `NULL`. Simple `CASE` cannot test for `NULL` (use `WHEN x IS NULL`). *Probe:* "can `CASE` be used in `ORDER BY` or inside `SUM`?" (yes, it is an expression).

**2. What does `COALESCE` do?**
Returns its first non-`NULL` argument, or `NULL` if all are `NULL`. Used for defaults and to make arithmetic and concatenation null-safe. It short-circuits (later arguments are not evaluated once a value is found), and all arguments must resolve to a common type. `COALESCE` is standard; `ISNULL` and `NVL` are other databases' variants.

**3. What does `NULLIF` do and why is it useful for division?**
`NULLIF(a, b)` returns `NULL` when `a = b`, else `a`. `x / NULLIF(y, 0)` returns `NULL` instead of raising "division by zero". It is also used to convert sentinel values such as `''` to `NULL`.

**4. How do you concatenate strings in PostgreSQL (`||`, `concat`, `concat_ws`)?**
`a || b` returns `NULL` if either side is `NULL`; `concat(a, b, ...)` treats `NULL` as empty text; `concat_ws(sep, a, b, ...)` adds a separator between non-null values and skips `NULL`s. `string_agg` concatenates across rows (section 02).

**5. How do you cast a value (`::` vs `CAST`)?**
`CAST(x AS type)` is standard SQL; `x::type` is the PostgreSQL shorthand with the same effect. Also `type 'literal'`, and `to_number`, `to_date`, `to_timestamp` when parsing formatted text. Failed casts raise errors; PostgreSQL 16 has no built-in "try cast" (use validation or a `PL/pgSQL` function with exception handling). Watch precedence: `::` binds tightly.

### Medium

**1. What is the difference between `date_trunc` and `EXTRACT`?**
`date_trunc('month', ts)` rounds down to the start of the unit and returns a timestamp (good for bucketing and grouping); `EXTRACT(month FROM ts)` returns one numeric field (good for "which month number"). Grouping by `EXTRACT(month ...)` merges different years. Use `to_char` for display only.

**2. What is the difference between `DATE`, `TIMESTAMP` and `TIMESTAMPTZ`?**
`DATE` is a calendar day; `TIMESTAMP` is date plus time with no zone (a wall-clock reading); `TIMESTAMPTZ` is an absolute instant stored in UTC and shown in the session `TimeZone`. Use `TIMESTAMPTZ` for events, `DATE` for calendar days.

**3. What does `AGE()` return and how do you get full years from it?**
An `interval` in years, months and days between two timestamps (or from today when given one argument). Completed years: `EXTRACT(YEAR FROM age(end, start))::int`. Do not subtract `EXTRACT(YEAR ...)` values because that counts boundaries, not birthdays.

**4. How does `concat` treat `NULL` compared with the `||` operator?**
`concat` ignores `NULL` arguments (treats them as empty strings) while `||` returns `NULL` if any operand is `NULL`. `concat_ws` also skips `NULL`s and, unlike `concat`, never produces stray separators.

**5. How do `INTERVAL` arithmetic and `date + integer` work?**
`date + integer` adds days and returns a `date`; `date - date` returns integer days. `date + interval` returns a `timestamp`; months are calendar-aware (`'2024-01-31' + interval '1 month'` is 2024-02-29). `timestamp - timestamp` returns an `interval`. Intervals can mix units (`'1 year 2 months 3 days'`), and `interval '1 day'` differs from `'24 hours'` across daylight-saving changes in `TIMESTAMPTZ`.

### Hard

**1. How does `TIMESTAMPTZ` store values and how does the session `TimeZone` affect output?**
It stores a UTC instant (8 bytes, microsecond resolution) and no zone name. Input is converted to UTC using any explicit offset, or else the session `TimeZone`; output is converted to the session `TimeZone`. Changing `TimeZone` changes the display, not the stored instant. `AT TIME ZONE` converts between `timestamptz` and `timestamp`. *Probe:* "a report shows different dates for users in different countries; why?" (day boundaries differ per zone; convert explicitly before truncating to a date).

**2. What is the difference between `NUMERIC`, `REAL` and `DOUBLE PRECISION`, and when does rounding bite?**
`NUMERIC` is exact decimal (arbitrary precision, slower, right for money). `REAL` (4 bytes, about 6 digits) and `DOUBLE PRECISION` (8 bytes, about 15 digits) are IEEE binary floats that cannot represent most decimal fractions exactly: `0.1 + 0.2 = 0.3` is false for floats. Rounding bites in equality tests, accumulated sums, `round()` tie-breaking (numeric rounds half away from zero; floats follow the platform) and in rounding per line versus on the total.

**3. How does implicit vs explicit casting affect index usage?**
A cast or function applied to an indexed column (`order_id::text = '3'`, `date_trunc(...)`, `lower(email)`) prevents the use of a plain index on that column, forcing a scan. A cast on the constant side (`order_id = '3'`) is fine. Fixes: compare in the column's native type, rewrite as a range, or create an expression index on the exact expression. Mismatched column types in joins cause the same silent problem.

## 14. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Task | Syntax |
|------|--------|
| If/else | `CASE WHEN cond THEN a ELSE b END` |
| Default for NULL | `COALESCE(x, default)` |
| Safe division | `a / NULLIF(b, 0)` |
| Null-safe join of text | `concat_ws(' ', a, b)` |
| Cast | `x::type` or `CAST(x AS type)` |
| Round | `round(x, 2)`, `ceil`, `floor`, `trunc` |
| Bucket by month | `date_trunc('month', ts)` |
| Pull a field | `EXTRACT(YEAR FROM d)` |
| Format date | `to_char(d, 'YYYY-MM-DD')` |
| Full years | `EXTRACT(YEAR FROM age(end, start))::int` |
| Add days / months | `d + 7`, `d + INTERVAL '1 month'` |
| Zone conversion | `ts AT TIME ZONE 'UTC'` |

**Common mistakes**

- `CASE col WHEN NULL ...` (never matches) instead of `WHEN col IS NULL`.
- Integer division in percentages (`clicks / views * 100`).
- Building text with `||` from nullable columns.
- Guarding division with `COALESCE` instead of `NULLIF` on the divisor.
- Subtracting calendar years instead of using `age()`.
- Grouping by month number without the year.
- Using `timestamp` where `timestamptz` is meant, or comparing floats with `=`.
- Wrapping an indexed column in a function or cast inside `WHERE`.
- Using `BETWEEN` for timestamps (half-open ranges are safer).

**Further reading**

- [Conditional expressions: CASE, COALESCE, NULLIF](https://www.postgresql.org/docs/current/functions-conditional.html)
- [String functions and operators](https://www.postgresql.org/docs/current/functions-string.html)
- [Type conversion](https://www.postgresql.org/docs/current/typeconv.html)
- [Mathematical functions and operators](https://www.postgresql.org/docs/current/functions-math.html)
- [Date and time types](https://www.postgresql.org/docs/current/datatype-datetime.html)
- [Date and time functions and operators](https://www.postgresql.org/docs/current/functions-datetime.html)
- [Data type formatting functions (to_char)](https://www.postgresql.org/docs/current/functions-formatting.html)
- [Numeric types](https://www.postgresql.org/docs/current/datatype-numeric.html)
- [Indexes on expressions](https://www.postgresql.org/docs/current/indexes-expressional.html)

Next: [04 - Joins](../04-joins/tutorial.md)
