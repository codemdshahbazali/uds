# 06 - Error Handling and Files

Exceptions, context managers and file I/O.

## Easy
1. How does `try` / `except` / `else` / `finally` work?
2. How do you read and write a file?
3. What is the difference between `r`, `w`, `a` and `rb` modes?
4. How do you raise an exception?

## Medium
1. Why use the `with` statement for files?
2. How do you create a custom exception class?
3. What is the difference between catching `Exception` and a bare `except:`?
4. How do you read a large file without loading it all into memory?
5. How do you work with JSON and CSV files?
6. What does `raise ... from ...` do?

## Hard
1. How do you write your own context manager (class-based and `contextlib`)?
2. What is the order of execution when `finally` contains a `return`?
3. What are exception groups and `except*`?
4. How does `pathlib` improve on `os.path`?

## Practice tasks
- Word counter for a file, safe division with custom errors, a CSV-to-JSON converter, a retry helper.
