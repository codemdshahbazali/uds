# 02 - Data Structures: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who can write variables, `if`, `for` and functions, and anyone preparing for data-structure questions in an interview.
> **Python version:** 3.12 or newer. Every example uses only the standard library.
> **Self-contained:** every `python` block is a complete program; the `output` block under it is what it prints.
> Practice questions for this section live in the [README](README.md).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every example yourself and compare your result with the `output` block.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in the [README](README.md), then compare with chapter 16.

Chapter tags tell you the level: **Beginner** needs only basic Python, **Intermediate** covers behaviour that causes real bugs, **Advanced** covers internals and design questions that interviewers probe.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup](#0-setup)
- [1. Choosing a container (Beginner)](#1-choosing-a-container-beginner)
- [2. Lists (Beginner)](#2-lists-beginner)
- [3. Tuples and named tuples (Beginner)](#3-tuples-and-named-tuples-beginner)
- [4. Sets (Beginner)](#4-sets-beginner)
- [5. Dictionaries (Beginner)](#5-dictionaries-beginner)
- [6. Comprehensions, unpacking and flattening (Intermediate)](#6-comprehensions-unpacking-and-flattening-intermediate)
- [7. Copying: shallow vs deep (Intermediate)](#7-copying-shallow-vs-deep-intermediate)
- [8. The collections module (Intermediate)](#8-the-collections-module-intermediate)
- [9. Sorting and key functions (Intermediate)](#9-sorting-and-key-functions-intermediate)
- [10. Time complexity of containers (Intermediate)](#10-time-complexity-of-containers-intermediate)
- [11. LRU cache from scratch (Advanced)](#11-lru-cache-from-scratch-advanced)
- [12. Dict internals and changing a container while looping (Advanced)](#12-dict-internals-and-changing-a-container-while-looping-advanced)
- [13. Production-grade practices](#13-production-grade-practices)
- [14. AI engineer's lens](#14-ai-engineers-lens)
- [15. Capstone project](#15-capstone-project)
- [16. Solving this section's programming problems](#16-solving-this-sections-programming-problems)
- [17. Interview Q&A](#17-interview-qa)
- [18. Cheat sheet, common mistakes and further reading](#18-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

You only need Python 3.12 or newer; nothing to install. Installation and virtual environments are covered in [section 01](../01-basics/tutorial.md). Check your version:

```powershell
python --version
```

```bash
python3 --version
```

Save this as `check_setup.py` and run `python check_setup.py`:

```python
import sys

print("Python 3.12 or newer:", sys.version_info >= (3, 12))
```

```output
Python 3.12 or newer: True
```

## 1. Choosing a container (Beginner)

### 1.1 Analogy: four kinds of storage

- A **list** is a shopping list: ordered, you can cross things out and add more.
- A **tuple** is a printed boarding pass: ordered, but fixed once printed.
- A **set** is a bag of unique stickers: no order, no duplicates, instant "do I have this one?".
- A **dict** is a phone book: look up a value by its name (the key).

A **container** is an object that holds other objects. The four built-in ones:

```python
shopping = ["milk", "eggs", "milk"]          # list
point = (3, 4)                               # tuple
unique = {"milk", "eggs"}                    # set
prices = {"milk": 1.20, "eggs": 2.50}        # dict

print(type(shopping).__name__, len(shopping))
print(type(point).__name__, len(point))
print(type(unique).__name__, len(unique))
print(type(prices).__name__, len(prices))
```

| | list | tuple | set | dict |
|---|------|-------|-----|------|
| Ordered | yes | yes | no | yes (insertion order) |
| Changeable (mutable) | yes | no | yes | yes |
| Duplicates | allowed | allowed | no | keys unique |
| Access by | position | position | membership test | key |
| Literal | `[1, 2]` | `(1, 2)` | `{1, 2}` | `{"a": 1}` |

> [!NOTE]
> `{}` is an empty **dict**, not an empty set. Use `set()` for an empty set.

### 1.2 Picking the right one

Ask three questions: Do I need order? Will it change? Do I look things up by a name or just check membership?

```python
scores = [88, 92, 75]         # ordered and changing -> list
scores.append(60)
seen_ids = {101, 102}         # "have I seen it?" -> set
print(101 in seen_ids, 999 in seen_ids)
stock = {"apple": 5}          # looked up by name -> dict
print(stock["apple"])
```

```output
True False
5
```

**Common mistake:** using a list for membership checks on big data (`if x in big_list`). That scans the whole list each time; a set answers instantly (chapter 10).

**Your turn:** which container fits "map each country code to its capital city"?

<details>
<summary>Answer</summary>

A dict, because you look values up by a key.

```python
capitals = {"FR": "Paris", "DE": "Berlin"}
print(capitals["FR"])
```

</details>

## 2. Lists (Beginner)

### 2.1 Analogy: a numbered to-do list

A list is a to-do list where every line has a number starting at 0. You can read any line, change it, add lines and cross them out.

```python
tasks = ["write", "test", "ship"]
print(tasks[0], tasks[-1])     # first and last
print(tasks[0:2])              # slice: positions 0 and 1
tasks[1] = "review"            # change an item
print(tasks, len(tasks))
```

Reading it: indexes start at 0, negative indexes count from the end, and a slice `a:b` includes `a` but stops before `b`.

### 2.2 append, extend and insert

- `append(x)` adds **one item** at the end.
- `extend(items)` adds **each item** of another iterable at the end.
- `insert(i, x)` puts one item at position `i`, shifting the rest right.

```python
nums = [1, 2]
nums.append([3, 4])      # one item that happens to be a list
print(nums)

nums = [1, 2]
nums.extend([3, 4])      # items are added one by one
print(nums)

nums.insert(0, 99)       # at the front
print(nums)
```

```output
[1, 2, [3, 4]]
[1, 2, 3, 4]
[99, 1, 2, 3, 4]
```

**Common mistake:** `append` when you meant `extend`, which creates a nested list. Also, these methods return `None`, so `nums = nums.append(5)` destroys your list reference.

**Your turn:** starting from `a = [1, 2]`, produce `[0, 1, 2, 3, 4]` using `insert` and `extend`.

<details>
<summary>Answer</summary>

```python
a = [1, 2]
a.insert(0, 0)
a.extend([3, 4])
print(a)
```

</details>

### 2.3 Removing and searching

```python
fruits = ["apple", "pear", "fig", "pear"]
fruits.remove("pear")        # removes the first match only
last = fruits.pop()          # removes and returns the last item
del fruits[0]                # remove by position
print(fruits, last)
print(["a", "b", "c"].index("c"), "b" in ["a", "b"])
```

```output
['fig'] pear
2 True
```

`remove` and `index` raise `ValueError` when the item is missing; check with `in` first or catch the error.

**Common mistake:** calling `pop(0)` in a loop to use a list as a queue. It shifts every item each time (chapter 8 shows `deque`).

### 2.4 List comprehensions

A **list comprehension** builds a new list from a loop in one expression: `[expression for item in iterable if condition]`. Read it as "give me the expression, for each item, but only when the condition is true".

```python
nums = [1, 2, 3, 4, 5, 6]
squares = [n * n for n in nums]
even_squares = [n * n for n in nums if n % 2 == 0]
print(squares)
print(even_squares)

# The same thing as a plain loop:
result = []
for n in nums:
    if n % 2 == 0:
        result.append(n * n)
print(result == even_squares)
```

```output
[1, 4, 9, 16, 25, 36]
[4, 16, 36]
True
```

> [!TIP]
> If the comprehension needs nested conditions or does not fit on one readable line, use a normal loop.

**Common mistake:** putting `else` at the end. A filter goes at the end (`if cond`); a choice between two values goes at the front: `[a if cond else b for x in xs]`.

**Your turn:** from `words = ["hi", "hello", "yo", "hey"]` build the list of words longer than 2 letters, uppercased.

<details>
<summary>Answer</summary>

```python
words = ["hi", "hello", "yo", "hey"]
print([w.upper() for w in words if len(w) > 2])
```

</details>

## 3. Tuples and named tuples (Beginner)

### 3.1 Analogy: a sealed envelope

A tuple is a sealed envelope with a few items inside. You can read them, but you cannot swap them out. That makes tuples ideal for records and for dict keys.

```python
point = (3, 4)
x, y = point                   # unpacking
print(x, y, point[0])

single = (5,)                  # the comma makes it a tuple
print(type(single).__name__, type((5)).__name__)

try:
    point[0] = 10
except TypeError as error:
    print("TypeError:", error)
```

```output
3 4 3
tuple int
TypeError: 'tuple' object does not support item assignment
```

Tuples compare item by item, so `sorted(players, key=lambda p: (-p[1], p[0]))` sorts by score descending, then name.

> [!NOTE]
> A tuple is immutable, but if it holds a mutable item (a list) that inner item can still change. Immutable means "the tuple cannot point at different items".

**Common mistake:** `(5)` is just the number 5 in parentheses. A one-item tuple needs a trailing comma.

### 3.2 Named tuples

Plain tuples make you remember that index 1 means "score". A `namedtuple` gives positions names while staying a light tuple.

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y, p[0])
print(p)
print(p._replace(x=10))        # tuples are immutable: this makes a new one
print(p._asdict())
```

```output
3 4 3
Point(x=3, y=4)
Point(x=10, y=4)
{'x': 3, 'y': 4}
```

> [!TIP]
> For records with defaults, type hints or methods, prefer a `@dataclass(frozen=True)` (chapter 13).

**Your turn:** create a `Pet` named tuple with `name` and `age`, and print the name of `Pet("Rex", 3)`.

<details>
<summary>Answer</summary>

```python
from collections import namedtuple

Pet = namedtuple("Pet", ["name", "age"])
print(Pet("Rex", 3).name)
```

</details>

## 4. Sets (Beginner)

### 4.1 Analogy: a bag of unique stickers

Putting the same sticker in twice changes nothing, and finding out whether you own one is instant. A set stores unique **hashable** items (chapter 5 explains the word).

```python
tags = {"python", "data", "python"}
print(len(tags))
tags.add("ai")
tags.discard("missing")        # no error if absent
print(sorted(tags))
print("data" in tags)
```

```output
2
['ai', 'data', 'python']
True
```

> [!NOTE]
> Sets have no reliable order. Use `sorted(...)` whenever you print or compare a set's contents.

### 4.2 Set algebra

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a | b)       # union: in either
print(a & b)       # intersection: in both
print(a - b)       # difference: in a, not in b
print(a ^ b)       # symmetric difference: in exactly one
print({1, 2} <= a) # subset
```

```output
{1, 2, 3, 4, 5}
{3, 4}
{1, 2}
{1, 2, 5}
True
```

A realistic use: `sorted(today - yesterday)` lists the users that are new since yesterday.

### 4.3 Frozenset

A `frozenset` is an immutable set. Because it cannot change, it can be a dict key or a member of another set.

```python
edge = frozenset({"A", "B"})
print(edge == frozenset({"B", "A"}))      # order does not matter
lengths = {edge: 7}
print(lengths[frozenset({"B", "A"})])
```

```output
True
7
```

**Common mistake:** `{[1, 2], [3]}` fails with `TypeError: unhashable type: 'list'`. Set members must be hashable; use tuples instead.

**Your turn:** how many distinct letters are in `"mississippi"`?

<details>
<summary>Answer</summary>

```python
print(len(set("mississippi")))
```

</details>

## 5. Dictionaries (Beginner)

### 5.1 Analogy: a phone book

You look up a name (key) and get a number (value). Keys are unique; looking one up is fast no matter how big the book is.

```python
person = {"name": "Ada", "age": 36}
print(person["name"])
person["city"] = "London"          # add
person["age"] = 37                 # update
del person["city"]                 # remove
print(person)
print(person.get("email"))                 # None instead of an error
print(person.get("email", "unknown"))      # custom default
print("name" in person)
```

```output
Ada
{'name': 'Ada', 'age': 37}
None
unknown
True
```

Indexing a missing key raises `KeyError`. Use `get` when absence is normal.

### 5.2 Looping over a dict

```python
stock = {"apple": 5, "pear": 0, "fig": 12}
for key in stock:                      # keys
    print(key, end=" ")
print()
for key, value in stock.items():       # key and value together
    if value > 0:
        print(key, value)
print(list(stock.values()))
```

```output
apple pear fig 
apple 5
fig 12
[5, 0, 12]
```

Dicts remember **insertion order** (guaranteed since Python 3.7).

### 5.3 Merging two dictionaries

```python
defaults = {"theme": "light", "size": 12}
user = {"theme": "dark"}

merged = defaults | user              # new dict; right side wins on clashes
print(merged)

merged2 = {**defaults, **user}        # older spelling of the same thing
print(merged2 == merged)

defaults |= user                      # update in place
print(defaults)
```

```output
{'theme': 'dark', 'size': 12}
True
{'theme': 'dark', 'size': 12}
```

**Common mistake:** expecting merge to combine values. When a key exists on both sides the **right** dict simply wins.

### 5.4 Grouping by hand

A very common dict job is grouping. `setdefault` inserts a default only when the key is missing:

```python
words = ["apple", "avocado", "banana", "blueberry", "cherry"]

groups = {}
for w in words:
    groups.setdefault(w[0], []).append(w)
print(groups)
```

```output
{'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

Chapter 8 shows shorter tools (`Counter`, `defaultdict`) for exactly this.

### 5.5 Why keys must be hashable

A dict finds a key by computing its **hash**, an integer fingerprint derived from the value. Equal values must produce equal hashes, so the key may never change after insertion. Mutable objects like lists could change, so Python refuses them.

```python
print(hash("abc") == hash("abc"))

grid = {(0, 0): "start", (2, 3): "goal"}      # a tuple is a fine key
print(grid[(2, 3)])

try:
    {[1, 2]: "x"}
except TypeError as error:
    print("TypeError:", error)

try:
    {(1, [2]): "x"}                            # tuple holding a list
except TypeError as error:
    print("TypeError:", error)
```

```output
True
goal
TypeError: unhashable type: 'list'
TypeError: unhashable type: 'list'
```

So a tuple can be a key **only if everything inside it is hashable**.

**Your turn:** build a dict that counts how often each character appears in `"banana"`.

<details>
<summary>Answer</summary>

```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
```

</details>

## 6. Comprehensions, unpacking and flattening (Intermediate)

### 6.1 Dict and set comprehensions

The same idea as a list comprehension, with braces:

```python
names = ["ann", "bob", "cy"]
lengths = {n: len(n) for n in names}
initials = {n[0] for n in names}
print(lengths)
print(sorted(initials))

```

```output
{'ann': 3, 'bob': 3, 'cy': 2}
['a', 'b', 'c']
```

A **generator expression** uses parentheses and produces items lazily: `sum(n * n for n in range(1000))` never builds a list.

### 6.2 Unpacking

```python
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)

a, b = 1, 2
a, b = b, a                    # swap without a temp variable
print(a, b)

for i, name in enumerate(["x", "y"], start=1):
    print(i, name)

for letter, number in zip("ab", [1, 2]):
    print(letter, number)
```

```output
1 [2, 3, 4] 5
2 1
1 x
2 y
a 1
b 2
```

**Common mistake:** unpacking the wrong number of items (`a, b = [1, 2, 3]`) raises `ValueError`. Use `*rest` to absorb extras.

### 6.3 Flattening a nested list

A nested list is a list whose items are lists. To flatten one level, use a comprehension with two `for` clauses (read left to right, like nested loops) or `itertools.chain`.

```python
from itertools import chain

nested = [[1, 2], [3], [], [4, 5]]
flat = [x for row in nested for x in row]
print(flat)
print(list(chain.from_iterable(nested)))
```

```output
[1, 2, 3, 4, 5]
[1, 2, 3, 4, 5]
```

For unknown depth, use a small recursive function. Strings need care: a string is iterable and contains one-character strings, so it would recurse forever.

```python
def flatten(items):
    out = []
    for item in items:
        if isinstance(item, list):
            out.extend(flatten(item))
        else:
            out.append(item)
    return out

print(flatten([1, [2, [3, [4]], "ab"], [[5]]]))
```

```output
[1, 2, 3, 4, 'ab', 5]
```

**Your turn:** flatten `[[1, 2], [3, 4]]` into `[1, 2, 3, 4]`.

<details>
<summary>Answer</summary>

```python
print([x for row in [[1, 2], [3, 4]] for x in row])
```

</details>

## 7. Copying: shallow vs deep (Intermediate)

### 7.1 Analogy: a photocopy of a folder of maps

If a folder holds sticky notes (numbers), a photocopy is independent. If it holds a **link** to a shared map, both copies point to the same map. Variables and items in Python are such links.

Plain assignment copies nothing; it adds a second name:

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a, a is b)
```

```output
[1, 2, 3, 4] True
```

### 7.2 Shallow copy

A **shallow copy** makes a new outer container but reuses the same inner objects. Make one with `list.copy()`, `a[:]`, `list(a)`, `dict.copy()` or `copy.copy(a)`.

```python
import copy

flat = [1, 2, 3]
c = flat.copy()
c.append(4)
print(flat, c)                 # independent: items are numbers

grid = [[1, 2], [3, 4]]
shallow = copy.copy(grid)
shallow[0].append(99)          # changes the shared inner list
print(grid)
print(grid[0] is shallow[0])
```

```output
[1, 2, 3] [1, 2, 3, 4]
[[1, 2, 99], [3, 4]]
True
```

### 7.3 Deep copy

A **deep copy** recursively copies everything, so nothing is shared.

```python
import copy

grid = [[1, 2], [3, 4]]
deep = copy.deepcopy(grid)
deep[0].append(99)
print(grid, deep)
```

```output
[[1, 2], [3, 4]] [[1, 2, 99], [3, 4]]
```

> [!TIP]
> Deep copies are slow on big data. Often the better fix is to avoid mutating shared data at all: build new lists instead of editing in place.

### 7.4 The classic trap: `[[0] * 3] * 3`

Multiplying a list repeats the **same** inner list.

```python
bad = [[0] * 3] * 3
bad[0][0] = 1
print(bad)

good = [[0] * 3 for _ in range(3)]    # a fresh row each time
good[0][0] = 1
print(good)
```

```output
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

**Common mistake:** assuming `copy()` protects nested data. It only protects the top level.

**Your turn:** `config = {"tags": ["a"]}`. Make a copy, add `"b"` to the copy's tags, and keep the original at `["a"]`.

<details>
<summary>Answer</summary>

```python
import copy

config = {"tags": ["a"]}
clone = copy.deepcopy(config)
clone["tags"].append("b")
print(config, clone)
```

</details>

## 8. The collections module (Intermediate)

### 8.1 Counter: tally things

Think of a scoreboard that starts every player at zero. `Counter` counts items from any iterable.

```python
from collections import Counter

votes = Counter(["red", "blue", "red", "green", "red", "blue"])
print(votes)
print(votes["red"], votes["purple"])        # missing -> 0, no error
print(votes.most_common(2))
votes.update(["green", "green"])
print(votes["green"])
```

```output
Counter({'red': 3, 'blue': 2, 'green': 1})
3 0
[('red', 3), ('blue', 2)]
3
```

### 8.2 defaultdict: a dict that creates missing values

Think of a filing cabinet that automatically creates a new folder when you file under a new label. You give it a factory (`list`, `int`, `set`) used for missing keys.

```python
from collections import defaultdict

by_letter = defaultdict(list)
for word in ["apple", "avocado", "banana"]:
    by_letter[word[0]].append(word)
print(dict(by_letter))

seen = defaultdict(int)
seen["x"] += 1
print(seen["x"], seen["y"])
```

```output
{'a': ['apple', 'avocado'], 'b': ['banana']}
1 0
```

**Common mistake:** merely *reading* `d[key]` on a defaultdict creates that key. Use `key in d` or `d.get(key)` to look without inserting.

### 8.3 deque: a queue with two fast ends

A `deque` (say "deck") is a line at a shop where people can join or leave from either end instantly.

```python
from collections import deque

line = deque(["ann", "ben"])
line.append("cara")            # join at the back
line.appendleft("vip")         # join at the front
print(line.popleft())          # serve from the front
print(list(line))

recent = deque(maxlen=3)       # keeps only the 3 latest items
for n in range(6):
    recent.append(n)
print(list(recent))
```

```output
vip
['ann', 'ben', 'cara']
[3, 4, 5]
```

### 8.4 OrderedDict: a dict with reordering tools

Plain dicts keep insertion order; `OrderedDict` adds `move_to_end` and `popitem(last=False)` (used for caches in chapter 11), and its equality cares about order.

```python
from collections import OrderedDict

d = OrderedDict(a=1, b=2, c=3)
d.move_to_end("a")
print(list(d), d.popitem(last=False))
```

```output
['b', 'c', 'a'] ('b', 2)
```

### 8.5 Which one when?

`Counter` to count and take top-N; `defaultdict(list)` to group; `deque` for queues and sliding windows; `OrderedDict` (or a plain dict) for recency order; `namedtuple` for light records.

**Your turn:** use `Counter` to find the most common letter in `"abracadabra"`.

<details>
<summary>Answer</summary>

```python
from collections import Counter

print(Counter("abracadabra").most_common(1))
```

</details>

## 9. Sorting and key functions (Intermediate)

### 9.1 sorted vs list.sort

`sorted(iterable)` returns a **new** list and works on anything iterable. `list.sort()` sorts a list **in place** and returns `None`.

```python
nums = [3, 1, 2]
new = sorted(nums)
print(nums, new)

print(nums.sort())             # None: it changes nums itself
print(nums)

print(sorted("hello"), sorted({3: "c", 1: "a"}))
print(sorted(nums, reverse=True))
```

```output
[3, 1, 2] [1, 2, 3]
None
[1, 2, 3]
['e', 'h', 'l', 'l', 'o'] [1, 3]
[3, 2, 1]
```

**Common mistake:** `nums = nums.sort()` sets `nums` to `None`.

### 9.2 The key function

`key` is a function called once per item; items are ordered by the value it returns. The original items are what you get back.

```python
words = ["banana", "Apple", "fig", "cherry"]
print(sorted(words))                              # capital letters first
print(sorted(words, key=str.lower))               # case-insensitive
print(sorted(words, key=len))                     # by length
print(sorted(words, key=lambda w: (len(w), w)))   # by length, then alphabetically

people = [{"name": "Bo", "age": 30}, {"name": "Al", "age": 25}]
print([p["name"] for p in sorted(people, key=lambda p: p["age"])])
```

```output
['Apple', 'banana', 'cherry', 'fig']
['Apple', 'banana', 'cherry', 'fig']
['fig', 'Apple', 'banana', 'cherry']
['fig', 'Apple', 'banana', 'cherry']
['Al', 'Bo']
```

Sorting is **stable**: items with equal keys keep their original relative order, so you can sort twice (secondary key first, then primary key).

**Your turn:** sort `["bb", "a", "ccc"]` from longest to shortest.

<details>
<summary>Answer</summary>

```python
print(sorted(["bb", "a", "ccc"], key=len, reverse=True))
```

</details>

## 10. Time complexity of containers (Intermediate)

### 10.1 Analogy: finding a name in a book

Reading every page until you find a name takes longer as the book grows: that is **O(n)** ("linear"). Jumping straight to the right page via an index takes about the same time for any book size: **O(1)** ("constant"). Big-O notation describes how work grows with the number of items `n`.

| Operation | list | dict | set |
|-----------|------|------|-----|
| Read by index / key | O(1) | O(1) average | n/a |
| `x in container` | **O(n)** | O(1) average | O(1) average |
| Add at the end | O(1) amortized | O(1) average | O(1) average |
| Insert / delete at the front or middle | **O(n)** | n/a | n/a |
| Delete by key / value | O(n) | O(1) average | O(1) average |
| Iterate | O(n) | O(n) | O(n) |
| Sort | O(n log n) | n/a | n/a |

```python
items = list(range(1000))
print(items[500], 999 in items)   # index is O(1); `in` scans: O(n)
```

```output
500 True
```

"Amortized" means occasional slow steps average out. "Average" for hash containers means a worst case exists (many hash clashes) but it is rare.

### 10.2 Seeing the difference

Timing numbers vary by machine, so this program prints only the comparison.

```python
import timeit

n = 20_000
as_list = list(range(n))
as_set = set(as_list)

slow = timeit.timeit(lambda: n - 1 in as_list, number=500)
fast = timeit.timeit(lambda: n - 1 in as_set, number=500)
print("set lookup faster than list lookup:", fast < slow)
```

```output
set lookup faster than list lookup: True
```

The practical rule: if you test membership many times, convert the data to a set once.

> [!IMPORTANT]
> Interviewers love "how would you make this faster?" Replacing a list lookup inside a loop with a set or dict lookup turns O(n squared) into O(n).

**Common mistake:** `list.insert(0, x)` and `list.pop(0)` look cheap but are O(n); with `deque` they are O(1).

**Your turn:** which is faster for 1 million lookups of `x in container`, a list or a set, and why?

<details>
<summary>Answer</summary>

A set. List membership scans items one by one (O(n)); a set computes the hash and jumps to the slot (O(1) average).

```python
print(5 in set(range(10)))
```

</details>

## 11. LRU cache from scratch (Advanced)

### 11.1 Analogy: a small desk

Your desk holds only 3 books. When you need a fourth, you put away the book you have not touched for the longest time. That policy is **LRU** (Least Recently Used). A cache is fast storage with limited size; LRU decides what to evict.

We need two things fast: look up a key (dict) and know which key is oldest (order). `OrderedDict` gives both: `move_to_end` marks "just used" and `popitem(last=False)` removes the oldest.

```python
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._data = OrderedDict()

    def get(self, key, default=None):
        if key not in self._data:
            return default
        self._data.move_to_end(key)          # mark as most recently used
        return self._data[key]

    def put(self, key, value):
        if key in self._data:
            self._data.move_to_end(key)
        self._data[key] = value
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)   # evict the oldest

    def __len__(self):
        return len(self._data)

    def keys(self):
        return list(self._data)


cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")              # "a" is now the most recent
cache.put("c", 3)           # evicts "b", the least recent
print(cache.keys())
print(cache.get("b"), cache.get("a"))
```

```output
['a', 'c']
None 1
```

Both `get` and `put` are O(1).

Because a plain dict also keeps insertion order, `pop` plus re-insert can emulate `move_to_end`.

> [!NOTE]
> The textbook version uses a hash map plus a doubly linked list (the map finds a node in O(1); the list reorders in O(1)). `OrderedDict` is exactly that, already built.

> [!TIP]
> In real code, use `functools.lru_cache` to cache a pure function's results. Writing your own is mainly an interview exercise.

**Common mistake:** forgetting to refresh recency on `get`, which turns LRU into plain FIFO (first in, first out).

**Your turn:** with capacity 2, run `put(1)`, `put(2)`, `get(1)`, `put(3)`. Which keys remain?

<details>
<summary>Answer</summary>

Keys 1 and 3: `get(1)` made 1 recent, so `put(3)` evicted 2. Check it by running the `LRUCache` above with those calls.

</details>

## 12. Dict internals and changing a container while looping (Advanced)

### 12.1 How a dict works inside

A dict is a **hash table**: an array of slots. To store a key, Python computes `hash(key)`, uses it to pick a slot, and places the entry there. To look up, it repeats the hash and goes straight to the slot, comparing keys for equality in case two keys landed in the same place (a **collision**). When the table gets about two-thirds full, it is resized and entries are re-placed, which is why adds are O(1) *amortized*.

Since Python 3.6 (an implementation detail) and officially since **3.7** (a language guarantee), dicts remember insertion order. CPython does this by keeping entries in a compact array in insertion order and using the hash table only to point into it. Sets use a similar hash table but are not ordered.

```python
d = {}
d["z"] = 1
d["a"] = 2
d["m"] = 3
print(list(d))
del d["a"]
d["a"] = 4                     # re-added keys go to the end
print(list(d))
```

```output
['z', 'a', 'm']
['z', 'm', 'a']
```

> [!IMPORTANT]
> Interview answer: "A dict is an open-addressing hash table with a compact entries array. Average O(1) get/set/delete, ordered by insertion since Python 3.7 (CPython 3.6 as an implementation detail). Keys must be hashable, and equal keys must have equal hashes."

### 12.2 list.pop(0) is slow

A list is a contiguous array. Removing the first item means every other item must shift one place left: O(n). A `deque` is built from linked blocks, so removing from either end is O(1).

```python
from collections import deque

queue = deque([1, 2, 3])
print(queue.popleft(), list(queue))
```

```output
1 [2, 3]
```

### 12.3 Modifying a list while iterating

The loop walks by position. If you delete an item, the next one slides into the current position and gets skipped.

```python
nums = [1, 2, 3, 4, 5, 6]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)                     # 4 survived: wrong
```

```output
[1, 3, 5]
```

The safest fixes: build a new list, or loop over a copy.

```python
nums = [1, 2, 3, 4, 5, 6]
odds = [n for n in nums if n % 2 == 1]       # best: new list
print(odds)

for n in nums[:]:                            # loop over a copy
    if n % 2 == 0:
        nums.remove(n)
print(nums)
```

```output
[1, 3, 5]
[1, 3, 5]
```

Dicts and sets protect you more loudly: changing their size during iteration raises `RuntimeError`, so rebuild with a comprehension: `{k: v for k, v in stock.items() if v != 0}`.

**Common mistake:** deleting inside a `for` loop. Prefer a comprehension that builds the result you want.

**Your turn:** remove all negative numbers from `[3, -1, -2, 5]` safely.

<details>
<summary>Answer</summary>

```python
nums = [3, -1, -2, 5]
nums = [n for n in nums if n >= 0]
print(nums)
```

</details>

## 13. Production-grade practices

Habits that prevent bugs in real systems.

### 13.1 Never use a mutable default argument

A default value is created **once**, when the function is defined, and then shared by every call.

```python
def add_bad(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add_bad(1), add_bad(2))      # surprise: shared list

def add_good(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(add_good(1), add_good(2))
```

```output
[1, 2] [1, 2]
[1] [2]
```

### 13.2 Do not mutate arguments you did not create

Callers rarely expect their list to change. Return a new object, or document the mutation (like `list.sort`).

### 13.3 Make records immutable

A frozen dataclass or a read-only view prevents accidental edits and is hashable, so it can be a dict key.

```python
from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class Job:
    name: str
    retries: int = 3


job = Job("train")
try:
    job.retries = 10
except AttributeError as error:
    print("AttributeError:", type(error).__name__)

SETTINGS = MappingProxyType({"debug": False})
try:
    SETTINGS["debug"] = True
except TypeError as error:
    print("TypeError:", error)

print({job: "queued"}[Job("train")])
```

```output
AttributeError: FrozenInstanceError
TypeError: 'mappingproxy' object does not support item assignment
queued
```

### 13.4 Other habits

- Use `dict.get`, `in`, or `defaultdict` instead of letting `KeyError` surprise you, but let it propagate when a missing key is a real bug.
- Bound every cache and queue: `deque(maxlen=...)`, an LRU with a capacity, or `functools.lru_cache(maxsize=...)`.
- Sort before printing sets or comparing results in tests; set order is not stable.
- Pick the container by the dominant operation (chapter 10), not by habit.
- Use generator expressions (`sum(x for x in xs)`) instead of building huge temporary lists.

## 14. AI engineer's lens

Most AI code is data wrangling with these four containers.

```python
from collections import Counter
from itertools import batched

docs = ["the cat sat", "the dog sat", "the cat ran"]

# 1. Vocabulary: token -> id, most frequent first, ties broken alphabetically
tokens = [t for d in docs for t in d.split()]
freq = Counter(tokens)
ordered = sorted(freq, key=lambda t: (-freq[t], t))
vocab = {tok: i for i, tok in enumerate(ordered)}
print(vocab)

# 2. Encode text to ids, mapping unknown words to a reserved id
UNK = len(vocab)
print([vocab.get(t, UNK) for t in "the cat flew".split()])

# 3. Batch ids for a model (itertools.batched, Python 3.12+)
ids = [vocab[t] for t in tokens]
print([list(b) for b in batched(ids, 4)])

# 4. Cache expensive results (e.g. embeddings) by a hashable key
cache = {}
def embed(text):
    if text not in cache:
        cache[text] = [len(text), text.count("a")]    # stand-in for a model call
    return cache[text]

embed("the cat"); embed("the cat")
print(len(cache))

# 5. Remove duplicate training examples, keep order
print(list(dict.fromkeys(["a", "b", "a", "c", "b"])))
```

```output
{'the': 0, 'cat': 1, 'sat': 2, 'dog': 3, 'ran': 4}
[0, 1, 5]
[[0, 1, 2, 0], [3, 2, 0, 1], [4]]
1
['a', 'b', 'c']
```

> [!TIP]
> Interview angle: "dedupe a dataset", "count token frequencies", "group by label", "batch a stream" and "cache embeddings" are all one-liners once you know `dict.fromkeys`, `Counter`, `defaultdict`, `batched` and a dict.

## 15. Capstone project

Build a tiny **search index**: given documents, answer "which documents mention these words, best match first?". It uses a dict of Counters (inverted index), a set for matching, `sorted` with a tuple key, and a unit test.

```python
import re
from collections import Counter, defaultdict


class SearchIndex:
    def __init__(self):
        self.index = defaultdict(Counter)    # word -> {doc id: count}
        self.docs = {}                       # doc id -> original text

    @staticmethod
    def tokenize(text):
        return re.findall(r"[a-z]+", text.lower())

    def add(self, doc_id, text):
        self.docs[doc_id] = text
        for word in self.tokenize(text):
            self.index[word][doc_id] += 1

    def search(self, query, k=3):
        words = self.tokenize(query)
        if not words:
            return []
        # Documents that contain every query word (set intersection).
        candidates = set.intersection(*(set(self.index.get(w, ())) for w in words))
        score = {d: sum(self.index[w][d] for w in words) for d in candidates}
        ranked = sorted(score, key=lambda d: (-score[d], d))
        return [(d, score[d]) for d in ranked[:k]]


def test_search():
    idx = SearchIndex()
    idx.add("d1", "Python lists and dicts.")
    idx.add("d2", "Python sets: sets are fast!")
    idx.add("d3", "Cooking pasta.")
    assert idx.search("python") == [("d1", 1), ("d2", 1)]
    assert idx.search("sets python") == [("d2", 3)]
    assert idx.search("missing") == []
    assert idx.search("") == []
    return "all tests passed"


idx = SearchIndex()
idx.add("d1", "Python lists and dicts.")
idx.add("d2", "Python sets: sets are fast!")
idx.add("d3", "Cooking pasta.")
print(idx.search("sets python"))
print(idx.search("python", k=1))
print(test_search())
```

```output
[('d2', 3)]
[('d1', 1)]
all tests passed
```

## 16. Solving this section's programming problems

### 1. Remove Duplicates Keeping Order

**Hints.**
- A set remembers what you have seen in O(1).
- Since dicts keep insertion order, `dict.fromkeys(nums)` already does it.

**Edge cases.** Empty list gives an empty list. Do not use `list(set(nums))`: sets lose order.

<details>
<summary>Reference solution</summary>

```python
def remove_duplicates(nums):
    seen = set()
    result = []
    for n in nums:
        if n not in seen:
            seen.add(n)
            result.append(n)
    return result


print(remove_duplicates([3, 1, 3, 2, 1, 4]))
print(list(dict.fromkeys([3, 1, 3, 2, 1, 4])))   # one-line version
print(remove_duplicates([]))
```

```output
[3, 1, 2, 4]
[3, 1, 2, 4]
[]
```

</details>

### 2. Group Anagrams

**Hints.**
- Anagrams become identical when their letters are sorted; use that as the dict key.
- A list is not hashable, so turn the sorted letters into a string or tuple.
- `defaultdict(list)` removes the "is the key there yet?" check.

**Edge cases.** Empty list gives no groups. Empty string is its own anagram group. Sorting each word costs O(k log k); a letter-count tuple is O(k).

<details>
<summary>Reference solution</summary>

```python
from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())


print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print(group_anagrams([]))
print(group_anagrams(["", ""]))
```

```output
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
[]
[['', '']]
```

</details>

### 3. Top K Frequent Elements

**Hints.**
- Count with `Counter`.
- `most_common(k)` returns `(value, count)` pairs, highest first.
- For very large inputs with small `k`, `heapq.nlargest` avoids sorting everything.

**Edge cases.** `k` larger than the number of distinct values returns all of them. The problem guarantees a unique answer, so ties at the boundary do not occur.

<details>
<summary>Reference solution</summary>

```python
import heapq
from collections import Counter


def top_k_frequent(nums, k):
    return [value for value, _ in Counter(nums).most_common(k)]


def top_k_frequent_heap(nums, k):
    counts = Counter(nums)
    return heapq.nlargest(k, counts, key=counts.get)


print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))
print(top_k_frequent_heap([1, 1, 1, 2, 2, 3], 2))
print(top_k_frequent([7], 1))
```

```output
[1, 2]
[1, 2]
[7]
```

</details>

### 4. Rotate List

**Hints.**
- Rotating right by `k` moves the last `k` items to the front.
- Reduce `k` with `k % len(nums)`: rotating by the length changes nothing.
- Assign to the slice `nums[:]` to change the same list object in place.

**Edge cases.** Empty list (avoid modulo by zero), `k = 0`, and `k` larger than the length.

<details>
<summary>Reference solution</summary>

```python
def rotate(nums, k):
    if not nums:
        return
    k %= len(nums)
    if k:
        nums[:] = nums[-k:] + nums[:-k]


a = [1, 2, 3, 4, 5]
rotate(a, 2)
print(a)

b = [1, 2, 3]
rotate(b, 7)          # 7 % 3 == 1
print(b)

c = []
rotate(c, 3)
print(c)
```

```output
[4, 5, 1, 2, 3]
[3, 1, 2]
[]
```

</details>

### Practice tasks

Implement a stack and a queue: a list is a good stack (`append`/`pop` at the end), a `deque` is a good queue (`append`/`popleft`).

```python
from collections import deque

stack = ["a", "b"]
print(stack.pop())
queue = deque(["a", "b"])
print(queue.popleft())
```

## 17. Interview Q&A

### Easy

**1. What are the differences between list, tuple, set and dict?**
A list is an ordered, mutable sequence that allows duplicates. A tuple is an ordered, immutable sequence. A set is an unordered, mutable collection of unique hashable items with fast membership tests. A dict is a mutable mapping of unique hashable keys to values, ordered by insertion (Python 3.7+). See chapter 1.
*How interviewers probe:* "Which would you use for a lookup table? For a fixed coordinate? To remove duplicates?" (dict, tuple, set).

**2. How do you remove duplicates from a list while keeping order?**
`list(dict.fromkeys(items))`, or a loop with a `seen` set. `list(set(items))` removes duplicates but loses the order. Items must be hashable.
*How interviewers probe:* "What if the items are unhashable, such as lists?" (convert to tuples for the `seen` set, or fall back to O(n squared) comparison).

**3. What is the difference between `append`, `extend` and `insert`?**
`append(x)` adds one item at the end (a list argument becomes a nested item). `extend(it)` adds each item of an iterable at the end. `insert(i, x)` places one item at position `i`, shifting the rest, so it is O(n).
*How interviewers probe:* "What does `[1].append([2, 3])` give?" (`[1, [2, 3]]`) and "what do these methods return?" (`None`).

**4. How do you merge two dictionaries?**
`merged = a | b` (Python 3.9+) creates a new dict; `a |= b` updates in place; `{**a, **b}` is the older equivalent. On clashing keys the right-hand value wins.
*How interviewers probe:* "Which value wins?" and "how would you merge by adding values instead?" (loop with `Counter` or `get`).

**5. What is a list comprehension? Write one with a condition.**
A compact expression that builds a list from an iterable: `[expr for x in items if cond]`. Example: `[n * n for n in nums if n % 2 == 0]` squares the even numbers.
*How interviewers probe:* "Where does `else` go?" (`[a if c else b for x in xs]`) and "when would you prefer a loop?" (complex logic).

### Medium

**1. What is the difference between shallow copy and deep copy?**
A shallow copy creates a new outer container but shares the inner objects; a deep copy (`copy.deepcopy`) recursively copies everything. With nested mutable data, editing an inner object through a shallow copy changes the original too. See chapter 7.
*How interviewers probe:* "Why does `[[0] * 3] * 3` misbehave?" (three references to one inner list).

**2. What is the time complexity of common operations on list, dict and set?**
List: index O(1), append O(1) amortized, `in` O(n), insert or delete at the front or middle O(n), sort O(n log n). Dict and set: get, set, delete and `in` are O(1) on average. Iteration is O(n) for all. See the table in chapter 10.
*How interviewers probe:* "What is the worst case for dict lookup?" (O(n) with pathological collisions) and "why is append 'amortized'?" (occasional resizes average out).

**3. Why must dict keys be hashable? Can a tuple be a key?**
The dict finds a slot from `hash(key)`, so the hash must never change while the key is stored, and equal keys must hash equally. Mutable containers can change, so they are unhashable. A tuple can be a key if all its items are hashable; `(1, [2])` is not.
*How interviewers probe:* "Why can a frozenset be a key but a set not?" (immutable versus mutable).

**4. When would you use `defaultdict`, `Counter`, `deque` or `OrderedDict`?**
`defaultdict` to group or accumulate without checking for missing keys. `Counter` to tally and find top-N. `deque` for queues, BFS and sliding windows (O(1) at both ends, optional `maxlen`). `OrderedDict` when you need `move_to_end` or order-sensitive equality, as in an LRU cache. See chapter 8.
*How interviewers probe:* "Why not `list.pop(0)` for a queue?" and "do you still need `OrderedDict` now that dicts are ordered?" (only for reordering tools and order-sensitive equality).

**5. How does `sorted()` differ from `list.sort()`? What is a `key` function?**
`sorted()` returns a new list from any iterable; `list.sort()` sorts a list in place and returns `None`. Both use the same stable O(n log n) algorithm. A `key` function maps each item to the value used for comparison, for example `key=len` or `key=lambda p: (-p.score, p.name)`.
*How interviewers probe:* "What does stable mean?" (equal keys keep original order) and "how do you sort descending by one field and ascending by another?" (negate the numeric field in a tuple key).

**6. How do you flatten a nested list?**
For one level: `[x for row in nested for x in row]` or `itertools.chain.from_iterable(nested)`. For arbitrary depth: a recursive function that extends the result for list items and appends everything else.
*How interviewers probe:* "What about strings?" (they are iterable, so never recurse into them blindly) and "how would you avoid recursion limits?" (an explicit stack).

### Hard

**1. How are dicts implemented internally, and since which version are they ordered?**
A dict is an open-addressing hash table plus a compact array of entries kept in insertion order; the table stores indexes into that array. Average O(1) get, set and delete, with resizing when the table fills up. Insertion order is preserved in CPython 3.6 as an implementation detail and guaranteed by the language since Python 3.7. See chapter 12.
*How interviewers probe:* "What happens on a hash collision?" (probe for another slot, compare keys with `==`) and "why do deleted-then-readded keys move to the end?"

**2. Why is `list.pop(0)` slow and what is the alternative?**
A list is a contiguous array, so removing the first item shifts every other item left: O(n). `collections.deque` supports `popleft()` and `appendleft()` in O(1). The trade-off: indexing in the middle of a deque is O(n).
*How interviewers probe:* "Implement BFS" (use a deque) and "what about `pop()` from the end?" (O(1)).

**3. Implement an LRU cache using `OrderedDict` or a dict plus linked list.**
Use `OrderedDict`: on `get`, call `move_to_end(key)`; on `put`, insert or update, `move_to_end`, then `popitem(last=False)` while the size exceeds capacity. Both operations are O(1). The linked-list version stores nodes in a dict and moves nodes to the head of a doubly linked list. See chapter 11 for working code.
*How interviewers probe:* "How would you add a time-to-live?" (store an expiry time and check it on `get`) and "is it thread-safe?" (no, add a lock).

**4. What happens if you modify a list while iterating over it?**
The loop index advances by position, so removing an item makes the next one slide into the current slot and be skipped; inserting can repeat items or loop forever. For dicts and sets Python raises `RuntimeError` when the size changes. Build a new container (comprehension) or iterate over a copy. See chapter 12.
*How interviewers probe:* "Remove all even numbers from a list in place" (`nums[:] = [n for n in nums if n % 2]` or iterate backwards).

## 18. Cheat sheet, common mistakes and further reading

**Cheat sheet**

| Need | Use |
|------|-----|
| Ordered, changeable items | `list` |
| Fixed record, dict key | `tuple`, `namedtuple`, frozen dataclass |
| Unique items, fast membership, set algebra | `set` (`frozenset` if hashable needed) |
| Lookup by key | `dict` |
| Remove duplicates, keep order | `list(dict.fromkeys(xs))` |
| Merge dicts | `a \| b` |
| Count / top N | `Counter(xs).most_common(n)` |
| Group by key | `defaultdict(list)` |
| Queue / sliding window | `deque(maxlen=n)` |
| Sort by field | `sorted(xs, key=...)` |
| Independent nested copy | `copy.deepcopy(x)` |
| Flatten one level | `[x for row in rows for x in row]` |

**Common mistakes**

- `[[0] * n] * n` shares one row; use a comprehension.
- Shallow-copying nested data and then mutating the inner items.
- `x = x.sort()` or `x = x.append(1)` (both return `None`).
- Mutable default arguments (`def f(a=[])`).
- Deleting from a list or dict inside a `for` loop over it.
- `list.pop(0)` / `insert(0, x)` in loops; use `deque`.
- `x in big_list` inside a loop; convert to a set first.
- `{}` for an empty set; it is a dict.
- Printing or comparing sets without sorting.

**Further reading**

- [Data structures (Python tutorial)](https://docs.python.org/3/tutorial/datastructures.html)
- [Time complexity of Python operations](https://wiki.python.org/moin/TimeComplexity)
- [collections module](https://docs.python.org/3/library/collections.html)
- [Sorting HOWTO](https://docs.python.org/3/howto/sorting.html)
- [copy module](https://docs.python.org/3/library/copy.html)

Next: [03 - Strings](../03-strings/tutorial.md)
