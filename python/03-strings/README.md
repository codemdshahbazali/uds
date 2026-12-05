# 03 - Strings

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

String manipulation, formatting and regular expressions.

## Easy
1. Are strings mutable? What follows from that?
2. How do you reverse a string?
3. What is the difference between `split`, `join` and `strip`?
4. How does slicing work, including negative indices?
5. Name three ways to format strings.

## Medium
1. How do you check whether a string is a palindrome?
2. Why is `+=` in a loop slow for building strings? What is the alternative?
3. What is the difference between `str`, `bytes` and `bytearray`?
4. How does Python handle Unicode and encoding/decoding?
5. What is the difference between `re.match`, `re.search` and `re.findall`?

## Hard
1. What is string interning and when does it happen?
2. Explain greedy vs non-greedy regex matching.
3. How would you find the longest substring without repeating characters?

## Programming Questions

### 1. Valid Palindrome
**Question**
Given a string `s`, return `True` if it reads the same forwards and backwards, otherwise `False`.

Consider only alphanumeric characters and ignore letter case.

**Example**
- Input: `s = "A man, a plan, a canal: Panama"`
- Output: `True`

### 2. Check Anagrams
**Question**
Given two strings `s` and `t`, return `True` if `t` is an anagram of `s`.

An anagram uses exactly the same characters with the same counts, in any order.

**Example**
- Input: `s = "listen", t = "silent"`
- Output: `True`

### 3. String Compression
**Question**
Given a string `s`, compress consecutive repeated characters into the character followed by its run length.

A character that appears once is still followed by `1`.

**Example**
- Input: `s = "aaabbc"`
- Output: `"a3b2c1"`

### 4. Character Frequency
**Question**
Given a string `s`, return a dictionary that maps each character to the number of times it appears.

The keys should follow the order of first appearance.

**Example**
- Input: `s = "hello"`
- Output: `{'h': 1, 'e': 1, 'l': 2, 'o': 1}`

## Practice tasks
- Count character frequency, check anagrams, validate an email with regex, compress a string (`aaabb` -> `a3b2`).
