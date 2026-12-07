# 10 - Algorithms and Problem Solving

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

## Easy
1. Two Sum: find indices of two numbers that add to a target.
2. Check whether a string is a valid palindrome.
3. Find the maximum and second maximum in a list.
4. Reverse a linked list.
5. Implement binary search.

## Medium
1. Explain Big-O notation and give examples for O(1), O(n), O(n log n) and O(n^2).
2. Implement merge sort and quicksort.
3. Detect a cycle in a linked list.
4. Validate balanced parentheses with a stack.
5. Find the longest substring without repeating characters (sliding window).
6. Merge overlapping intervals.

## Hard
1. Solve the 0/1 knapsack problem using dynamic programming.
2. Find the shortest path in a graph (BFS and Dijkstra).
3. Implement an LRU cache with O(1) operations.
4. Find the longest common subsequence.
5. Solve N-Queens using backtracking.
6. Design a trie and use it for prefix search.

## Programming Questions

### 1. Two Sum
**Question**
Given an array of integers `nums` and an integer `target`, return the indices of the two numbers that add up to `target`.

Exactly one solution exists, and the same element cannot be used twice.

The answer may be returned in any order. Aim for O(n) time.

**Example**
- Input: `nums = [2, 7, 11, 15], target = 9`
- Output: `[0, 1]`

### 2. Binary Search
**Question**
Given a sorted array `arr` and a value `target`, return the index of `target`.

If it is not present, return `-1`. The solution must run in O(log n) time.

**Example**
- Input: `arr = [1, 3, 5, 7, 9], target = 7`
- Output: `3`

### 3. Valid Parentheses
**Question**
Given a string containing only `()`, `[]` and `{}`, determine whether it is valid.

Every opening bracket must be closed by the same type of bracket, and in the correct order.

**Example**
- Input: `s = "{[()]}"`, `s = "([)]"`
- Output: `True`, `False`

### 4. Merge Intervals
**Question**
Given a list of intervals `[start, end]`, merge all overlapping intervals.

Return the non-overlapping intervals that cover the same ranges, sorted by start.

**Example**
- Input: `intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]`
- Output: `[[1, 6], [8, 10], [15, 18]]`

### 5. Longest Substring Without Repeating Characters
**Question**
Given a string `s`, return the length of the longest substring that contains no repeated characters.

Use a sliding window to solve it in O(n) time.

**Example**
- Input: `s = "abcabcbb"`
- Output: `3` (the substring `"abc"`)

### 6. 0/1 Knapsack
**Question**
You are given `weights`, `values` and a `capacity`. Each item can be taken at most once.

Return the maximum total value that fits within the capacity.

**Example**
- Input: `weights = [1, 3, 4, 5], values = [1, 4, 5, 7], capacity = 7`
- Output: `9` (take the items with weights 3 and 4)

## Practice tasks
- Implement each of the above in a separate `.py` file with test cases.
