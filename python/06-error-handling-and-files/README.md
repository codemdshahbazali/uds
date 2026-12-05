# 06 - Error Handling and Files

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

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

## Programming Questions

### 1. Safe Division
**Question**
Implement `safe_div(a, b)` that returns `a / b`.

If `b` is zero, catch the `ZeroDivisionError` and return `None` instead of raising.

**Example**
- Input: `safe_div(10, 2)`, `safe_div(1, 0)`
- Output: `5.0`, `None`

### 2. Word Count in a File
**Question**
Given a path to a text file, count how many times each word appears and return a dictionary.

Read the file with a `with` statement, treat words as case-insensitive and split on whitespace.

**Example**
- Input: file `a.txt` containing `"the cat the dog"`
- Output: `{'the': 2, 'cat': 1, 'dog': 1}`

### 3. CSV to JSON
**Question**
Given a CSV file with a header row, convert it to a JSON list where each row becomes an object keyed by the header names.

Values stay as strings.

**Example**
- Input: CSV `name,age\nAnn,30\nBob,25`
- Output: `[{"name": "Ann", "age": "30"}, {"name": "Bob", "age": "25"}]`

### 4. Custom Context Manager Timer
**Question**
Implement a `Timer` context manager that records the time when the block starts and prints the elapsed seconds when it exits.

It must still print the time if the block raises an exception.

**Example**
- Input: `with Timer(): time.sleep(1)`
- Output: prints about `Elapsed: 1.0s`

## Practice tasks
- Word counter for a file, safe division with custom errors, a CSV-to-JSON converter, a retry helper.
