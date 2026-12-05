# 02 - Data Structures

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

Lists, tuples, dicts, sets and the `collections` module.

## Easy
1. What are the differences between list, tuple, set and dict?
2. How do you remove duplicates from a list while keeping order?
3. What is the difference between `append`, `extend` and `insert`?
4. How do you merge two dictionaries?
5. What is a list comprehension? Write one with a condition.

## Medium
1. What is the difference between shallow copy and deep copy?
2. What is the time complexity of common operations on list, dict and set?
3. Why must dict keys be hashable? Can a tuple be a key?
4. When would you use `defaultdict`, `Counter`, `deque` or `OrderedDict`?
5. How does `sorted()` differ from `list.sort()`? What is a `key` function?
6. How do you flatten a nested list?

## Hard
1. How are dicts implemented internally, and since which version are they ordered?
2. Why is `list.pop(0)` slow and what is the alternative?
3. Implement an LRU cache using `OrderedDict` or a dict plus linked list.
4. What happens if you modify a list while iterating over it?

## Programming Questions

### 1. Remove Duplicates Keeping Order
**Question**
Given a list of integers `nums`, return a new list with duplicates removed.

Keep only the first occurrence of each value and preserve the original order.

**Example**
- Input: `nums = [3, 1, 3, 2, 1, 4]`
- Output: `[3, 1, 2, 4]`

### 2. Group Anagrams
**Question**
Given a list of strings, group the strings that are anagrams of each other.

Two strings are anagrams if they contain the same letters with the same counts.

The order of the groups and of the words inside a group does not matter.

**Example**
- Input: `words = ["eat", "tea", "tan", "ate", "nat", "bat"]`
- Output: `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`

### 3. Top K Frequent Elements
**Question**
Given an integer array `nums` and an integer `k`, return the `k` most frequent elements.

The answer is guaranteed to be unique, and it may be returned in any order.

**Example**
- Input: `nums = [1, 1, 1, 2, 2, 3], k = 2`
- Output: `[1, 2]`

### 4. Rotate List
**Question**
Given a list `nums` and a non-negative integer `k`, rotate the list to the right by `k` steps.

Modify the list in place. `k` may be larger than the length of the list.

**Example**
- Input: `nums = [1, 2, 3, 4, 5], k = 2`
- Output: `nums = [4, 5, 1, 2, 3]`

## Practice tasks
- Group anagrams, find the top-k frequent elements, rotate a list, implement a stack and queue.
