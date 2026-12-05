# 10 - Algorithms and Problem Solving: Complete Tutorial

> [!NOTE]
> **Audience.** Beginners who know loops, functions and the built-in data structures, up to engineers preparing for coding interviews and writing efficient production code.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+].
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 10 in order. Chapter 11 covers production habits, 12 AI-engineering applications, 13 a capstone project, 14 solves the programming problems and 15 answers every README question as a self-test. Every `python` block is complete and ends with `assert` tests, so you can copy it into a file, run it and change it. Try each problem yourself before reading the solution. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Complexity and Big-O (Beginner)](#1-complexity-and-big-o-beginner)
- [2. Arrays, strings and hashing (Beginner)](#2-arrays-strings-and-hashing-beginner)
- [3. Searching and sorting (Intermediate)](#3-searching-and-sorting-intermediate)
- [4. Linked lists, stacks and queues (Intermediate)](#4-linked-lists-stacks-and-queues-intermediate)
- [5. Sliding window, two pointers and intervals (Intermediate)](#5-sliding-window-two-pointers-and-intervals-intermediate)
- [6. Recursion and backtracking (Advanced)](#6-recursion-and-backtracking-advanced)
- [7. Dynamic programming (Advanced)](#7-dynamic-programming-advanced)
- [8. Graphs: BFS, DFS and shortest paths (Advanced)](#8-graphs-bfs-dfs-and-shortest-paths-advanced)
- [9. Heaps, tries and the LRU cache (Advanced)](#9-heaps-tries-and-the-lru-cache-advanced)
- [10. A method for solving unfamiliar problems (Beginner)](#10-a-method-for-solving-unfamiliar-problems-beginner)
- [11. Production-grade practices (Production)](#11-production-grade-practices-production)
- [12. AI engineer's lens](#12-ai-engineers-lens)
- [13. Capstone project](#13-capstone-project)
- [14. Solving this section's programming problems](#14-solving-this-sections-programming-problems)
- [15. Interview Q&A](#15-interview-qa)
- [16. Cheat sheet, common mistakes and further reading](#16-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

Nothing to install: only the standard library is used. See [tutorial 01](../01-basics/tutorial.md) for installation.

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python --version
```

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

Keep one file per problem with its tests (`two_sum.py`) and run it with `python two_sum.py`. Tutorial 11 shows how to move the asserts into `pytest`.

## 1. Complexity and Big-O (Beginner)

**Big-O** describes how the work of an algorithm grows with the input size `n`, ignoring constant factors and small terms. It answers "what happens when the input is 1000 times bigger?".

| Class | Name | Example |
|---|---|---|
| O(1) | constant | `d[key]`, `list.append`, `x == y` |
| O(log n) | logarithmic | binary search, heap push |
| O(n) | linear | scan a list, `sum`, `in` on a list |
| O(n log n) | linearithmic | `sorted`, merge sort |
| O(n^2) | quadratic | nested loops over the same data |
| O(2^n) | exponential | naive subsets, naive recursive Fibonacci |

Counting operations (instead of timing) shows the growth without noise.

```python
def linear(items, target):
    steps = 0
    for x in items:
        steps += 1
        if x == target:
            break
    return steps

def binary(items, target):
    lo, hi, steps = 0, len(items) - 1, 0
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2
        if items[mid] == target:
            break
        lo, hi = (mid + 1, hi) if items[mid] < target else (lo, mid - 1)
    return steps

for n in (1_000, 1_000_000):
    data = list(range(n))
    print(n, linear(data, n - 1), binary(data, n - 1))

def pairs(items):                      # O(n^2)
    return sum(1 for a in items for b in items)

print(pairs(range(10)), pairs(range(100)))
```

```output
1000 1000 10
1000000 1000000 20
100 10000
```

Rules of thumb: drop constants (`3n` is O(n)); keep the dominant term (`n^2 + n` is O(n^2)); sequential steps add, nested steps multiply; **space complexity** counts extra memory. **Amortised** O(1) means cheap on average: `list.append` occasionally resizes but averages O(1).

Python facts worth memorising: list index O(1), `x in list` O(n), `x in set` or `x in dict` O(1) average, `list.insert(0, x)` and `pop(0)` O(n) (use `collections.deque`), `sorted` O(n log n), slicing O(k), string `+=` in a loop O(n^2) overall (use `join`).

> [!IMPORTANT]
> Interview (M1): give the table with an example for each class and explain that Big-O is about growth rate, usually the worst case.

## 2. Arrays, strings and hashing (Beginner)

### 2.1 Hash maps remove inner loops: Two Sum

Brute force checks all pairs (O(n^2)). A dictionary remembering "value to index" turns the inner loop into an O(1) lookup, so one pass is enough. This is README problem 1.

```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i

assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 3], 6) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
print(two_sum([2, 7, 11, 15], 9))
```

```output
[0, 1]
```

### 2.2 Palindrome and two pointers

Two indexes moving inward from both ends compare characters in O(n) time and O(1) space.

```python
def is_palindrome(s):
    i, j = 0, len(s) - 1
    while i < j:
        while i < j and not s[i].isalnum():
            i += 1
        while i < j and not s[j].isalnum():
            j -= 1
        if s[i].lower() != s[j].lower():
            return False
        i, j = i + 1, j - 1
    return True

assert is_palindrome("A man, a plan, a canal: Panama")
assert not is_palindrome("race a car")
assert is_palindrome("") and is_palindrome("a")
print(is_palindrome("Was it a car or a cat I saw?"))
```

```output
True
```

### 2.3 Maximum and second maximum in one pass

```python
def top_two(nums):
    first = second = None
    for n in nums:
        if first is None or n > first:
            first, second = n, first
        elif n != first and (second is None or n > second):
            second = n
    return first, second

assert top_two([5, 1, 9, 9, 7]) == (9, 7)
assert top_two([2]) == (2, None)
assert top_two([4, 4]) == (4, None)
print(top_two([5, 1, 9, 9, 7]))
```

```output
(9, 7)
```

Other patterns on arrays: **prefix sums** (precompute running totals so any range sum is O(1)), **frequency counting** with `collections.Counter`, and **sorting first** to make later steps simple.

```python
from itertools import accumulate

nums = [3, 1, 4, 1, 5, 9]
prefix = [0, *accumulate(nums)]
print(prefix[5] - prefix[2])      # sum of nums[2:5]
assert prefix[5] - prefix[2] == sum(nums[2:5])
```

```output
10
```

> [!IMPORTANT]
> Interview (E1, E2, E3): state the brute force, name the bottleneck, then fix it with a hash map or two pointers and give the complexity.

## 3. Searching and sorting (Intermediate)

### 3.1 Binary search

On a **sorted** array, compare the target with the middle element and discard half each step: O(log n). The classic bug is the loop condition and the bounds update. This is README problem 2.

```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

arr = [1, 3, 5, 7, 9]
assert binary_search(arr, 7) == 3
assert binary_search(arr, 4) == -1
assert binary_search([], 1) == -1
assert all(binary_search(arr, v) == i for i, v in enumerate(arr))
print(binary_search(arr, 7))
```

```output
3
```

The standard library `bisect` module does the same for insertion points (`bisect_left`, `bisect_right`, `insort`).

```python
import bisect

scores = [10, 20, 20, 30]
print(bisect.bisect_left(scores, 20), bisect.bisect_right(scores, 20), bisect.bisect_left(scores, 25))
```

```output
1 3 3
```

### 3.2 Merge sort and quicksort

**Merge sort**: split in half, sort each half, merge: O(n log n) always, stable, O(n) extra space. **Quicksort**: choose a pivot, partition into smaller and larger, recurse: O(n log n) on average, O(n^2) worst case (bad pivots), usually in place and very fast in practice. Python's built-in `sorted` and `list.sort` use **Timsort**, a stable O(n log n) hybrid that is very fast on partly ordered data.

```python
import random

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

def quicksort(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    return (quicksort([x for x in a if x < pivot])
            + [x for x in a if x == pivot]
            + quicksort([x for x in a if x > pivot]))

random.seed(0)
data = [random.randint(0, 50) for _ in range(200)]
assert merge_sort(data) == quicksort(data) == sorted(data)
assert merge_sort([]) == [] and quicksort([1]) == [1]
print(merge_sort([5, 2, 9, 1, 5, 6]))
```

```output
[1, 2, 5, 5, 6, 9]
```

`sorted(items, key=..., reverse=...)` sorts by a key function and is stable, so multi-level sorts can be done by sorting repeatedly.

```python
people = [("ann", 30), ("bob", 25), ("cat", 30)]
print(sorted(people, key=lambda p: (-p[1], p[0])))
```

```output
[('ann', 30), ('cat', 30), ('bob', 25)]
```

> [!IMPORTANT]
> Interview (E5, M2): binary search needs sorted input and halves the range; merge sort is stable and O(n log n) with O(n) space; quicksort is O(n log n) on average and O(n^2) worst case.

## 4. Linked lists, stacks and queues (Intermediate)

A **linked list** is a chain of nodes, each holding a value and a reference to the next node. Inserting at the head is O(1); indexing is O(n).

### 4.1 Reverse a linked list and detect a cycle

Reversing walks the list once while redirecting each `next` pointer. **Floyd's tortoise and hare** detects a cycle: a slow pointer moves one step, a fast pointer two; if there is a loop they meet, in O(n) time and O(1) space.

```python
class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next

def from_list(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head

def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out

def reverse(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False

assert to_list(reverse(from_list([1, 2, 3, 4]))) == [4, 3, 2, 1]
assert reverse(None) is None
a = from_list([1, 2, 3])
assert has_cycle(a) is False
a.next.next.next = a            # tail points back to the head
assert has_cycle(a) is True
print(to_list(reverse(from_list([1, 2, 3]))))
```

```output
[3, 2, 1]
```

### 4.2 Stack: balanced parentheses

A **stack** is last-in first-out (a list with `append` and `pop`); a **queue** is first-in first-out (`collections.deque` with `append` and `popleft`). For brackets, push openers and require each closer to match the most recent opener. This is README problem 3.

```python
from collections import deque

def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

assert is_valid("{[()]}") and not is_valid("([)]")
assert is_valid("") and not is_valid("(") and not is_valid("]")

q = deque([1, 2, 3])
q.append(4)
print(q.popleft(), list(q), is_valid("{[()]}"))
```

```output
1 [2, 3, 4] True
```

> [!IMPORTANT]
> Interview (E4, M3, M4): reverse by redirecting pointers with `prev`; detect cycles with two speeds; use a stack for nested structure and a deque for a queue.

## 5. Sliding window, two pointers and intervals (Intermediate)

### 5.1 Sliding window

A **window** `[left, right]` over a sequence grows on the right and shrinks on the left to keep a condition true; each element enters and leaves once, so the cost is O(n). For the longest substring without repeats keep the last index seen of each character. This is README problem 5.

```python
def longest_unique(s):
    last, left, best = {}, 0, 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best

assert longest_unique("abcabcbb") == 3
assert longest_unique("bbbbb") == 1
assert longest_unique("pwwkew") == 3
assert longest_unique("") == 0
print(longest_unique("abcabcbb"))
```

```output
3
```

### 5.2 Merge overlapping intervals

Sort by start. Walk through: if the next interval starts before (or at) the current end they overlap, so extend the end; otherwise begin a new interval. O(n log n) for the sort. This is README problem 4.

```python
def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
assert merge_intervals([]) == []
assert merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]
print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
```

```output
[[1, 6], [8, 10], [15, 18]]
```

> [!IMPORTANT]
> Interview (M5, M6): sliding window for contiguous ranges with a condition; sort first for intervals.

## 6. Recursion and backtracking (Advanced)

**Recursion** solves a problem by solving smaller copies of it, with a **base case** to stop. Python limits depth (default about 1000; `sys.getrecursionlimit()`), so very deep recursion should be rewritten as a loop. **Backtracking** builds a solution step by step and undoes (backtracks) a step when it leads nowhere: choose, explore, un-choose. N-Queens places queens so none attack each other.

```python
def solve_n_queens(n):
    solutions, cols, diag1, diag2, placement = [], set(), set(), set(), []

    def place(row):
        if row == n:
            solutions.append(placement[:])
            return
        for col in range(n):
            if col in cols or row - col in diag1 or row + col in diag2:
                continue
            cols.add(col); diag1.add(row - col); diag2.add(row + col); placement.append(col)
            place(row + 1)
            cols.remove(col); diag1.remove(row - col); diag2.remove(row + col); placement.pop()

    place(0)
    return solutions

assert len(solve_n_queens(4)) == 2
assert len(solve_n_queens(6)) == 4
assert len(solve_n_queens(8)) == 92
print(solve_n_queens(4))
```

```output
[[1, 3, 0, 2], [2, 0, 3, 1]]
```

```python
def subsets(items):
    result = []
    def go(i, current):
        if i == len(items):
            result.append(current[:])
            return
        go(i + 1, current)                # skip item i
        current.append(items[i])
        go(i + 1, current)                # take item i
        current.pop()
    go(0, [])
    return result

assert len(subsets([1, 2, 3])) == 8
print(subsets([1, 2]))
```

```output
[[], [2], [1], [1, 2]]
```

> [!IMPORTANT]
> Interview (H5): N-Queens: place one queen per row, track used columns and diagonals in sets, recurse, and undo on return.

## 7. Dynamic programming (Advanced)

**Dynamic programming** (DP) solves problems with **overlapping subproblems** and **optimal substructure** by storing each subproblem's answer once. Two styles: **top-down** (recursion plus memoisation with `functools.cache`) and **bottom-up** (fill a table). Naive recursive Fibonacci is O(2^n); with memoisation it is O(n).

```python
from functools import cache

@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

assert fib(50) == 12586269025
print(fib(50))
```

```output
12586269025
```

### 7.1 0/1 knapsack

Choose items (each at most once) to maximise value within a weight capacity. `dp[w]` is the best value with capacity `w`; iterating capacities downwards ensures each item is used once. Time O(n * capacity), space O(capacity). This is README problem 6.

```python
def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for w in range(capacity, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[capacity]

assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
assert knapsack([], [], 10) == 0
assert knapsack([5], [10], 4) == 0
print(knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7))
```

```output
9
```

### 7.2 Longest common subsequence

`dp[i][j]` is the LCS length of the first `i` characters of `a` and first `j` of `b`: if the characters match, `1 + dp[i-1][j-1]`, otherwise the larger of dropping one character. O(len(a) * len(b)).

```python
def lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]

assert lcs("abcde", "ace") == 3
assert lcs("abc", "def") == 0
assert lcs("", "abc") == 0
print(lcs("AGGTAB", "GXTXAYB"))
```

```output
4
```

> [!IMPORTANT]
> Interview (H1, H4): define the state, the transition and the base case; start with a recursive solution, add memoisation, then convert to a table if asked to optimise space.

## 8. Graphs: BFS, DFS and shortest paths (Advanced)

A **graph** is nodes connected by edges; store it as an adjacency list (`dict` of lists). **BFS** (breadth-first search, a queue) explores level by level and finds the shortest path in an unweighted graph in O(V + E). **DFS** (depth-first search, recursion or a stack) goes deep first. **Dijkstra** finds shortest paths with non-negative weights using a priority queue (`heapq`) in O((V + E) log V).

```python
import heapq
from collections import deque

def bfs_shortest(graph, start, goal):
    queue, seen = deque([(start, [start])]), {start}
    while queue:
        node, path = queue.popleft()
        if node == goal:
            return path
        for nxt in graph.get(node, []):
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, path + [nxt]))
    return None

def dijkstra(graph, start):
    dist, heap = {start: 0}, [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist.get(node, float("inf")):
            continue
        for nxt, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(nxt, float("inf")):
                dist[nxt] = nd
                heapq.heappush(heap, (nd, nxt))
    return dist

def dfs(graph, node, seen=None):
    seen = set() if seen is None else seen
    seen.add(node)
    for nxt in graph.get(node, []):
        if nxt not in seen:
            dfs(graph, nxt, seen)
    return seen

g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
w = {"A": [("B", 1), ("C", 4)], "B": [("C", 2), ("D", 6)], "C": [("D", 3)], "D": []}
assert bfs_shortest(g, "A", "D") in (["A", "B", "D"], ["A", "C", "D"])
assert bfs_shortest(g, "D", "A") is None
assert dijkstra(w, "A") == {"A": 0, "B": 1, "C": 3, "D": 6}
assert dfs(g, "A") == {"A", "B", "C", "D"}
print(bfs_shortest(g, "A", "D"), dijkstra(w, "A"))
```

```output
['A', 'B', 'D'] {'A': 0, 'B': 1, 'C': 3, 'D': 6}
```

> [!IMPORTANT]
> Interview (H2): BFS for unweighted shortest paths, Dijkstra with a min-heap for non-negative weights (negative weights need Bellman-Ford).

## 9. Heaps, tries and the LRU cache (Advanced)

### 9.1 Heaps

`heapq` implements a **min-heap** in a list: `heappush`, `heappop` and `heapify` are O(log n), O(log n) and O(n); `nlargest(k, data)` finds the k largest. For a max-heap push negated values.

```python
import heapq

nums = [5, 1, 8, 3, 9, 2]
heap = []
for n in nums:
    heapq.heappush(heap, n)
print([heapq.heappop(heap) for _ in range(3)], heapq.nlargest(2, nums))
```

```output
[1, 2, 3] [9, 8]
```

### 9.2 Trie for prefix search

A **trie** stores strings character by character in a tree so all words sharing a prefix share a path. Insert and prefix lookup cost O(length of the word), independent of the number of words.

```python
class Trie:
    def __init__(self):
        self.children, self.is_word = {}, False

    def insert(self, word):
        node = self
        for ch in word:
            node = node.children.setdefault(ch, Trie())
        node.is_word = True

    def _find(self, prefix):
        node = self
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def contains(self, word):
        node = self._find(word)
        return bool(node and node.is_word)

    def with_prefix(self, prefix):
        node, out = self._find(prefix), []
        def walk(n, path):
            if n.is_word:
                out.append(path)
            for ch in sorted(n.children):
                walk(n.children[ch], path + ch)
        if node:
            walk(node, prefix)
        return out

t = Trie()
for word in ("car", "card", "care", "dog"):
    t.insert(word)
assert t.contains("car") and not t.contains("ca")
assert t.with_prefix("car") == ["car", "card", "care"] and t.with_prefix("x") == []
print(t.with_prefix("car"))
```

```output
['car', 'card', 'care']
```

### 9.3 LRU cache with O(1) operations

A **least recently used** cache evicts the entry unused for the longest time. A hash map gives O(1) lookup and a doubly linked list gives O(1) reordering; `collections.OrderedDict` provides both (`move_to_end`, `popitem(last=False)`).

```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity, self.data = capacity, OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)

cache = LRUCache(2)
cache.put("a", 1); cache.put("b", 2)
assert cache.get("a") == 1
cache.put("c", 3)                         # evicts "b"
assert cache.get("b") == -1 and cache.get("c") == 3 and cache.get("a") == 1
print(list(cache.data))
```

```output
['c', 'a']
```

> [!IMPORTANT]
> Interview (H3, H6): LRU = hash map + ordering structure for O(1) get and put; a trie shares prefixes so lookups cost O(word length).

## 10. A method for solving unfamiliar problems (Beginner)

1. **Restate** the problem and ask about input size, duplicates, negatives, empty input and what to return when there is no answer.
2. **Work an example** by hand, then a tricky one (empty, single element, all equal).
3. **State brute force** and its complexity, even if slow.
4. **Find the bottleneck** and pick a pattern: hash map (lookup), two pointers or sliding window (ranges), sorting, stack (nesting), heap (top-k), BFS (shortest unweighted path), recursion or DP (overlapping choices).
5. **Code** cleanly with meaningful names.
6. **Test** with your examples and edge cases; **trace** one by hand.
7. **State complexity** (time and space) and discuss trade-offs.

| Clue in the statement | Try |
|---|---|
| "pair that sums to", "have I seen" | hash map or set |
| sorted array, "find position" | binary search or two pointers |
| "substring" or "subarray" with a condition | sliding window |
| "k largest", "kth" | heap |
| nested or matching symbols | stack |
| "number of ways", "maximum value" with choices | dynamic programming |
| "all combinations", "all arrangements" | backtracking |
| connected, shortest path, grid | BFS, DFS, Dijkstra |

## 11. Production-grade practices (Production)

- **Use the standard library first.** `sorted`, `heapq`, `bisect`, `collections` (`Counter`, `deque`, `defaultdict`, `OrderedDict`), `itertools` and `functools.cache` are battle-tested and implemented in C.
- **Choose data structures by the operations you need**: membership `set`/`dict`; FIFO `deque`; priority `heapq`; sorted lookups `bisect`.
- **Measure before optimising** with `timeit` or a profiler; improve the algorithm before micro-optimising.
- **Guard recursion.** Python's default limit is about 1000 frames; convert deep recursion to loops or an explicit stack.
- **Validate inputs** (types, ranges, empty), document complexity in the docstring, and make functions pure so they are easy to test.
- **Know the memory cost**: building a huge list or DP table can exceed memory; stream with generators or keep only the last row.
- **Test edge cases and compare with a brute force** on random inputs (property-style testing).

```python
import random
import timeit

def two_sum_fast(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return sorted([seen[target - n], i])
        seen[n] = i

def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

random.seed(1)
for _ in range(500):
    nums = random.sample(range(-50, 50), 8)
    a, b = random.sample(range(8), 2)
    target = nums[a] + nums[b]
    fast, brute = two_sum_fast(nums, target), two_sum_brute(nums, target)
    assert nums[fast[0]] + nums[fast[1]] == nums[brute[0]] + nums[brute[1]] == target

big = list(range(2000))
slow_t = timeit.timeit(lambda: two_sum_brute(big, 3997), number=1)
fast_t = timeit.timeit(lambda: two_sum_fast(big, 3997), number=1)
print("randomised comparison passed; hash map faster:", fast_t < slow_t)
```

```output
randomised comparison passed; hash map faster: True
```

## 12. AI engineer's lens

### 12.1 Top-k similarity search with a heap

Retrieval compares a query vector with stored vectors using **cosine similarity** (how close the directions are). `heapq.nlargest` keeps only k candidates: O(n log k).

```python
import heapq
import math

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

docs = {"cats": [1.0, 0.1, 0.0], "dogs": [0.9, 0.3, 0.1], "stocks": [0.0, 0.2, 1.0], "bonds": [0.1, 0.1, 0.9]}
query = [1.0, 0.2, 0.0]
top = heapq.nlargest(2, docs, key=lambda name: cosine(query, docs[name]))
print(top)
```

```output
['cats', 'dogs']
```

### 12.2 Chunking text with a sliding window and overlap

Long documents are split into overlapping windows of tokens so context is not cut mid-thought.

```python
def chunk_tokens(tokens, size, overlap):
    if not 0 <= overlap < size:
        raise ValueError("overlap must be smaller than size")
    step = size - overlap
    return [tokens[i:i + size] for i in range(0, max(len(tokens) - overlap, 1), step)]

tokens = "a b c d e f g h".split()
chunks = chunk_tokens(tokens, size=4, overlap=1)
print(chunks)
assert chunks[0][-1] == chunks[1][0]
```

```output
[['a', 'b', 'c', 'd'], ['d', 'e', 'f', 'g'], ['g', 'h']]
```

### 12.3 Deduplicating a dataset with hashing

```python
import hashlib

def dedupe(texts):
    seen, out = set(), []
    for text in texts:
        key = hashlib.sha256(" ".join(text.lower().split()).encode("utf-8")).hexdigest()
        if key not in seen:
            seen.add(key)
            out.append(text)
    return out

print(dedupe(["Hello  world", "hello world", "Goodbye"]))
```

```output
['Hello  world', 'Goodbye']
```

### 12.4 Pipeline order with a topological sort

A data pipeline is a DAG (directed acyclic graph) of steps with dependencies. Kahn's algorithm (BFS on in-degrees) gives a valid run order and detects cycles; the standard library offers `graphlib.TopologicalSorter`.

```python
from graphlib import TopologicalSorter, CycleError

pipeline = {"train": {"features", "labels"}, "features": {"clean"}, "labels": {"clean"}, "evaluate": {"train"}, "clean": set()}
order = list(TopologicalSorter(pipeline).static_order())
print(order[0], order[-1], order.index("train") > order.index("features"))

try:
    list(TopologicalSorter({"a": {"b"}, "b": {"a"}}).static_order())
except CycleError:
    print("cycle detected")
```

```output
clean evaluate True
cycle detected
```

### 12.5 Fuzzy matching with edit distance

**Edit distance** (Levenshtein) is the minimum number of insertions, deletions and substitutions to turn one string into another: a DP over two prefixes. It powers spell correction and fuzzy search.

```python
def edit_distance(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

assert edit_distance("kitten", "sitting") == 3
assert edit_distance("", "abc") == 3
words = ["transformer", "tokenizer", "optimizer"]
print(min(words, key=lambda w: edit_distance("tokenzer", w)))
```

```output
tokenizer
```

### 12.6 Caching prompt results with LRU

```python
from functools import lru_cache

calls = 0

@lru_cache(maxsize=2)
def answer(prompt):
    global calls
    calls += 1
    return prompt[::-1]

for p in ("a", "b", "a", "c", "b"):
    answer(p)
print(calls, answer.cache_info().hits)
```

```output
4 1
```

## 13. Capstone project

A mini search engine: tokenise documents, build an **inverted index** (word to set of document ids), rank by how many query words match, return the top k with a heap, cache repeated queries with an LRU and offer prefix autocomplete with a trie.

```python
import heapq
import re
from collections import OrderedDict, defaultdict

class LRU:
    def __init__(self, capacity):
        self.capacity, self.data = capacity, OrderedDict()

    def get(self, key):
        if key in self.data:
            self.data.move_to_end(key)
            return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)

class Trie:
    def __init__(self):
        self.children, self.end = {}, False

    def add(self, word):
        node = self
        for ch in word:
            node = node.children.setdefault(ch, Trie())
        node.end = True

    def complete(self, prefix):
        node = self
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return []
        out = []
        def walk(n, path):
            if n.end:
                out.append(path)
            for ch in sorted(n.children):
                walk(n.children[ch], path + ch)
        walk(node, prefix)
        return out

class SearchEngine:
    def __init__(self, docs):
        self.docs, self.index, self.trie = docs, defaultdict(set), Trie()
        self.cache, self.cache_hits = LRU(2), 0
        for doc_id, text in docs.items():
            for word in self.tokenise(text):
                self.index[word].add(doc_id)
                self.trie.add(word)

    @staticmethod
    def tokenise(text):
        return re.findall(r"[a-z0-9]+", text.lower())

    def search(self, query, k=2):
        key = (" ".join(self.tokenise(query)), k)
        cached = self.cache.get(key)
        if cached is not None:
            self.cache_hits += 1
            return cached
        scores = defaultdict(int)
        for word in set(self.tokenise(query)):
            for doc_id in self.index.get(word, ()):
                scores[doc_id] += 1
        top = heapq.nsmallest(k, scores, key=lambda d: (-scores[d], d))
        self.cache.put(key, top)
        return top

docs = {1: "Python generators are lazy", 2: "Lazy evaluation in Python", 3: "Binary search is fast", 4: "Python search tricks"}
engine = SearchEngine(docs)
assert engine.search("python lazy") == [1, 2]
assert engine.search("Python  LAZY") == [1, 2] and engine.cache_hits == 1
assert engine.search("binary") == [3]
assert engine.search("nothing here") == []
assert engine.trie.complete("sea") == ["search"]
assert engine.trie.complete("zzz") == []
print(engine.search("python search"), engine.trie.complete("la"))
```

```output
[4, 1] ['lazy']
```

## 14. Solving this section's programming problems

### 1. Two Sum

**Question**
Given an array of integers `nums` and an integer `target`, return the indices of the two numbers that add up to `target`.

Exactly one solution exists, and the same element cannot be used twice.

The answer may be returned in any order. Aim for O(n) time.

**Example**
- Input: `nums = [2, 7, 11, 15], target = 9`
- Output: `[0, 1]`

**Hints.** (1) For each number you need `target - number`; searching a list for it is O(n). (2) A dictionary from value to index makes that lookup O(1). (3) One pass: check the dictionary first, then store the current value (so an element is never paired with itself).

**Edge cases.** Duplicates (`[3, 3]`, target 6), negative numbers, zero, target made from the first and last items.

**Complexity.** O(n) time, O(n) space (brute force is O(n^2) time, O(1) space).

<details>
<summary>Reference solution</summary>

```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        j = seen.get(target - n)
        if j is not None:
            return [j, i]
        seen[n] = i

assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 3], 6) == [0, 1]
assert two_sum([-1, -2, -3, -4], -6) == [1, 3]
assert two_sum([0, 4, 3, 0], 0) == [0, 3]
print(two_sum([2, 7, 11, 15], 9))
```

```output
[0, 1]
```

</details>


### 2. Binary Search

**Question**
Given a sorted array `arr` and a value `target`, return the index of `target`.

If it is not present, return `-1`. The solution must run in O(log n) time.

**Example**
- Input: `arr = [1, 3, 5, 7, 9], target = 7`
- Output: `3`

**Hints.** (1) Keep two bounds `lo` and `hi`. (2) Compare the middle element with the target and discard the half that cannot contain it. (3) Loop while `lo <= hi`; return `-1` when the bounds cross.

**Edge cases.** Empty array, one element, target smaller than all or larger than all, duplicate values (any matching index is accepted here).

**Complexity.** O(log n) time, O(1) space.

<details>
<summary>Reference solution</summary>

```python
import bisect

def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

def binary_search_bisect(arr, target):
    i = bisect.bisect_left(arr, target)
    return i if i < len(arr) and arr[i] == target else -1

arr = [1, 3, 5, 7, 9]
for fn in (binary_search, binary_search_bisect):
    assert fn(arr, 7) == 3 and fn(arr, 1) == 0 and fn(arr, 9) == 4
    assert fn(arr, 4) == -1 and fn(arr, 0) == -1 and fn(arr, 10) == -1
    assert fn([], 1) == -1 and fn([5], 5) == 0
print(binary_search(arr, 7))
```

```output
3
```

</details>


### 3. Valid Parentheses

**Question**
Given a string containing only `()`, `[]` and `{}`, determine whether it is valid.

Every opening bracket must be closed by the same type of bracket, and in the correct order.

**Example**
- Input: `s = "{[()]}"`, `s = "([)]"`
- Output: `True`, `False`

**Hints.** (1) Closers must match the most recent unmatched opener: last in, first out. (2) Push openers on a list; on a closer pop and compare. (3) The string is valid only if the stack is empty at the end.

**Edge cases.** Empty string (valid), a closer first, leftover openers, odd length (can never be valid).

**Complexity.** O(n) time, O(n) space.

<details>
<summary>Reference solution</summary>

```python
def is_valid(s):
    match = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in match:
            if not stack or stack.pop() != match[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

assert is_valid("{[()]}") is True
assert is_valid("([)]") is False
assert is_valid("") is True
assert is_valid("]") is False and is_valid("((") is False and is_valid("()[]{}") is True
print(is_valid("{[()]}"), is_valid("([)]"))
```

```output
True False
```

</details>


### 4. Merge Intervals

**Question**
Given a list of intervals `[start, end]`, merge all overlapping intervals.

Return the non-overlapping intervals that cover the same ranges, sorted by start.

**Example**
- Input: `intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]`
- Output: `[[1, 6], [8, 10], [15, 18]]`

**Hints.** (1) Overlap is easiest to see when sorted by start. (2) Keep a result list; compare each interval's start with the last result's end. (3) If they overlap extend the end with `max`; otherwise append a new interval.

**Edge cases.** Empty list, touching intervals (`[1, 4]` and `[4, 5]` merge), one interval inside another, unsorted input.

**Complexity.** O(n log n) time for the sort, O(n) space.

<details>
<summary>Reference solution</summary>

```python
def merge_intervals(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result

assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]
assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
assert merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]
assert merge_intervals([]) == []
print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
```

```output
[[1, 6], [8, 10], [15, 18]]
```

</details>


### 5. Longest Substring Without Repeating Characters

**Question**
Given a string `s`, return the length of the longest substring that contains no repeated characters.

Use a sliding window to solve it in O(n) time.

**Example**
- Input: `s = "abcabcbb"`
- Output: `3` (the substring `"abc"`)

**Hints.** (1) A brute force checks every substring: O(n^3) or O(n^2). (2) Keep a window `[left, right]` that never contains a repeat. (3) Remember the last index of each character; when you meet a repeat inside the window move `left` just past it.

**Edge cases.** Empty string, all identical characters, repeat outside the current window (do not move `left` backwards), non-letters.

**Complexity.** O(n) time, O(k) space for k distinct characters.

<details>
<summary>Reference solution</summary>

```python
def length_of_longest_substring(s):
    last, left, best = {}, 0, 0
    for right, ch in enumerate(s):
        if last.get(ch, -1) >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best

assert length_of_longest_substring("abcabcbb") == 3
assert length_of_longest_substring("bbbbb") == 1
assert length_of_longest_substring("pwwkew") == 3
assert length_of_longest_substring("abba") == 2
assert length_of_longest_substring("") == 0
print(length_of_longest_substring("abcabcbb"))
```

```output
3
```

</details>


### 6. 0/1 Knapsack

**Question**
You are given `weights`, `values` and a `capacity`. Each item can be taken at most once.

Return the maximum total value that fits within the capacity.

**Example**
- Input: `weights = [1, 3, 4, 5], values = [1, 4, 5, 7], capacity = 7`
- Output: `9` (take the items with weights 3 and 4)

**Hints.** (1) Greedy by value-to-weight ratio is wrong for 0/1 choices. (2) Let `dp[w]` be the best value for capacity `w`. (3) For each item update `dp[w] = max(dp[w], dp[w - weight] + value)` going from high `w` to low so the item is used at most once.

**Edge cases.** Capacity 0, an item heavier than the capacity, no items, all items fit.

**Complexity.** O(n * capacity) time, O(capacity) space.

<details>
<summary>Reference solution</summary>

```python
def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for w in range(capacity, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[capacity]

def knapsack_bruteforce(weights, values, capacity):
    best = 0
    for mask in range(1 << len(weights)):
        w = sum(weights[i] for i in range(len(weights)) if mask >> i & 1)
        if w <= capacity:
            best = max(best, sum(values[i] for i in range(len(weights)) if mask >> i & 1))
    return best

assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 0) == 0
assert knapsack([10], [5], 3) == 0
assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == knapsack_bruteforce([1, 3, 4, 5], [1, 4, 5, 7], 7)
print(knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7))
```

```output
9
```

</details>


### Practice tasks from the README

The README asks for each algorithm in its own `.py` file with tests. Use this layout and run each file directly; every chapter block above is already a complete file with asserts.

```text
algorithms/
  two_sum.py
  binary_search.py
  valid_parentheses.py
  merge_intervals.py
  longest_substring.py
  knapsack.py
  test_all.py        # optional: pytest wrappers (see tutorial 11)
```

A small harness that runs several functions against a table of cases keeps the files uniform:

```python
def check(fn, cases):
    for args, expected in cases:
        got = fn(*args)
        assert got == expected, f"{fn.__name__}{args}: expected {expected}, got {got}"
    return f"{fn.__name__}: {len(cases)} cases ok"

def reverse_words(s):
    return " ".join(reversed(s.split()))

print(check(reverse_words, [(("a b c",), "c b a"), (("  hi  there ",), "there hi"), (("",), "")]))
```

```output
reverse_words: 3 cases ok
```

## 15. Interview Q&A

### Easy

### Easy

#### Two Sum: find indices of two numbers that add to a target.

**Short answer.** Brute force checks all pairs (O(n^2)). Store each number's index in a dictionary and look up `target - n` as you scan: O(n) time, O(n) space (see chapter 2.1).

**Go deeper:** [Chapter 2](#2-arrays-strings-and-hashing-beginner)


#### Check whether a string is a valid palindrome.

**Short answer.** Compare characters from both ends moving inward, skipping non-alphanumerics and ignoring case: O(n) time, O(1) space (chapter 2.2).

**Go deeper:** [Chapter 2](#2-arrays-strings-and-hashing-beginner)


#### Find the maximum and second maximum in a list.

**Short answer.** Scan once keeping `first` and `second`; update `second` to the old `first` when a new maximum appears, otherwise compare with `second`, ignoring duplicates of the maximum (chapter 2.3). Sorting also works in O(n log n).

**Go deeper:** [Chapter 2](#2-arrays-strings-and-hashing-beginner)


#### Reverse a linked list.

**Short answer.** Walk the list with a `prev` pointer: save `next`, point `node.next` at `prev`, advance both. O(n) time, O(1) space (chapter 4.1).

**Go deeper:** [Chapter 4](#4-linked-lists-stacks-and-queues-intermediate)


#### Implement binary search.

**Short answer.** On a sorted array keep `lo` and `hi`, test the middle and discard half each step; return the index or `-1`. O(log n) time (chapter 3.1); `bisect` is the library version.

**Go deeper:** [Chapter 3](#3-searching-and-sorting-intermediate)


### Medium

### Medium

#### Explain Big-O notation and give examples for O(1), O(n), O(n log n) and O(n^2).

**Short answer.** Big-O is the growth rate of time or space with input size, ignoring constants: O(1) `d[k]`, O(n) scanning a list, O(n log n) sorting, O(n^2) nested loops over the same input.

**Go deeper:** [Chapter 1](#1-complexity-and-big-o-beginner)


#### Implement merge sort and quicksort.

**Short answer.** Merge sort splits, sorts halves recursively and merges: always O(n log n), stable, O(n) extra space. Quicksort partitions around a pivot and recurses: O(n log n) average, O(n^2) worst case, usually in place. Both are implemented in chapter 3.2.

**Go deeper:** [Chapter 3](#3-searching-and-sorting-intermediate)


#### Detect a cycle in a linked list.

**Short answer.** Floyd's algorithm: a slow pointer moves one step, a fast pointer two; if they ever meet there is a cycle, otherwise the fast pointer reaches `None`. O(n) time, O(1) space (chapter 4.1).

**Go deeper:** [Chapter 4](#4-linked-lists-stacks-and-queues-intermediate)


#### Validate balanced parentheses with a stack.

**Short answer.** Push openers on a stack; on a closer pop and compare it with the matching opener; the string is valid if every closer matched and the stack ends empty (chapter 4.2).

**Go deeper:** [Chapter 4](#4-linked-lists-stacks-and-queues-intermediate)


#### Find the longest substring without repeating characters (sliding window).

**Short answer.** Keep a window `[left, right]` and a map of each character's last index; on a repeat inside the window move `left` past the earlier occurrence; track the maximum length. O(n) (chapter 5.1).

**Go deeper:** [Chapter 5](#5-sliding-window-two-pointers-and-intervals-intermediate)


#### Merge overlapping intervals.

**Short answer.** Sort by start; for each interval, if it starts at or before the previous end extend that end with `max`, otherwise start a new interval. O(n log n) (chapter 5.2).

**Go deeper:** [Chapter 5](#5-sliding-window-two-pointers-and-intervals-intermediate)


### Hard

### Hard

#### Solve the 0/1 knapsack problem using dynamic programming.

**Short answer.** Let `dp[w]` be the best value with capacity `w`; for each item iterate `w` downwards and set `dp[w] = max(dp[w], dp[w - weight] + value)`. O(n * capacity) time, O(capacity) space (chapter 7.1).

**Go deeper:** [Chapter 7](#7-dynamic-programming-advanced)


#### Find the shortest path in a graph (BFS and Dijkstra).

**Short answer.** Unweighted graphs: BFS with a queue finds the fewest edges in O(V + E). Weighted with non-negative weights: Dijkstra with a min-heap of `(distance, node)` in O((V + E) log V) (chapter 8).

**Go deeper:** [Chapter 8](#8-graphs-bfs-dfs-and-shortest-paths-advanced)


#### Implement an LRU cache with O(1) operations.

**Short answer.** Use a hash map for O(1) lookup plus an ordering structure for O(1) recency updates; in Python `OrderedDict` with `move_to_end` and `popitem(last=False)`, or a dict plus a doubly linked list (chapter 9.3).

**Go deeper:** [Chapter 9](#9-heaps-tries-and-the-lru-cache-advanced)


#### Find the longest common subsequence.

**Short answer.** Build a table where `dp[i][j]` is the LCS of the first `i` and `j` characters: match gives `dp[i-1][j-1] + 1`, otherwise the larger neighbour. O(m * n) time (chapter 7.2).

**Go deeper:** [Chapter 7](#7-dynamic-programming-advanced)


#### Solve N-Queens using backtracking.

**Short answer.** Place one queen per row, track used columns and both diagonals in sets, recurse to the next row and undo the placement on return. The solution counts are 2, 4, 92 for n = 4, 6, 8 (chapter 6).

**Go deeper:** [Chapter 6](#6-recursion-and-backtracking-advanced)


#### Design a trie and use it for prefix search.

**Short answer.** Each node holds a dictionary of children and an end-of-word flag; insertion and prefix lookup cost O(length); collect words under the prefix node with a depth-first walk (chapter 9.2).

**Go deeper:** [Chapter 9](#9-heaps-tries-and-the-lru-cache-advanced)


## 16. Cheat sheet, common mistakes and further reading

| Structure or call | Cost |
|---|---|
| `list[i]`, `list.append`, `dict[k]`, `set` membership | O(1) (average) |
| `x in list`, `list.index`, `list.remove` | O(n) |
| `list.insert(0, x)`, `list.pop(0)` | O(n) (use `deque`) |
| `sorted`, `list.sort` | O(n log n), stable |
| `heapq.heappush` / `heappop` | O(log n) |
| `bisect.bisect_left` | O(log n) |
| BFS / DFS | O(V + E) |
| Dijkstra with heap | O((V + E) log V) |

| Pattern | Typical use |
|---|---|
| Hash map | pairs, counting, de-duplication |
| Two pointers | sorted arrays, palindromes |
| Sliding window | substrings and subarrays with a condition |
| Stack | nesting, undo, monotonic problems |
| Heap | top-k, merging sorted streams |
| BFS | shortest path, levels |
| DP | optimal choices with overlapping subproblems |
| Backtracking | permutations, combinations, constraint puzzles |

### Common mistakes

1. Jumping to code before restating the problem and testing an example.
2. Off-by-one errors in binary search bounds (`lo <= hi`, `mid + 1`, `mid - 1`).
3. Using `list.pop(0)` as a queue. Use `deque`.
4. Mutating a list while iterating over it.
5. Forgetting empty input, single element and duplicates.
6. Mutable default arguments in recursive helpers.
7. Greedy choices for 0/1 knapsack. Use DP.
8. Not marking visited nodes in graph search (infinite loops).
9. Using BFS for weighted graphs. Use Dijkstra.
10. Deep recursion beyond the recursion limit.
11. Sorting inside a loop (accidental O(n^2 log n)).
12. Reusing an item in 0/1 knapsack by iterating capacities upward.
13. Building strings with `+=` in a loop. Use `join`.
14. Claiming a complexity without justifying it. State it and explain.

### Further reading

- [Time complexity of Python operations](https://wiki.python.org/moin/TimeComplexity)
- [heapq](https://docs.python.org/3/library/heapq.html), [bisect](https://docs.python.org/3/library/bisect.html) and [collections](https://docs.python.org/3/library/collections.html)
- [graphlib](https://docs.python.org/3/library/graphlib.html)
- [Sorting HOWTO](https://docs.python.org/3/howto/sorting.html)

### Related sections

02-data-structures, 04-functions, 08-iterators-generators-decorators, 11-testing-and-debugging
