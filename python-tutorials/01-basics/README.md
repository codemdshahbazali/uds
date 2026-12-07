# 01 - Python Basics

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

Core syntax, types, operators and control flow.

## Easy
1. What are Python's built-in primitive types?
2. What is the difference between `is` and `==`?
3. What is dynamic typing? How does it differ from static typing?
4. What is the difference between `/`, `//` and `%`?
5. What values are considered falsy in Python?
6. How do `break`, `continue` and `pass` differ?
7. What does `range(start, stop, step)` produce?

## Medium
1. What are mutable and immutable types? Give examples of each.
2. How does Python pass arguments: by value or by reference?
3. What is the difference between `for ... else` and `while ... else`?
4. How does short-circuit evaluation work with `and` / `or`?
5. What is integer caching (small int interning)?
6. What is the walrus operator `:=` and when is it useful?

## Hard
1. Why does `0.1 + 0.2 != 0.3`? How do you compare floats safely?
2. Explain how `match` / `case` structural pattern matching works.
3. How does Python handle arbitrarily large integers internally?

## Programming Questions

### 1. FizzBuzz
**Question**
Given an integer `n`, print the numbers from 1 to `n`, separated by spaces.

For multiples of 3 print `Fizz` instead of the number.

For multiples of 5 print `Buzz` instead of the number.

For multiples of both 3 and 5 print `FizzBuzz`.

**Example**
- Input: `n = 15`
- Output: `1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz`

### 2. Leap Year Check
**Question**
Given a year as an integer, return `True` if it is a leap year, otherwise `False`.

A year is a leap year if it is divisible by 4, except years divisible by 100, which are leap years only if they are also divisible by 400.

**Example**
- Input: `year = 2024`, `1900`, `2000`
- Output: `True`, `False`, `True`

### 3. Sum of Digits
**Question**
Given a non-negative integer `n`, return the sum of its decimal digits.

Solve it without converting the number to a string.

**Example**
- Input: `n = 12345`
- Output: `15`

### 4. Swap Without Temp Variable
**Question**
Given two variables `a` and `b`, swap their values without using a third variable.

Print the values after the swap.

**Example**
- Input: `a = 3, b = 7`
- Output: `a = 7, b = 3`

## Practice tasks
- FizzBuzz, swap two variables without a temp, check for leap year, count digits of an integer.
