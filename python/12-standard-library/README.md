# 12 - Standard Library

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

## Easy
1. How do you work with dates and times using `datetime`?
2. What do `os` and `sys` provide?
3. How do you generate random numbers with `random`?
4. How do you parse JSON with `json`?

## Medium
1. What useful tools does `itertools` offer (`chain`, `groupby`, `product`, `combinations`)?
2. How does `collections` extend the built-in containers?
3. How do you parse command-line arguments with `argparse`?
4. What is `pathlib` and how do you list files recursively?
5. How do you use `subprocess` safely?

## Hard
1. What is the difference between `functools.reduce`, `cache` and `singledispatch`?
2. How do `heapq` and `bisect` work and when are they useful?
3. How do you handle time zones correctly with `zoneinfo`?
4. What are `typing` constructs (`Protocol`, `TypedDict`, `Generic`)?
5. How does `pickle` work and why is it a security risk?

## Programming Questions

### 1. Days Between Dates
**Question**
Given two dates as strings in `YYYY-MM-DD` format, return the number of days between them.

Use the `datetime` module. The result is positive when the second date is later.

**Example**
- Input: `"2024-01-01", "2024-03-01"`
- Output: `60`

### 2. Combinations
**Question**
Given a list and a number `r`, return all unique combinations of `r` elements, without regard to order.

Use `itertools`.

**Example**
- Input: `list(combinations([1, 2, 3], 2))`
- Output: `[(1, 2), (1, 3), (2, 3)]`

### 3. Log Parser
**Question**
Given log lines that start with a level such as `ERROR` or `INFO`, count how many lines exist for each level.

Use `collections.Counter`.

**Example**
- Input: `["ERROR a", "INFO b", "ERROR c"]`
- Output: `Counter({'ERROR': 2, 'INFO': 1})`

### 4. K Smallest With heapq
**Question**
Given an integer list `nums` and an integer `k`, return the `k` smallest values in ascending order.

Use the `heapq` module instead of sorting the whole list.

**Example**
- Input: `nums = [5, 1, 8, 3, 2], k = 3`
- Output: `[1, 2, 3]`

## Practice tasks
- A CLI file-organizer, a log parser with `re` and `Counter`, a scheduler using `heapq`.
