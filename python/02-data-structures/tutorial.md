# 02 - Data Structures: Complete Tutorial

> [!NOTE]
> **Who this is for.** You can write a few lines of Python (variables, `if`, `for`, functions) and you want to become a production-ready AI engineer who also passes technical interviews. Every term is defined the first time it appears, so you can learn everything from this tutorial alone.
>
> **What you need first.** Nothing beyond the basics. The "Prerequisite refresher" chapter recaps exactly the Python this section uses.
>
> **Python version.** Every code example in this tutorial is tested on Python 3.12 and 3.15. Features that need a newer version than 3.12 are tagged in the text, for example [3.15+], and always come with a version that runs on 3.12.

## How to use this tutorial

Read the chapters in order the first time; each one builds on the chapters before it. When you come back to look something up, use the table of contents below.

This section is about **data structures**: ways of organising data in memory so that the operations you need are fast and your code stays clear. Python gives you four built-in **containers** (objects that hold other objects): `list`, `tuple`, `set` and `dict`. By the end you will know how each one works inside, what each operation costs, and how to choose, copy, share and protect them in production code.

### Chapter tags

The tag in a chapter title tells you the level.

| Tag | Meaning |
| --- | --- |
| (Beginner) | Needs only the prerequisite refresher |
| (Intermediate) | Builds on the beginner chapters and covers behaviour that causes real bugs |
| (Advanced) | Internals and design trade-offs that interviewers probe |
| (Production) | What to do differently when the code runs in a real system |

### The same six steps in every concept

Every concept inside a tagged chapter follows one pattern, so you always know where to look.

| Step | What you get | How it looks |
| --- | --- | --- |
| 1 | Plain-English explanation with an analogy | Text |
| 2 | Smallest runnable example and its output | `python` block, then `output` block |
| 3 | Realistic example (AI, data or backend flavour) and its output | `python` block, then `output` block |
| 4 | Pitfalls, with a runnable demo when the behaviour is surprising | `[!WARNING]` callout |
| 5 | Production or performance note | `[!TIP]` callout |
| 6 | Interview note, often citing a question code such as M3 | `[!IMPORTANT]` callout |

Two more callouts appear when needed: `[!NOTE]` for version or operating-system notes and `[!CAUTION]` for security warnings.

### Running the examples

- Every `python` block is a complete program. Copy it into a file such as `example.py` and run `python example.py`; no block depends on an earlier one.
- The `output` block right below a program shows exactly what it prints. Timing examples print `True` or `False` instead of seconds, because raw times depend on your computer.
- Code that needs a newer Python is introduced with a sentence that names the version, and a version that runs on Python 3.12 is always shown too.
- Blocks that start with `>>>` are transcripts of the interactive prompt (the REPL, where Python evaluates each line you type). Type only the text after `>>>`; the other lines are Python's replies.

```pycon
>>> scores = [88, 92, 75]
>>> max(scores)
92
>>> sorted(scores)
[75, 88, 92]
```

### Question codes

Codes such as E3, M5, H2 and P1 point to the list of questions in this folder's `README.md`: **E**asy, **M**edium and **H**ard interview questions and **P**rogramming problems, each followed by its number. [Chapter 17](#17-interview-qa) answers every question and links back to the chapter that explains it. [Chapter 16](#16-solving-this-sections-programming-problems) solves every programming problem.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [Prerequisite refresher](#prerequisite-refresher)
- [1. Choosing a container: list, tuple, set or dict (Beginner)](#1-choosing-a-container-list-tuple-set-or-dict-beginner)
- [2. Lists (Beginner to Intermediate)](#2-lists-beginner-to-intermediate)
- [3. Tuples and named tuples (Beginner)](#3-tuples-and-named-tuples-beginner)
- [4. Sets and frozensets (Beginner to Intermediate)](#4-sets-and-frozensets-beginner-to-intermediate)
- [5. Dictionaries (Beginner to Advanced)](#5-dictionaries-beginner-to-advanced)
- [6. Comprehensions and unpacking in depth (Intermediate)](#6-comprehensions-and-unpacking-in-depth-intermediate)
- [7. Copying: shallow vs deep (Intermediate)](#7-copying-shallow-vs-deep-intermediate)
- [8. The collections module (Intermediate)](#8-the-collections-module-intermediate)
- [9. Time and space complexity of containers (Intermediate)](#9-time-and-space-complexity-of-containers-intermediate)
- [10. Heaps, bisect and queues (Intermediate to Advanced)](#10-heaps-bisect-and-queues-intermediate-to-advanced)
- [11. LRU cache from scratch (Advanced)](#11-lru-cache-from-scratch-advanced)
- [12. Immutability and safe sharing (Intermediate to Advanced)](#12-immutability-and-safe-sharing-intermediate-to-advanced)
- [13. Production-grade practices (Production)](#13-production-grade-practices-production)
- [14. AI engineer's lens](#14-ai-engineers-lens)
- [15. Capstone project](#15-capstone-project)
- [16. Solving this section's programming problems](#16-solving-this-sections-programming-problems)
- [17. Interview Q&A](#17-interview-qa)
- [18. Cheat sheet, common mistakes and further reading](#18-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

This section needs only Python itself. Every example uses the standard library, so there is nothing to `pip install`. You need Python 3.12 or newer, a terminal and a text editor (VS Code is a good default). Section 01-basics has the complete installation guide for Windows, macOS and Linux; this chapter is the short version.

### Install Python

On Windows, install the **Python install manager** (from the Microsoft Store or from python.org); it provides the `py` command. The [Windows guide](https://docs.python.org/3/using/windows.html#python-install-manager) lists every option. On macOS and Linux, run `python3 --version` first; if it is older than 3.12, install a newer version with your package manager or with `uv`, a fast Python installer and project tool (install it with `pip install uv` or `brew install uv`). The commands below install Python 3.15; change the number to pick another version.

```powershell
py install 3.15
py list
```

```bash
uv python install 3.15
uv python list --only-installed
```

### Create and activate a virtual environment

A **virtual environment** (venv) is a folder that holds its own copy of Python and its own installed packages, so one project cannot break another. This section installs nothing into it, but creating one per project is a habit worth starting now. See the [venv documentation](https://docs.python.org/3/library/venv.html) for every option. On Windows PowerShell:

```powershell
py -3.15 -m venv .venv
.venv\Scripts\Activate.ps1
python --version
```

If PowerShell refuses to run `Activate.ps1`, allow scripts for your user once, then activate again:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

On macOS and Linux (bash or zsh):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

With `uv` on any system, `uv venv --python 3.15` creates `.venv` with that Python; activate it with the command for your system above.

> [!NOTE]
> On macOS and Linux, outside an activated virtual environment the command is `python3`, not `python`. Inside an activated environment `python` works on every system, so this tutorial writes `python` everywhere.

### Run a script and check your setup

Save this program as `check_setup.py`:

<!-- file: check_setup.py -->
```python
import sys

print("Python 3.12 or newer:", sys.version_info >= (3, 12))
```

Run it from the folder that contains the file, with the virtual environment active:

```text
python check_setup.py
```

<!-- run: python check_setup.py -->
```output
Python 3.12 or newer: True
```

If you see `True`, your setup is ready. Every other example in this tutorial is a complete program that you run the same way.

## Prerequisite refresher

This chapter recaps only the Python that the rest of the tutorial uses. If it is all familiar, go straight to chapter 1. If an example later confuses you, come back here.

### Names, objects and identity

A **variable** is a name that points to an object (a value stored in memory). Assigning one variable to another (`b = a`) gives the same object a second name; it does not copy the object. A second name for the same object is called an **alias**. Use `==` to ask whether two objects have equal values, `is` to ask whether they are the very same object, and `id()` to get a number that identifies an object while it exists.

```python
a = [1, 2, 3]
b = a                    # alias: the same list under a second name
c = [1, 2, 3, 4]         # a different list object
b.append(4)
print(a)
print(a == c, a is c)    # equal values, different objects
print(a is b, id(a) == id(b))
```

```output
[1, 2, 3, 4]
True False
True True
```

### Mutable and immutable objects

A **mutable** object can be changed in place, which means the same object is modified instead of a new one being built. An **immutable** object cannot be changed, so every "change" creates a new object. (A `frozenset` is a set that cannot be changed; chapter 4 covers it.)

| Immutable | Mutable |
| --- | --- |
| `int`, `float`, `bool`, `str`, `bytes`, `tuple`, `frozenset`, `None` | `list`, `dict`, `set`, `bytearray`, most objects you define yourself |

```python
text = "data"
shout = text.upper()      # str methods return a new string
print(text, shout)

nums = [3, 1, 2]
result = nums.sort()      # sort changes the list in place and returns None
print(nums, result)
```

```output
data DATA
[1, 2, 3] None
```

### Loops, functions and iterables

An **iterable** is any object you can loop over with `for`: lists, tuples, strings, dicts, sets and ranges. `range(n)` produces `0` to `n - 1`, and `enumerate` adds a counter. A **function** is a named, reusable block of code defined with `def`. It receives values through its parameters and sends a result back with `return`; a function that never reaches `return` gives back `None`. A parameter can have a default value (`ndigits=2` below), which is used unless the caller passes that argument by name (`ndigits=0`).

```python
def average(values, ndigits=2):
    total = 0
    for value in values:
        total += value
    return round(total / len(values), ndigits)


for position, name in enumerate(["ada", "grace"], start=1):
    print(position, name)

for i in range(5):
    if i == 1:
        continue          # skip to the next round
    if i == 3:
        break             # leave the loop
    print("i =", i)

print(average([90, 85, 78]), average([90, 85, 78], ndigits=0))
```

```output
1 ada
2 grace
i = 0
i = 2
84.33 84.0
```

### f-strings

An **f-string** is a string literal that starts with `f`; Python evaluates every `{expression}` inside it. After a colon you can add a format: `.2f` means two digits after the decimal point and `>8` means right-aligned in 8 characters. `!r` shows the `repr` (the unambiguous form, with quotes) and `=` prints the expression together with its value.

```python
name, score = "Ada", 91.456
print(f"{name} scored {score:.1f}")
print(f"{name!r:>8}|{score:8.2f}|")
print(f"{score=}")
```

```output
Ada scored 91.5
   'Ada'|   91.46|
score=91.456
```

### Truthiness and comparison operators

Every object has a **truth value**, which `if`, `while` and `not` use. These are false: `None`, `False`, zero (`0`, `0.0`) and empty strings or containers (`""`, `[]`, `()`, `{}`, `set()`, `range(0)`). Everything else is true, so `if items:` means "if the list is not empty".

| Operator | Meaning |
| --- | --- |
| `==`, `!=` | Equal, not equal (compares values) |
| `<`, `<=`, `>`, `>=` | Ordering; can be chained: `0 < x < 10` |
| `in`, `not in` | Membership: is the item inside the container? |
| `is`, `is not` | Identity: the same object? Write `is None`, never `== None` |

```python
for value in (0, 1, "", "a", [], [0], None):
    print(repr(value), bool(value))

x = 5
print(0 < x < 10, x in [1, 5], "a" not in "xyz", x is None)
```

```output
0 False
1 True
'' False
'a' True
[] False
[0] True
None False
True True True False
```

## 1. Choosing a container: list, tuple, set or dict (Beginner)

Python's four built-in containers cover most everyday needs, and picking the right one early prevents slow code and subtle bugs later. This chapter gives you the facts and the decision rules. Chapters [2](#2-lists-beginner-to-intermediate), [3](#3-tuples-and-named-tuples-beginner), [4](#4-sets-and-frozensets-beginner-to-intermediate) and [5](#5-dictionaries-beginner-to-advanced) then go deep on one container each.

### The four built-in containers at a glance

Think of a **list** as a numbered shopping list: order matters, and you can add or cross out items. A **tuple** is a printed receipt: a fixed record you read but do not edit. A **set** is a bag of unique name tags: you can ask whether a tag is in the bag, but there is no first or last tag. A **dict** (short for dictionary) is a phone book: you look up a value (the number) by its key (the name).

Two terms appear in the table below. An object is **hashable** if it has a fixed integer fingerprint (its *hash*) for its whole life, which lets a container find it quickly. Numbers, strings and tuples of hashable items are hashable; lists, dicts and sets are not (chapter 5 explains why). **Big-O notation** describes how the work of an operation grows with `n`, the number of items. `O(1)` (constant) means the work stays the same however large `n` is. `O(log n)` (logarithmic) grows very slowly: one extra step each time `n` doubles. `O(n)` (linear) grows in proportion to `n`, and `O(n log n)` is slightly worse than linear. `O(n^2)` (quadratic) grows with the square of `n`: ten times more items means about a hundred times more work. [Chapter 9](#9-time-and-space-complexity-of-containers-intermediate) compares every operation.

| Property | `list` | `tuple` | `set` | `dict` |
| --- | --- | --- | --- | --- |
| Literal | `[1, 2]` | `(1, 2)` | `{1, 2}` | `{"a": 1}` |
| Empty | `[]` | `()` | `set()` | `{}` |
| Ordered | Yes, by position | Yes, by position | No guaranteed order | Yes, insertion order (guaranteed since Python 3.7) |
| Mutable (changeable) | Yes | No | Yes | Yes |
| Duplicates | Allowed | Allowed | Not allowed | Keys are unique, values may repeat |
| Must be hashable | No | No | The items | The keys |
| Read an item by | Position: `a[0]` | Position: `t[0]` | Membership only: `x in s` | Key: `d["a"]` |
| `x in c` costs | `O(n)` | `O(n)` | `O(1)` on average | `O(1)` on average (tests keys) |
| Typical use | Ordered collection that grows or changes | Fixed record, dict key | Unique items, fast membership, set algebra | Lookup table, counting, grouping, records |

Here is the smallest example of each container:

```python
shopping = ["milk", "eggs", "milk"]   # list
point = (3, 4)                        # tuple
tags = {"python", "sql", "python"}    # set
ages = {"ada": 36, "alan": 41}        # dict

print(shopping, len(shopping))
print(point, len(point))
print(len(tags), "python" in tags)
print(ages["ada"], list(ages))       # list(d) gives the keys
```

```output
['milk', 'eggs', 'milk'] 3
(3, 4) 2
2 True
36 ['ada', 'alan']
```

A realistic case uses all four at once. Below, a tuple holds one labelled example, a list holds the rows of a tiny dataset, a set collects the distinct labels, and a dict turns each label into an integer id, which is how classifiers are usually trained.

```python
dataset = [
    ("great product, works well", "positive"),   # tuple: a (text, label) record
    ("arrived broken", "negative"),
    ("great product, works well", "positive"),   # a list may hold duplicate rows
]

labels = set()                                   # set: the distinct labels
for text, label in dataset:
    labels.add(label)

label_to_id = {}                                 # dict: label -> integer id
for label in sorted(labels):
    label_to_id[label] = len(label_to_id)

print(len(dataset), sorted(labels))
print(label_to_id)
print(label_to_id["positive"])
```

```output
3 ['negative', 'positive']
{'negative': 0, 'positive': 1}
1
```

> [!WARNING]
> - `{}` is an empty **dict**. An empty set must be written `set()`.
> - `(5)` is just the number 5 in parentheses. A one-item tuple needs a comma: `(5,)`.
> - A tuple cannot be changed after it is created, and a set silently drops duplicates and has no order. Do not use them where you need the opposite.

```python
print(type({}).__name__, type(set()).__name__)
print(type((1)).__name__, type((1,)).__name__)

try:
    (1, 2).append(3)
except AttributeError as exc:
    print(exc)
```

```output
dict set
int tuple
'tuple' object has no attribute 'append'
```

> [!TIP]
> Choose the least powerful container that does the job. A tuple or a `frozenset` (an immutable set, chapter 4) cannot be changed by accident; a dict makes lookups explicit. Fewer allowed operations mean fewer ways to introduce bugs.

> [!IMPORTANT]
> **Interview note (E1).** The expected answer to "differences between list, tuple, set and dict" is the table above: ordered or not, mutable or not, duplicates, hashing requirement, lookup cost and typical use. Mention that dicts keep insertion order since Python 3.7 while sets have no guaranteed order.

### What every container can do: len, in, iteration and sorted

All four containers answer the same four questions, so code written for one often works for the others: `len(c)` (how many items), `x in c` (is it inside?), `for x in c` (visit each item) and `sorted(c)` (a new sorted list). For a dict these look at the **keys**. You can also convert between containers with `list(...)`, `tuple(...)`, `set(...)` and `dict(...)`. Each container is a box with a lid: whatever it holds, you can count the items, check for one and take them out one by one.

```python
containers = {
    "list": [3, 1, 2, 3],
    "tuple": (3, 1, 2, 3),
    "set": {3, 1, 2},
    "dict": {"c": 3, "a": 1, "b": 2},
}
for name, box in containers.items():
    print(name, len(box), 3 in box, sorted(box))
```

```output
list 4 True [1, 2, 3, 3]
tuple 4 True [1, 2, 3, 3]
set 3 True [1, 2, 3]
dict 3 False ['a', 'b', 'c']
```

Conversions are how real programs move between containers. Here a list of tokens becomes a sorted vocabulary, a token-to-id table and a frozen tuple:

```python
tokens = "the cat sat on the mat the end".split()

vocab = sorted(set(tokens))                        # set drops duplicates, sorted() returns a list
word_to_id = dict(zip(vocab, range(len(vocab))))   # pair each word with 0, 1, 2, ...
fixed_vocab = tuple(vocab)                         # freeze the final vocabulary

print(vocab)
print(word_to_id)
print(len(tokens), len(fixed_vocab))
```

```output
['cat', 'end', 'mat', 'on', 'sat', 'the']
{'cat': 0, 'end': 1, 'mat': 2, 'on': 3, 'sat': 4, 'the': 5}
8 6
```

> [!WARNING]
> - `in`, `for` and `sorted()` on a dict use the **keys**. Use `.values()` or `.items()` to reach values or pairs.
> - `sorted()` always returns a **list**, whatever you give it.
> - The iteration order of a set is not guaranteed, so never rely on `list(s)` giving a particular order. Use `sorted(s)` when you need a stable one.

```python
ages = {"ada": 36, "alan": 41}
print(36 in ages, "ada" in ages)          # in checks the keys
print(36 in ages.values())                # check the values explicitly
print(type(sorted({3, 1, 2})).__name__)   # sorted() always builds a list
```

```output
False True
True
list
```

> [!TIP]
> Write functions so that they accept any iterable (anything you can loop over) instead of requiring a list. Call `list(...)` or `sorted(...)` inside only if you need one, and callers can pass a tuple, a set or a dict.

> [!IMPORTANT]
> **Interview note (E1).** A common follow-up is "what do you get when you iterate over a dict, and in what order?" The keys, in insertion order since Python 3.7. A set gives its items in no guaranteed order.

### How to choose: decision rules

Choosing a container is like choosing a storage box: a labelled filing cabinet when you find things by label (`dict`), a guest list when you only ask "is this person invited?" (`set`), a sealed envelope for a fixed record (`tuple`) and a notebook for ordered notes (`list`). Ask four questions in this order.

| Question | Choose |
| --- | --- |
| Do you find things by a name or key (user id to record, word to count)? | `dict` |
| Do you only need to know whether something is present, or need unique items? | `set` |
| Is it a small fixed record that must not change (coordinates, a text and its label), or must it be a dict key? | `tuple` |
| None of the above: an ordered collection that grows, shrinks or has duplicates | `list` |

Two habits follow. Look things up by key instead of scanning a list, and convert a list to a set once if you test membership many times. When the choice is close, prefer the type that cannot be changed.

```python
history = ["hi", "hello", "bye"]      # ordered, grows over time: list
history.append("thanks")

location = (48.85, 2.35)              # fixed record: tuple

seen_ids = {101, 102}                 # "have I seen this id?": set
print(101 in seen_ids, 999 in seen_ids)

users = {101: "ada", 102: "alan"}     # find a record by key: dict
print(users[102])
print(history[-1], location[0])
```

```output
True False
alan
thanks 48.85
```

The cost difference is not theoretical. The next program times a membership test on a list and on a set that hold the same 20,000 numbers. `timeit.repeat` calls a function many times and returns the total time of each round; the smallest round is the one least disturbed by other programs. The `lambda: missing in ids` part is a `lambda`, a one-line function without a name.

```python
import timeit

ids = list(range(20_000))
ids_set = set(ids)
missing = 19_999            # the last item: the worst case for a list

list_time = min(timeit.repeat(lambda: missing in ids, number=100, repeat=5))
set_time = min(timeit.repeat(lambda: missing in ids_set, number=100, repeat=5))
print("set_is_faster =", set_time < list_time)
print("at_least_100x_faster =", list_time > 100 * set_time)
```

```output
set_is_faster = True
at_least_100x_faster = True
```

> [!WARNING]
> Set items and dict keys must be hashable. Putting a list in a set or using one as a dict key raises `TypeError`.

```python
try:
    {[1, 2]: "a list as a key"}
except TypeError as exc:
    print(type(exc).__name__, "unhashable type: 'list'" in str(exc))
```

```output
TypeError True
```

> [!NOTE]
> Exception wording is not part of Python's compatibility promise and changes between releases. Python 3.12 prints `unhashable type: 'list'` here, while Python 3.15 prints `cannot use 'list' as a dict key (unhashable type: 'list')`. Test the exception type, not the message text.

> [!TIP]
> Build the set or dict once, outside the loop, then query it many times. Measure before optimising: with ten items the difference is invisible.

> [!IMPORTANT]
> **Interview note (E1, M2).** "Which container gives the fastest membership test?" A set (or dict keys): `O(1)` on average, against `O(n)` for a list or tuple.

### Beyond the four: array, deque and dataclass

The four built-ins cover most needs. Three standard-library tools handle narrower problems better:

- `array.array` stores numbers of one C type side by side, with no separate object per number. Think of an egg carton: every slot holds the same kind of item, packed tightly.
- `collections.deque` (say "deck") is a double-ended queue with fast adds and removes at both ends. Think of a ticket counter with a door at each end.
- `dataclasses.dataclass` generates a class with named, typed fields. Think of a form with labelled boxes instead of an anonymous row of values.

Chapters [8](#8-the-collections-module-intermediate) and [10](#10-heaps-bisect-and-queues-intermediate-to-advanced) cover `deque` in depth, and chapter 3 compares dataclasses with named tuples. NumPy, a third-party package, is the standard tool for serious numeric arrays.

```python
from array import array
from collections import deque
from dataclasses import dataclass


@dataclass                                  # generates __init__, __repr__ and __eq__
class Example:
    text: str
    label: str


scores = array("d", [0.5, 0.25, 0.75])      # "d" is a C double: an 8-byte float
queue = deque(["job-1", "job-2"])
queue.append("job-3")                       # join at the right end
first = queue.popleft()                     # leave from the left end

print(scores[1], first, list(queue))
print(Example("great product", "positive"))
```

```output
0.25 job-1 ['job-2', 'job-3']
Example(text='great product', label='positive')
```

The memory saving of `array` is the main reason to use it. The sizes below are for 64-bit CPython (the standard Python from python.org); yours may differ slightly. A list stores a reference per item plus a separate float object per number, while the array stores the numbers directly.

```python
import sys
from array import array

values = [float(i) for i in range(1000)]
packed = array("d", values)

list_bytes = sys.getsizeof(values) + sum(sys.getsizeof(v) for v in values)
array_bytes = sys.getsizeof(packed)
print("list of floats:", list_bytes, "bytes")
print("array of doubles:", array_bytes, "bytes")
print("the array is about", round(list_bytes / array_bytes), "times smaller")
```

```output
list of floats: 32856 bytes
array of doubles: 8080 bytes
the array is about 4 times smaller
```

> [!WARNING]
> - An `array` holds only the one C type you choose when you create it (`"d"` above means doubles), and a `deque` does not support slicing.
> - A plain `@dataclass` is mutable and unhashable, so it cannot be a dict key or set item unless you write `@dataclass(frozen=True)`.

```python
from array import array
from collections import deque
from dataclasses import dataclass


@dataclass
class Example:
    text: str


try:
    deque([1, 2, 3])[0:2]
except TypeError as exc:
    print("deque slice ->", exc)

try:
    array("d").append("x")
except TypeError as exc:
    print("array text ->", exc)

try:
    hash(Example("a"))
except TypeError as exc:
    print("dataclass hash ->", exc)
```

```output
deque slice -> sequence index must be integer, not 'slice'
array text -> must be real number, not str
dataclass hash -> unhashable type: 'Example'
```

> [!TIP]
> Use a dataclass (or a `NamedTuple`, chapter 3) when a record has more than two or three fields or you want type hints. Reach for `array` or NumPy only after you know that memory or speed matters.

> [!IMPORTANT]
> **Interview note (M4, H2).** "When would you use a deque instead of a list?" For a first-in, first-out queue or a rolling window: `popleft()` and `appendleft()` are `O(1)`, while `pop(0)` and `insert(0, x)` on a list are `O(n)`.

## 2. Lists (Beginner to Intermediate)

A **list** is Python's general-purpose container: an ordered, changeable **sequence**. A sequence is an ordered container whose items you reach by position; lists, tuples, strings and ranges are all sequences. Most programs use lists more than any other structure, so it pays to know exactly what each operation does and what it costs.

The methods at a glance (`a` stands for any list; the sections below show each method at work):

| Method | What it does | Returns |
| --- | --- | --- |
| `a.append(x)` | Add one item at the end | `None` |
| `a.extend(iterable)` | Add every item of an iterable at the end | `None` |
| `a.insert(i, x)` | Insert `x` before position `i` | `None` |
| `a.remove(x)` | Remove the first item equal to `x` | `None` |
| `a.pop(i)` | Remove and return the item at `i` (default: the last) | The item |
| `a.clear()` | Remove every item | `None` |
| `a.index(x)` | Position of the first item equal to `x` | An `int` |
| `a.count(x)` | How many items equal `x` | An `int` |
| `a.sort()` | Sort in place | `None` |
| `a.reverse()` | Reverse in place | `None` |
| `a.copy()` | Make a shallow copy (a new list holding the same items) | A new list |

Methods that change a list in place return `None`, so you cannot mistake them for functions that build a new list. `pop` is the exception because it hands you the item it removed.

### Creating lists, indexing and negative indices

A list is a row of numbered boxes. Each box holds a **reference** (a link) to an object, and the boxes are numbered from `0`. The items can be of any type, mixed together, and can even be other lists. The number of a box is its **index** (plural: indices). A negative index counts from the end: `a[-1]` is the last item and `a[-len(a)]` is the first. Create a list with square brackets, or convert any iterable with `list(...)`.

```python
langs = ["python", "sql", "rust"]
print(langs[0], langs[2], langs[-1], langs[-3])
print(len(langs), langs.index("sql"))
print(list("abc"), list(range(3)), [0] * 4, [])
```

```output
python rust rust python
3 1
['a', 'b', 'c'] [0, 1, 2] [0, 0, 0, 0] []
```

Chat APIs for large language models (LLMs) take the conversation as a list of messages, oldest first. Order matters, and the newest message is always `history[-1]`.

```python
history = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is a list?"},
    {"role": "assistant", "content": "An ordered, changeable sequence."},
]
print(history[0]["role"], history[-1]["role"], len(history))

history.append({"role": "user", "content": "Thanks!"})
print(history[-1]["content"])
```

```output
system assistant 3
Thanks!
```

> [!WARNING]
> - Valid indices run from `0` to `len(a) - 1`, and from `-1` down to `-len(a)`. Anything else raises `IndexError`, including `a[0]` and `a[-1]` on an empty list.
> - Slices behave differently: they never raise `IndexError` (next section).

```python
items = []
for position in (0, -1):
    try:
        items[position]
    except IndexError as exc:
        print(position, "->", exc)

print(items[:1], items[-1:])
```

```output
0 -> list index out of range
-1 -> list index out of range
[] []
```

> [!TIP]
> Test for an empty list with `if not items:` instead of comparing the length. When you need both the position and the item, loop with `enumerate(items)` instead of `range(len(items))`.

> [!IMPORTANT]
> **Interview note.** Indexing is `O(1)` because a list is an array of references (see "How a list works inside" below). A negative index is only shorthand for `a[len(a) - k]`.

### Slicing: reading, copying and assigning ranges

A **slice** `a[start:stop:step]` cuts a piece out of a list and returns it as a new list. `start` is included and `stop` is excluded. Picture the numbers as marks between the items, like cut marks on a loaf of bread: `a[1:4]` is the piece between mark 1 and mark 4. Missing bounds default to the ends, `step` defaults to `1`, and a negative step walks backwards.

```python
a = [10, 20, 30, 40, 50, 60]
print(a[1:4], a[:2], a[4:], a[-2:])
print(a[::2], a[::-1], a[1:5:2])
```

```output
[20, 30, 40] [10, 20] [50, 60] [50, 60]
[10, 30, 50] [60, 50, 40, 30, 20, 10] [20, 40]
```

A slice on the left of `=` replaces that range, even with a different number of items, and `del` removes it. A slice with no bounds copies the list; `list(a)` and `a.copy()` do the same.

```python
a = [10, 20, 30, 40, 50, 60]
a[1:3] = ["x", "y", "z"]      # replace two items with three: the list grows
print(a)
del a[::2]                    # delete every second item
print(a)

copy1 = a[:]                  # three ways to copy the outer list
copy2 = list(a)
copy3 = a.copy()
copy1.append("new")
print(a, copy1)
print(copy2 == copy3 == a, copy2 is a)
```

```output
[10, 'x', 'y', 'z', 40, 50, 60]
['x', 'z', 50]
['x', 'z', 50] ['x', 'z', 50, 'new']
True False
```

Slicing is how you split data and cut it into batches. The last batch is smaller because a slice past the end is clipped instead of raising an error.

```python
rows = list(range(10))              # pretend these are 10 labelled examples
split = int(len(rows) * 0.8)
train, validation = rows[:split], rows[split:]
print(train, validation)

batch_size = 4
for start in range(0, len(rows), batch_size):
    print(rows[start:start + batch_size])
```

```output
[0, 1, 2, 3, 4, 5, 6, 7] [8, 9]
[0, 1, 2, 3]
[4, 5, 6, 7]
[8, 9]
```

> [!WARNING]
> - A slice out of range is clipped silently, which can hide an off-by-one bug.
> - Assigning to an extended slice (one with a step) needs exactly as many items as the slice holds.
> - A slice copies only the outer list. Nested lists inside are shared, not copied.

```python
a = [10, 20, 30, 40, 50, 60]
print(a[10:20])

try:
    a[::2] = [1, 2]
except ValueError as exc:
    print(exc)

nested = [[1], [2]]
shallow = nested[:]
shallow[0].append("shared")
print(nested)
```

```output
[]
attempt to assign sequence of size 2 to extended slice of size 3
[[1, 'shared'], [2]]
```

> [!TIP]
> A slice builds a new list, so it costs `O(k)` for `k` items. Avoid `a[1:]` inside loops and recursive calls: it copies the list on every step and turns the algorithm into `O(n^2)`. Pass indices instead. Python 3.12 adds `itertools.batched`, which does the batching loop above for you (chapter [14](#14-ai-engineers-lens)).

> [!IMPORTANT]
> **Interview note (M1).** `a[:]`, `list(a)` and `a.copy()` are **shallow copies**: the new list is separate, but its items are the same objects. [Chapter 7](#7-copying-shallow-vs-deep-intermediate) covers shallow versus deep copies in full.

### Adding items: append, extend and insert

`append(x)` adds **one** item at the end; if `x` is a list, the whole list becomes a single item. `extend(iterable)` adds **each** item of an iterable at the end. `insert(i, x)` puts `x` before position `i` and shifts everything after it one place to the right. Think of a queue of people: `append` is one person (who may be carrying a bag) joining the back, `extend` is a group joining one by one, and `insert` is someone squeezing into the middle while everyone behind steps back.

```python
a = [1, 2]
a.append(3)
a.append([4, 5])      # the whole list becomes ONE item
print(a)

b = [1, 2]
b.extend([4, 5])      # each item is added
b.extend("hi")        # any iterable works; a string yields its characters
print(b)

c = ["a", "c"]
c.insert(1, "b")      # insert before position 1
c.insert(99, "z")     # a position past the end appends
print(c)
```

```output
[1, 2, 3, [4, 5]]
[1, 2, 4, 5, 'h', 'i']
['a', 'b', 'c', 'z']
```

When a model embeds texts in batches, `extend` gives one flat list of vectors, while `append` keeps one sub-list per batch. A vector here is just a list of numbers.

```python
def embed_batch(texts):
    vectors = []
    for text in texts:                    # stand-in for a model call
        vectors.append([float(len(text)), float(text.count("a"))])
    return vectors


batches = [["data", "banana"], ["tea"]]
flat = []
nested = []
for texts in batches:
    vectors = embed_batch(texts)
    flat.extend(vectors)                  # one vector per text
    nested.append(vectors)                # one sub-list per batch

print(flat)
print(nested)
print(len(flat), len(nested))
```

```output
[[4.0, 2.0], [6.0, 3.0], [3.0, 1.0]]
[[[4.0, 2.0], [6.0, 3.0]], [[3.0, 1.0]]]
3 2
```

> [!WARNING]
> - `append`, `extend` and `insert` return `None`. Writing `items = items.append(3)` throws your list away.
> - `extend` with a string adds its characters, not the string.

```python
items = [1, 2]
items = items.append(3)       # BUG: append returns None
print(items)

words = ["ok"]
words.extend("hello")         # a string is an iterable of characters
print(words)
```

```output
None
['ok', 'h', 'e', 'l', 'l', 'o']
```

> [!TIP]
> Building a list item by item with `append` is fine: it is `O(1)` on average (see "How a list works inside"). `insert(0, x)` is `O(n)`, so for queues use a `deque` ("Why `list.pop(0)` is slow" below).

> [!IMPORTANT]
> **Interview note (E3).** `append` adds one object (even a list), `extend` adds every item of an iterable, and `insert` adds at a position and costs `O(n)`. All three return `None`.

### Removing items: pop, remove, del and clear

`pop()` removes and returns the last item, which is fast. `pop(i)` removes and returns the item at position `i`, and `remove(x)` deletes the first item equal to `x`; both must shift the items after the gap. `del a[i]` and `del a[i:j]` remove by position without returning anything, and `clear()` empties the list. Think of a stack of plates: taking the top plate is easy, while pulling one from the middle disturbs everything above it.

```python
stack = ["a", "b", "c", "d", "e"]
print(stack.pop())            # remove and return the last item
print(stack.pop(0))           # remove and return the item at position 0
stack.remove("c")             # remove the first item equal to "c"
print(stack)
del stack[0]                  # remove by position, nothing returned
print(stack)
stack.clear()                 # remove everything
print(stack)
```

```output
e
a
['b', 'd']
['d']
[]
```

A **stack** is a last-in, first-out (LIFO) structure, and a list is a good one because `append` and `pop()` both work at the end. An undo history is the classic example:

```python
steps = []
for name in ("load", "clean", "train"):
    steps.append(name)                 # push

while steps:
    print("undo", steps.pop())         # the last step added is undone first
```

```output
undo train
undo clean
undo load
```

> [!WARNING]
> - `remove(x)` deletes only the first match, and raises `ValueError` if there is none.
> - `pop()` raises `IndexError` on an empty list.
> - `pop(i)`, `remove(x)` and `del a[i]` are `O(n)` because later items shift left.

```python
tokens = ["<pad>", "hello", "<pad>", "world"]
tokens.remove("<pad>")
print(tokens)                          # only the first match is gone
tokens = [t for t in tokens if t != "<pad>"]
print(tokens)                          # build a new list to drop every match

try:
    [].pop()
except IndexError as exc:
    print("IndexError:", exc)

try:
    [1].remove(2)
except ValueError as exc:
    print("ValueError:", exc)
```

```output
['hello', '<pad>', 'world']
['hello', 'world']
IndexError: pop from empty list
ValueError: list.remove(x): x not in list
```

> [!TIP]
> Use `pop()` from the end for stacks. To drop many items, filter once with a list comprehension (next section) instead of calling `remove` repeatedly: each `remove` is `O(n)`, so a loop of them is `O(n^2)`.

> [!IMPORTANT]
> **Interview note.** Be ready to explain the difference between `pop`, `remove` and `del` (by index, by value, no return value) and which ones raise which error.

### List comprehensions

A **list comprehension** builds a new list from an iterable in one expression: `[expression for item in iterable if condition]`. Read it as "make a list of `expression` for each `item` in `iterable`, keeping only the items where `condition` is true". It does the same job as a loop with `append`, in less code. Think of a conveyor belt: each item passes a quality check (`if`), gets transformed (`expression`) and lands in a new box. The loop variable exists only inside the comprehension.

```python
numbers = [1, 2, 3, 4, 5, 6]

squares = [n * n for n in numbers]
even_squares = [n * n for n in numbers if n % 2 == 0]
print(squares)
print(even_squares)

result = []                      # the same list built with a loop
for n in numbers:
    if n % 2 == 0:
        result.append(n * n)
print(result == even_squares)
```

```output
[1, 4, 9, 16, 25, 36]
[4, 16, 36]
True
```

Cleaning text and filtering predictions are everyday data jobs. Notice that an `if` at the end filters items out, while `a if condition else b` at the front changes each item.

```python
raw_rows = ["  Great product ", "", "   ", "Arrived BROKEN", "ok"]
clean = [row.strip().lower() for row in raw_rows if row.strip()]
print(clean)

predictions = [
    {"label": "cat", "score": 0.91},
    {"label": "dog", "score": 0.42},
    {"label": "cat", "score": 0.77},
]
confident = [p["label"] for p in predictions if p["score"] >= 0.5]
print(confident)

decisions = ["keep" if p["score"] >= 0.5 else "review" for p in predictions]
print(decisions)
```

```output
['great product', 'arrived broken', 'ok']
['cat', 'cat']
['keep', 'review', 'keep']
```

> [!WARNING]
> - An `if` at the end **filters** (fewer items); `x if cond else y` at the front **transforms** (same number of items). Mixing the two up is a frequent comprehension bug.
> - Do not write a comprehension only for its side effects, such as `[print(x) for x in xs]`: it builds a throwaway list. Use a plain loop.
> - If a comprehension needs more than one condition and one nested loop, a normal loop is easier to read.

```python
values = [-2, 5, -1, 8]
print([v for v in values if v > 0])            # filter: fewer items
print([v if v > 0 else 0 for v in values])     # transform: same number of items
```

```output
[5, 8]
[0, 5, 0, 8]
```

> [!TIP]
> For large or endless data, a **generator expression** (the same syntax in parentheses) produces items one at a time instead of building a whole list. [Chapter 6](#6-comprehensions-and-unpacking-in-depth-intermediate) covers it, together with set and dict comprehensions.

> [!IMPORTANT]
> **Interview note (E5).** Asked to "write a list comprehension with a condition", write `[x for x in nums if x % 2 == 0]` and say it builds a new list; mention the generator expression as the memory-friendly variant.

### Concatenation, repetition and the `[[0] * 3] * 3` trap

`a + b` builds a **new** list holding the items of both. `a * n` builds a new list that repeats the items of `a` `n` times. `a += b` is different: it extends `a` **in place**, like `extend`. The trap is that repetition copies **references**, not objects. Repeating numbers or strings is harmless because they cannot change, but repeating a list gives you the same inner list several times. It is like giving three people the same house key: they all walk into the same house.

```python
a = [1, 2]
b = [3]
print(a + b, a * 2, [0] * 4)
print(a)                   # unchanged: + and * build new lists
a += b                     # in place, the same as a.extend(b)
print(a)
```

```output
[1, 2, 3] [1, 2, 1, 2] [0, 0, 0, 0]
[1, 2]
[1, 2, 3]
```

A confusion matrix counts how often each true class was predicted as each class. It needs one **separate** row per class, so the rows are built in a comprehension, which runs `[0] * n` once per row. `zip(true, pred)` walks both lists in step and hands you one true label and one prediction at a time.

```python
classes = ["cat", "dog", "bird"]
true = ["cat", "dog", "dog", "bird", "cat"]
pred = ["cat", "dog", "cat", "bird", "dog"]

n = len(classes)
matrix = [[0] * n for _ in range(n)]       # n separate rows
for t, p in zip(true, pred):
    matrix[classes.index(t)][classes.index(p)] += 1

for name, row in zip(classes, matrix):
    print(f"{name:>5}", row)
```

```output
  cat [1, 1, 0]
  dog [1, 1, 0]
 bird [0, 0, 1]
```

> [!WARNING]
> - `[[0] * 3] * 3` makes three references to **one** row, so changing one row changes all of them.
> - `a += b` changes the list in place, so every alias of `a` sees the change, while `a = a + b` creates a new list and leaves the aliases alone.

```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)
print(grid[0] is grid[1] is grid[2])

fixed = [[0] * 3 for _ in range(3)]
fixed[0][0] = 1
print(fixed)

x = [1, 2]
y = x                      # y is another name for the same list
x += [3]                   # in place: y sees the change
print(y)
x = x + [4]                # new list: y is unaffected
print(x, y)
```

```output
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
True
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
[1, 2, 3]
[1, 2, 3, 4] [1, 2, 3]
```

> [!TIP]
> Joining lists with `+` inside a loop copies everything built so far on every step, which is `O(n^2)` overall. Use `append`, `extend`, a comprehension or `itertools.chain` instead.

> [!IMPORTANT]
> **Interview note (M1).** `[[0] * 3] * 3` is a classic trap question about aliasing: `*` copies references, not objects. The fix is a comprehension that creates each row separately.

### Membership tests and searching

`x in a` answers "is it in the list?" by comparing `x` with each item from the front until one matches. For every item Python first checks whether it is the same object (`is`) and, if not, whether it is equal (`==`). `a.index(x)` returns the position of the first match (optional `start` and `stop` arguments limit the search to part of the list) and `a.count(x)` counts all matches. All three scan the list, so they cost `O(n)`. It is like looking for a name in an unsorted pile of papers: you check them one by one.

```python
langs = ["python", "sql", "rust", "sql"]
print("sql" in langs, "go" in langs)
print(langs.index("sql"), langs.count("sql"))

try:
    langs.index("go")
except ValueError:
    print("go is not in the list")
```

```output
True False
1 2
go is not in the list
```

The cost depends on where the item sits. Searching for the first item stops immediately, while searching for the last item scans everything.

```python
import timeit

data = list(range(20_000))
first = min(timeit.repeat(lambda: 0 in data, number=1000, repeat=5))
last = min(timeit.repeat(lambda: 19_999 in data, number=1000, repeat=5))
print("last item is slower to find:", last > first)
print("by more than 100 times:", last > 100 * first)
```

```output
last item is slower to find: True
by more than 100 times: True
```

If the list is **sorted**, you can do far better with the `bisect` module, which uses binary search: look at the middle, discard the half that cannot contain the answer, and repeat. That costs `O(log n)`: a million sorted items need only about 20 steps. `bisect_left` returns the position where an item is or would be inserted, `insort` inserts while keeping the list sorted, and `bisect` finds the bucket a value falls into.

```python
import bisect

ids = [10, 20, 30, 40]
print(bisect.bisect_left(ids, 30), bisect.bisect_left(ids, 35))   # where 30 is, where 35 would go
bisect.insort(ids, 35)                                             # insert and stay sorted
print(ids)

edges = [0.2, 0.4, 0.6, 0.8]                    # sorted bin edges
labels = ["very low", "low", "medium", "high", "very high"]
for score in (0.05, 0.2, 0.55, 0.95):
    print(score, "->", labels[bisect.bisect(edges, score)])
```

```output
2 3
[10, 20, 30, 35, 40]
0.05 -> very low
0.2 -> low
0.55 -> medium
0.95 -> very high
```

> [!WARNING]
> - `index` raises `ValueError` when the item is missing; check with `in` first or catch the error.
> - Membership uses identity first and equality second, which gives surprising results with `nan` (not a number) and with `True == 1`.

```python
nan = float("nan")
print(nan in [nan], float("nan") in [nan])      # identity is checked before equality
print(1 in [True], 1.0 in [1])                  # equality is used: True == 1 == 1.0
```

```output
True False
True True
```

> [!TIP]
> If you test membership repeatedly, convert the list to a set once (`O(1)` on average) or keep it sorted and use `bisect`. [Chapter 10](#10-heaps-bisect-and-queues-intermediate-to-advanced) covers `bisect` in depth.

> [!IMPORTANT]
> **Interview note (E1, M2).** `x in list` is `O(n)`, `x in set` is `O(1)` on average, and `bisect` on a sorted list is `O(log n)`. Knowing all three is the standard answer.

### How a list works inside: dynamic arrays and over-allocation

In CPython, a list object stores a pointer to one block of memory that holds the references to its items side by side, plus its current length and its **capacity**, the number of slots allocated. Because the slots are contiguous, `a[i]` is computed by simple arithmetic (start address plus `i` times the slot size), which is why indexing is `O(1)`. This structure is called a **dynamic array**.

When `append` finds no free slot, CPython allocates a larger block and copies the references over. It allocates **more than needed** (about 12.5% extra plus a few slots), so the next appends are cheap. Think of renting a bigger warehouse with spare shelves each time the old one fills up: moving is expensive but rare.

This is why `append` is **amortized** `O(1)`: one append is occasionally slow, but averaged over a long run each append costs a constant amount. The program below finds each point where the capacity grows.

```python
import struct
import sys

slot = struct.calcsize("P")          # bytes per reference: 8 on 64-bit Python
empty = sys.getsizeof([])
numbers = []
last_size = empty
for n in range(1, 31):
    numbers.append(n)
    size = sys.getsizeof(numbers)
    if size != last_size:
        print(f"length {n:>2}: capacity grew to {(size - empty) // slot}")
        last_size = size
```

```output
length  1: capacity grew to 4
length  5: capacity grew to 8
length  9: capacity grew to 16
length 17: capacity grew to 24
length 25: capacity grew to 32
```

How rare are the resizes? Appending a million items triggers only a few dozen of them.

```python
import sys

appends = 1_000_000
data = []
resizes = 0
last_size = sys.getsizeof(data)
for n in range(appends):
    data.append(n)
    size = sys.getsizeof(data)
    if size != last_size:
        resizes += 1
        last_size = size

print("appends:", appends)
print("resizes:", resizes)
print("resizes are rare:", resizes < appends / 1000)
```

```output
appends: 1000000
resizes: 86
resizes are rare: True
```

The costs that follow from this layout (`n` is the length of the list):

| Operation | Cost | Why |
| --- | --- | --- |
| `a[i]`, `a[i] = x`, `len(a)` | `O(1)` | Address arithmetic; the length is stored |
| `a.append(x)`, `a.pop()` | `O(1)` amortized | Work at the end; spare capacity |
| `a.extend(b)` | `O(len(b))` | One append per item |
| `a.insert(i, x)`, `a.pop(i)`, `del a[i]`, `a.remove(x)` | `O(n)` | Later items shift by one slot |
| `x in a`, `a.index(x)`, `a.count(x)` | `O(n)` | Linear scan |
| `a[i:j]`, `a.copy()`, `a + b` | `O(n)` | A new list is built |
| `a.sort()` | `O(n log n)` | Timsort (see "Sorting" below) |

> [!WARNING]
> - `sys.getsizeof(a)` measures only the list itself (its slots), **not** the objects it points to.
> - Capacity is not length: removing items does not return memory at once. The array shrinks only when the length falls below half of the capacity.
> - The exact growth numbers are an implementation detail of CPython, not a language promise.

```python
import sys

small = [1] * 3                    # three references to a tiny int
large = ["x" * 10_000] * 3         # three references to one 10,000-character string
print("same list size:", sys.getsizeof(small) == sys.getsizeof(large))
print("the string itself is big:", sys.getsizeof(large[0]) > 10_000)

data = list(range(1000))
before = sys.getsizeof(data)
for _ in range(400):
    data.pop()
print("memory kept after removing 40% of the items:", sys.getsizeof(data) == before)
```

```output
same list size: True
the string itself is big: True
memory kept after removing 40% of the items: True
```

> [!TIP]
> The growth strategy is why a loop of `append` calls is fine and preallocating is rarely worth it. For millions of numbers, a list stores a reference plus a separate float object per item (about 4 times more memory than an `array`, as measured in chapter 1); use `array` or NumPy.

> [!IMPORTANT]
> **Interview note (M2, H2).** "How is a list implemented?" A dynamic array of references: contiguous, over-allocated, `O(1)` indexing, amortized `O(1)` append, `O(n)` insert and delete at the front.

### Why `list.pop(0)` is slow, and the alternative

Because a list is one contiguous block, removing the first item means moving **all** the other references one slot to the left. That is `O(n)`; `insert(0, x)` and `del a[0]` pay the same price in the other direction. The move is one fast block copy, so you will not notice it on a short list, but the cost still grows with the length.

Imagine a queue in a narrow corridor where everyone must shuffle forward whenever the first person leaves. A `collections.deque` instead works like a ticket system: you just call the next number. The Python [documentation for `deque`](https://docs.python.org/3/library/collections.html#deque-objects) states it directly: lists "incur O(n) memory movement costs for `pop(0)` and `insert(0, v)`", while a deque has `O(1)` appends and pops at both ends.

```python
import timeit
from collections import deque

n = 20_000


def drain_list():
    items = list(range(n))
    while items:
        items.pop(0)          # O(n): every remaining item shifts left


def drain_deque():
    items = deque(range(n))
    while items:
        items.popleft()       # O(1)


list_time = min(timeit.repeat(drain_list, number=1, repeat=3))
deque_time = min(timeit.repeat(drain_deque, number=1, repeat=3))
print("deque_is_faster =", deque_time < list_time)
```

```output
deque_is_faster = True
```

Draining the whole list shows the total cost. The next program isolates **one** operation at the front of the list and shows that its price depends on the length of the list.

```python
import timeit


def pop_front(items):
    items.append(items.pop(0))       # remove at the front, add at the end


def insert_front(items):
    items.insert(0, items.pop())     # remove at the end, add at the front


def cost_per_call(operation, size):
    items = list(range(size))
    return min(timeit.repeat(lambda: operation(items), number=100, repeat=5)) / 100


for operation in (pop_front, insert_front):
    small = cost_per_call(operation, 1_000)
    large = cost_per_call(operation, 1_000_000)
    print(operation.__name__, "cost grows with length:", large > 100 * small)
```

```output
pop_front cost grows with length: True
insert_front cost grows with length: True
```

A first-in, first-out (FIFO) queue of jobs is the natural use. Work joins at the right and leaves from the left:

```python
from collections import deque

jobs = deque(["embed-doc-1", "embed-doc-2", "embed-doc-3"])
jobs.append("embed-doc-4")                # new work joins at the back
while jobs:
    print("processing", jobs.popleft())   # the oldest job leaves first
```

```output
processing embed-doc-1
processing embed-doc-2
processing embed-doc-3
processing embed-doc-4
```

> [!WARNING]
> - `del a[0]`, `a = a[1:]` and `insert(0, x)` are all `O(n)` too. Only operations at the **end** of a list are cheap.
> - A deque is not a drop-in list: reading an item in the middle (`d[i]`) is `O(n)`, and slicing is not supported.

> [!TIP]
> For a rolling window of the last `k` items use `deque(maxlen=k)` ([chapter 8](#8-the-collections-module-intermediate)). If you only need to consume a list once, reverse it and `pop()` from the end.

> [!IMPORTANT]
> **Interview note (H2).** "Why is `list.pop(0)` slow, and what is the alternative?" The array must shift `n - 1` references, so it is `O(n)`; use `collections.deque.popleft()`, which is `O(1)`.

### Modifying a list while iterating over it

A `for` loop over a list keeps a hidden position counter. It reads `a[0]`, then `a[1]`, and so on, until the counter reaches the current length. If you remove an item inside the loop, the items after it shift one place to the left, and the counter then steps **over** the item that slid into the spot you just visited. Python raises no error. It is like reading a book while someone tears out pages: the page that slides into place is never read.

```python
nums = [1, 2, 2, 3, 4, 4, 5]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)        # BUG: shifts items under the loop's feet
print(nums)                   # the evens 2 and 4 are still there
```

```output
[1, 2, 3, 4, 5]
```

There are three safe patterns. Pick the first unless you have a reason not to.

```python
numbers = [1, 2, 2, 3, 4, 4, 5]

# 1. Build a new list (usually the best choice)
only_odd = [n for n in numbers if n % 2 != 0]

# 2. Loop over a copy while changing the real list
changed = list(numbers)
for n in changed[:]:
    if n % 2 == 0:
        changed.remove(n)

# 3. Loop backwards by position: removals never shift items you have yet to visit
backwards = list(numbers)
for i in range(len(backwards) - 1, -1, -1):
    if backwards[i] % 2 == 0:
        del backwards[i]

print(only_odd, changed, backwards)
```

```output
[1, 3, 5] [1, 3, 5] [1, 3, 5]
```

Sometimes other code holds a reference to the same list, so you must change it in place. Assigning to a full slice (`a[:] = ...`) replaces the contents of the existing list object instead of creating a new one.

```python
corpus = ["alpha beta", "", "gamma", "  ", "delta epsilon"]
view = corpus                  # another name for the same list

corpus[:] = [doc for doc in corpus if doc.strip()]
print(view)
print(view is corpus)
```

```output
['alpha beta', 'gamma', 'delta epsilon']
True
```

> [!WARNING]
> - Lists skip items silently, but dicts and sets raise `RuntimeError` when their size changes during iteration.
> - Adding items to a list while looping over it can keep the loop running forever.

```python
scores = {"a": 1, "b": 2}
try:
    for key in scores:
        scores[key + "2"] = 0
except RuntimeError as exc:
    print(exc)
```

```output
dictionary changed size during iteration
```

> [!TIP]
> Filtering with a comprehension is `O(n)`. Calling `remove` inside a loop is `O(n^2)`, because every call searches and shifts. Prefer one pass that builds a new list, or `a[:] = [...]` when the list must stay the same object.

> [!IMPORTANT]
> **Interview note (H4).** "What happens if you modify a list while iterating?" No exception, but items are skipped because the iterator uses a position counter. Iterate over a copy, build a new list, or iterate backwards; dicts and sets raise `RuntimeError` instead.

### Flattening a nested list

To **flatten** is to turn a list of lists into one list of items. Imagine emptying several small boxes into one big box. For one level of nesting, use a comprehension with two `for` parts (read left to right, like two nested loops) or `itertools.chain.from_iterable`, which hands out the items lazily without building an intermediate list.

```python
from itertools import chain

nested = [[1, 2], [3], [4, 5, 6]]
print([x for sub in nested for x in sub])       # reads like two nested loops
print(list(chain.from_iterable(nested)))        # lazy chaining
```

```output
[1, 2, 3, 4, 5, 6]
[1, 2, 3, 4, 5, 6]
```

> [!NOTE]
> [3.15+] Python 3.15 allows unpacking inside a comprehension ([PEP 798](https://docs.python.org/3/whatsnew/3.15.html#pep-798-unpacking-in-comprehensions)), so `[*sub for sub in nested]` flattens one level. On Python 3.14 and older this line is a `SyntaxError`; use one of the two forms above.

<!-- py: 3.15+ -->
```python
nested = [[1, 2], [3], [4, 5, 6]]
print([*sub for sub in nested])
```

```output
[1, 2, 3, 4, 5, 6]
```

When the depth is unknown, use **recursion**: a function that calls itself on a smaller piece of the problem. Here the function calls itself on every sub-list it meets. The same idea flattens nested configuration or JSON-like data, and it can merge the chunks of several documents into one list before a retrieval system embeds them.

```python
def flatten(items):
    flat = []
    for item in items:
        if isinstance(item, list):
            flat.extend(flatten(item))     # recurse into the sub-list
        else:
            flat.append(item)
    return flat


print(flatten([1, [2, [3, [4]], 5], [], [[6]]]))

chunks_per_doc = [["intro", "usage"], [], ["faq"]]
print(flatten(chunks_per_doc))
```

```output
[1, 2, 3, 4, 5, 6]
['intro', 'usage', 'faq']
```

> [!WARNING]
> - Iterating over a string gives one-character strings, and iterating over a one-character string gives itself, so a flatten that asks "is it iterable?" instead of `isinstance(item, list)` recurses without end.
> - `sum(nested, [])` also flattens, but it is `O(n^2)` because every `+` copies the list built so far.

```python
import timeit
from itertools import chain


def naive_flatten(items):
    flat = []
    for item in items:
        try:
            iter(item)
        except TypeError:
            flat.append(item)
        else:
            flat.extend(naive_flatten(item))
    return flat


try:
    naive_flatten(["ab"])
except RecursionError as exc:
    print(type(exc).__name__)

lists = [[i] * 50 for i in range(1500)]
t_sum = min(timeit.repeat(lambda: sum(lists, []), number=1, repeat=3))
t_chain = min(timeit.repeat(lambda: list(chain.from_iterable(lists)), number=1, repeat=3))
print("chain_is_faster =", t_chain < t_sum)
print("same_result =", sum(lists, []) == list(chain.from_iterable(lists)))
```

```output
RecursionError
chain_is_faster = True
same_result = True
```

> [!TIP]
> `chain.from_iterable` is lazy, so you can process a very large nested structure item by item without ever holding the flat list in memory. For very deep structures, use an explicit stack instead of recursion to stay under Python's recursion limit.

> [!IMPORTANT]
> **Interview note (M6).** "How do you flatten a nested list?" Comprehension or `chain.from_iterable` for one level, recursion for any depth. Mention that `sum(lists, [])` is `O(n^2)` and that strings are iterable.

### Sorting: sorted() vs list.sort(), key= and reverse=

Python has two ways to sort. `sorted(iterable)` returns a **new** list and accepts any iterable. `list.sort()` sorts a list **in place** and returns `None`. Both sort ascending by default and accept `reverse=True` for descending order.

Both also accept `key=`. A **key function** takes one item and returns the value to compare, such as `len` or `str.lower`; Python calls it once per item. Both sorts are **stable**, which means items with equal keys keep their original order, and both use Timsort, Python's built-in sorting algorithm: it costs `O(n log n)` and is faster on data that is already partly ordered. Think of sorting exam papers by surname: the key is "look at the surname on the paper".

```python
words = ["banana", "Cherry", "apple"]
print(sorted(words))                          # uppercase letters sort before lowercase
print(sorted(words, key=str.lower))           # compare the lowercase versions
print(sorted(words, key=len, reverse=True))   # longest first
print(words)                                  # unchanged: sorted() builds a new list

numbers = [3, 1, 2]
result = numbers.sort()                       # sorts in place and returns None
numbers.reverse()                             # reverses in place, also returns None
print(numbers, result)
```

```output
['Cherry', 'apple', 'banana']
['apple', 'banana', 'Cherry']
['banana', 'Cherry', 'apple']
['banana', 'Cherry', 'apple']
[3, 2, 1] None
```

Ranking is the everyday use: highest score first, and ties broken by name. The key returns a tuple, and tuples compare item by item. Here the `lambda` takes one parameter: `lambda p: expr` is shorthand for `def f(p): return expr`.

```python
predictions = [
    {"name": "doc-b", "score": 0.80},
    {"name": "doc-a", "score": 0.80},
    {"name": "doc-c", "score": 0.95},
    {"name": "doc-d", "score": 0.10},
]
ranked = sorted(predictions, key=lambda p: (-p["score"], p["name"]))
for p in ranked:
    print(p["name"], p["score"])
```

```output
doc-c 0.95
doc-a 0.8
doc-b 0.8
doc-d 0.1
```

> [!WARNING]
> - `numbers = numbers.sort()` sets `numbers` to `None`.
> - `reverse=True` keeps equal items in their **original** order, which is not the same as reversing the sorted list.
> - Items of different types usually cannot be compared, so sorting a mixed list raises `TypeError`.
> - Strings sort by character code, so uppercase letters come before lowercase ones and accented letters come last.

```python
rows = [("a", 1), ("b", 2), ("c", 1), ("d", 2)]
print(sorted(rows, key=lambda r: r[1], reverse=True))
print(sorted(rows, key=lambda r: r[1])[::-1])

try:
    sorted([3, "a", 1])
except TypeError as exc:
    print(exc)
```

```output
[('b', 2), ('d', 2), ('a', 1), ('c', 1)]
[('d', 2), ('b', 2), ('c', 1), ('a', 1)]
'<' not supported between instances of 'str' and 'int'
```

In the first line `b` stays before `d` and `a` before `c`: equal keys keep their original order even with `reverse=True`. Reversing the sorted list, as in the second line, flips those ties.

> [!TIP]
> The key function runs once per item, so it is much cheaper than a pairwise comparison function. `operator.itemgetter` and `operator.attrgetter` are faster than a `lambda` for simple keys. If you only need the top `k` items, `heapq.nlargest` ([chapter 10](#10-heaps-bisect-and-queues-intermediate-to-advanced)) avoids a full sort, and `bisect.insort` keeps a list sorted as you add items. The official [Sorting Techniques guide](https://docs.python.org/3/howto/sorting.html) has many more recipes.

> [!IMPORTANT]
> **Interview note (M5).** `sorted()` returns a new list from any iterable; `list.sort()` sorts in place and returns `None`; both are stable Timsort in `O(n log n)`, and `key` is the function that computes each item's sort key.

## 3. Tuples and named tuples (Beginner)

A **tuple** is an ordered collection whose items you cannot add, remove or replace after it is created. That restriction is the feature: tuples are safe to share, cheap to store and, when every item is hashable, usable as dictionary keys. This chapter covers creating and unpacking tuples, using them as keys, the two named-tuple tools, and a guide for choosing between tuple, list, named tuple and dataclass.

### Creating tuples and why immutability matters

Think of a tuple as a sealed envelope: you can read everything inside, but you cannot swap an item. The technical word is **immutable** (see [mutable and immutable objects](#mutable-and-immutable-objects)). Python builds a tuple from commas, not from parentheses; parentheses only group items or write the empty tuple `()`. That is why a one-item tuple needs a trailing comma.

```python
point = (3, 4)
packed = 1, 2, 3                  # the commas make the tuple; parentheses are optional
single = (3,)                     # one item needs a trailing comma
not_a_tuple = (3)                 # just the number 3 in parentheses
print(point, packed, single, not_a_tuple)
print(type(single).__name__, type(not_a_tuple).__name__, tuple("abc"), ())

print(point[0], point[-1], point[0:1], len(point), 4 in point)
print(packed + point, point * 2, packed.count(2), packed.index(3))
try:
    point[0] = 99
except TypeError as exc:
    print("TypeError:", exc)
```

```output
(3, 4) (1, 2, 3) (3,) 3
tuple int ('a', 'b', 'c') ()
3 4 (3,) 2 True
(1, 2, 3, 3, 4) (3, 4, 3, 4) 1 2
TypeError: 'tuple' object does not support item assignment
```

A tuple has only two methods, `count` and `index`, because nothing can change; `+` and `*` build new tuples. Tuples compare item by item, first items first, like words in a dictionary. That makes them excellent sort keys and a natural way to return several results at once:

```python
results = [("bob", 82), ("alice", 82), ("carol", 91)]

# Highest score first, ties broken by name: tuples compare item by item.
ranked = sorted(results, key=lambda r: (-r[1], r[0]))
print(ranked)
print((1, 2) < (1, 3), (2,) < (1, 99), (1, 2) < (1, 2, 0))

def min_max_mean(values):
    """Return three results at once as one tuple."""
    return min(values), max(values), sum(values) / len(values)

print(min_max_mean([72, 85, 90, 64]))
```

```output
[('carol', 91), ('alice', 82), ('bob', 82)]
True False True
(64, 90, 77.75)
```

> [!WARNING]
> Parentheses alone do not make a tuple. `("admin")` is just a string, so `"min" in ("admin")` is a substring test instead of a membership test, and looping over it visits single characters.

```python
roles_wrong = ("admin")           # a string
roles_right = ("admin",)          # a one-item tuple
print("min" in roles_wrong, "min" in roles_right, list(roles_wrong), list(roles_right))
```

```output
True False ['a', 'd', 'm', 'i', 'n'] ['admin']
```

> [!TIP]
> Use a tuple for a fixed group of values (an image shape, a pair of coordinates, the allowed roles) and a list for a collection that grows. A list keeps spare capacity for future appends (see [chapter 2](#2-lists-beginner-to-intermediate)); a tuple never grows, so it needs none and is a little smaller than the equivalent list.

> [!IMPORTANT]
> **Interview note (E1).** A tuple is an ordered, immutable sequence. It is hashable when all its items are, so it can be a dict key or set item, and it is the natural type for fixed records and multiple return values. A list is mutable and not hashable.

### Packing, unpacking and swapping

**Packing** means putting several values into one tuple (`record = "Ada", 36`). **Unpacking** means pulling the items out into separate names in one statement. Picture a parcel with labelled shelves: the first item goes on the first shelf, the second on the second. The number of names must match the number of items, unless one name carries a star (`*`): it collects "all the rest" into a list. Any iterable can be unpacked, not only tuples.

```python
record = "Ada", 36, "London"                  # packing
name, age, city = record                      # unpacking
print(name, age, city)

a, b = 1, 2
a, b = b, a                                   # swap: the right side is built first, then unpacked
print(a, b)

first, *middle, last = [10, 20, 30, 40, 50]   # extended unpacking: * collects the rest
print(first, middle, last)
head, *tail = "python"                        # strings are iterable too
print(head, tail)

_, second, *_ = (1, 2, 3, 4)                  # _ is a convention for "I do not need this"
(x, y), label = (1, 2), "point"               # nested unpacking
print(second, x, y, label)

only, *rest = [1]                             # the starred name is always a list, even when empty
key1, key2 = {"k1": 1, "k2": 2}               # unpacking a dict gives its KEYS
print(only, rest, key1, key2)
```

```output
Ada 36 London
2 1
10 [20, 30, 40] 50
p ['y', 't', 'h', 'o', 'n']
2 1 2 point
1 [] k1 k2
```

Why does `a, b = b, a` need no temporary variable? Python evaluates the whole right side first and stores `(2, 1)` as a new tuple. Only then does it unpack that tuple into `a` and `b`, so neither value is lost. The same mechanism is what makes everyday code such as `for key, value in d.items()` work:

```python
def fake_llm(prompt):
    """Pretend model call: returns (text, prompt_tokens, completion_tokens)."""
    text = prompt.upper()
    return text, len(prompt.split()), len(text.split())

text, prompt_tokens, completion_tokens = fake_llm("summarize this report")
print(text, prompt_tokens, completion_tokens)

for row in ["alice,90,85,77", "bob,60,70"]:
    name, *scores = row.split(",")            # the first field is the name, the rest are scores
    average = sum(int(s) for s in scores) / len(scores)
    print(f"{name}: {average:.1f}")
```

```output
SUMMARIZE THIS REPORT 3 3
alice: 84.0
bob: 65.0
```

> [!WARNING]
> A wrong number of names raises `ValueError` (`a, b = (1, 2, 3)` fails with "too many values to unpack"). The starred name always receives a list, even an empty one, and unpacking a dict gives its keys, not its values, as the last lines above show.

> [!TIP]
> Return a tuple when a function produces two or three related results. Beyond that, return a named tuple or dataclass (later in this chapter) so callers cannot mix up the order. Use `_` for values you ignore.

> [!IMPORTANT]
> **Interview note.** Python has no special swap operation: `a, b = b, a` packs a tuple on the right and unpacks it on the left. Be ready to explain extended unpacking (`first, *rest = items`) as well.

### Tuples as dictionary keys and the mutable-item trap

A dict key or set item must be **hashable** (it has a fixed integer fingerprint for its whole life). A tuple is hashable when all of its items are, so tuples are the standard way to build a composite key such as `(row, column)` or `(model, prompt)`. [Chapter 4](#4-sets-and-frozensets-beginner-to-intermediate) introduces the hashing contract and [chapter 5](#5-dictionaries-beginner-to-advanced) explains why dict keys need it.

```python
grid = {(0, 0): "start", (0, 1): "wall", (2, 3): "goal"}
print(grid[(0, 0)], grid.get((9, 9), "unknown"))

for candidate in [(1, 2), (1, [2])]:
    try:
        hash(candidate)
        print(candidate, "is hashable")
    except TypeError:
        print(candidate, "is not hashable")
```

```output
start unknown
(1, 2) is hashable
(1, [2]) is not hashable
```

A cache keyed by a tuple is a typical real-world use: the key combines everything that determines the result.

```python
cache = {}

def embed(model, text):
    """Fake embedding call, cached per (model, text) pair."""
    key = (model, text)
    if key not in cache:
        print("computing", key)
        cache[key] = [float(len(model)), float(len(text))]
    return cache[key]

embed("small", "hello")
embed("small", "hello")           # served from the cache
embed("large", "hello")           # a different key, so it is computed again
print(len(cache))
```

```output
computing ('small', 'hello')
computing ('large', 'hello')
2
```

> [!WARNING]
> A tuple is immutable only one level deep. It stores references, and a reference to a list still lets you change that list. The tuple then holds different content and becomes unhashable. The augmented assignment `record[2] += [5]` is the classic puzzle: the list is extended in place, and then Python fails to store the result back into the tuple. The [Python FAQ](https://docs.python.org/3/faq/programming.html#faq-augmented-assignment-tuple-error) explains the steps.

```python
record = (1, 2, [3])
record[2].append(4)               # allowed: the tuple still points at the same list
print(record)

try:
    record[2] += [5]              # raises TypeError ...
except TypeError as exc:
    print("TypeError:", exc)
print(record)                     # ... yet the list was already extended

try:
    {record: "value"}
except TypeError:
    print("record is unhashable because it contains a list")
```

```output
(1, 2, [3, 4])
TypeError: 'tuple' object does not support item assignment
(1, 2, [3, 4, 5])
record is unhashable because it contains a list
```

> [!TIP]
> Build keys from immutable values. Convert a list with `tuple(items)`, use a `frozenset` when order does not matter (chapter 4), and normalise values (for example `text.lower()`) before putting them into the key so that equal-looking keys are really equal.

> [!IMPORTANT]
> **Interview note (M3).** "Can a tuple be a dict key?" Yes, if every item inside it is hashable; `(1, [2])` is not. Say that immutability is shallow, and that keys must be hashable because lookup is driven by the key's hash ([chapter 5](#5-dictionaries-beginner-to-advanced)).

### Named tuples: `collections.namedtuple` and `typing.NamedTuple`

A **named tuple** is a tuple whose positions also have names, like a spreadsheet row with column headers: `p.x` instead of `p[0]`. It is still a real tuple, so unpacking, indexing, comparison and hashing keep working. Two spellings exist. `collections.namedtuple("Point", ["x", "y"])` is a function call, handy when the field names are only known at run time (for example the header row of a CSV file). `typing.NamedTuple` uses class syntax and adds type hints, defaults and methods.

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p, p.x, p[1])                    # access by name or by position
x, y = p                               # unpacks like any tuple
print(x + y, p == (3, 4), isinstance(p, tuple))
print(Point._fields, p._asdict())
print(p._replace(x=10), p)             # _replace builds a NEW tuple; p is unchanged
try:
    p.x = 99
except AttributeError as exc:
    print(type(exc).__name__)
```

```output
Point(x=3, y=4) 3 4
7 True True
('x', 'y') {'x': 3, 'y': 4}
Point(x=10, y=4) Point(x=3, y=4)
AttributeError
```

In application code prefer the class form. Every named tuple also defines `__match_args__`, the tuple of its field names, so a `match` statement (structural pattern matching, Python 3.10+) can take chat messages apart by position:

```python
from typing import NamedTuple

class Message(NamedTuple):
    role: str
    content: str = ""                                # fields with defaults come last

    def is_question(self) -> bool:                   # methods work as in any class
        return self.content.endswith("?")

def route(message):
    match message:                                   # positional patterns use __match_args__
        case Message("system", text):
            return f"system prompt: {text}"
        case Message("user", text):
            return f"{'question' if message.is_question() else 'statement'}: {text}"
        case _:
            return "ignored"

print(Message.__match_args__, Message("user"))
for msg in [Message("system", "Be brief."), Message("user", "Why?"), Message("user", "Hi"), Message("tool", "x")]:
    print(route(msg))
```

```output
('role', 'content') Message(role='user', content='')
system prompt: Be brief.
question: Why?
statement: Hi
ignored
```

> [!WARNING]
> A named tuple is still a tuple, so equality ignores the type name: two different named tuples with the same values are equal, and they hash alike, so they collide as dict keys. Type hints are not enforced at run time. And a mutable default such as `[]` is created once and shared by every instance that omits it, because a named tuple does not guard against this the way `dataclass` does.

```python
from collections import namedtuple
from typing import NamedTuple

Point = namedtuple("Point", "x y")
Size = namedtuple("Size", "width height")
print(Point(1, 2) == Size(1, 2), Point(1, 2) == (1, 2))
print({Point(1, 2): "point", Size(1, 2): "size"})

class Job(NamedTuple):
    name: str
    tags: list = []                    # one list shared by every Job built without tags

first, second = Job("a"), Job("b")
first.tags.append("urgent")
print(second.tags, namedtuple("Bad", ["a", "class", "a"], rename=True)._fields)
```

```output
True True
{Point(x=1, y=2): 'size'}
['urgent'] ('a', '_1', '_2')
```

> [!TIP]
> A named tuple has no per-instance `__dict__`, so it costs about as much memory as a plain tuple, which makes it a good record type for millions of rows. Use `_asdict()` to hand a record to JSON code and `_replace()` to make a modified copy. For mutable defaults use an immutable value such as `()` or `None`.

> [!IMPORTANT]
> **Interview note.** "What is a namedtuple?" A factory for tuple subclasses whose items can also be read by name: immutable, light and unpackable. The `typing.NamedTuple` class form behaves the same at run time and adds hints, defaults and methods. Choose a dataclass instead when the record must change or needs validation.

### Tuple, list, named tuple or dataclass: how to choose

Ask two questions. Does the data change after creation? Does each position have a meaning of its own? If nothing changes and positions are interchangeable, use a tuple. If positions have meaning, name them. If the object must change, validate itself or carry behaviour, use a dataclass.

| Structure | Mutable | Named fields | Hashable | Unpacks | Typical use |
| --- | --- | --- | --- | --- | --- |
| `list` | yes | no | no | yes | growing sequence of similar items |
| `tuple` | no | no | if its items are | yes | small fixed record, multiple return values, composite key |
| `namedtuple` / `NamedTuple` | no | yes | if its items are | yes | light immutable record, CSV rows, tokens |
| `@dataclass` | yes | yes | no (by default) | no | record with validation, defaults or behaviour |
| `@dataclass(frozen=True)` | no | yes | yes, if its fields are | no | immutable record with methods |
| `dict` | yes | keys | no | keys only | records with dynamic fields, JSON payloads |

The program below checks four rows of the table instead of asking you to trust it:

```python
from dataclasses import dataclass
from typing import NamedTuple

class UserNT(NamedTuple):
    name: str
    age: int

@dataclass
class UserDC:
    name: str
    age: int

@dataclass(frozen=True)
class UserFrozen:
    name: str
    age: int

def can_hash(obj):
    try:
        hash(obj)
        return True
    except TypeError:
        return False

def can_unpack(obj):
    try:
        _, _ = obj
        return True
    except TypeError:
        return False

def can_mutate(obj):
    try:
        obj.age = 99
        return True
    except AttributeError:            # a frozen dataclass raises a subclass of AttributeError
        return False

candidates = {
    "tuple": ("Ada", 36),
    "NamedTuple": UserNT("Ada", 36),
    "dataclass": UserDC("Ada", 36),
    "frozen dataclass": UserFrozen("Ada", 36),
}
print(f"{'type':18}{'hashable':10}{'unpackable':12}mutable")
for label, obj in candidates.items():
    print(f"{label:18}{can_hash(obj)!s:10}{can_unpack(obj)!s:12}{can_mutate(obj)}")
```

```output
type              hashable  unpackable  mutable
tuple             True      True        False
NamedTuple        True      True        False
dataclass         False     False       True
frozen dataclass  True      False       False
```

In practice, tokens, rows and coordinates are tuples or named tuples. A model prediction is different: it is updated later and must stay valid, and neither kind of tuple can check its own values. That is the job of a dataclass:

```python
from dataclasses import dataclass

@dataclass
class Prediction:
    label: str
    score: float

    def __post_init__(self):
        if not 0.0 <= self.score <= 1.0:
            raise ValueError(f"score out of range: {self.score}")

prediction = Prediction("positive", 0.93)
prediction.score = 0.5                 # records that change: dataclass
print(prediction)
try:
    Prediction("positive", 1.7)
except ValueError as exc:
    print("ValueError:", exc)
```

```output
Prediction(label='positive', score=0.5)
ValueError: score out of range: 1.7
```

> [!WARNING]
> Do not use a bare tuple when the fields have meaning: `record[3]` tells the next reader nothing. Do not use a plain `@dataclass` as a dict key or set item: it defines `__eq__` and therefore sets `__hash__` to `None`. Add `frozen=True` when you want hashable records.

> [!IMPORTANT]
> **Interview note.** Start with the simplest type that fits and promote it when a requirement appears ([chapter 12](#12-immutability-and-safe-sharing-intermediate-to-advanced) returns to immutable records). A one-line rule: tuple for a fixed, unnamed record; named tuple for a fixed, named record; dataclass for a record that changes or validates; list for a growing sequence of similar items; dict when the field names are dynamic.

## 4. Sets and frozensets (Beginner to Intermediate)

A **set** is an unordered collection of unique items with very fast membership tests. This chapter covers creating and changing sets, the maths-style operations between them, why they are fast (and what that demands of their items), the standard answer to "remove duplicates while keeping order" (E2), and the immutable variant, the `frozenset`.

### Creating and changing sets

Think of a set as a bag of name tags. Adding the same tag twice changes nothing, you can ask "is this tag in the bag?" instantly, but there is no first or last tag and no way to ask for "the third one". Build a set with braces (`{1, 2, 3}`), with `set(iterable)`, or with a set comprehension. The empty set is `set()`, because `{}` already means an empty dict. The items must be hashable (see [chapter 1](#1-choosing-a-container-list-tuple-set-or-dict-beginner); the details follow later in this chapter).

```python
tags = {"python", "ai", "python", "data"}     # duplicates disappear
print(sorted(tags), len(tags))
print(type(set()).__name__, type({}).__name__)

tags.add("ml")
tags.update(["nlp", "ai"])                    # add many items; "ai" is already there
tags.discard("missing")                       # silent when the item is absent
tags.remove("data")                           # KeyError when the item is absent
print(sorted(tags), "ai" in tags)
try:
    tags.remove("data")
except KeyError as exc:
    print("KeyError:", exc)
try:
    tags[0]
except TypeError as exc:
    print(type(exc).__name__)                 # sets have no positions
```

```output
['ai', 'data', 'python'] 3
set dict
['ai', 'ml', 'nlp', 'python'] True
KeyError: 'data'
TypeError
```

A set of unique tokens is the starting point of most text processing, and a set also remembers what you have already seen:

```python
text = "the cat sat on the mat the end"
tokens = text.split()
vocab = set(tokens)                           # unique tokens only
print(len(tokens), len(vocab), sorted(vocab))
three_letter = {t for t in tokens if len(t) == 3}     # set comprehension
print(sorted(three_letter))

seen_before = set()
for token in tokens:
    if token in seen_before:
        print("repeat:", token)
    seen_before.add(token)
```

```output
8 6 ['cat', 'end', 'mat', 'on', 'sat', 'the']
['cat', 'end', 'mat', 'sat', 'the']
repeat: the
repeat: the
```

> [!WARNING]
> A set promises no order. Small integers often come out sorted by accident, which tempts people to rely on it. Strings are worse: Python salts their hashes differently in every process, so the same set can print in a different order on every run. The program below starts fresh interpreters with different hash seeds to prove it.

```python
import os
import subprocess
import sys

CODE = "print(list({'apple', 'banana', 'cherry', 'date', 'elder', 'fig'}))"

def set_order(seed):
    env = {**os.environ, "PYTHONHASHSEED": str(seed)}
    run = subprocess.run([sys.executable, "-c", CODE], env=env, capture_output=True, text=True)
    return run.stdout.strip()

orders = {set_order(seed) for seed in range(4)}
print("one set, several different orders:", len(orders) > 1)
```

```output
one set, several different orders: True
```

> [!TIP]
> Wrap a set in `sorted(...)` before printing, logging or comparing it in a test; the output is then identical on every run. A set also loses counts: it remembers that "the" occurred, not how often. For counts use `Counter` ([chapter 8](#8-the-collections-module-intermediate)).

> [!IMPORTANT]
> **Interview note (E1).** A set stores unique, hashable items with no order and `O(1)` average membership. Use `set()` for an empty set, because `{}` is a dict.

### Set operations: union, intersection, difference and more

Set operations are the Venn diagrams from school mathematics. Each has an operator and a method:

- Union, everything in either set: `a | b` or `a.union(b)`.
- Intersection, only what both share: `a & b` or `a.intersection(b)`.
- Difference, in the first set but not the second: `a - b` or `a.difference(b)`.
- Symmetric difference, in exactly one of the two: `a ^ b` or `a.symmetric_difference(b)`.
- Subset and superset tests: `a <= b` (or `a.issubset(b)`), `a >= b` (or `a.issuperset(b)`); `<` and `>` demand that the sets are not equal.
- No overlap at all: `a.isdisjoint(b)`.

```python
a = {"alice", "bob", "carol"}
b = {"bob", "dave"}
print(sorted(a | b))                      # union
print(sorted(a & b))                      # intersection
print(sorted(a - b), sorted(b - a))       # difference depends on the order of the operands
print(sorted(a ^ b))                      # symmetric difference
print({"bob"} <= a, {"bob"} < a, a >= {"bob"}, a.isdisjoint({"zed"}))
print({1, 2} <= {2, 3}, {1, 2} >= {2, 3}, {1, 2} == {2, 3})    # neither contains the other
```

```output
['alice', 'bob', 'carol', 'dave']
['bob']
['alice', 'carol'] ['dave']
['alice', 'carol', 'dave']
True True True True
False False False
```

Comparing two snapshots and measuring the overlap of two texts are the everyday uses:

```python
old_files = {"a.txt", "b.txt", "c.txt"}
new_files = {"b.txt", "c.txt", "d.txt"}
print("added:", sorted(new_files - old_files))
print("removed:", sorted(old_files - new_files))
print("unchanged:", sorted(old_files & new_files))

def jaccard(text_a, text_b):
    """Overlap of two texts: shared words divided by all distinct words."""
    words_a, words_b = set(text_a.split()), set(text_b.split())
    union = words_a | words_b
    return len(words_a & words_b) / len(union) if union else 1.0

print(jaccard("the cat sat", "the cat ran"), jaccard("a b", "c d"), jaccard("", ""))
```

```output
added: ['d.txt']
removed: ['a.txt']
unchanged: ['b.txt', 'c.txt']
0.5 0.0 1.0
```

> [!WARNING]
> The operators insist on two sets (`{1, 2} | [3]` raises `TypeError`), while the named methods accept any iterable (`{1, 2}.union([3])` works). Subset tests are only a partial order: for `{1, 2}` and `{2, 3}` neither contains the other and they are not equal, so all three comparisons on the last line above are false. That is why `sorted()` or `max()` on a list of sets gives meaningless results.

> [!TIP]
> Use `a.isdisjoint(b)` instead of `not (a & b)`: it never builds the intersection. Intersection costs about `O(min(len(a), len(b)))` on average, so intersecting a small set with a huge one is cheap. The in-place forms `|=`, `&=`, `-=` and `^=` change the left set instead of building a new one. To combine many sets use `set().union(*list_of_sets)`.

> [!IMPORTANT]
> **Interview note.** "Find the common items of two lists": `set(a) & set(b)`, which is `O(n + m)` but loses order and duplicates. Mention that `-` is not symmetric while `^` is.

### Why sets are fast: hashing and equality

A set does not scan its items. It computes a number from the item, its **hash** (the built-in `hash()` returns it), uses that number to jump to a position in an internal table, and then confirms the match with `==`. It works like a library with numbered shelves: the number tells you which shelf to check, so you never walk past every book. Two rules make this work. Items that compare equal must have the same hash, and an item's hash must never change while it sits in the set. Numbers, strings and tuples of those follow the rules automatically; [chapter 5](#5-dictionaries-beginner-to-advanced) explains why lists and dicts cannot.

```python
import timeit

n = 20_000
as_list = list(range(n))
as_set = set(as_list)
missing = -1                       # absent, so the list must be scanned completely

list_time = timeit.timeit(lambda: missing in as_list, number=200)
set_time = timeit.timeit(lambda: missing in as_set, number=200)
print("set lookup is at least 100 times faster:", list_time / set_time > 100)
```

```output
set lookup is at least 100 times faster: True
```

For your own classes you decide what "equal" means, so you must supply a matching hash. Hash the same fields that `__eq__` compares:

```python
class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name

    def __eq__(self, other):
        return isinstance(other, User) and self.user_id == other.user_id

    def __hash__(self):
        return hash(self.user_id)             # must agree with __eq__

    def __repr__(self):
        return f"User({self.user_id}, {self.name!r})"

users = {User(1, "ada"), User(2, "lin"), User(1, "ada (duplicate)")}
print(sorted(users, key=lambda u: u.user_id))
print(User(2, "anything") in users)
```

```output
[User(1, 'ada'), User(2, 'lin')]
True
```

> [!WARNING]
> If a class defines `__eq__` and no `__hash__`, Python sets `__hash__` to `None` and the instances become unusable in sets. Lists, dicts and sets are unhashable for the same reason: they compare by content and can change. The [data model reference](https://docs.python.org/3/reference/datamodel.html#basic-customization) states the rules.

```python
class Bad:
    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        return self.value == other.value

print(Bad.__hash__)                       # defining __eq__ removed the default hash
try:
    {Bad(1)}
except TypeError:
    print("TypeError: Bad instances cannot be set items")
```

```output
None
TypeError: Bad instances cannot be set items
```

> [!TIP]
> Build a set once, outside the loop, and query it many times. When a custom class is only a bundle of values, `@dataclass(frozen=True)` generates matching `__eq__` and `__hash__` for you. In `__hash__`, combine the compared fields in a tuple: `hash((self.a, self.b))`.

> [!IMPORTANT]
> **Interview note (E1, M2).** "Why is `x in set` `O(1)`?" It is a hash table: the hash of `x` selects a slot directly. That is the average case; if many items collide the cost degrades towards `O(n)`. Equal objects must have equal hashes.

### Removing duplicates while keeping order

A set removes duplicates but forgets order, so it is not the whole answer to E2. The trick is to let a set do only the remembering, like a doorman with a guest list: each guest is let in the first time and turned away afterwards. Two techniques give `O(n)` time. The first is a loop with a "seen" set. The second, `dict.fromkeys`, works because dict keys are unique and keep insertion order ([chapter 5](#5-dictionaries-beginner-to-advanced)).

```python
nums = [3, 1, 3, 2, 1, 4]

seen = set()
unique = []
for n in nums:
    if n not in seen:             # O(1) membership test
        seen.add(n)
        unique.append(n)
print(unique)

print(list(dict.fromkeys(nums)))  # dict keys are unique and keep insertion order
print(sorted(set(nums)))          # a set removes duplicates but not in the original order
```

```output
[3, 1, 2, 4]
[3, 1, 2, 4]
[1, 2, 3, 4]
```

The loop version generalises to "unique by some key", which is what data pipelines need: keep the best search hit per document, or one record per normalised email address.

```python
def dedupe_by(items, key):
    """Keep the first item for each key and preserve the original order."""
    seen = set()
    unique = []
    for item in items:
        k = key(item)
        if k not in seen:
            seen.add(k)
            unique.append(item)
    return unique

hits = [("doc1", 0.9), ("doc2", 0.8), ("doc1", 0.7), ("doc3", 0.6)]
print(dedupe_by(hits, key=lambda hit: hit[0]))            # best-ranked hit per document
print(dedupe_by(["Ada@x.com", "lin@x.com", "ada@x.com"], key=str.lower))
print(dedupe_by([[1, 2], [3], [1, 2]], key=tuple))        # lists are unhashable: key by a tuple
```

```output
[('doc1', 0.9), ('doc2', 0.8), ('doc3', 0.6)]
['Ada@x.com', 'lin@x.com']
[[1, 2], [3]]
```

> [!WARNING]
> Items must be hashable, so a list of lists needs a key such as `tuple`, as the last line above shows. A dict comprehension `{key(x): x for x in items}` looks like an alternative but keeps the last item for each key (at the position of the first one), not the first item.

> [!TIP]
> `list(dict.fromkeys(items))` is the shortest form; the explicit loop is the most flexible, because you can add a key function, count the duplicates or stop early. Both need extra memory proportional to the number of unique items.

> [!IMPORTANT]
> **Interview note (E2).** "How do you remove duplicates while keeping order?" `list(dict.fromkeys(items))` or a seen-set loop, both `O(n)`. Add that `list(set(items))` loses the order. The full practice problem is in [chapter 16](#16-solving-this-sections-programming-problems).

### Frozensets: immutable, hashable sets

A **frozenset** is a set that cannot change after creation, like a laminated membership list. Because it cannot change, it can have a stable hash, so it can be an item of another set or a key of a dict, which a plain `set` cannot. It supports every read-only operation of a set.

```python
permissions = frozenset({"read", "write"})
print(sorted(permissions), "read" in permissions, len(permissions))
try:
    permissions.add("delete")
except AttributeError as exc:
    print(type(exc).__name__)

extended = permissions | {"admin"}              # operators still work and build a NEW frozenset
print(type(extended).__name__, type({"x"} | permissions).__name__, permissions == {"read", "write"})
```

```output
['read', 'write'] True 2
AttributeError
frozenset set True
```

Frozensets are the natural key when the order of a group does not matter: an undirected graph edge, or a cache of results per group of features.

```python
# An undirected edge is the same edge in either direction.
edges = {frozenset({"a", "b"}), frozenset({"b", "a"}), frozenset({"b", "c"})}
print(len(edges))

cache = {}

def score(features):
    """Cache results per unordered group of features."""
    key = frozenset(features)
    if key not in cache:
        cache[key] = len(key) * 10
    return cache[key]

print(score(["x", "y"]), score(["y", "x"]), len(cache))
```

```output
2
20 20 1
```

> [!WARNING]
> You cannot put a `set` inside a set (`{{1, 2}}` raises `TypeError`); use frozensets for the inner ones, as the `edges` example above does. The result type of a mixed operation follows the left operand, as the first example shows, although `==` between a set and a frozenset with the same items is true.

> [!TIP]
> Use a frozenset for module-level constants such as `STOP_WORDS` or `ALLOWED_ROLES`, so no code can change them by accident. [Chapter 12](#12-immutability-and-safe-sharing-intermediate-to-advanced) compares the immutable containers.

> [!IMPORTANT]
> **Interview note.** `set`: mutable, unhashable. `frozenset`: immutable, hashable, so it can be a dict key or an item of another set. Both need hashable items.

## 5. Dictionaries (Beginner to Advanced)

A **dictionary** (`dict`) maps keys to values, like a phone book: you look up a name (the key) and get a number (the value). Keys are unique and must be hashable; values can be anything. This chapter covers everyday use, merging (E4), insertion order, hashable keys (M3) and how dicts are built inside (H1).

### Creating dictionaries and reading, adding and removing items

Write a dict with braces and `key: value` pairs, or build one from pairs with `dict(...)`. `d[key]` reads a value and raises `KeyError` when the key is missing; assigning to a key adds it or overwrites it; `in` tests keys, never values.

```python
user = {"name": "Ada", "age": 36}
print(user["name"], len(user), "age" in user, "email" in user)   # in tests KEYS
user["email"] = "ada@example.com"       # add a new key
user["age"] = 37                        # overwrite an existing key
del user["email"]                       # remove a key
print(user)
try:
    user["phone"]
except KeyError as exc:
    print("KeyError:", exc)

print(dict([("a", 1), ("b", 2)]), dict(zip("xy", [10, 20])), dict(a=1, b=2))
```

```output
Ada 2 True False
{'name': 'Ada', 'age': 37}
KeyError: 'phone'
{'a': 1, 'b': 2} {'x': 10, 'y': 20} {'a': 1, 'b': 2}
```

Dicts nest freely, which is why they mirror JSON so well. A request to a chat model is exactly such a nest of dicts and lists:

```python
request = {
    "model": "demo-model",
    "messages": [
        {"role": "system", "content": "Be brief."},
        {"role": "user", "content": "What is a dict?"},
    ],
    "temperature": 0.2,
}
print(request["messages"][1]["content"])      # dicts and lists nest freely
print(list(request))                          # iterating a dict yields its keys
print(request.get("max_tokens", 256))         # .get returns a default instead of raising
```

```output
What is a dict?
['model', 'messages', 'temperature']
256
```

> [!WARNING]
> `dict.fromkeys(keys, value)` uses the same `value` object for every key. With a mutable value such as `[]`, all keys share one list. Build one list per key with a comprehension.

```python
shared = dict.fromkeys(["a", "b"], [])
shared["a"].append(1)
print(shared)                                  # both keys see the change
separate = {key: [] for key in ["a", "b"]}
separate["a"].append(1)
print(separate)
```

```output
{'a': [1], 'b': [1]}
{'a': [1], 'b': []}
```

> [!TIP]
> For keys that may be absent use `get`, an `in` test or `try/except KeyError`, and validate the keys of external JSON before relying on them. For counting and grouping, `defaultdict` and `Counter` ([chapter 8](#8-the-collections-module-intermediate)) remove the boilerplate.

> [!IMPORTANT]
> **Interview note.** A dict maps unique, hashable keys to values with `O(1)` average lookup, insert and delete, and it remembers insertion order since Python 3.7.

### Dictionary methods: get, setdefault, pop, popitem and update

The methods you will use daily differ mainly in what they do when the key is missing:

- `d.get(key, default)` returns the value or the default (`None` if omitted) and never changes `d`.
- `d.setdefault(key, default)` returns the value, and inserts the default first if the key is missing.
- `d.pop(key[, default])` removes a key and returns its value; without a default a missing key raises `KeyError`.
- `d.popitem()` removes and returns the most recently inserted pair (last in, first out).
- `d.update(other)` merges `other` into `d` in place; incoming values win.

```python
stock = {"apples": 3, "pears": 0}
print(stock.get("apples"), stock.get("kiwis"), stock.get("kiwis", 0))   # get never raises
print(stock.setdefault("kiwis", 5), stock)    # inserts the default when the key is missing
print(stock.pop("pears"), stock.pop("plums", None))   # a default avoids KeyError
stock.update({"apples": 10, "figs": 2})       # merge in place; incoming values win
print(stock)
print(stock.popitem(), stock)                 # removes the LAST inserted pair
```

```output
3 None 0
5 {'apples': 3, 'pears': 0, 'kiwis': 5}
0 None
{'apples': 10, 'kiwis': 5, 'figs': 2}
('figs', 2) {'apples': 10, 'kiwis': 5}
```

Counting and grouping are the two classic jobs for `get` and `setdefault`:

```python
words = "to be or not to be".split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1              # count occurrences
print(counts)

by_length = {}
for word in words:
    by_length.setdefault(len(word), []).append(word)    # group words by length
print(by_length)
```

```output
{'to': 2, 'be': 2, 'or': 1, 'not': 1}
{2: ['to', 'be', 'or', 'to', 'be'], 3: ['not']}
```

> [!WARNING]
> The default argument of `get` and `setdefault` is evaluated before the call, even when the key exists. If building the default is expensive or has side effects, that work is wasted on every call. Test with `if key not in d` instead, or use `defaultdict(factory)`, which calls the factory only for missing keys ([chapter 8](#8-the-collections-module-intermediate)).

```python
calls = []

def expensive_default():
    calls.append("computed")
    return 0

cache = {"x": 1}
cache.get("x", expensive_default())            # the default is built BEFORE get runs
cache.setdefault("x", expensive_default())
print(calls)
```

```output
['computed', 'computed']
```

> [!IMPORTANT]
> **Interview note.** Be ready to contrast `d[k]` (raises `KeyError`), `d.get(k)` (returns `None`, no insert) and `d.setdefault(k, v)` (inserts). `popitem()` is LIFO since Python 3.7; before that it removed an arbitrary pair.

### Views and iteration: keys, values and items

`d.keys()`, `d.values()` and `d.items()` return **views**: live windows onto the dict, not copies. Picture a shop window: if the stock changes inside, the window changes too. Iterating a dict directly yields its keys, `items()` yields `(key, value)` pairs that you normally unpack in the loop header, and `reversed(d)` walks backwards (Python 3.8+). Key views behave like sets, so `&`, `|` and `-` work on them.

```python
prices = {"apple": 1.2, "pear": 0.8}
keys = prices.keys()
for name, price in prices.items():
    print(name, price)
prices["kiwi"] = 2.0                  # a view is live: it sees the new key
print(list(keys), len(keys))
print(sorted(prices.keys() & {"apple", "grape"}), list(reversed(prices)))
```

```output
apple 1.2
pear 0.8
['apple', 'pear', 'kiwi'] 3
['apple'] ['kiwi', 'pear', 'apple']
```

Because key views are set-like, comparing two configurations takes three lines:

```python
old = {"lr": 0.1, "epochs": 3, "seed": 1}
new = {"lr": 0.05, "epochs": 3, "dropout": 0.2}
print("added:", sorted(new.keys() - old.keys()))
print("removed:", sorted(old.keys() - new.keys()))
changed = {k for k in old.keys() & new.keys() if old[k] != new[k]}
print("changed:", sorted(changed))
```

```output
added: ['dropout']
removed: ['seed']
changed: ['lr']
```

> [!WARNING]
> Adding or removing keys while looping over a dict raises `RuntimeError: dictionary changed size during iteration`. Changing the values of existing keys is fine. Loop over a snapshot (`list(d)`) or build a new dict instead. (A list behaves differently: it silently skips items, see [chapter 2](#2-lists-beginner-to-intermediate).)

```python
scores = {"a": 50, "b": 80, "c": 20}
try:
    for name, score in scores.items():
        if score < 60:
            del scores[name]
except RuntimeError as exc:
    print("RuntimeError:", exc)

scores = {"a": 50, "b": 80, "c": 20}
for name in list(scores):                  # iterate over a snapshot of the keys
    if scores[name] < 60:
        del scores[name]
print(scores)
print({n: s for n, s in {"a": 50, "b": 80, "c": 20}.items() if s >= 60})   # or build a new dict
```

```output
RuntimeError: dictionary changed size during iteration
{'b': 80}
{'b': 80}
```

> [!TIP]
> Loop with `for key, value in d.items()` instead of `for key in d: d[key]`: it avoids a second lookup per item. `values()` is not set-like, so `x in d.values()` scans every value in `O(n)`.

> [!IMPORTANT]
> **Interview note (H4).** Dicts and sets raise `RuntimeError` when their size changes during iteration; lists silently skip items. The safe patterns are a snapshot, a comprehension, or collecting the keys to delete first.

### Merging dictionaries

To **merge** two dicts means building one dict that holds the keys of both. When a key appears in both, the later dict wins, like transparencies stacked on a projector: the top layer covers the ones below. Python offers several spellings (E4). `a | b` (Python 3.9+) builds a new dict, `a |= b` and `a.update(b)` change `a` in place, and `{**a, **b}` is the unpacking form that also works on older versions.

```python
defaults = {"theme": "light", "font": 12, "lang": "en"}
user = {"theme": "dark", "font": 14}

print(defaults | user)                     # 3.9+: a new dict, the right side wins
print({**defaults, **user})                # the same result with unpacking (3.5+)
combined = dict(defaults)                  # copy first ...
combined.update(user)                      # ... then update in place
print(combined == defaults | user)
defaults |= user                           # in place: defaults itself changes
print(defaults)
```

```output
{'theme': 'dark', 'font': 14, 'lang': 'en'}
{'theme': 'dark', 'font': 14, 'lang': 'en'}
True
{'theme': 'dark', 'font': 14, 'lang': 'en'}
```

Layered configuration is the standard real-world case: built-in defaults, then a file, then environment variables, then command-line flags. `ChainMap` ([chapter 8](#8-the-collections-module-intermediate)) gives the same lookup without copying, but there the first mapping wins.

```python
from collections import ChainMap

defaults = {"model": "small", "temperature": 0.7, "max_tokens": 256}
from_file = {"temperature": 0.2}
from_env = {"max_tokens": 512}
from_cli = {"model": "large"}

config = defaults | from_file | from_env | from_cli          # later layers win
print(config)

layered = ChainMap(from_cli, from_env, from_file, defaults)  # a view: the FIRST mapping wins
print(layered["temperature"], dict(layered) == config)
```

```output
{'model': 'large', 'temperature': 0.2, 'max_tokens': 512}
0.2 True
```

> [!WARNING]
> Every merge form is shallow: if both dicts have a nested dict under the same key, the whole nested value is replaced, not combined. The `|` operator also insists on two dicts, while `update` and `|=` accept an iterable of pairs.

```python
defaults = {"db": {"host": "localhost", "port": 5432}, "debug": False}
override = {"db": {"port": 6543}}
print(defaults | override)                 # the whole "db" entry is replaced: host is gone
try:
    defaults | [("debug", True)]
except TypeError:
    print("| needs two dicts; update() and |= accept pairs")
defaults |= [("debug", True)]
print(defaults["debug"])
```

```output
{'db': {'port': 6543}, 'debug': False}
| needs two dicts; update() and |= accept pairs
True
```

> [!TIP]
> Copy before you merge (`dict(a)` or `a | b`) when `a` belongs to the caller, so you do not change their data. For nested configuration write a recursive deep merge; [chapter 14](#14-ai-engineers-lens) builds one.

> [!IMPORTANT]
> **Interview note (E4).** `{**a, **b}`, `a | b` (3.9+) and `a.update(b)`: later values win and the merge is shallow. Know which forms create a new dict and which modify one.

### Nested dictionaries, comprehensions and sorting

A **dict comprehension** (`{k: v for ...}`) builds a dict from any iterable in one expression; [chapter 6](#6-comprehensions-and-unpacking-in-depth-intermediate) covers comprehensions in depth. Sorting needs care: a dict has no sort method, and `sorted(d)` returns a sorted list of the keys. To sort by value, sort the `items()` and pass a `key` function that picks the value.

```python
squares = {n: n * n for n in range(1, 5)}               # dict comprehension
print(squares, {v: k for k, v in squares.items()})      # and its inverse

inventory = {"apple": 5, "pear": 12, "kiwi": 7}
print(sorted(inventory))                                          # the keys, sorted
print(sorted(inventory.items(), key=lambda kv: kv[1], reverse=True))   # pairs by value, descending
print(dict(sorted(inventory.items())))                            # a new dict sorted by key
print(max(inventory, key=inventory.get))                          # the key with the largest value
```

```output
{1: 1, 2: 4, 3: 9, 4: 16} {1: 1, 4: 2, 9: 3, 16: 4}
['apple', 'kiwi', 'pear']
[('pear', 12), ('kiwi', 7), ('apple', 5)]
{'apple': 5, 'kiwi': 7, 'pear': 12}
pear
```

Aggregating records by a field and reading nested configuration cover most backend uses:

```python
orders = [
    {"customer": "ada", "total": 30},
    {"customer": "lin", "total": 20},
    {"customer": "ada", "total": 15},
]
totals = {}
for order in orders:
    totals[order["customer"]] = totals.get(order["customer"], 0) + order["total"]
print(totals)

config = {"db": {"host": "localhost", "ports": [5432, 5433]}}
print(config["db"]["ports"][0])
print(config.get("cache", {}).get("ttl", 60))       # safe lookup through a missing level
```

```output
{'ada': 45, 'lin': 20}
5432
60
```

> [!WARNING]
> Inverting a dict silently loses entries when two keys share a value, because the second assignment overwrites the first. If values can repeat, group the keys in lists.

```python
grades = {"ada": "A", "lin": "B", "bob": "A"}
print({grade: name for name, grade in grades.items()})      # "ada" is lost
inverted = {}
for name, grade in grades.items():
    inverted.setdefault(grade, []).append(name)
print(inverted)
```

```output
{'A': 'bob', 'B': 'lin'}
{'A': ['ada', 'bob'], 'B': ['lin']}
```

> [!TIP]
> `sorted` is stable, so entries with equal values keep their insertion order. `operator.itemgetter(1)` is a faster, clearer alternative to `lambda kv: kv[1]`. For the top `k` entries of a large dict use `heapq.nlargest` ([chapter 10](#10-heaps-bisect-and-queues-intermediate-to-advanced)).

> [!IMPORTANT]
> **Interview note (M5).** "Sort a dict by value": `sorted(d.items(), key=lambda kv: kv[1])` returns a list of pairs; wrap it in `dict(...)` if you need a dict again. The `key` function maps each item to the value that is compared.

### Insertion order: what Python guarantees

A dict remembers the order in which keys were first inserted, and iteration, `keys()`, `values()`, `items()`, `list(d)` and `json.dumps` all follow it. The history matters in interviews (H1): before CPython 3.6 dicts had no usable order. CPython 3.6 kept insertion order as a side effect of a new, compact layout (explained below), but only as an implementation detail. Python 3.7 made it a language guarantee, so every compliant implementation must provide it (see the [data model reference](https://docs.python.org/3/reference/datamodel.html#dictionaries)).

> [!NOTE]
> Insertion order is guaranteed from Python 3.7. On 3.6 it worked in CPython only, and sets have never had it.

The rules are small: overwriting a key keeps its position, deleting and re-inserting a key moves it to the end, `popitem()` takes the last key, and two dicts are equal when their pairs are equal, whatever their order. It is insertion order, never sorted order.

```python
d = {"a": 1, "b": 2, "c": 3}
d["a"] = 100                      # overwriting keeps the position
del d["b"]
d["b"] = 2                        # re-inserting moves the key to the end
print(list(d), d.popitem())
print({"x": 1, "y": 2} == {"y": 2, "x": 1})
```

```output
['a', 'c', 'b'] ('b', 2)
True
```

Order is what makes a dict a safe way to assemble a prompt from named sections: the sections come out exactly as you inserted them.

```python
sections = {"system": "You are concise.", "examples": "Q: 1+1 A: 2", "question": "Q: 2+2 A:"}
prompt = " | ".join(f"[{name}] {text}" for name, text in sections.items())
print(prompt)
```

```output
[system] You are concise. | [examples] Q: 1+1 A: 2 | [question] Q: 2+2 A:
```

> [!WARNING]
> Dict equality ignores order but JSON text does not. Two equal dicts can serialise to different strings, so a cache key built from `json.dumps(payload)` misses unless you pass `sort_keys=True`.

```python
import json

a = {"model": "m", "temperature": 0.2}
b = {"temperature": 0.2, "model": "m"}
print(a == b, json.dumps(a) == json.dumps(b), json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True))
```

```output
True False True
```

> [!TIP]
> Rely on order only for data you inserted yourself. When a human-readable report needs sorted output, sort explicitly. `OrderedDict` ([chapter 8](#8-the-collections-module-intermediate)) is only needed when equality must also depend on order.

> [!IMPORTANT]
> **Interview note (H1).** "Since which version are dicts ordered?" Insertion order is guaranteed from Python 3.7; CPython 3.6 had it as an implementation detail of the compact dict.

### Hashable keys: what can be a key and why

Every dict key must be **hashable**. The reason is how lookup works (explained step by step in the next section): Python computes `hash(key)`, jumps to the matching slot, and then compares keys with `==`. That only works if the same key always produces the same hash. A list can change after you insert it, so its hash would have to change too, and the entry would be stranded in the wrong slot. Python prevents the problem by refusing lists, dicts and sets as keys. Think of a coat-check ticket: the number on it tells the clerk which hook holds your coat, so the number must never change after check-in. The two rules are the ones from [chapter 4](#4-sets-and-frozensets-beginner-to-intermediate): equal keys have equal hashes, and the hash never changes during the key's lifetime.

```python
samples = {
    "int": 42, "float": 3.14, "str": "key", "None": None, "bool": True,
    "tuple of ints": (1, 2), "tuple with a list": (1, [2]),
    "frozenset": frozenset({1}), "list": [1], "dict": {}, "set": set(),
}
for label, value in samples.items():
    try:
        hash(value)
        status = "hashable"
    except TypeError:
        status = "NOT hashable"
    print(f"{label:18}{status}")

print(hash(1) == hash(1.0) == hash(True))
mixed = {1: "int", 1.0: "float", True: "bool"}
print(mixed, len(mixed))                      # one key: 1 == 1.0 == True
```

```output
int               hashable
float             hashable
str               hashable
None              hashable
bool              hashable
tuple of ints     hashable
tuple with a list NOT hashable
frozenset         hashable
list              NOT hashable
dict              NOT hashable
set               NOT hashable
True
{1: 'bool'} 1
```

Keys are matched by equality, not by type, so `1`, `1.0` and `True` are one key: the first object inserted stays as the key and the last assignment wins as the value. A realistic consequence appears when a request carries a dict of parameters that you want in a cache key. A dict is unhashable, so convert it to a sorted tuple of pairs:

```python
def cache_key(model, params):
    """Turn a model name and a params dict into a hashable cache key."""
    return (model, tuple(sorted(params.items())))

cache = {cache_key("small", {"temperature": 0.2, "top_p": 1.0}): "cached answer"}
print(cache[cache_key("small", {"top_p": 1.0, "temperature": 0.2})])   # same params, other order
try:
    {("small", {"temperature": 0.2}): 1}
except TypeError:
    print("a dict inside the key makes the key unhashable")
```

```output
cached answer
a dict inside the key makes the key unhashable
```

> [!WARNING]
> A key whose hash changes after insertion is stranded: it is still stored in the dict, but lookups search the wrong slot. The dict saves each key's hash when the key is inserted and never recomputes it. This happens when a custom class hashes mutable fields.

```python
class Tag:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return self.name == other.name

    def __hash__(self):
        return hash(self.name)

tag = Tag("ai")
registry = {tag: "artificial intelligence"}
print(registry[Tag("ai")])
tag.name = "ml"                               # the key's hash would change while it is stored
print(Tag("ml") in registry, Tag("ai") in registry, len(registry))
```

```output
artificial intelligence
False False 1
```

> [!TIP]
> Prefer immutable keys: strings, integers, tuples of those, frozensets and frozen dataclasses. Normalise keys before use (`strip()`, `lower()`). Avoid floats as keys: rounding makes equal-looking values differ, and `float("nan")` is never equal to itself.

> [!IMPORTANT]
> **Interview note (M3).** "Why must dict keys be hashable? Can a tuple be a key?" Lookup is driven by the key's hash, so the hash must be stable and equal keys must hash alike. A tuple is a valid key if all its items are hashable. `1`, `1.0` and `True` collapse into one key.

### How a dict works inside: hash table and compact layout

A dict is a **hash table**: an array of slots in which the hash of a key decides which slot to look at first. Picture a hotel with numbered rooms. The hash is a room number computed from the guest's name, so the receptionist walks straight to the room instead of searching the whole building. A lookup has four steps:

1. Compute `hash(key)` and keep its low bits. For a table of `size` slots, always a power of two, the first slot is `hash & (size - 1)`.
2. If that slot is empty, the key is absent.
3. If it holds an entry, compare: the same object (`is`), or an equal hash and `==`, means found.
4. Otherwise this is a **collision**: two keys claimed the same slot. Python **probes**, which means it tries another slot along a fixed sequence derived from the hash, and repeats from step 2. Keeping every entry inside the table itself, with no linked lists, is called **open addressing**.

Since CPython 3.6 the table is **compact**. Instead of one large sparse array of full `(hash, key, value)` entries, there are two arrays: a small **index table** with one tiny integer per slot (or "empty"), and a dense **entries array** holding `(hash, key, value)` in insertion order. A slot stores the position of an entry. This saves memory: on a 64-bit build, an 8-slot table of 24-byte entries used 8 x 24 = 192 bytes, while the compact layout needs 8 x 1 for the indices plus 5 x 24 for the five entries it may hold, 128 bytes. It also explains the order: iterating a dict just walks the entries array, so you get insertion order for free. Deleting leaves a tombstone (a marker that keeps probe chains unbroken) and `popitem()` takes the last entry, which is why it is last in, first out.

The class below is a teaching model of this layout, not CPython's real code. It probes the next slot, and it grows when more than two thirds of the slots would be needed, like CPython.

```python
class MiniDict:
    """A teaching model of CPython's compact dict (not the real implementation)."""

    def __init__(self):
        self.indices = [None] * 8        # sparse index table: slot -> position in entries
        self.entries = []                # dense entries in insertion order: [hash, key, value]

    def _find(self, key):
        """Return (slot, position); position is None when the key is absent."""
        h = hash(key)
        mask = len(self.indices) - 1
        slot = h & mask                  # step 1: first slot from the low bits of the hash
        while self.indices[slot] is not None:
            pos = self.indices[slot]
            stored_hash, stored_key, _ = self.entries[pos]
            if stored_hash == h and (stored_key is key or stored_key == key):
                return slot, pos         # step 3: found
            slot = (slot + 1) & mask     # step 4: collision, probe the next slot
        return slot, None                # step 2: empty slot, key absent

    def __setitem__(self, key, value):
        slot, pos = self._find(key)
        if pos is not None:
            self.entries[pos][2] = value                          # existing key keeps its position
            return
        if (len(self.entries) + 1) * 3 > len(self.indices) * 2:   # more than 2/3 full: grow
            self._resize()
            slot, _ = self._find(key)
        self.indices[slot] = len(self.entries)
        self.entries.append([hash(key), key, value])

    def _resize(self):
        size = len(self.indices) * 2
        self.indices = [None] * size
        for pos, (h, _, _) in enumerate(self.entries):            # re-place every entry
            slot = h & (size - 1)
            while self.indices[slot] is not None:
                slot = (slot + 1) & (size - 1)
            self.indices[slot] = pos

    def __getitem__(self, key):
        _, pos = self._find(key)
        if pos is None:
            raise KeyError(key)
        return self.entries[pos][2]

    def __iter__(self):
        return (key for _, key, _ in self.entries)                # insertion order for free

model = MiniDict()
for key, value in [(3, "a"), (11, "b"), (19, "c"), (5, "d")]:     # 3, 11 and 19 all map to slot 3
    model[key] = value
print("indices:", model.indices)
print("entries:", model.entries)
print(model[19], list(model))
```

```output
indices: [None, None, None, 0, 1, 2, 3, None]
entries: [[3, 3, 'a'], [11, 11, 'b'], [19, 19, 'c'], [5, 5, 'd']]
c [3, 11, 19, 5]
```

Read the output like this: keys 3, 11 and 19 all belong in slot 3 (they are equal modulo 8). Key 3 takes it, key 11 probes to slot 4, key 19 probes on to slot 5, and key 5 finds slot 5 taken and settles in slot 6. The entries array never moves, so the order stays 3, 11, 19, 5. The practical result is a lookup that does not slow down as the dict grows:

```python
import timeit

small = {i: i for i in range(10)}
large = {i: i for i in range(1_000_000)}
t_small = timeit.timeit(lambda: small[7], number=200_000)
t_large = timeit.timeit(lambda: large[7], number=200_000)
print("a lookup in a 1,000,000-key dict costs about the same:", t_large < 3 * t_small)
```

```output
a lookup in a 1,000,000-key dict costs about the same: True
```

> [!WARNING]
> The model is a simplification. CPython probes in a pseudo-random sequence that mixes in more bits of the hash, which avoids long runs of collisions; its index table uses the smallest integer width that fits (1, 2, 4 or 8 bytes per slot); and the details change between versions. In an interview describe the idea (hash, slot, probe, index table plus entries array), not byte counts.

> [!IMPORTANT]
> **Interview note (H1).** "How are dicts implemented?" A hash table with open addressing. Since CPython 3.6 it is compact: a sparse index table points into a dense, insertion-ordered entries array. Average `O(1)` get, set and delete; worst case `O(n)` when many keys collide.

### Resizing, collisions and key sharing

A hash table stays fast only while it has free slots. CPython keeps a dict at most about two thirds full. The fraction of slots in use is the **load factor**. When the entries array is full, the dict **resizes**: it allocates a table roughly twice as large and re-places every entry. One resize costs `O(n)`, but the table doubles each time, so resizes become rarer and a single insert is `O(1)` amortized, the same idea as list growth in [chapter 2](#2-lists-beginner-to-intermediate). You can see the resizes through `sys.getsizeof`, which jumps whenever the memory block is reallocated:

```python
import sys

d = {}
last_size = sys.getsizeof(d)
grows_at = []
for n in range(1, 400):
    d[n] = n
    size = sys.getsizeof(d)
    if size != last_size:                      # the memory block was reallocated
        grows_at.append(n)
        last_size = size
print(grows_at)
print(grows_at[1:] == [size * 2 // 3 + 1 for size in (8, 16, 32, 64, 128, 256, 512)])
```

```output
[1, 6, 11, 22, 43, 86, 171, 342]
True
```

The first insert allocates 8 slots. The sixth insert finds the five usable entries (two thirds of 8) taken, so the table doubles to 16 slots, which hold ten entries, then 32 slots hold 21, and so on. The `True` on the last line confirms that every later resize happens exactly one entry past the two-thirds mark.

Objects store their attributes in dict-like storage too. If every instance carried a full dict, a million small objects would cost as much as a million dicts. CPython avoids that with **key-sharing** (PEP 412, since Python 3.3): all instances of a class share one table of attribute names, and each instance stores only its values.

Strings and bytes get a different hash in every process (**hash randomization**, switched on by default since Python 3.3 and controlled by the `PYTHONHASHSEED` environment variable, as [chapter 4](#4-sets-and-frozensets-beginner-to-intermediate) demonstrated). It defends servers against attackers who craft keys that all collide. The consequence for your code: never store `hash()` values or use them to shard data, because they change between runs. Use `hashlib` for anything that must be stable:

```python
import hashlib

def stable_bucket(text, buckets=10):
    """Deterministic bucket id: unlike hash(), it is the same in every process."""
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big") % buckets

ids = [f"user-{i}" for i in range(1000)]
train = [i for i in ids if stable_bucket(i) < 8]          # an 80/20 split by id
print(len(train), stable_bucket("user-42") == stable_bucket("user-42"))
```

```output
802 True
```

> [!WARNING]
> The `O(1)` promise is an average. If many keys share a hash, every lookup must walk past all of them and the dict degrades towards `O(n)` per operation, `O(n^2)` to build. The program below counts how often `__eq__` runs while building a dict with well-spread hashes and with one hash for every key.

```python
counter = {"eq_calls": 0}

class Key:
    """A key whose hash is either well spread or the same for every instance."""

    def __init__(self, value, same_hash):
        self.value = value
        self.same_hash = same_hash

    def __hash__(self):
        return 1 if self.same_hash else hash(self.value)

    def __eq__(self, other):
        counter["eq_calls"] += 1
        return self.value == other.value

def comparisons_to_build(n, same_hash):
    counter["eq_calls"] = 0
    table = {}
    for i in range(n):
        table[Key(i, same_hash)] = i
    return counter["eq_calls"]

for n in (100, 200, 400):
    print(n, comparisons_to_build(n, False), comparisons_to_build(n, True))
```

```output
100 0 4950
200 0 19900
400 0 79800
```

Doubling `n` quadruples the work in the colliding case, which is the signature of `O(n^2)`.

> [!TIP]
> Do not write constant or low-variety `__hash__` methods. Hash the same fields that `__eq__` compares, preferably as a tuple, and let hashes spread. For stable identifiers across processes use `hashlib`, never `hash()`.

> [!IMPORTANT]
> **Interview note (H1, M2).** Average `O(1)` get, set and delete; worst case `O(n)` with heavy collisions. The table resizes at about two thirds full, so inserts are `O(1)` amortized. String hashes are randomised per process (`PYTHONHASHSEED`) to resist collision attacks.

## 6. Comprehensions and unpacking in depth (Intermediate)

A **comprehension** builds a new container from an iterable in one expression, and **unpacking** with `*` and `**` spreads the items of an iterable or mapping into calls, literals and assignments. [Chapter 2](#2-lists-beginner-to-intermediate) introduced list comprehensions (E5). This chapter completes the picture: all four forms, scope rules, the walrus operator, generator expressions, unpacking, and the [3.15+] syntax that combines the two.

### The anatomy of a comprehension: list, set and dict forms

Picture an assembly line. Items arrive on a belt (the iterable), a quality gate rejects some of them (the `if`), a machine transforms each survivor (the expression), and the result lands in a bin whose shape you chose with the brackets: `[...]` for a list, `{...}` for a set, `{key: value ...}` for a dict. Every comprehension has this template: `expression for item in iterable if condition`. A second `for` clause nests inside the first, so the clauses read in the same order as the equivalent nested loops (see also [list comprehensions](#list-comprehensions)).

```python
nums = [1, 2, 3, 4, 5, 6]

evens_loop = []
for n in nums:                                   # the loop version ...
    if n % 2 == 0:
        evens_loop.append(n * n)

evens = [n * n for n in nums if n % 2 == 0]      # ... and the same logic as a comprehension
parities = {n % 2 for n in nums}                 # set comprehension
squares = {n: n * n for n in nums if n < 4}      # dict comprehension
print(evens_loop == evens, evens, sorted(parities), squares)

labels = ["even" if n % 2 == 0 else "odd" for n in nums]       # if/else goes BEFORE the for
pairs = [(x, y) for x in range(3) for y in range(3) if x < y]  # for clauses nest left to right
print(labels, pairs)
```

```output
True [4, 16, 36] [0, 1] {1: 1, 2: 4, 3: 9}
['odd', 'even', 'odd', 'even', 'odd', 'even'] [(0, 1), (0, 2), (1, 2)]
```

Building a vocabulary and encoding text as numbers uses all three forms, and it is how every tokenizer starts:

```python
docs = ["The cat sat", "the dog sat down", "A cat ran"]
tokens = {word for doc in docs for word in doc.lower().split()}             # set: unique words
token_to_id = {tok: i for i, tok in enumerate(sorted(tokens))}              # dict: word -> id
encoded = [[token_to_id[w] for w in doc.lower().split()] for doc in docs]   # list of lists
print(token_to_id)
print(encoded)
```

```output
{'a': 0, 'cat': 1, 'dog': 2, 'down': 3, 'ran': 4, 'sat': 5, 'the': 6}
[[6, 1, 5], [6, 2, 5, 3], [0, 1, 4]]
```

> [!WARNING]
> The order of `for` clauses is the order of the nested loops, which surprises many people when flattening or transposing a matrix. And a comprehension is for building a container: calling `print` inside one works, but it builds a useless list of `None` values.

```python
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [value for row in matrix for value in row]            # outer loop first
transposed = [[row[i] for row in matrix] for i in range(3)]  # an inner comprehension builds each new row
print(flat, transposed)

result = [print(n) for n in range(2)]                        # anti-pattern: use a for loop instead
print(result)
```

```output
[1, 2, 3, 4, 5, 6] [[1, 4], [2, 5], [3, 6]]
0
1
[None, None]
```

> [!TIP]
> Keep one idea per comprehension. When it needs more than two `for` clauses, a complicated condition, `break` or error handling, write a loop or give the condition a name: `[x for x in data if is_valid(x)]`.

> [!IMPORTANT]
> **Interview note (E5).** `[n for n in nums if n % 2 == 0]` builds a new list of the items that pass the condition. `if` after the `for` filters; `if/else` before the `for` transforms. Set and dict comprehensions use braces. For large data, switch to a generator expression.

### Scope, the walrus operator and closure surprises

A comprehension runs in its own small **scope** (the region in which a name is visible), so its loop variable disappears when it finishes. A plain `for` loop leaks its variable into the enclosing scope; a comprehension does not. The exception is the **walrus operator** `:=` (an assignment inside an expression, Python 3.8+), which assigns in the enclosing scope on purpose. The language reference adds one more rule: the iterable of the leftmost `for` is the one expression evaluated outside the comprehension's scope ([reference](https://docs.python.org/3/reference/expressions.html#comprehensions)).

```python
x = "outer"
squares = [x * x for x in range(4)]       # this x lives only inside the comprehension
print(squares, x)

for i in range(3):                         # a for loop DOES leak its variable
    pass
print(i)

lines = ["  a ", "", "  b", "   "]
cleaned = [text for line in lines if (text := line.strip())]   # strip once, test and keep
print(cleaned, repr(text))                 # the walrus target leaks: the last stripped value
```

```output
[0, 1, 4, 9] outer
2
['a', 'b'] ''
```

The walrus pays off whenever you need a computed value twice, once to filter and once to keep, for example the result of a regular-expression search:

```python
import re

lines = ["acc=0.91", "loss=nan", "acc=0.78", "note", "acc=0.85"]
pattern = re.compile(r"acc=([0-9.]+)")
scores = [float(m.group(1)) for line in lines if (m := pattern.search(line))]   # search once per line
print(scores, round(sum(scores) / len(scores), 3))
```

```output
[0.91, 0.78, 0.85] 0.847
```

> [!WARNING]
> Closures capture variables, not values: every lambda made in a comprehension sees the final value of the loop variable. A comprehension in a class body cannot see the class's variables, except in its first iterable. And the walrus is forbidden in a comprehension's iterable expression, on the iteration variable itself, and inside comprehensions directly in a class body.

```python
callbacks = [lambda: n for n in range(3)]
print([cb() for cb in callbacks])            # [2, 2, 2]: every lambda sees the final n
fixed = [lambda n=n: n for n in range(3)]    # a default argument freezes the current value
print([cb() for cb in fixed])

class Settings:
    base = 10
    try:
        doubled = [base * k for k in range(3)]     # base is a class variable ...
    except NameError as exc:
        doubled = f"NameError: {exc}"              # ... which the comprehension cannot see
    first_ok = [k for k in range(base)]            # only the first iterable is evaluated outside
print(Settings.doubled, len(Settings.first_ok))

for source in ("[y for x in (y := [1, 2])]", "[i := 0 for i in range(3)]"):
    try:
        compile(source, "<demo>", "eval")
    except SyntaxError as exc:
        print(exc.msg)
```

```output
[2, 2, 2]
[0, 1, 2]
NameError: name 'base' is not defined 10
assignment expression cannot be used in a comprehension iterable expression
assignment expression cannot rebind comprehension iteration variable 'i'
```

> [!IMPORTANT]
> **Interview note.** "Does a comprehension's loop variable leak?" Not in Python 3, unlike a `for` loop; a walrus target does. Lambdas capture variables, so bind the current value with a default argument.

### Generator expressions versus list comprehensions

Replace the square brackets with parentheses and you get a **generator expression**. Instead of building the whole list, it produces one item each time something asks for it. That is **lazy** evaluation: a cookie machine that bakes one cookie per button press, instead of baking all the cookies and storing them in a box. A generator is also **single-use**: once its items are consumed it is exhausted, and it has no `len()` or indexing.

```python
squares_list = [n * n for n in range(5)]
squares_gen = (n * n for n in range(5))
print(squares_list, type(squares_gen).__name__)
print(next(squares_gen), next(squares_gen))      # items are produced one at a time
print(list(squares_gen))                         # the rest
print(list(squares_gen))                         # exhausted: nothing left
print(sum(n * n for n in range(5)), max(len(w) for w in ["a", "bcd", "ef"]))   # no extra parentheses needed
```

```output
[0, 1, 4, 9, 16] generator
0 1
[4, 9, 16]
[]
30 3
```

Laziness gives you two things on big data: constant memory, and the ability to stop early. The program measures both:

```python
import tracemalloc

def peak_bytes(make):
    tracemalloc.start()
    make()
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak

n = 200_000
list_peak = peak_bytes(lambda: sum([i * i for i in range(n)]))
gen_peak = peak_bytes(lambda: sum(i * i for i in range(n)))
print("generator peak memory is under 1% of the list's:", gen_peak < list_peak / 100)

checked = []
def is_big(value):
    checked.append(value)
    return value > 3

print(any(is_big(v) for v in range(1000)), len(checked))      # stops at the first True
checked.clear()
print(any([is_big(v) for v in range(1000)]), len(checked))    # the list is built completely first
```

```output
generator peak memory is under 1% of the list's: True
True 5
True 1000
```

> [!WARNING]
> Only the iterable of the leftmost `for` is evaluated immediately; everything else, including names used in the expression, is looked up later, when the items are requested. A generator that reads a variable you change afterwards produces surprising values.

```python
data = [1, 2, 3]
factor = 2
gen = (n * factor for n in data)       # data is read NOW, factor only when items are requested
factor = 10
data = [100]
print(list(gen))

try:
    (n for n in undefined_name)        # the first iterable is evaluated immediately
except NameError:
    print("NameError at creation, not at first use")
```

```output
[10, 20, 30]
NameError at creation, not at first use
```

> [!TIP]
> Pass generator expressions straight to `sum`, `min`, `max`, `any`, `all`, `sorted`, `set`, `dict` and `str.join`. Use `list(...)` when you must loop twice, index or take `len`. For small inputs a list comprehension is often a little faster; the generator wins on memory for big or endless data, for example `sum(len(line) for line in file)` never holds the whole file.

> [!IMPORTANT]
> **Interview note.** List comprehension: eager, builds the full list, `O(n)` memory. Generator expression: lazy, single-use, `O(1)` memory. `any()` and `all()` over a generator short-circuit.

### Unpacking with * and ** in calls, literals and assignments

The star operators **unpack**: `*` spreads the items of an iterable, `**` spreads the key-value pairs of a mapping. Think of emptying a box of cards onto a table: the cards are now separate. They work in three places: in function calls (as arguments), in container literals (to build lists, tuples, sets and dicts), and in assignments (the `first, *rest = items` form from [chapter 3](#3-tuples-and-named-tuples-beginner)). Python 3.5 generalised them (PEP 448); the [reference](https://docs.python.org/3/reference/expressions.html#dictionary-displays) shows that in a dict display later values replace earlier ones.

```python
def area(width, height):
    return width * height

size = (3, 4)
options = {"width": 5, "height": 2}
print(area(*size), area(**options))            # * spreads positional arguments, ** keyword arguments

first, second = [1, 2], (3, 4)
print([*first, *second, 5], (*first, *second))
print(sorted({*first, *second, 2}))            # a set literal
print({**{"a": 1, "b": 2}, "b": 20, "c": 3})   # later keys win
head, *middle, tail = range(6)
print(head, middle, tail)
print(*[1, 2, 3], sep=" | ")                   # the same as print(1, 2, 3, sep=" | ")
```

```output
12 10
[1, 2, 3, 4, 5] (1, 2, 3, 4)
[1, 2, 3, 4]
{'a': 1, 'b': 20, 'c': 3}
0 [1, 2, 3, 4] 5
1 | 2 | 3
```

Merging default settings with overrides and forwarding every argument to another function are the two everyday uses:

```python
def call_model(prompt, *, model="small", temperature=0.7, max_tokens=256):
    return f"{model}|{temperature}|{max_tokens}|{prompt}"

base = {"model": "small", "temperature": 0.7}
overrides = {"temperature": 0.1, "max_tokens": 64}
settings = {**base, **overrides}                         # later keys win
print(call_model("hello", **settings))

def with_logging(func, *args, **kwargs):
    """Forward every argument unchanged to func."""
    print("calling", func.__name__, args, kwargs)
    return func(*args, **kwargs)

print(with_logging(call_model, "hi", temperature=0.3))
```

```output
small|0.1|64|hello
calling call_model ('hi',) {'temperature': 0.3}
small|0.3|256|hi
```

> [!WARNING]
> In a dict literal a repeated key silently takes the later value, but in a call a repeated keyword is an error, and `**` in a call needs string keys. Unpacking also copies references only, so nested objects stay shared.

```python
a, b = {"x": 1}, {"x": 2}
print({**a, **b})                            # in a literal the later value silently wins
try:
    dict(**a, **b)                           # in a call a repeated keyword is an error
except TypeError as exc:
    print("TypeError:", "multiple values" in str(exc))
try:
    print(**{1: "int key"})                  # ** needs string keys when calling
except TypeError as exc:
    print("TypeError:", exc)
```

```output
{'x': 2}
TypeError: True
TypeError: keywords must be strings
```

> [!TIP]
> In public functions prefer explicit parameters to a bare `**kwargs` pass-through: a misspelled option then fails immediately instead of being forwarded and ignored.

> [!IMPORTANT]
> **Interview note (E4).** `{**a, **b}` merges dicts (later wins), `f(*args, **kwargs)` forwards arguments, and `first, *rest = items` is extended unpacking.

### Unpacking inside comprehensions [3.15+]

Before Python 3.15 you could not put a star on the expression of a comprehension. [3.15+] Unpacking in comprehensions (PEP 798) allows `[*sub for sub in lists]` to flatten one level, `{*s for s in sets}` to union many sets, `{**d for d in dicts}` to merge many dicts (later ones win) and `(*sub for sub in lists)` for the lazy form. The [language reference](https://docs.python.org/3/reference/expressions.html#unpacking-in-comprehensions) describes `[*people for people in lists]` as roughly a loop that calls `result.extend(people)`.

The version that runs on every Python 3.12 or newer uses two `for` clauses, or `itertools.chain.from_iterable` for lists:

```python
from itertools import chain

lists = [[1, 2], [3], [], [4, 5]]
dicts = [{"a": 1, "b": 2}, {"b": 3}, {"c": 4}]

flat_loops = [item for sub in lists for item in sub]       # works on every version
flat_chain = list(chain.from_iterable(lists))              # also works everywhere
print(flat_loops == flat_chain, flat_loops)

merged = {key: value for d in dicts for key, value in d.items()}   # later dicts win
print(merged)
```

```output
True [1, 2, 3, 4, 5]
{'a': 1, 'b': 3, 'c': 4}
```

On 3.15 and newer the same results need no inner loop:

<!-- py: 3.15+ -->
```python
lists = [[1, 2], [3], [], [4, 5]]
dicts = [{"a": 1, "b": 2}, {"b": 3}, {"c": 4}]

print([*sub for sub in lists])                  # flatten one level
print(sorted({*sub for sub in lists}))          # one set from many
print({**d for d in dicts})                     # merge many dicts, later ones win
print(list((*sub for sub in lists)))            # the lazy generator form

layers = [{"model": "small"}, {"temperature": 0.2}, {"model": "large"}]
print({**layer for layer in layers})            # layered configuration in one expression
```

```output
[1, 2, 3, 4, 5]
[1, 2, 3, 4, 5]
{'a': 1, 'b': 3, 'c': 4}
[1, 2, 3, 4, 5]
{'model': 'large', 'temperature': 0.2}
```

> [!WARNING]
> Code that uses this syntax cannot even be imported on an older interpreter: the `SyntaxError` is raised when the file is compiled, before any line runs, so a `try/except` around it does not help. Library code that supports 3.12 to 3.14 must keep the two-`for` or `chain` forms until its minimum version is 3.15.

<!-- py: <3.15 -->
```python
for source in ("[*sub for sub in [[1], [2]]]", "{**d for d in [{'a': 1}]}"):
    try:
        compile(source, "<demo>", "eval")
    except SyntaxError:
        print("SyntaxError: needs Python 3.15 or newer")
```

```output
SyntaxError: needs Python 3.15 or newer
SyntaxError: needs Python 3.15 or newer
```

> [!IMPORTANT]
> **Interview note (M6).** "How do you flatten a nested list?" A nested comprehension or `chain.from_iterable` on any version; Python 3.15 adds `[*sub for sub in lists]`. All of these flatten one level; arbitrary depth needs recursion ([chapter 2](#2-lists-beginner-to-intermediate)).

## 7. Copying: shallow vs deep (Intermediate)

Copying looks simple until it fails in production: a "copy" of a default configuration that still changes the original, or a deep copy that crashes because an object owns a lock. This chapter answers interview question M1 (shallow copy vs deep copy) and then covers the follow-ups: shared references, cycles, custom copy behavior, cost and alternatives.

### Assignment binds a name, it does not copy

`b = a` copies nothing. It attaches a second name to the object that `a` already names, like two address labels on one parcel, so a change made through either name is visible through both. Function arguments are assignments too: a function receives the caller's object, not a copy of it. Names, objects and `is` are explained in [Names, objects and identity](#names-objects-and-identity).

```python
def add_system_prompt(messages):
    messages.insert(0, {"role": "system", "content": "Answer briefly."})
    return messages

history = [{"role": "user", "content": "Hi"}]
request = history                     # assignment: a second name, not a copy
add_system_prompt(request)            # the function mutates the one shared list
print(len(history), history is request)
```

```output
2 True
```

> [!WARNING]
> A function that mutates a list or dict argument changes the caller's object. Python's own API shows both styles: `list.sort()` changes the list and returns `None`, while `sorted()` returns a new list. Pick one style per function and make it clear from the name or the docstring.

> [!IMPORTANT]
> Interview (M1): start with "assignment copies nothing, it adds a name to the same object", then explain the two kinds of copy.

### Shallow copies: new container, same items

A **shallow copy** is a new container whose items are the same objects as in the original. Think of a new folder full of shortcuts: adding or deleting a shortcut in the new folder does not touch the old folder, but editing a file through any shortcut changes the one real file that both folders point to.

| Expression | Works on | Note |
| --- | --- | --- |
| `copy.copy(x)` | almost any object | keeps the exact type, also for subclasses |
| `x.copy()` | list, dict, set, deque, bytearray | on a subclass it can return the base type |
| `x[:]` | list and other sequences | on a list subclass it returns a plain list |
| `list(x)`, `dict(x)`, `set(x)` | any iterable or mapping | the constructor builds a new container |
| `[*x]`, `{**d}`, `{*s}` | iterables, dicts, sets | unpacking into a new literal |

```python
import copy

original = [[1, 2], [3, 4]]
copies = [copy.copy(original), original.copy(), original[:], list(original), [*original]]

print([c is not original for c in copies])         # every copy is a new outer list
print([c[0] is original[0] for c in copies])       # but the inner lists are shared
```

```output
[True, True, True, True, True]
[True, True, True, True, True]
```

Real-world case: a default request configuration that every call copies and then adjusts.

```python
DEFAULTS = {"model": "fake-small", "temperature": 0.2, "stop": ["###"]}

def build_request_buggy(**overrides):
    request = DEFAULTS.copy()                  # shallow copy: only the top-level keys are new
    request.update(overrides)
    request["stop"].append("END")              # mutates the list that DEFAULTS also holds
    return request

def build_request_fixed(**overrides):
    request = {**DEFAULTS, **overrides}
    request["stop"] = [*request["stop"], "END"]   # a new list for this request only
    return request

build_request_buggy(temperature=0.9)
build_request_buggy()
print("after buggy calls:", DEFAULTS["stop"])

DEFAULTS["stop"] = ["###"]
build_request_fixed(temperature=0.9)
build_request_fixed()
print("after fixed calls:", DEFAULTS["stop"])
```

```output
after buggy calls: ['###', 'END', 'END']
after fixed calls: ['###']
```

> [!WARNING]
> A shallow copy protects only the top level. Replacing a key in the copy is safe; mutating an object that both containers hold (the list under `"stop"`) changes both. Also, `x.copy()` and slices on a subclass of `list` or `dict` can return the base type, while `copy.copy()` keeps the subclass.

> [!IMPORTANT]
> Interview (M1): a shallow copy creates a new outer container but shares the inner objects ("new folder, same files"). It is safe when the items are immutable.

### Deep copies with copy.deepcopy

A **deep copy** copies the outer container and, recursively, every mutable object inside it. Think of photocopying the whole binder, every page of every section, instead of making a new table of contents that points to the old pages.

```python
import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0].append(99)
print("original:", original)
print("shallow: ", shallow)
print("deep:    ", deep)
```

```output
original: [[1, 2, 99], [3, 4]]
shallow:  [[1, 2, 99], [3, 4]]
deep:     [[1, 2], [3, 4]]
```

Real-world case: branching a conversation to try an alternative answer without touching the saved history.

```python
import copy

history = [
    {"role": "user", "content": "Summarize this report."},
    {"role": "assistant", "content": "It covers three topics."},
]

branch = copy.deepcopy(history)
branch[-1]["content"] = "It covers five topics."
branch.append({"role": "user", "content": "List them."})

print(len(history), history[-1]["content"])
print(len(branch), branch[-1]["content"])
```

```output
2 It covers three topics.
3 List them.
```

> [!WARNING]
> `deepcopy` copies everything it can reach, including data that was meant to be shared (a large lookup table referenced from a config), and it fails on objects that cannot be copied (locks, sockets, open files, database connections). [Customizing copies with `__copy__` and `__deepcopy__`](#customizing-copies-with-__copy__-and-__deepcopy__) shows how to control both problems.

> [!IMPORTANT]
> Interview (M1): a deep copy duplicates the nested objects recursively, so later changes to the original's inner objects no longer affect the copy. It is the general tool for small, JSON-like data and an expensive one for large data.

### How deepcopy handles shared references and cycles

While copying, `deepcopy` keeps a **memo**: a dictionary that maps the `id` of every object it has already copied to its copy. When it meets the same object again, it reuses that copy. Two consequences follow: sharing inside the structure is preserved (two references to one list become two references to one new list), and cycles end instead of recursing forever.

```python
import copy

shared = [1, 2]
data = {"a": shared, "b": shared}          # two keys, one list
clone = copy.deepcopy(data)

print(clone["a"] is clone["b"])            # the sharing is preserved inside the copy
print(clone["a"] is shared)                # but the list itself is new

loop = [1]
loop.append(loop)                          # a list that contains itself
loop_copy = copy.deepcopy(loop)
print(loop_copy[1] is loop_copy)           # the cycle is rebuilt inside the copy
print(loop_copy is loop)
```

```output
True
False
True
False
```

Real-world case: a document outline where every node knows its parent. The copy must point to its own parents, not back into the original tree.

```python
import copy

class Node:
    def __init__(self, name, parent=None):
        self.name = name
        self.parent = parent
        self.children = []
        if parent is not None:
            parent.children.append(self)

root = Node("report")
Node("intro", root)
Node("methods", root)

clone = copy.deepcopy(root)
child = clone.children[0]
print([c.name for c in clone.children])
print(child.parent is clone)              # the parent pointer stays inside the copy
print(child.parent is root)               # and never leaks back to the original
```

```output
['intro', 'methods']
True
False
```

> [!WARNING]
> `deepcopy` is recursive, so a very deep structure (a linked list thousands of nodes long) raises `RecursionError`. A JSON round trip is not a substitute: it turns shared references into separate copies and raises `ValueError: Circular reference detected` for cycles. If you hit the recursion limit, copy a flatter representation (ids and plain dicts) instead of the live objects.

> [!IMPORTANT]
> Interview: "How does `deepcopy` avoid infinite recursion?" It keeps a memo dictionary of objects already copied and reuses the copy when it meets the same object again.

### Customizing copies with `__copy__` and `__deepcopy__`

By default `copy.copy` builds a new instance and shallow-copies its attributes, and `deepcopy` deep-copies them. A class can take control by defining `__copy__(self)` and `__deepcopy__(self, memo)`. You need this when an attribute cannot be copied (a lock), should be shared on purpose (a client, a big read-only table), or needs fresh state in the copy.

Real-world case: a conversation object owns its messages but only borrows an API client. The client holds a lock, like a real connection pool, so it cannot be copied and should be shared anyway.

```python
import copy
import threading

class FakeLLM:
    """Stands in for an API client; the lock makes it impossible to copy."""
    def __init__(self):
        self.lock = threading.Lock()

class Conversation:
    def __init__(self, client, messages):
        self.client = client
        self.messages = messages

chat = Conversation(FakeLLM(), [{"role": "user", "content": "Hi"}])
try:
    copy.deepcopy(chat)
except TypeError as exc:
    print("plain deepcopy fails:", exc)

class ForkableConversation(Conversation):
    def __copy__(self):
        return type(self)(self.client, list(self.messages))     # new list, same message dicts

    def __deepcopy__(self, memo):
        clone = type(self).__new__(type(self))                  # empty instance, __init__ not called
        memo[id(self)] = clone                                  # register first so cycles find the clone
        clone.client = self.client                              # share the client on purpose
        clone.messages = copy.deepcopy(self.messages, memo)     # copy the messages, passing memo along
        return clone

chat = ForkableConversation(chat.client, chat.messages)
fork = copy.deepcopy(chat)
print("same client:", fork.client is chat.client)
print("same message dict:", fork.messages[0] is chat.messages[0])
print("shallow copy, same message dict:", copy.copy(chat).messages[0] is chat.messages[0])
```

```output
plain deepcopy fails: cannot pickle '_thread.lock' object
same client: True
same message dict: False
shallow copy, same message dict: True
```

> [!WARNING]
> If `__deepcopy__` calls `copy.deepcopy(x)` without passing `memo`, shared references and cycles inside the object are no longer tracked and the copy can recurse forever. Treat `memo` as an opaque object: pass it along, do not inspect it. The `copy` module does not copy modules, files, sockets or similar resources, and it returns functions and classes unchanged.

> [!TIP]
> An immutable class can return `self` from `__copy__` and `__deepcopy__`: if nothing can change, nothing needs copying. That is what tuples of immutable items and strings effectively do.

> [!IMPORTANT]
> Interview: "How do you customize copying?" Define `__copy__(self)` and `__deepcopy__(self, memo)`, pass `memo` to nested `deepcopy` calls, and mention that locks, sockets and open files cannot be deep-copied.

### Copying with changes: `dataclasses.replace` and `copy.replace` [3.13+]

Immutable records are never edited; you create a new record with some fields changed. `dataclasses.replace(obj, **changes)` does that for dataclasses and `namedtuple._replace(**changes)` does it for named tuples. [3.13+] `copy.replace(obj, **changes)` is the generic version: it supports named tuples, dataclasses and any class that defines `__replace__()`. Named tuples are introduced in [3. Tuples and named tuples (Beginner)](#3-tuples-and-named-tuples-beginner); immutable records return in [12. Immutability and safe sharing (Intermediate to Advanced)](#12-immutability-and-safe-sharing-intermediate-to-advanced).

Real-world case: a temperature sweep for an evaluation run, where every variant comes from one base configuration.

```python
from collections import namedtuple
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class GenerationConfig:
    model: str
    temperature: float
    stop: tuple = ()

base = GenerationConfig("fake-small", 0.0, ("###",))
sweep = [replace(base, temperature=t) for t in (0.0, 0.5, 1.0)]    # new objects, base is unchanged

print([cfg.temperature for cfg in sweep])
print(sweep[1])
print(all(cfg.stop is base.stop for cfg in sweep))     # replace is shallow: untouched fields are shared

Point = namedtuple("Point", "x y")
print(Point(1, 2)._replace(y=5))
```

```output
[0.0, 0.5, 1.0]
GenerationConfig(model='fake-small', temperature=0.5, stop=('###',))
True
Point(x=1, y=5)
```

On Python 3.13 and newer the generic function gives the same results. On 3.12 use `dataclasses.replace` and `_replace` as above.

<!-- py: 3.13+ -->
```python
import copy
from collections import namedtuple
from dataclasses import dataclass

@dataclass(frozen=True)
class GenerationConfig:
    model: str
    temperature: float

Point = namedtuple("Point", "x y")

print(copy.replace(GenerationConfig("fake-small", 0.2), temperature=0.9))
print(copy.replace(Point(1, 2), y=5))
```

```output
GenerationConfig(model='fake-small', temperature=0.9)
Point(x=1, y=5)
```

> [!WARNING]
> `replace` is shallow, and `frozen=True` only blocks re-assigning attributes. If a field holds a list, the old and the new object still share that list, and mutating it changes both. Use tuples and other immutable values for the fields of frozen objects.

> [!IMPORTANT]
> Interview: "How do you change one field of an immutable record?" You do not; you create a modified copy with `dataclasses.replace`, `namedtuple._replace` or [3.13+] `copy.replace`.

### What copying costs, and when not to copy

Copying costs time and memory in proportion to what is copied. A shallow copy touches the top-level items only; a deep copy walks every reachable object in Python code and is much slower. The cheapest copy is no copy: immutable objects can be shared freely, and the `copy` module knows it.

```python
import copy

pair = (1, 2)
tagged = (1, [2])
text = "prompt"

print(copy.copy(pair) is pair)
print(copy.deepcopy(pair) is pair)        # nothing inside is mutable: no copy is needed
print(copy.deepcopy(tagged) is tagged)    # contains a list: a new tuple holding a new list
print(copy.deepcopy(text) is text)
```

```output
True
True
False
True
```

Real-world case: a chat history with 2,000 messages. The timing check prints booleans with wide margins instead of raw times.

```python
import copy
import timeit

history = [{"role": "user", "content": f"message {i}", "meta": {"tokens": i}} for i in range(2_000)]

def best(fn):
    return min(timeit.repeat(fn, number=3, repeat=3))

shallow = best(lambda: list(history))
by_hand = best(lambda: [{**m, "meta": dict(m["meta"])} for m in history])
deep = best(lambda: copy.deepcopy(history))

print("deepcopy at least 100x slower than a shallow copy:", deep / shallow > 100)
print("deepcopy slower than copying by hand:", deep > by_hand)
```

```output
deepcopy at least 100x slower than a shallow copy: True
deepcopy slower than copying by hand: True
```

When only one branch of a nested structure changes, copy just the path to it and share everything else. This is called **structural sharing**.

```python
config = {"model": {"name": "fake-small", "temperature": 0.2}, "tools": ["search", "calc"]}

new = {**config, "model": {**config["model"], "temperature": 0.9}}   # copy only the path that changes
print(config["model"]["temperature"], new["model"]["temperature"])
print(new["tools"] is config["tools"])      # untouched branches are shared on purpose
```

```output
0.2 0.9
True
```

> [!WARNING]
> A JSON round trip (`json.loads(json.dumps(x))`) is often suggested as a fast deep copy, but it is not a faithful copy: tuples become lists, integer keys become strings, and sets, datetimes and custom objects raise `TypeError`.

> [!TIP]
> Share immutable data freely, copy mutable data at the boundary where ownership changes (received from a caller, handed to another thread, stored in a cache), and copy only the levels you will mutate.

> [!IMPORTANT]
> Interview: "When should you not copy?" When the data is immutable or the callee only reads it. Mentioning structural sharing shows you know the trade-off.

## 8. The collections module (Intermediate)

The `collections` module holds container types that solve specific problems better than the four built-ins: grouping, counting, queues, reordering and layered lookups. Interview question M4 asks when you would use `defaultdict`, `Counter`, `deque` or `OrderedDict`; this chapter answers it with examples and the traps of each type. `namedtuple` also lives in this module and is covered in [3. Tuples and named tuples (Beginner)](#3-tuples-and-named-tuples-beginner).

### defaultdict: grouping and counting without KeyError checks

A normal dict raises `KeyError` when you read a missing key, so grouping code fills up with `if key not in d` checks. A `defaultdict` takes a **factory** (a callable that needs no arguments, such as `list`, `int` or `set`). When a missing key is read, it calls the factory, stores the result under that key and returns it. Think of an assistant who hands you a fresh empty folder whenever you ask for one that does not exist yet.

```python
from collections import defaultdict

words = ["apple", "avocado", "banana", "blueberry", "cherry"]
by_letter = defaultdict(list)       # list() is called to create the value of a missing key
for word in words:
    by_letter[word[0]].append(word)

print(dict(by_letter))
```

```output
{'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

Real-world case: counting how a classifier's predictions are distributed per true label. The result is a **confusion matrix**, the table behind precision and recall.

```python
from collections import defaultdict

# (true label, predicted label) pairs from a classifier evaluation
results = [("spam", "spam"), ("spam", "ham"), ("ham", "ham"), ("ham", "ham"), ("spam", "spam")]

confusion = defaultdict(lambda: defaultdict(int))     # a dict of counters
for true_label, predicted in results:
    confusion[true_label][predicted] += 1

for true_label in sorted(confusion):
    print(true_label, dict(confusion[true_label]))
```

```output
ham {'ham': 2}
spam {'spam': 2, 'ham': 1}
```

> [!WARNING]
> Reading a missing key creates it. The factory runs only for `d[key]`; `key in d`, `d.get(key)` and `d.pop(key, default)` never create anything. The factory must be callable (`defaultdict(0)` fails), and a typo such as `counts["speling"]` silently adds a key instead of raising `KeyError`.

```python
from collections import defaultdict

counts = defaultdict(int)
print(counts["missing"], len(counts))                       # reading a missing key creates it
print("other" in counts, counts.get("other"), len(counts))  # `in` and .get() do not create keys

try:
    defaultdict(0)                      # the factory must be callable, not a value
except TypeError as exc:
    print("TypeError:", exc)

counts.default_factory = None           # freeze: missing keys raise KeyError again
try:
    counts["nope"]
except KeyError as exc:
    print("KeyError:", exc)
```

```output
0 1
False None 1
TypeError: first argument must be callable or None
KeyError: 'nope'
```

> [!TIP]
> `d.setdefault(key, []).append(v)` does the same job on a plain dict, but it builds a new empty list on every call even when the key exists, so `defaultdict(list)` is simpler and faster. Return `dict(d)` from functions so callers cannot create keys by accident.

> [!IMPORTANT]
> Interview (M4): use `defaultdict` to group or accumulate values per key, and mention that reading a missing key inserts it.

### Counter: counting hashable items

A `Counter` is a dict subclass built for tallies: the keys are the items (any **hashable** value, meaning anything that can be a dict key; see [5. Dictionaries (Beginner to Advanced)](#5-dictionaries-beginner-to-advanced)) and the values are their counts (it is also called a multiset or bag). Think of tally marks on a whiteboard: asking for an item that was never counted gives zero instead of an error.

```python
from collections import Counter

counts = Counter("abracadabra")
print(counts)
print(counts.most_common(2))
print(counts["z"], len(counts))          # a missing item reads as 0 and is not stored

counts.update("aaa")                     # update ADDS to the counts
counts.subtract("bb")                    # subtract lowers the counts, they may reach 0 or below
print(counts["a"], counts["b"])
print(counts.total())                    # sum of all counts [3.10+]
```

```output
Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})
[('a', 5), ('b', 2)]
0 5
8 0
12
```

Counters combine with arithmetic operators, which makes them useful for comparing two bodies of text.

| Expression | Meaning |
| --- | --- |
| `c + d` | add the counts |
| `c - d` | subtract, keep only positive counts |
| `c & d` | minimum of each count (intersection) |
| `c \| d` | maximum of each count (union) |
| `c ^ d` [3.15+] | difference between the larger and the smaller count; on older versions use `(c \| d) - (c & d)` |
| `+c` | drop zero and negative counts |
| `c.elements()` | iterator that repeats each item as many times as its count |
| `c.most_common(n)` | the `n` highest counts, ties in first-seen order |

```python
from collections import Counter

def tokens(text):
    return text.lower().replace(",", "").replace(".", "").split()

train = Counter(tokens("The cat sat. The cat ran, the dog sat."))
test = Counter(tokens("A cat ran. The bird sat."))

print(train.most_common(3))
print("only in test:", sorted((test - train).keys()))      # subtraction keeps positive counts only
print("shared (min):", sorted((train & test).items()))     # & keeps the smaller count
print("total tokens:", train.total(), test.total())
```

```output
[('the', 3), ('cat', 2), ('sat', 2)]
only in test: ['a', 'bird']
shared (min): [('cat', 1), ('ran', 1), ('sat', 1), ('the', 1)]
total tokens: 9 6
```

> [!WARNING]
> `Counter.update()` takes items to count, not `(key, count)` pairs, and it adds instead of replacing like `dict.update()`. Counts can go negative and stay in the counter until you apply `+c`. Equal counts come back from `most_common()` in first-seen order, and since Python 3.10 a missing item compares as zero.

```python
from collections import Counter

c = Counter(a=2, b=1)
c.update([("x", 5)])                       # counts the tuple ("x", 5) once
print(list(c.items()))

c = Counter(a=2, b=1)
c["a"] -= 3                                # counts can go negative and stay in the counter
print(c, +c)                               # unary + keeps only positive counts

print(Counter(a=1) == Counter(a=1, b=0))   # a missing item counts as zero (3.10+)
print(Counter("abc").most_common())        # equal counts keep first-seen order
```

```output
[('a', 2), ('b', 1), (('x', 5), 1)]
Counter({'b': 1, 'a': -1}) Counter({'b': 1})
True
[('a', 1), ('b', 1), ('c', 1)]
```

> [!TIP]
> `most_common(k)` with a number uses `heapq.nlargest` internally (see [Heaps and heapq: always the smallest first](#heaps-and-heapq-always-the-smallest-first)), about O(n log k); without a number it sorts all items. For an alphabetical tie-break, sort explicitly with `sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))`.

> [!IMPORTANT]
> Interview (M4): counting and frequency problems are `Counter` problems. Know `most_common`, that `update` adds, the arithmetic operators, and that missing items read as 0. Problem 3 (Top K Frequent Elements) starts with a `Counter`.

### deque: fast ends, bounded history and rotation

A `deque` (pronounced "deck", short for double-ended queue) is a sequence optimized for adding and removing at both ends. Picture a line of people where anyone can join or leave at the front or the back. CPython stores it as a doubly linked list of fixed-size blocks, so `append`, `appendleft`, `pop` and `popleft` are O(1), while `list.insert(0, x)` and `list.pop(0)` are O(n) ([why](#why-listpop0-is-slow-and-the-alternative)).

```python
from collections import deque

d = deque([1, 2, 3])
d.append(4)                 # right end
d.appendleft(0)             # left end
print(d)
print(d.pop(), d.popleft(), list(d))

d.rotate(1)                 # one step to the right: the last item moves to the front
print(list(d))

last3 = deque(maxlen=3)     # bounded: when full, the item at the opposite end is dropped
for n in range(1, 6):
    last3.append(n)
print(last3)
```

```output
deque([0, 1, 2, 3, 4])
4 0 [1, 2, 3]
[3, 1, 2]
deque([3, 4, 5], maxlen=3)
```

Real-world case: a rolling average of request latencies, and round-robin selection of API providers.

```python
from collections import deque

def rolling_average(values, window):
    recent = deque(maxlen=window)          # only the last `window` values are kept
    for v in values:
        recent.append(v)
        yield sum(recent) / len(recent)

latencies_ms = [120, 80, 100, 400, 90, 110]
print([round(x, 1) for x in rolling_average(latencies_ms, 3)])

providers = deque(["provider-a", "provider-b", "provider-c"])
picked = []
for _ in range(5):
    picked.append(providers[0])
    providers.rotate(-1)                   # the provider just used moves to the back
print(picked)
```

```output
[120.0, 100.0, 100.0, 193.3, 196.7, 200.0]
['provider-a', 'provider-b', 'provider-c', 'provider-a', 'provider-b']
```

> [!WARNING]
> A deque is not a faster list. `d[i]` is O(1) at both ends but O(n) in the middle, and slicing is not supported. `maxlen` discards items silently, and `extendleft` reverses the order of its input. Single `append` and `popleft` calls are thread-safe, but a check followed by a pop (`if d: d.popleft()`) is not atomic: another thread can empty the deque in between.

```python
from collections import deque

d = deque([1, 2, 3, 4, 5])
try:
    d[1:3]                                  # deques do not support slicing
except TypeError as exc:
    print("slice:", type(exc).__name__)

d.extendleft([8, 9])                        # each item goes to the left in turn: the order flips
print(list(d))
```

```output
slice: TypeError
[9, 8, 1, 2, 3, 4, 5]
```

> [!TIP]
> Use `deque(maxlen=n)` for "the last n items" (recent events, a context window) and as the queue in breadth-first search. When threads must hand work to each other with blocking and timeouts, use `queue.Queue` ([The queue module: thread-safe queues](#the-queue-module-thread-safe-queues)).

> [!IMPORTANT]
> Interview: H2 asks why `list.pop(0)` is slow (it shifts every remaining item, O(n)) and what to use instead (`deque.popleft()`, O(1)). M4 expects `deque` for queues, sliding windows and bounded history.

### OrderedDict: reordering and order-sensitive equality

Since Python 3.7 every dict remembers insertion order, so `OrderedDict` is needed less often. It is still the right tool when you must move keys around efficiently (`move_to_end`), pop from the oldest end (`popitem(last=False)`) or make equality depend on order. A plain dict is a list of entries in arrival order; an `OrderedDict` is the same list with a handle to move any entry to the front or back.

```python
from collections import OrderedDict

od = OrderedDict.fromkeys("abcd")
od.move_to_end("a")                    # a goes to the right end
od.move_to_end("d", last=False)        # d goes to the left end
print(list(od))
print(od.popitem(last=False))          # remove the leftmost (oldest) entry
print(od.popitem())                    # remove the rightmost (newest) entry

x = OrderedDict(a=1, b=2)
y = OrderedDict(b=2, a=1)
plain = {"a": 1, "b": 2}
print(x == y)                          # False: two OrderedDicts also compare their order
print(x == plain, plain == y)          # True True: against a plain dict the order is ignored
```

```output
['d', 'b', 'c', 'a']
('d', None)
('a', None)
False
True True
```

Real-world case: remember the three most recent distinct prompts. Adding a prompt again refreshes it, and the oldest one is dropped when the capacity is exceeded. This is the core of the cache in [11. LRU cache from scratch (Advanced)](#11-lru-cache-from-scratch-advanced).

```python
from collections import OrderedDict

recent = OrderedDict()                       # prompt -> None, oldest first
for prompt in ["a", "b", "c", "a", "d", "e"]:
    recent[prompt] = None
    recent.move_to_end(prompt)               # adding a prompt again refreshes it
    if len(recent) > 3:
        recent.popitem(last=False)           # drop the oldest
print(list(recent))
```

```output
['a', 'd', 'e']
```

> [!WARNING]
> Equality is not transitive: an `OrderedDict` equals a plain dict whatever the order, yet two `OrderedDict`s with different order are unequal (see the last two lines of the first example). An `OrderedDict` also keeps extra bookkeeping and uses more than twice the memory of a plain dict for 1,000 integer keys on CPython 3.12 and 3.15.

> [!TIP]
> Default to a plain `dict`. Reach for `OrderedDict` for LRU-style caches and recency lists, or when order must take part in equality. A plain dict can emulate `move_to_end(k)` with `d[k] = d.pop(k)`, but it has no efficient way to move a key to the front.

> [!IMPORTANT]
> Interview: "Are dicts ordered?" Yes, insertion order is guaranteed by the language since Python 3.7 (it was an implementation detail of CPython 3.6). "Then why `OrderedDict`?" For `move_to_end`, `popitem(last=False)` and order-sensitive equality. The LRU cache question (H3) is the classic use.

### ChainMap: layered lookups without merging

A `ChainMap` groups several mappings into one view without copying them. A lookup searches the mappings in order and returns the first hit; writes and deletions touch only the first mapping. Think of a stack of transparent sheets: you read through all of them from the top, but you can only write on the top sheet. Real-world case: layered configuration where the command line beats the environment, the environment beats a config file, and the file beats the built-in defaults.

```python
from collections import ChainMap

defaults = {"model": "fake-small", "temperature": 0.2, "retries": 3}
config_file = {"temperature": 0.5}
environment = {"retries": 5}
cli_args = {"model": None, "temperature": 0.9}

cli = {k: v for k, v in cli_args.items() if v is not None}   # ignore options the user did not set
config = ChainMap(cli, environment, config_file, defaults)    # the first map wins

print(dict(config))                                  # flatten into a plain dict when needed
print(config.parents["temperature"])                 # skip the first layer
request_config = config.new_child({"retries": 0})    # a per-request layer on top
print(request_config["retries"], config["retries"])

config["max_tokens"] = 50                            # writes go to the first map only
print(cli)
print(defaults)
```

```output
{'model': 'fake-small', 'temperature': 0.9, 'retries': 5}
0.5
0 5
{'temperature': 0.9, 'max_tokens': 50}
{'model': 'fake-small', 'temperature': 0.2, 'retries': 3}
```

> [!WARNING]
> Deletion and assignment only affect the first mapping, so `del chain[key]` raises `KeyError` when the key lives in a deeper layer. A `ChainMap` holds references, not copies: changes to an underlying dict show through. And a `None` value in an upper layer still counts as found, so it hides the real value below it.

```python
from collections import ChainMap

base = {"retries": 3}
layered = ChainMap({}, base)
try:
    del layered["retries"]                  # only the first map is searched for deletion
except KeyError as exc:
    print("KeyError:", exc)

base["retries"] = 4
print(layered["retries"])                   # the chain holds references, so it sees the change
print(ChainMap({"timeout": None}, {"timeout": 30})["timeout"])   # None hides 30
```

```output
KeyError: "Key not found in the first mapping: 'retries'"
4
None
```

> [!TIP]
> Building a `ChainMap` costs O(number of maps), while merging dicts with `{**a, **b}` copies every item. The price is that a lookup may walk several maps. `new_child()` gives a cheap per-request or per-scope layer.

> [!IMPORTANT]
> Interview (M4): `ChainMap` is the answer for layered configuration and scoped lookups (variable scopes, templates) when you do not want to merge dictionaries.

### UserDict, UserList and UserString: safe subclassing

Subclassing `dict` to change how keys are stored looks easy and quietly fails. The built-in `dict` methods are implemented in C: `update()`, the constructor and `setdefault()` do not call your overridden `__setitem__`. `UserDict` is a wrapper written in Python that keeps a real dict in its `data` attribute and routes every operation through your overrides. `UserList` and `UserString` do the same for lists and strings.

Real-world case: HTTP header names are case-insensitive, so a headers container must find `Content-Type` under any spelling.

```python
from collections import UserDict

class LowerDict(dict):                         # the tempting version
    def __setitem__(self, key, value):
        super().__setitem__(key.lower(), value)

class Headers(UserDict):                       # the safe version: header names are case-insensitive
    def __setitem__(self, key, value):
        super().__setitem__(key.lower(), value)

    def __getitem__(self, key):
        return super().__getitem__(key.lower())

    def __contains__(self, key):
        return super().__contains__(key.lower())

tempting = LowerDict(Accept="all")             # the constructor and update() bypass __setitem__
tempting.update({"Host": "x"})
print(list(tempting))

headers = Headers(Accept="all")
headers.update({"Host": "x"})
headers["Content-Type"] = "json"
print(sorted(headers), "ACCEPT" in headers, headers["content-type"], isinstance(headers, dict))
```

```output
['Accept', 'Host']
['accept', 'content-type', 'host'] True json False
```

> [!WARNING]
> A `UserDict` is not a `dict`: `isinstance(x, dict)` is false (the last value printed above), and `json.dumps` raises `TypeError` for it, so pass `x.data` (the real dict) to code that needs one. It is also slower than a plain dict because its methods run in Python.

> [!TIP]
> If you only add new methods, subclass `dict` directly. If you override `__setitem__`, `__getitem__` or `__delitem__` to enforce a rule, use `UserDict` or implement `collections.abc.MutableMapping`.

> [!IMPORTANT]
> Interview: "Why does my `dict` subclass ignore `__setitem__` in `update()`?" Because the C implementation of the built-in methods does not call overridden Python methods; use `UserDict`.

### Choosing the right tool

| Need | Use | Why |
| --- | --- | --- |
| Group values by key | `defaultdict(list)` or `defaultdict(set)` | no existence checks |
| Count items, find the top k | `Counter` | `most_common`, arithmetic |
| Queue, sliding window, bounded history | `deque` | O(1) at both ends, `maxlen` |
| Recency order, LRU, order-sensitive equality | `OrderedDict` | `move_to_end`, `popitem(last=False)` |
| Layered lookups (config, scopes) | `ChainMap` | no merging, cheap child scopes |
| Override dict behavior safely | `UserDict` | built-in methods go through your overrides |
| Records with named fields | `namedtuple` | covered in chapter 3 |

> [!IMPORTANT]
> Interview (M4): answer with this table in one breath: group with `defaultdict`, count with `Counter`, queue or window with `deque`, reorder with `OrderedDict`, layer with `ChainMap`, and say why a plain dict or list would be slower or more error-prone.

## 9. Time and space complexity of containers (Intermediate)

Interview question M2 asks for the time complexity of common operations on a list, a dict and a set. Complexity describes how the work grows as the input grows, not how many seconds an operation takes, so the proofs in this chapter count steps or print ratios and booleans instead of raw timings.

### Big-O in practice: average, worst case and amortized cost

Let `n` be the number of items. **Big-O notation** keeps only the part of the cost that grows fastest with `n` and ignores constant factors. Think of finding a word in a printed dictionary: reading page by page is O(n), opening in the middle and halving is O(log n), and a thumb index is close to O(1).

| Notation | Name | Steps for n = 1,000 | Example |
| --- | --- | --- | --- |
| O(1) | constant | 1 | `d[key]`, `lst[i]` |
| O(log n) | logarithmic | about 10 | binary search with `bisect` |
| O(n) | linear | 1,000 | `x in lst`, `sum(lst)` |
| O(n log n) | linearithmic | about 10,000 | `sorted(lst)` |
| O(n^2) | quadratic | 1,000,000 | calling `x in lst` once per item |

Three phrases matter in interviews. The **average case** is the cost on typical input (a dict lookup is O(1) on average). The **worst case** is the cost on the most unlucky input (a dict lookup is O(n) when many keys collide, a mechanism explained in [5. Dictionaries (Beginner to Advanced)](#5-dictionaries-beginner-to-advanced)). The **amortized cost** is the cost per operation averaged over a long sequence, where rare expensive steps are paid for by many cheap ones: `list.append` sometimes copies the whole list, yet the average append is O(1) ([How a list works inside: dynamic arrays and over-allocation](#how-a-list-works-inside-dynamic-arrays-and-over-allocation)).

Real-world case: removing duplicates from `n` ids. Counting steps instead of seconds gives a proof that never varies between machines: doubling `n` quadruples the steps of the list version and only doubles those of the set version.

```python
def dedupe_with_list(items):
    seen, steps = [], 0
    for x in items:
        steps += 1
        for y in seen:                 # this loop is what `x in seen` does for a list
            steps += 1
            if y == x:
                break
        else:
            seen.append(x)
    return steps

def dedupe_with_set(items):
    seen, steps = set(), 0
    for x in items:
        steps += 1                     # one hash lookup per item
        if x not in seen:
            seen.add(x)
    return steps

for n in (500, 1_000, 2_000):          # all items distinct: the worst case for the list
    print(n, dedupe_with_list(range(n)), dedupe_with_set(range(n)))
```

```output
500 125250 500
1000 500500 1000
2000 2001000 2000
```

> [!WARNING]
> Big-O hides constants. For a handful of items the simplest structure is fastest, and an O(n log n) algorithm with a small constant can beat an O(n) one with a large constant, so measure before optimizing. The most common accidental O(n^2) is an O(n) operation (`x in some_list`, `lst.index`, a slice) inside a loop over n items.

> [!IMPORTANT]
> Interview (M2): give average and worst case for dict and set (O(1) average, O(n) worst), say that `list.append` is amortized O(1), and that `x in list` is O(n).

### Lists, dicts, sets and deques: what each operation costs

| Operation | list | dict | set | deque |
| --- | --- | --- | --- | --- |
| read by index or key | O(1) | O(1) average | n/a | O(1) at the ends, O(n) in the middle |
| `x in c` | O(n) | O(1) average (keys) | O(1) average | O(n) |
| add at the end, add a key | O(1) amortized | O(1) average | O(1) average | O(1) |
| insert or remove at the front | O(n) | n/a | n/a | O(1) |
| insert or remove in the middle | O(n) | n/a | n/a | O(n) |
| delete by value or key | O(n) | O(1) average | O(1) average | O(n) |
| iterate, copy, `min`, `max` | O(n) | O(n) | O(n) | O(n) |

Also good to know: `lst.pop()` is O(1); a slice `lst[a:b]` costs O(b - a) because it copies; `lst + other` costs O(n + m); `lst.sort()` costs O(n log n); `len()` is O(1) for all four; for sets, `a | b` costs O(len(a) + len(b)), `a & b` costs O(min(len(a), len(b))) on average, and `a - b` costs O(len(a)).

The next program turns the table into evidence. For each operation it measures the cost on 10,000 items and on 1,000,000 items (100 times more) and prints `flat` when the cost barely changes and `grows with n` when it grows with the size. The threshold is wide: flat operations come out near 1, linear ones near 100.

<!-- timeout: 90 -->
```python
import timeit
from collections import deque

def cost(fn, number):
    """Best-of-3 seconds per call."""
    return min(timeit.repeat(fn, number=number, repeat=3)) / number

def growth(make, op, number):
    """How many times slower is `op` on 1,000,000 items than on 10,000 items?"""
    small, large = make(10_000), make(1_000_000)
    return cost(lambda: op(large), number) / cost(lambda: op(small), number)

def make_list(n):
    return list(range(n))

def make_dict(n):
    return {i: i for i in range(n)}

def make_deque(n):
    return deque(range(n))

def append_pop(lst):
    lst.append(0)
    lst.pop()

def insert_pop_front(lst):
    lst.insert(0, 0)
    lst.pop(0)

cases = [
    ("lst[len(lst) // 2]", make_list, lambda lst: lst[len(lst) // 2], 20_000),
    ("lst.append(x); lst.pop()", make_list, append_pop, 20_000),
    ("lst.insert(0, x); lst.pop(0)", make_list, insert_pop_front, 100),
    ("-1 in lst", make_list, lambda lst: -1 in lst, 20),
    ("-1 in set", lambda n: set(range(n)), lambda s: -1 in s, 20_000),
    ("-1 in dict.values()", make_dict, lambda d: -1 in d.values(), 20),
    ("deque[len(dq) // 2]", make_deque, lambda dq: dq[len(dq) // 2], 200),
]
for name, make, op, number in cases:
    print(f"{name:30} {'grows with n' if growth(make, op, number) > 10 else 'flat'}")
```

```output
lst[len(lst) // 2]             flat
lst.append(x); lst.pop()       flat
lst.insert(0, x); lst.pop(0)   grows with n
-1 in lst                      grows with n
-1 in set                      flat
-1 in dict.values()            grows with n
deque[len(dq) // 2]            grows with n
```

> [!WARNING]
> Dict and set operations are O(1) on average, not always: if many keys share a hash the work degrades to O(n). Hashing a long string key also costs time proportional to its length the first time. And `x in d.values()` scans every value, unlike `x in d`, which hashes the key (see the table above).

> [!IMPORTANT]
> Interview (M2): list index and append are O(1); list insert, delete and `in` are O(n); dict and set lookup, insert and delete are O(1) average and O(n) worst; deque is O(1) at the ends and O(n) in the middle.

### Sorting and Timsort: why sorted data is cheap

`sorted()` and `list.sort()` use **Timsort**, a hybrid of merge sort and insertion sort. It looks for runs (stretches that are already ascending or strictly descending) and merges them. The result is O(n log n) in the worst case, close to O(n) when the data is already or almost sorted, and the sort is **stable**: equal items keep their original order. `sorted()` builds a new list (O(n) extra memory); `list.sort()` works in place but still uses temporary working space.

Real-world case: a log that arrives as a few already sorted batches. Counting comparisons shows how much work the sorter saves.

```python
import math
import random

class Counted:
    """Wraps a value and counts every `<` comparison made by sorted()."""
    calls = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        Counted.calls += 1
        return self.value < other.value

def comparisons(values):
    Counted.calls = 0
    sorted(Counted(v) for v in values)
    return Counted.calls

n = 10_000
random.seed(0)
ascending = list(range(n))
batches = sorted(random.sample(range(10 * n), n // 2)) + sorted(random.sample(range(10 * n), n // 2))
shuffled = random.sample(ascending, n)

for name, data in [("ascending", ascending), ("descending", ascending[::-1]),
                   ("two sorted batches", batches), ("shuffled", shuffled)]:
    print(f"{name:18} about {round(comparisons(data) / n):>2} comparisons per item")
print("log2(n) =", round(math.log2(n)))
```

```output
ascending          about  1 comparisons per item
descending         about  1 comparisons per item
two sorted batches about  2 comparisons per item
shuffled           about 12 comparisons per item
log2(n) = 13
```

> [!WARNING]
> Sorting cost is the number of comparisons times the cost of one comparison, so slow comparisons (long strings, Python `__lt__` methods) multiply the cost. Pass a `key=` function, which is called once per item, instead of comparing expensive objects directly. Calling `sorted()` inside a loop repeats the whole O(n log n) work: to get the smallest item over and over, use a heap or keep the list sorted with `bisect.insort` (see [10. Heaps, bisect and queues (Intermediate to Advanced)](#10-heaps-bisect-and-queues-intermediate-to-advanced)).

> [!TIP]
> Because of run detection, appending a small sorted batch to a sorted list and calling `sort()` again is cheap, and `heapq.merge` merges several sorted streams lazily without loading them into memory.

> [!IMPORTANT]
> Interview: Timsort is stable, O(n log n) in the worst case, O(n) on already sorted input, and needs O(n) auxiliary space in the worst case.

### Hidden costs that look like O(1)

> [!WARNING]
> Some one-line operations hide a loop or a copy, and inside a loop they turn an O(n) algorithm into O(n^2). The table lists the usual suspects.

| Looks cheap | Real cost | Better |
| --- | --- | --- |
| `lst[1:]` or `lst[:k]` | copies the items | iterate with an index or `itertools.islice` |
| `x in lst` inside a loop | O(n) per check, O(n^2) overall | build a `set` once, before the loop |
| `set(vocab)` inside a loop | rebuilds the set on every pass | build it once |
| `x in d.values()` | scans every value | keep a `set` of the values |
| `lst.pop(0)`, `lst.insert(0, x)` | shifts every item | `collections.deque` |
| `a + b + c` on lists | a new list at every `+` | `[*a, *b, *c]` or `extend` |
| `s += piece` in a loop | not guaranteed linear: CPython often optimizes it, other implementations may not | `"".join(pieces)` |
| `sorted(x)[0]` | O(n log n) | `min(x)`, O(n) |

Real-world case: counting how many tokens of a text are in a vocabulary. The slow version rebuilds the set for every token.

```python
import timeit

vocab = [f"tok{i}" for i in range(5_000)]
tokens = [f"tok{i * 7 % 6000}" for i in range(300)]

def count_known_slow():
    return sum(1 for t in tokens if t in set(vocab))     # builds a 5,000-item set 300 times

def count_known_fast():
    known = set(vocab)                                    # built once
    return sum(1 for t in tokens if t in known)

assert count_known_slow() == count_known_fast()
slow = min(timeit.repeat(count_known_slow, number=1, repeat=3))
fast = min(timeit.repeat(count_known_fast, number=1, repeat=3))
print("rebuilding the set is at least 50x slower:", slow / fast > 50)
```

```output
rebuilding the set is at least 50x slower: True
```

> [!IMPORTANT]
> Interview: "Why is this loop slow?" Look for hidden O(n) work inside it: `in` on a list, slicing, `pop(0)`, repeated `set()` or `sorted()` calls.

### Space complexity: shallow and deep sizes

**Space complexity** is the extra memory a container or algorithm needs as `n` grows. Every container in this chapter uses O(n) memory, but the constants differ a lot. `sys.getsizeof(x)` reports only the memory of the container itself (a **shallow** size); the objects it points to are not included. A **deep** size adds everything reachable, counting each shared object once.

```python
import random
import sys
from array import array

def deep_size(obj, seen=None):
    """Bytes used by obj and everything it references; shared objects count once."""
    seen = set() if seen is None else seen
    if id(obj) in seen:
        return 0
    seen.add(id(obj))
    size = sys.getsizeof(obj)
    if isinstance(obj, dict):
        size += sum(deep_size(k, seen) + deep_size(v, seen) for k, v in obj.items())
    elif isinstance(obj, (list, tuple, set, frozenset)):
        size += sum(deep_size(item, seen) for item in obj)
    return size

words = [f"token-{i}" * 10 for i in range(3)]
print("shallow < deep:", sys.getsizeof(words) < deep_size(words))
shared = "x" * 1_000
print("a shared object counts once:", deep_size([shared, shared]) < 2 * sys.getsizeof(shared))

ints = list(range(1_000, 2_000))
for name, container in [("tuple", tuple(ints)), ("set", set(ints)), ("dict", dict.fromkeys(ints))]:
    print(f"{name:5} is {sys.getsizeof(container) / sys.getsizeof(ints):.1f}x the size of a list")

random.seed(1)
vector = [random.random() for _ in range(384)]        # an embedding as a list of floats
packed = array("d", vector)                           # the same numbers as raw 8-byte doubles
print(f"list of floats is {deep_size(vector) / sys.getsizeof(packed):.1f}x the size of array('d')")
```

```output
shallow < deep: True
a shared object counts once: True
tuple is 1.0x the size of a list
set   is 4.1x the size of a list
dict  is 4.6x the size of a list
list of floats is 4.0x the size of array('d')
```

> [!WARNING]
> `getsizeof` ignores referenced objects, and exact byte counts differ between Python versions and platforms, so compare ratios, not absolute numbers. Use `tracemalloc` for real measurements of a running program (introduced in [13. Production-grade practices (Production)](#13-production-grade-practices-production)).

> [!TIP]
> For millions of numbers use `array` or NumPy arrays: 8 bytes per float instead of a 24-byte float object plus an 8-byte pointer. Iterate with generators instead of building large lists, and use `__slots__` for many small objects.

> [!IMPORTANT]
> Interview (M2): list, tuple, set and dict are all O(n) in space, but hash tables use several times more memory per item than a list; `sorted()` copies (O(n)) while `list.sort()` sorts in place.

### Choosing a structure for speed: a worked example

Most optimizations replace an inner loop with a lookup. Real-world case: attach a user name to each of 4,000 events. The scan version walks the user list for every event; the index version builds a dict once.

```python
import timeit

users = [{"id": i, "name": f"user{i}"} for i in range(2_000)]
events = [{"user_id": (i * 7) % 2_000, "kind": "click"} for i in range(4_000)]

def join_scan(events, users):
    out = []
    for e in events:
        for u in users:                         # O(len(users)) for every event
            if u["id"] == e["user_id"]:
                out.append((e["kind"], u["name"]))
                break
    return out

def join_index(events, users):
    by_id = {u["id"]: u for u in users}         # built once: O(len(users))
    return [(e["kind"], by_id[e["user_id"]]["name"]) for e in events]    # O(1) per event

assert join_scan(events, users) == join_index(events, users)
slow = min(timeit.repeat(lambda: join_scan(events, users), number=1, repeat=2))
fast = min(timeit.repeat(lambda: join_index(events, users), number=1, repeat=3))
print("same result, index at least 50x faster:", slow / fast > 50)
```

```output
same result, index at least 50x faster: True
```

> [!WARNING]
> An index trades memory for speed and goes stale when the source data changes: build it once, and update or rebuild it whenever the records change.

> [!IMPORTANT]
> Interview: "Optimize this O(n^2) code." Find the inner scan, replace it with a dict or set built once, and state both the new complexity and the memory you traded for it.

## 10. Heaps, bisect and queues (Intermediate to Advanced)

A **heap** keeps the smallest item at the front of a list, `bisect` keeps a list sorted and searchable, and the `queue` module moves work between threads safely. With `deque` they are the toolbox for priority queues, top-k problems, schedulers and caches. This chapter also covers the practice task "implement a stack and a queue".

### Heaps and heapq: always the smallest first

A **heap** is a list arranged so that every item is less than or equal to its two children (the items at positions `2k + 1` and `2k + 2` for the item at position `k`). This rule is called the heap **invariant**, and every operation preserves it. Consequences: `heap[0]` is always the smallest item, adding or removing an item costs O(log n), and the list as a whole is not sorted. Picture a tournament bracket: the champion sits on top, and when it leaves, one match per round decides the next champion. `heapq` works on a plain list and builds a min-heap.

| Function | What it does | Cost |
| --- | --- | --- |
| `heapify(x)` | turn a list into a heap, in place | O(n) |
| `heappush(h, x)` | add an item | O(log n) |
| `heappop(h)` | remove and return the smallest item | O(log n) |
| `heappushpop(h, x)`, `heapreplace(h, x)` | push then pop, or pop then push, in one step | O(log n) |
| `h[0]` | peek at the smallest item | O(1) |
| `nsmallest(k, it)`, `nlargest(k, it)` | the k smallest or largest items | O(n log k) |
| `merge(*sorted_inputs)` | lazily merge sorted inputs into one sorted stream | O(log s) per item, s = number of inputs |

```python
import heapq

heap = []
for n in [5, 3, 8, 1, 9, 2]:
    heapq.heappush(heap, n)

print(heap)                       # a valid heap, not a sorted list
print(heap[0])                    # the smallest item is always first
print([heapq.heappop(heap) for _ in range(len(heap))])   # popping everything gives sorted order

data = [5, 3, 8, 1, 9, 2]
heapq.heapify(data)               # turn an existing list into a heap in O(n)
print(data[0], heapq.nsmallest(2, data), heapq.nlargest(2, data))
```

```output
[1, 3, 2, 5, 9, 8]
1
[1, 2, 3, 5, 8, 9]
1 [1, 2] [9, 8]
```

Real-world case: keep the k best scores of a stream without storing the whole stream, the pattern behind top-k retrieval and the sampling step of language models.

```python
import heapq
import random

def top_k(scores, k):
    """Keep the k largest scores: O(n log k) time and O(k) memory."""
    heap = []                                   # min-heap: heap[0] is the weakest of the current top k
    for score in scores:
        if len(heap) < k:
            heapq.heappush(heap, score)
        elif score > heap[0]:
            heapq.heapreplace(heap, score)      # drop the weakest, add the new score
    return sorted(heap, reverse=True)

random.seed(0)
scores = [random.randrange(1_000_000) for _ in range(100_000)]
print(top_k(scores, 3))
print(top_k(scores, 3) == heapq.nlargest(3, scores) == sorted(scores, reverse=True)[:3])
```

```output
[999996, 999991, 999989]
True
```

> [!WARNING]
> A heap is not a sorted list: only `heap[0]` is guaranteed, `heap[1]` is not the second smallest, and iterating over the list does not give sorted order (pop repeatedly for that). Do not change items in place, because that breaks the invariant; pop and push instead. `heappop` on an empty heap raises `IndexError`. For k close to n, `sorted()` is faster than `nlargest`, and for k = 1 use `min` or `max`.

> [!IMPORTANT]
> Interview: top k of n items in O(n log k) with a heap of size k; push and pop are O(log n), `heapify` is O(n). Problem 3 (Top K Frequent Elements) in [16. Solving this section's programming problems](#16-solving-this-sections-programming-problems) uses this.

### Max-heaps and nearest neighbors with a bounded heap

`heapq` is a min-heap. For a max-heap, store negated numbers (the smallest negative number is the largest original value) or tuples such as `(-priority, item)`, as the nearest-neighbor example below does. [3.14+] adds ready-made functions: `heapify_max`, `heappush_max`, `heappop_max`, `heappushpop_max` and `heapreplace_max`. On 3.12 and 3.13 use negation.

<!-- py: 3.14+ -->
```python
import heapq

heap = [5, 3, 8, 1]
heapq.heapify_max(heap)              # a max-heap: heap[0] is the largest item
print(heapq.heappop_max(heap), heapq.heappop_max(heap))
heapq.heappush_max(heap, 7)
print(heap[0])
```

```output
8 5
7
```

Real-world case: the k nearest neighbors of a query vector, the core of embedding search (an **embedding** is a list of numbers that represents a text or an image). A max-heap of size k holds the best candidates, with the worst of them on top, ready to be evicted.

```python
import heapq
import math

def nearest(query, vectors, k):
    """Ids of the k vectors closest to `query` (Euclidean distance)."""
    heap = []                                    # (-distance, id): heap[0] is the farthest of the best k
    for vec_id, vec in vectors.items():
        dist = math.dist(query, vec)
        if len(heap) < k:
            heapq.heappush(heap, (-dist, vec_id))
        elif -dist > heap[0][0]:                 # closer than the farthest vector kept so far
            heapq.heapreplace(heap, (-dist, vec_id))
    return [vec_id for _, vec_id in sorted(heap, reverse=True)]    # nearest first

vectors = {"doc1": (1.0, 0.0), "doc2": (0.9, 0.1), "doc3": (0.0, 1.0), "doc4": (0.5, 0.5)}
print(nearest((1.0, 0.0), vectors, 2))
```

```output
['doc1', 'doc2']
```

> [!WARNING]
> Negation only works for numbers. For strings or custom objects, invert the key some other way. Tuples compare element by element, so when the first elements tie, the second elements must be comparable too, as the next section shows.

> [!IMPORTANT]
> Interview: "k nearest neighbors" or "k smallest items of a stream" means a bounded max-heap (negated keys in Python), O(n log k) time and O(k) memory.

### Priority queues: ties, updates and cancellation

A **priority queue** returns the most urgent item first; with a heap, the most urgent item is the one with the lowest priority number. Two traps appear at once. If two priorities are equal, Python compares the next tuple element, which fails for items such as dicts, and equal priorities come out in no guaranteed order. The fix is a **tie-breaker**: an increasing counter stored between the priority and the item, which also makes equal priorities run first-in, first-out.

```python
import heapq
import itertools

heap = [(1, {"task": "embed"})]
try:
    heapq.heappush(heap, (1, {"task": "chat"}))      # equal priority: Python compares the dicts
except TypeError as exc:
    print("TypeError:", exc)

counter = itertools.count()                           # 0, 1, 2, ...: a unique tie-breaker
heap = []
for priority, name in [(2, "embed"), (1, "chat"), (2, "summarize"), (1, "moderate")]:
    heapq.heappush(heap, (priority, next(counter), {"task": name}))

print([heapq.heappop(heap)[2]["task"] for _ in range(len(heap))])    # equal priorities come out in insertion order
```

```output
TypeError: '<' not supported between instances of 'dict' and 'dict'
['chat', 'moderate', 'embed', 'summarize']
```

Real-world case: a scheduler for model requests where tasks can be re-prioritized or cancelled. Editing or deleting an entry in the middle of a heap would break the invariant, so the entry is only marked as removed (**lazy deletion**) and skipped when it reaches the top.

```python
import heapq
import itertools

class Scheduler:
    """Lowest priority number runs first; ties run in insertion order."""
    REMOVED = object()

    def __init__(self):
        self._heap = []
        self._entries = {}                       # task id -> its heap entry
        self._counter = itertools.count()

    def add(self, task_id, priority):
        if task_id in self._entries:
            self.cancel(task_id)                 # a new priority = cancel the old entry, push a new one
        entry = [priority, next(self._counter), task_id]
        self._entries[task_id] = entry
        heapq.heappush(self._heap, entry)

    def cancel(self, task_id):
        self._entries.pop(task_id)[-1] = self.REMOVED    # mark it now, skip it later

    def pop(self):
        while self._heap:
            _, _, task_id = heapq.heappop(self._heap)
            if task_id is not self.REMOVED:
                del self._entries[task_id]
                return task_id
        raise KeyError("pop from an empty scheduler")

jobs = Scheduler()
for task, priority in [("summarize", 5), ("chat", 1), ("embed", 3), ("moderate", 3)]:
    jobs.add(task, priority)
jobs.add("summarize", 0)                         # raise the priority of a queued task
jobs.cancel("embed")                             # drop a task that is no longer needed
print([jobs.pop() for _ in range(3)])
```

```output
['summarize', 'chat', 'moderate']
```

> [!WARNING]
> Stale entries stay in the heap until they are popped, so a long-running queue with many cancellations grows and needs an occasional rebuild. The counter must be unique: reusing a priority as the tie-breaker brings the comparison error back.

> [!TIP]
> Instead of a counter you can wrap the task in a `@dataclass(order=True)` whose payload field uses `field(compare=False)`. For threads use `queue.PriorityQueue`, a locked wrapper around the same heap (see [The queue module: thread-safe queues](#the-queue-module-thread-safe-queues)).

> [!IMPORTANT]
> Interview: "Implement a priority queue where equal priorities keep insertion order." Store `(priority, counter, item)` in a heap. Follow-up: "How do you change a priority?" Lazy deletion.

### bisect: binary search on sorted lists

**Binary search** finds a position in a sorted list by repeatedly halving the range: about 20 steps for a million items, like opening a printed dictionary in the middle. `bisect_left(a, x)` returns the leftmost position where `x` can be inserted (before equal items), `bisect_right(a, x)` (also called `bisect`) returns the position after equal items, and `insort(a, x)` inserts while keeping the order. [3.10+] the optional `key=` function extracts the comparison key from each list item: `bisect_left` and `bisect_right` do not apply it to `x` (you pass a key value), while `insort` applies it to `x` for the search and then inserts `x` itself.

```python
import bisect

a = [10, 20, 20, 30]
print(bisect.bisect_left(a, 20), bisect.bisect_right(a, 20))    # before and after the equal items
print(bisect.bisect_left(a, 25))                                  # where 25 would go
bisect.insort(a, 25)                                              # insert and keep the order
print(a)

rows = [{"age": 20}, {"age": 30}, {"age": 40}]
bisect.insort(rows, {"age": 35}, key=lambda r: r["age"])          # key extracts each record's sort key
print([r["age"] for r in rows])
```

```output
1 3
3
[10, 20, 20, 25, 30]
[20, 30, 35, 40]
```

Real-world case: a rate limiter that counts the requests of the last 60 seconds, and a price-tier lookup. Two `bisect_right` calls count the items in a range in O(log n).

```python
import bisect

class RateWindow:
    """Count events in the last `window` seconds; timestamps arrive in increasing order."""

    def __init__(self, window):
        self.window = window
        self.times = []

    def record(self, t):
        self.times.append(t)

    def count(self, now):
        start = bisect.bisect_right(self.times, now - self.window)
        end = bisect.bisect_right(self.times, now)
        return end - start                         # events with now - window < t <= now

limiter = RateWindow(window=60)
for t in [0, 10, 20, 50, 61, 70, 119]:
    limiter.record(t)
print(limiter.count(now=70), limiter.count(now=120), limiter.count(now=200))

tiers = [1_000, 10_000, 100_000]                   # boundaries in tokens
names = ["small", "medium", "large", "enterprise"]
print([names[bisect.bisect_right(tiers, tokens)] for tokens in (500, 1_000, 25_000, 1_000_000)])
```

```output
4 3 0
['small', 'medium', 'large', 'enterprise']
```

> [!WARNING]
> The list must already be sorted: `bisect` never checks, and on unsorted data it silently returns a wrong position (`bisect_left([3, 1, 2, 5, 4], 4)` returns 3, but the 4 sits at index 4). `insort` is O(n) because inserting shifts the tail of the list, so the O(log n) search does not make insertion cheap. The functions are not thread-safe: guard a shared list with a lock. For exact lookups a dict is faster; to confirm an exact match with `bisect_left`, test `i < len(a) and a[i] == x`.

> [!IMPORTANT]
> Interview: binary search is O(log n) but inserting into a Python list is O(n), so `insort` is O(n). `bisect_left` and `bisect_right` differ only when the value is already present.

### The queue module: thread-safe queues

A **thread** is an independent path of execution inside one program; threads share memory, so they need a safe way to hand work to each other. `queue.Queue` is a thread-safe first-in, first-out (FIFO) queue: `put` adds an item, `get` removes one and waits while the queue is empty, and `maxsize` makes `put` wait while the queue is full, which gives **backpressure**. `task_done()` and `join()` let a producer wait until all work is finished. `put_nowait()` and `get(timeout=...)` raise `queue.Full` or `queue.Empty` instead of waiting. `LifoQueue` is a stack, `PriorityQueue` returns the smallest item first, and `SimpleQueue` is an unbounded queue without task tracking. Picture an order window in a restaurant: cooks take tickets in order, and the window stops accepting tickets when it is full.

```python
import queue

fifo, lifo, prio = queue.Queue(), queue.LifoQueue(), queue.PriorityQueue()
for item in [(2, "b"), (1, "a"), (3, "c")]:
    for q in (fifo, lifo, prio):
        q.put(item)

for name, q in [("Queue", fifo), ("LifoQueue", lifo), ("PriorityQueue", prio)]:
    print(f"{name:13}", [q.get() for _ in range(q.qsize())])
```

```output
Queue         [(2, 'b'), (1, 'a'), (3, 'c')]
LifoQueue     [(3, 'c'), (1, 'a'), (2, 'b')]
PriorityQueue [(1, 'a'), (2, 'b'), (3, 'c')]
```

Real-world case: three worker threads call a fake model. The bounded task queue slows the producer down when the workers fall behind, and one `None` per worker (a **sentinel**) tells them to stop.

```python
import queue
import threading

def fake_llm(prompt):
    return prompt.upper()

def worker(tasks, results):
    while True:
        item = tasks.get()
        if item is None:                      # sentinel: no more work
            tasks.task_done()
            return
        index, prompt = item
        results.put((index, fake_llm(prompt)))
        tasks.task_done()

tasks, results = queue.Queue(maxsize=4), queue.Queue()
threads = [threading.Thread(target=worker, args=(tasks, results)) for _ in range(3)]
for t in threads:
    t.start()

for index, prompt in enumerate(["alpha", "beta", "gamma", "delta", "epsilon"]):
    tasks.put((index, prompt))                # blocks while 4 tasks are already waiting
for _ in threads:
    tasks.put(None)                           # one sentinel per worker

tasks.join()                                  # wait until every task is marked done
for t in threads:
    t.join()

print(sorted(results.get() for _ in range(results.qsize())))
```

```output
[(0, 'ALPHA'), (1, 'BETA'), (2, 'GAMMA'), (3, 'DELTA'), (4, 'EPSILON')]
```

> [!WARNING]
> `qsize()`, `empty()` and `full()` are only approximate while other threads are running. A missing `task_done()` makes `join()` wait forever, a `get()` without a timeout blocks forever if nothing is ever put, and calling `task_done()` more often than items were put raises `ValueError`. A `Queue` works between threads only: use `multiprocessing.Queue` across processes and `asyncio.Queue` for coroutines (section 09-concurrency-and-async).

> [!NOTE]
> [3.13+] `Queue.shutdown()` ends a queue cleanly: later `put` calls raise `queue.ShutDown`, and `get` raises it once the queue is empty, so workers can stop without sentinels. On 3.12 use the sentinel pattern above.

> [!IMPORTANT]
> Interview: list vs `deque` vs `queue.Queue`. A list is a poor queue (`pop(0)` is O(n)), a `deque` is the fast general queue, and `queue.Queue` adds thread-safe blocking, `maxsize` and `join` on top.

### Implementing a stack and a queue

A **stack** is last in, first out (LIFO), like a pile of plates: you add and remove at the top. A **queue** is first in, first out (FIFO), like a line at a counter: you join at the back and leave from the front. A list is a good stack because `append` and `pop` at the end are O(1) amortized, but a poor queue because `pop(0)` is O(n), so the queue below wraps a `deque`. This is the practice task from the README.

```python
from collections import deque

class Stack:
    """Last in, first out, on top of a list."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()              # IndexError when empty

    def peek(self):
        return self._items[-1]                # IndexError when empty

    def __len__(self):
        return len(self._items)

class Queue:
    """First in, first out, on top of a deque."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        return self._items.popleft()          # IndexError when empty

    def __len__(self):
        return len(self._items)

stack = Stack()
for x in "abc":
    stack.push(x)
assert (stack.peek(), stack.pop(), stack.pop(), len(stack)) == ("c", "c", "b", 1)

line = Queue()
for x in "abc":
    line.enqueue(x)
assert (line.dequeue(), line.dequeue(), len(line)) == ("a", "b", 1)

for empty in (Stack().pop, Queue().dequeue):
    try:
        empty()
    except IndexError as exc:
        print(type(exc).__name__)
print("stack and queue tests passed")
```

```output
IndexError
IndexError
stack and queue tests passed
```

Real-world case: a stack checks that brackets in model-generated JSON or code are balanced, and a queue drives breadth-first search, which finds the fewest links between two pages.

```python
from collections import deque

def is_balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

def fewest_hops(graph, start, goal):
    frontier = deque([(start, 0)])             # the queue of nodes still to visit
    seen = {start}
    while frontier:
        node, hops = frontier.popleft()
        if node == goal:
            return hops
        for nxt in graph.get(node, []):
            if nxt not in seen:
                seen.add(nxt)
                frontier.append((nxt, hops + 1))
    return None

print(is_balanced('{"a": [1, (2)]}'), is_balanced('{"a": [1, 2}]'))
links = {"home": ["docs", "blog"], "docs": ["api"], "blog": ["api", "about"], "api": ["ref"]}
print(fewest_hops(links, "home", "ref"), fewest_hops(links, "ref", "home"))
```

```output
True False
3 None
```

> [!WARNING]
> Decide what an empty stack or queue does: raising `IndexError` (as here) or returning `None` are both valid, but pick one and test it. Avoid naming your own class `Queue` in code that also imports `queue.Queue`, and never build a queue on `list.pop(0)` when the data can grow.

> [!IMPORTANT]
> Interview: LIFO vs FIFO and the complexities above. Classic follow-ups: "implement a queue with two stacks" (push onto an input stack, and move items to an output stack only when the output stack is empty, which makes every operation amortized O(1)) and "implement a stack with queues".

## 11. LRU cache from scratch (Advanced)

An LRU cache is one of the most common data-structure interview problems (Hard question H3) because two structures have to cooperate: one for fast lookup and one for fast reordering. In this chapter you build it three ways: a slow but obviously correct version, an `OrderedDict` version, and a version made from a dictionary and a doubly linked list. Then you compare your classes with `functools.lru_cache`, make the cache safe for threads, add expiry, and compare the costs with a measurement.

### What an LRU cache must guarantee

A **cache** is a small, fast store that remembers the results of slow work (a database query, an API call, a model inference), so asking again is cheap. A **hit** means the key was found. A **miss** means it was not, and the slow work must be done. The **hit rate** is `hits / (hits + misses)`.

Memory is limited, so a cache has a **capacity**: the maximum number of entries. When a new entry arrives and the cache is full, one entry has to go. The rule that picks the victim is the **eviction policy**. **LRU** (least recently used) evicts the entry whose last use is the oldest.

Analogy: a desk with room for three books. Every time you open a book you put it on top of the pile. When a fourth book arrives, you return the book at the bottom, the one you touched longest ago.

An LRU cache offers two operations, and both count as a "use" of the key:

| Operation | What it does | Cost target |
| --- | --- | --- |
| `get(key)` | Returns the stored value, or a default on a miss; a hit makes the key the most recently used | O(1) |
| `put(key, value)` | Stores or replaces the value, makes the key the most recently used, and evicts the least recently used entry if the cache is over capacity | O(1) |
| `len(cache)` | Number of entries; never more than the capacity | O(1) |

The hard part is the cost target. You must find an entry by key in O(1) **and** update "which entry is the oldest" in O(1) on every access. A dict gives you the first, a list of keys gives you the order, but a list makes every update O(n) (see [why `list.pop(0)` is slow](#why-listpop0-is-slow-and-the-alternative)). The simplest correct version combines them anyway, and it is worth keeping as a **reference model**: slow, but so simple that you can trust it.

```python
class NaiveLRU:
    """Slow but obviously correct: a dict plus a list of keys, oldest first."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.data = {}
        self.order = []                      # least recently used ... most recently used

    def get(self, key, default=None):
        if key not in self.data:
            return default
        self.order.remove(key)               # O(n): scans the list
        self.order.append(key)
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.order.remove(key)           # O(n)
        elif len(self.data) == self.capacity:
            oldest = self.order.pop(0)       # O(n): shifts every element
            del self.data[oldest]
        self.data[key] = value
        self.order.append(key)


cache = NaiveLRU(capacity=2)
cache.put("a", 1)
cache.put("b", 2)
print("after put a, put b:", cache.order)
print("get a ->", cache.get("a"), "| order:", cache.order)
cache.put("c", 3)                            # full: evicts "b", the least recently used
print("after put c:", cache.order)
print("get b ->", cache.get("b"))
```

```output
after put a, put b: ['a', 'b']
get a -> 1 | order: ['b', 'a']
after put c: ['a', 'c']
get b -> None
```

Why does "recently used" matter at all? Because an entry that was just used is more likely to be used again soon. A policy that ignores reads, such as **FIFO** (first in, first out: evict the entry that was *inserted* first), throws away a key that is requested again and again just because it arrived early. LRU keeps it, because every request makes it the newest.

> [!WARNING]
> The classic bug is a cache that refreshes on `put` but not on `get`: it behaves like FIFO and evicts the hot key. A second one is evicting when you merely *update* a key that is already stored. The tests later in this chapter are written to catch both.

> [!TIP]
> Real caches also use other policies: FIFO, LFU (least frequently used) or random eviction. LRU is the default choice when "used recently" predicts "will be used soon", which is true for chat sessions, popular documents and repeated prompts.

> [!IMPORTANT]
> Interview note (H3): start by stating the two requirements (O(1) `get` and `put`, evict the least recently used) and then name the two structures that meet them: a hash map for lookup and a linked list or ordered mapping for recency.

### Implementation 1: OrderedDict

`collections.OrderedDict` (see [the collections module](#8-the-collections-module-intermediate)) is a dict that remembers the order of its keys and can reorder them cheaply. Two methods do all the work. We keep the entries in recency order: oldest first, newest last.

| Method | Effect | Cost |
| --- | --- | --- |
| `od.move_to_end(key)` | Moves an existing key to the newest end (`last=False` moves it to the oldest end) | O(1) |
| `od.popitem(last=False)` | Removes and returns the oldest entry (the default `last=True` removes the newest) | O(1) |

The whole class is short, because assigning to a key either appends a new entry at the end or updates an existing one in place, and `move_to_end` then makes both cases "newest":

```python
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self._data = OrderedDict()           # oldest ... newest

    def get(self, key, default=None):
        if key not in self._data:
            return default                   # miss
        self._data.move_to_end(key)          # hit: now the most recently used
        return self._data[key]

    def put(self, key, value):
        self._data[key] = value              # append a new key, or update in place
        self._data.move_to_end(key)          # either way it is now the newest
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)   # over capacity: drop the oldest

    def __len__(self):
        return len(self._data)

    def keys_oldest_first(self):
        return list(self._data)


cache = LRUCache(capacity=2)
cache.put("a", 1)
cache.put("b", 2)
print("after put a, put b:", cache.keys_oldest_first())
print("get a ->", cache.get("a"), "| order:", cache.keys_oldest_first())
cache.put("c", 3)
print("after put c:", cache.keys_oldest_first())
print("get b ->", cache.get("b"))
cache.put("c", 30)                           # update: no eviction, "c" stays newest
print("after update:", cache.keys_oldest_first(), "size:", len(cache))
```

```output
after put a, put b: ['a', 'b']
get a -> 1 | order: ['b', 'a']
after put c: ['a', 'c']
get b -> None
after update: ['a', 'c'] size: 2
```

The first four lines match the naive version above. Now a realistic use. In the **cache-aside** pattern the application asks the cache first, loads from the real source on a miss, and writes the result back. Here the "database" is a function that records every call, so you can count how much work the cache saved:

```python
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self._data = OrderedDict()

    def get(self, key, default=None):
        if key not in self._data:
            return default
        self._data.move_to_end(key)
        return self._data[key]

    def put(self, key, value):
        self._data[key] = value
        self._data.move_to_end(key)
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)

    def keys_oldest_first(self):
        return list(self._data)


database_calls = []


def load_profile(user_id):
    database_calls.append(user_id)           # stands in for a slow database query
    return {"id": user_id, "name": f"user-{user_id}"}


cache = LRUCache(capacity=3)


def get_profile(user_id):
    profile = cache.get(user_id)
    if profile is None:                      # miss: do the slow work, then remember it
        profile = load_profile(user_id)
        cache.put(user_id, profile)
    return profile


requests = [1, 2, 1, 3, 1, 2, 4, 1, 5, 1, 2]
for user_id in requests:
    get_profile(user_id)

print("requests:", len(requests))
print("database calls:", len(database_calls))
print("hit rate:", round(1 - len(database_calls) / len(requests), 2))
print("cached now, oldest first:", cache.keys_oldest_first())
```

```output
requests: 11
database calls: 6
hit rate: 0.45
cached now, oldest first: [5, 1, 2]
```

> [!WARNING]
> Four details break real caches. (1) `get` must refresh recency, otherwise you built FIFO. (2) `put` on an existing key must update the value and refresh recency without evicting anything. (3) If `None` can be a legitimate cached value, `cache.get(key) is None` cannot tell a miss from a stored `None`: pass a unique `missing = object()` as the `default`. (4) Decide what capacity 0 means; this class raises `ValueError`, while `functools.lru_cache(maxsize=0)` turns caching off.

> [!IMPORTANT]
> Interview note (H3): "I keep the entries in an `OrderedDict` in recency order. `get` calls `move_to_end`, `put` inserts then calls `move_to_end`, and when the size exceeds the capacity I call `popitem(last=False)`. All of these are O(1)."

### Implementation 2: a dictionary plus a doubly linked list

`OrderedDict` hides the mechanics. Interviewers often say "now without `OrderedDict`", and building it yourself shows what the library does for you.

The design uses two structures that point at the same entries:

- A **dict** maps each key to a **node**, so finding an entry is O(1).
- A **doubly linked list** keeps the nodes in recency order. A **node** is a small object that holds a key, a value and two references (`prev` and `next`) to its neighbours. "Doubly" means every node knows both neighbours, which is what lets you remove a node from the middle in O(1): you only rewire its two neighbours. With a singly linked list you would have to walk from the head to find the predecessor, which is O(n).
- Two **sentinel** nodes sit at the ends. A sentinel never holds data. It guarantees that every real node always has a neighbour on both sides, so there is no special case for "first" or "last".

```text
 least recently used                                most recently used
          |                                                  |
 head <-> [ "a" ] <-> [ "c" ] <-> [ "b" ] <-> tail
 (sentinel)                                    (sentinel)

 dict:   "a" -> node a      "c" -> node c      "b" -> node b
```

Every operation is a few pointer assignments:

- **get**: find the node in the dict, unlink it (`node.prev.next = node.next` and `node.next.prev = node.prev`), then link it again just before the tail sentinel.
- **put** a new key when full: take `head.next` (the oldest), unlink it, delete its key from the dict, then link the new node before the tail.
- **put** an existing key: update the value, then move the node exactly as in `get`.

Save the class as `lru_linked.py`. Later examples in this section import it.

<!-- file: lru_linked.py -->
```python
# lru_linked.py
class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LinkedLRUCache:
    def __init__(self, capacity, on_evict=None):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.on_evict = on_evict          # optional callback(key, value) for evicted entries
        self._nodes = {}                  # key -> node
        self._head = _Node()              # sentinel: head.next is the least recently used
        self._tail = _Node()              # sentinel: tail.prev is the most recently used
        self._head.next = self._tail
        self._tail.prev = self._head

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_newest(self, node):
        last = self._tail.prev
        last.next = node
        node.prev = last
        node.next = self._tail
        self._tail.prev = node

    def get(self, key, default=None):
        node = self._nodes.get(key)
        if node is None:
            return default
        self._unlink(node)
        self._push_newest(node)
        return node.value

    def put(self, key, value):
        node = self._nodes.get(key)
        if node is not None:              # existing key: update and refresh
            node.value = value
            self._unlink(node)
            self._push_newest(node)
            return
        if len(self._nodes) == self.capacity:
            oldest = self._head.next
            self._unlink(oldest)
            del self._nodes[oldest.key]
            if self.on_evict is not None:
                self.on_evict(oldest.key, oldest.value)
        node = _Node(key, value)
        self._nodes[key] = node
        self._push_newest(node)

    def __len__(self):
        return len(self._nodes)

    def keys_oldest_first(self):
        keys, node = [], self._head.next
        while node is not self._tail:
            keys.append(node.key)
            node = node.next
        return keys
```

The optional `on_evict` callback is a hook that production caches use to flush an evicted entry to slower storage. The class has the same `get` and `put` interface as the `OrderedDict` version, so code written against one works with the other. That is the payoff of a small, stable interface.

#### Testing it

Pointer code is easy to get subtly wrong, so the test file has two kinds of tests. The first five pin down the behaviours that real caches get wrong, the bugs from the warning list earlier. The last one is a **randomized comparison against a reference model** (differential testing). A seeded random generator produces thousands of `get` and `put` calls. After every call the test checks that the cache returns what the simple model returns, that the recency order is the same, and that the real pointers are consistent: walking forward and backward gives the same keys, and the dict and the list hold the same keys. A broken pointer is found at the exact step where it breaks.

<!-- file: test_lru_linked.py -->
```python
# test_lru_linked.py
import random

from lru_linked import LinkedLRUCache


def make(capacity, *pairs, **options):
    cache = LinkedLRUCache(capacity, **options)
    for key, value in pairs:
        cache.put(key, value)
    return cache


def test_evicts_the_least_recently_used():
    cache = make(2, ("a", 1), ("b", 2), ("c", 3))
    assert cache.keys_oldest_first() == ["b", "c"]


def test_get_refreshes_recency():
    cache = make(2, ("a", 1), ("b", 2))
    assert cache.get("a") == 1               # "a" is now newer than "b"
    cache.put("c", 3)
    assert cache.keys_oldest_first() == ["a", "c"]


def test_update_refreshes_without_evicting():
    cache = make(2, ("a", 1), ("b", 2))
    cache.put("a", 10)                       # full, but this is not a new key
    assert len(cache) == 2
    assert cache.keys_oldest_first() == ["b", "a"] and cache.get("a") == 10


def test_none_is_a_valid_value():
    cache = make(2, ("k", None))
    missing = object()
    assert cache.get("k", missing) is None
    assert cache.get("other", missing) is missing


def test_on_evict_receives_the_evicted_entry():
    seen = []
    make(1, ("a", 1), ("b", 2), on_evict=lambda key, value: seen.append((key, value)))
    assert seen == [("a", 1)]


class ModelLRU:
    """Reference model: a plain dict whose key order is the recency order."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.data = {}

    def get(self, key, default=None):
        if key not in self.data:
            return default
        self.data[key] = self.data.pop(key)       # re-insert: moves the key to the end
        return self.data[key]

    def put(self, key, value):
        self.data.pop(key, None)
        self.data[key] = value
        if len(self.data) > self.capacity:
            del self.data[next(iter(self.data))]  # the first key is the oldest


def check_links(cache):
    forward, node = [], cache._head.next
    while node is not cache._tail:
        forward.append(node.key)
        node = node.next
    backward, node = [], cache._tail.prev
    while node is not cache._head:
        backward.append(node.key)
        node = node.prev
    assert forward == backward[::-1], "prev and next links disagree"
    assert sorted(forward) == sorted(cache._nodes), "list and dict hold different keys"
    assert len(forward) <= cache.capacity, "over capacity"


def test_random_operations_match_the_reference_model():
    rng = random.Random(0)
    for capacity in (1, 2, 5, 50):
        cache, model = LinkedLRUCache(capacity), ModelLRU(capacity)
        for step in range(5_000):
            key = rng.randrange(80)
            if rng.random() < 0.5:
                assert cache.get(key) == model.get(key), f"get({key}) differs"
            else:
                cache.put(key, step)
                model.put(key, step)
            assert cache.keys_oldest_first() == list(model.data), "recency order differs"
            check_links(cache)


tests = sorted(name for name in dir() if name.startswith("test_"))
for name in tests:
    globals()[name]()
    print("ok", name)
print(len(tests), "tests passed")
```

```bash
python test_lru_linked.py
```

<!-- run: python test_lru_linked.py -->
```output
ok test_evicts_the_least_recently_used
ok test_get_refreshes_recency
ok test_none_is_a_valid_value
ok test_on_evict_receives_the_evicted_entry
ok test_random_operations_match_the_reference_model
ok test_update_refreshes_without_evicting
6 tests passed
```

> [!WARNING]
> The typical pointer bugs are: relinking a node before unlinking it, forgetting `del self._nodes[...]` on eviction (the dict then leaks entries), forgetting to update the value of an existing key, and touching `node.prev` or `node.next` after you have already overwritten it. Symptoms are an endless `while` loop, `AttributeError: 'NoneType' object has no attribute 'next'`, or a cache that silently grows past its capacity. The link checker above turns every one of them into an immediate assertion failure.

> [!TIP]
> `__slots__` on the node class (see [production-grade practices](#13-production-grade-practices-production)) saves memory when the cache holds millions of entries. A pure-Python linked list is not faster than `OrderedDict`, whose reordering runs in C; choose the linked list when you need control, for example to evict by total size instead of by entry count.

> [!IMPORTANT]
> Interview note (H3): say why the list is doubly linked (O(1) removal from the middle), why you use sentinels (no `None` checks at the ends), and that the dict maps keys to nodes, not to values. Then walk through `get` and `put` pointer by pointer.

### Comparing with functools.lru_cache

The standard library already has an LRU cache for functions: [`functools.lru_cache`](https://docs.python.org/3/library/functools.html#functools.lru_cache). It wraps a function and remembers the results by arguments. Analogy: a memo pad stapled to the function; before doing the work, the wrapper checks the pad.

What you need to know about it:

- `@lru_cache(maxsize=128)` keeps the 128 most recent results. `maxsize=None` disables eviction, so the cache can grow without bound (`functools.cache` is the same thing).
- The arguments must be hashable, because they become the key in an internal dict.
- The wrapper has `cache_info()` (hits, misses, maxsize, current size), `cache_clear()` and `cache_parameters()`.
- The cache is thread-safe, but the function can run more than once if two threads miss on the same arguments at the same moment. The lock is not held while your function runs.

A realistic use is counting the tokens of text that is sent again and again, such as a long system prompt. The `print` inside the function marks every call that was not served from the cache. With `maxsize=2` you can watch the LRU rule at work:

```python
from functools import lru_cache


@lru_cache(maxsize=2)
def count_tokens(text):
    print("tokenizing:", text)                # stands in for an expensive tokenizer call
    return len(text.split())


for text in ("alpha beta", "gamma", "alpha beta", "delta epsilon", "gamma", "alpha beta"):
    count_tokens(text)

info = count_tokens.cache_info()
print(info)
print("hit rate:", round(info.hits / (info.hits + info.misses), 2))
count_tokens.cache_clear()
print(count_tokens.cache_info())
```

```output
tokenizing: alpha beta
tokenizing: gamma
tokenizing: delta epsilon
tokenizing: gamma
tokenizing: alpha beta
CacheInfo(hits=1, misses=5, maxsize=2, currsize=2)
hit rate: 0.17
CacheInfo(hits=0, misses=0, maxsize=2, currsize=0)
```

The second `"alpha beta"` is a hit and refreshes it. When `"delta epsilon"` arrives, `"gamma"` is the oldest entry and goes, so the later `"gamma"` and the last `"alpha beta"` have to be computed again. In production use a `maxsize` large enough to hold the working set.

When should you write your own class instead?

| Need | `functools.lru_cache` | Your own class |
| --- | --- | --- |
| Cache a pure function with hashable arguments | One line | Extra code |
| Explicit `get` and `put` with any key and value | No | Yes |
| Remove one entry (invalidate by key) | No, only `cache_clear()` for everything | Yes |
| Expiry, eviction callbacks, size measured in bytes | No | Yes |
| Statistics | `cache_info()` | Add counters |
| Thread safety | Built in | Add a lock |
| Speed | C implementation | Pure Python |

The standard library source (`Lib/functools.py`) also contains a pure-Python reference version, used when the C accelerator is not available. It is the design of the previous section with one variation: a dict plus a doubly linked list that is circular and has a single root sentinel instead of two, protected by a lock.

> [!WARNING]
> Two surprises. On an `async def` function `lru_cache` stores the coroutine object, and a coroutine can be awaited only once, so the second call fails. On a method, `self` becomes part of the key, so the cache keeps every instance alive for as long as the cache lives (the official docs point to the FAQ entry on caching method calls). Both are easy to demonstrate:

```python
import asyncio
import gc
import weakref
from functools import lru_cache


@lru_cache(maxsize=None)
async def fetch(n):
    return n * 2


async def main():
    print(await fetch(1))
    try:
        print(await fetch(1))                # the cache hands back the same coroutine object
    except RuntimeError as exc:
        print("RuntimeError:", exc)


asyncio.run(main())


class Model:
    @lru_cache(maxsize=None)
    def predict(self, x):
        return x + 1


model = Model()
model.predict(1)
ref = weakref.ref(model)                     # a weak reference does not keep the object alive
del model
gc.collect()
print("instance still alive after del:", ref() is not None)
```

```output
2
RuntimeError: cannot reuse already awaited coroutine
instance still alive after del: True
```

> [!TIP]
> Put `lru_cache` on a module-level pure function, not on a method. For per-instance caching, keep a small cache object (such as the classes in this chapter) inside the instance, or use `functools.cached_property` for a value that is computed once per instance.

> [!IMPORTANT]
> Interview note (H3): name `functools.lru_cache` first, then say what it cannot do (invalidate one key, expire entries, cache coroutines) and why you wrote a class. Mentioning that its reference implementation is a dict plus a doubly linked list shows you know the design.

### Making the cache thread-safe

A **thread** is a separate flow of execution inside one process. A web server often handles requests in several threads that share one cache object. A **race condition** is a bug whose outcome depends on unlucky timing between threads.

Our `get` is a sequence of steps: check that the key exists, move it, read it. Another thread can run between any two steps. The global interpreter lock (the GIL) keeps single operations on built-in types from interleaving, but not a whole sequence, and the free-threaded build (3.13+, covered in tutorial 09) removes the GIL anyway. The failure is easy to reproduce by hand, with the interleaving written out in order:

```python
from collections import OrderedDict

# A cache of capacity 2 that already holds "a" and "b".
cache = OrderedDict(a=1, b=2)

key_is_present = "a" in cache                # thread 1, step 1 of get("a"): the check passes
cache["c"] = 3                               # thread 2 runs put("c") ...
cache.popitem(last=False)                    # ... and evicts the oldest entry, which is "a"
try:
    cache.move_to_end("a")                   # thread 1, step 2: acts on a stale check
except KeyError as exc:
    print("thread 1 fails with KeyError:", exc)
```

```output
thread 1 fails with KeyError: 'a'
```

The cure is **mutual exclusion**: a `threading.Lock` lets one thread at a time into the protected block, like a room with one key. Wrap the body of every public method in `with self._lock:`. Under real contention a single run proves little, so the test below uses eight threads and checks invariants at the end: every call was counted and the size never exceeds the capacity.

```python
import random
import threading
from collections import OrderedDict


class ThreadSafeLRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self._data = OrderedDict()
        self._lock = threading.Lock()
        self.hits = 0
        self.misses = 0

    def get(self, key, default=None):
        with self._lock:
            if key not in self._data:
                self.misses += 1
                return default
            self._data.move_to_end(key)
            self.hits += 1
            return self._data[key]

    def put(self, key, value):
        with self._lock:
            self._data[key] = value
            self._data.move_to_end(key)
            if len(self._data) > self.capacity:
                self._data.popitem(last=False)

    def __len__(self):
        with self._lock:
            return len(self._data)


def worker(cache, seed, operations):
    rng = random.Random(seed)
    for _ in range(operations):
        key = rng.randrange(50)
        if cache.get(key) is None:
            cache.put(key, key * key)


cache = ThreadSafeLRUCache(capacity=10)
threads = [threading.Thread(target=worker, args=(cache, seed, 5_000)) for seed in range(8)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print("every get was counted:", cache.hits + cache.misses == 8 * 5_000)
print("never above capacity:", len(cache) <= cache.capacity)
```

```output
every get was counted: True
never above capacity: True
```

> [!WARNING]
> Protect every path that touches the shared state, including `__len__` and any method that lists keys. If a locked method calls another locked method, a plain `Lock` deadlocks (the thread waits for itself); use `threading.RLock` or private helpers that assume the lock is held. Never hold the lock while running slow work such as the database query in a cache-aside function: do the load outside the lock and accept that two threads may load the same key, exactly as `lru_cache` does. The free-threaded build also does not remove the need for your own lock around a sequence of operations; the official docs have a page on the thread-safety guarantees of the built-in containers ([dict](https://docs.python.org/3/builtins/threadsafety.html#thread-safety-dict)).

> [!TIP]
> If one lock becomes a bottleneck, shard the cache: keep N independent caches, each with its own lock, and pick one with `hash(key) % N`. To avoid duplicate loads of the same missing key, use a "single flight" structure where the first thread loads and the others wait for its result.

> [!IMPORTANT]
> Interview note (H3 follow-up): "A lock around every public method; `RLock` if methods call each other; short critical sections; slow loads outside the lock." Explain that the GIL does not make a sequence of operations atomic.

### Extension: entries that expire (TTL)

A plain LRU cache keeps an entry as long as it is used, even if the real data changed long ago. **TTL** (time to live) adds a second rule: an entry is valid only for `ttl` seconds after it was stored. Typical uses are access tokens, feature flags and prices.

Implementation idea: store `(value, expires_at)` and compare `expires_at` with the current time in `get`. Expired entries are removed **lazily**, when someone asks for them. Use `time.monotonic()`, not `time.time()`: the wall clock can jump backwards or forwards when the system clock is adjusted, a monotonic clock cannot. And inject the clock as a parameter, so a test can use a fake clock and never has to sleep:

```python
import time
from collections import OrderedDict


class TTLCache:
    def __init__(self, capacity, ttl, clock=time.monotonic):
        self.capacity = capacity
        self.ttl = ttl
        self._clock = clock
        self._data = OrderedDict()           # key -> (value, expires_at)

    def get(self, key, default=None):
        entry = self._data.get(key)
        if entry is None:
            return default
        value, expires_at = entry
        if self._clock() >= expires_at:
            del self._data[key]              # expired: remove it now, on access
            return default
        self._data.move_to_end(key)
        return value

    def put(self, key, value):
        self._data[key] = (value, self._clock() + self.ttl)
        self._data.move_to_end(key)
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)

    def __len__(self):
        return len(self._data)


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


clock = FakeClock()
tokens = TTLCache(capacity=100, ttl=60, clock=clock)

tokens.put("ana", "token-1")
clock.advance(30)
print("after 30 s:", tokens.get("ana"))
clock.advance(31)
print("after 61 s:", tokens.get("ana"), "| entries left:", len(tokens))
```

```output
after 30 s: token-1
after 61 s: None | entries left: 0
```

> [!WARNING]
> Expiry on read means an expired entry that nobody asks for again stays in memory until it is evicted by capacity, so a long-lived service should also purge periodically (a full scan is O(n); run it rarely). Decide whether the TTL counts from the last write (as here) or from the last access. If many entries are created together they also expire together, which can send a burst of reloads to the backend (a cache stampede); adding a small random jitter to the TTL spreads them out.

> [!IMPORTANT]
> Interview note: "Add TTL" is the most common follow-up. Say: store the expiry next to the value, check it lazily with a monotonic clock, and inject the clock so the test is instant.

### Choosing an implementation

| Option | `get` / `put` / evict | Choose it when |
| --- | --- | --- |
| `functools.lru_cache` | O(1), C speed | You cache a pure function with hashable arguments |
| Class on `OrderedDict` | O(1) | You need `get`/`put`, per-key invalidation, TTL or callbacks; it is the default for custom caches |
| Dict plus doubly linked list | O(1) | Interviews, or when you need control the library does not give, such as eviction by total size |
| Plain dict (pop and re-insert) | `get` and `put` O(1), but finding the oldest key degrades as the cache grows | Only for tiny caches |
| Dict plus list of keys | O(n) | Only as a test oracle |

One measurement backs the "plain dict" row, which is a trap. Since dicts keep insertion order, `d[key] = d.pop(key)` moves a key to the end, and `del d[next(iter(d))]` removes the oldest. It looks like an `OrderedDict` for free. But in CPython a dict stores its entries in an array, and deleting the first entry leaves an empty slot at the front; `next(iter(d))` must skip all the empty slots, and they pile up until the dict is rebuilt. The cost of one eviction therefore grows with the size of the dict, while `popitem(last=False)` stays flat. This is a CPython implementation detail, so the code measures it instead of assuming it:

```python
import time
from collections import OrderedDict


def seconds_per_eviction(store, evict_oldest, capacity, rounds=20_000):
    for key in range(capacity):
        store[key] = key
    start = time.perf_counter()
    for key in range(capacity, capacity + rounds):
        store[key] = key
        evict_oldest(store)
    return (time.perf_counter() - start) / rounds


def evict_from_dict(d):
    del d[next(iter(d))]


def evict_from_ordered_dict(od):
    od.popitem(last=False)


for name, make, evict in (("dict", dict, evict_from_dict),
                          ("OrderedDict", OrderedDict, evict_from_ordered_dict)):
    small = min(seconds_per_eviction(make(), evict, 1_000) for _ in range(3))
    large = min(seconds_per_eviction(make(), evict, 100_000) for _ in range(3))
    print(f"{name}: eviction got more than 4x slower on a 100x larger cache: {large > 4 * small}")
```

```output
dict: eviction got more than 4x slower on a 100x larger cache: True
OrderedDict: eviction got more than 4x slower on a 100x larger cache: False
```

Beyond this chapter: third-party libraries such as `cachetools` provide ready-made LRU, TTL and LFU caches. In a production system prefer a tested library to your own class unless you need something it does not offer; keep your own class for learning, interviews and special cases.

> [!WARNING]
> Do not use an unbounded cache (`maxsize=None`, or a module-level dict that only grows) for keys that come from users: every new key stays forever. [Chapter 13](#13-production-grade-practices-production) shows the fix.

> [!TIP]
> Entries differ in size (an embedding of 3,072 numbers is larger than one of 384). When memory is the real limit, keep a running total of the entry sizes and evict from the oldest end while the total exceeds a byte budget, instead of counting entries.

> [!IMPORTANT]
> Interview note (H3): answer in layers. First `functools.lru_cache` for functions; then the `OrderedDict` class; then, if asked, the dict plus doubly linked list. Mention the complexity of each operation and the thread-safety and TTL follow-ups before the interviewer asks.

## 12. Immutability and safe sharing (Intermediate to Advanced)

An **immutable** object cannot change after it is created; a **mutable** one can. Many data-structure bugs in real systems have one cause: the same mutable object is reachable from several places and one of them changes it. This chapter turns that into a design rule. Use immutable types when you can, hand out read-only views when you cannot, copy at the boundaries, and describe your containers with type hints so tools can check the rest. Tuples and frozensets were introduced in [chapter 3](#3-tuples-and-named-tuples-beginner) and [chapter 4](#4-sets-and-frozensets-beginner-to-intermediate); here they become design tools.

### Why immutability matters: shared references and shallow immutability

Two names can refer to one object. If the object is mutable, a change made through one name is visible through the other. If it is immutable, there is nothing to see: "changing" a value means building a new object, and everyone else keeps the old one. Analogy: a whiteboard in a shared office that anyone can wipe, versus a printed handout. To change the handout you print a new one, and the old copies stay as they were.

| Immutable | Mutable |
| --- | --- |
| `int`, `float`, `bool`, `str`, `bytes`, `tuple`, `frozenset`, `range`, `None` | `list`, `dict`, `set`, `bytearray`, `collections.deque`, instances of ordinary classes |

Immutable objects are safe to share between functions and threads, can be dict keys and set members when they are hashable (see [dictionaries](#5-dictionaries-beginner-to-advanced)), and are safe to cache. The cost is that every "change" builds a new object.

```python
class Classifier:
    def __init__(self, labels):
        self.labels = labels                 # keeps a reference to the caller's list


shared = ["ham", "spam"]
model_a, model_b = Classifier(shared), Classifier(shared)
model_a.labels.append("phishing")            # "just" tweaking model A
print("model B now has:", model_b.labels)

fixed = ("ham", "spam")
try:
    fixed.append("phishing")
except AttributeError as exc:
    print(type(exc).__name__, "- a tuple has no append")

row = ("id-1", [1, 2])                       # a tuple is immutable, but it only holds references
row[1].append(3)
print("tuple with a list inside:", row)
try:
    hash(row)
except TypeError as exc:
    print("hash fails:", type(exc).__name__)
```

```output
model B now has: ['ham', 'spam', 'phishing']
AttributeError - a tuple has no append
tuple with a list inside: ('id-1', [1, 2, 3])
hash fails: TypeError
```

The last lines show the limit of the idea: an immutable container is only **shallowly** immutable. It protects *which* objects it holds, not the objects themselves.

A realistic use is a cache keyed by a whole request. A nested request (dicts, lists) is not hashable, so it needs a hashable twin. The recursive `freeze` function below builds one. The tags stop a dict from colliding with a list of pairs, and a `frozenset` makes the key independent of the key order:

```python
def freeze(value):
    """Return a hashable, read-only equivalent of nested dicts, lists and sets."""
    if isinstance(value, dict):
        return ("dict", frozenset((key, freeze(item)) for key, item in value.items()))
    if isinstance(value, (list, tuple)):
        return ("seq", tuple(freeze(item) for item in value))
    if isinstance(value, (set, frozenset)):
        return ("set", frozenset(freeze(item) for item in value))
    return value                             # str, int, float, bool, None are already immutable


calls = []                                   # one entry per expensive backend call
answers = {}


def cached_llm(request):
    key = freeze(request)
    if key not in answers:
        calls.append(key)                    # stands in for an expensive API call
        answers[key] = f"answer #{len(calls)}"
    return answers[key]


first = {"model": "demo-1", "messages": [{"role": "user", "content": "Hi"}],
         "params": {"temperature": 0, "stop": ["\n"]}}
reordered = {"params": {"stop": ["\n"], "temperature": 0}, "model": "demo-1",
             "messages": [{"role": "user", "content": "Hi"}]}
warmer = {**first, "params": {"temperature": 1, "stop": ["\n"]}}

print(cached_llm(first), "|", cached_llm(reordered), "|", cached_llm(warmer))
print("backend calls:", len(calls))
```

```output
answer #1 | answer #1 | answer #2
backend calls: 2
```

> [!WARNING]
> Immutable containers can hide mutable contents, and then they are neither safe to share nor hashable (the first example). `freeze` treats a list and a tuple with equal items as the same on purpose, and it inherits the key rules of dictionaries: `1`, `1.0` and `True` are one key ([chapter 5](#5-dictionaries-beginner-to-advanced)), and a key that contains a `float("nan")` does not match a later request with another NaN, because `nan != nan`.

> [!IMPORTANT]
> Interview note (M3): dict keys must be hashable because the hash of a key must not change while the key sits in the dict. Immutability is what guarantees that, which is why `tuple` can be a key and `list` cannot.

### Read-only views with MappingProxyType

A **view** shows another object's data without owning a copy. `types.MappingProxyType` wraps a dict in a read-only proxy: reading works, writing raises `TypeError`, and the proxy always shows the current content of the original. The official documentation calls it a dynamic view ([types.MappingProxyType](https://docs.python.org/3/library/types.html#types.MappingProxyType)). Analogy: a shop window. You can look but not touch, and if the shopkeeper rearranges the display, the window shows the new arrangement.

A registry that exposes its contents but lets only its own methods change them is the typical use:

```python
from types import MappingProxyType


class ModelRegistry:
    def __init__(self):
        self._models = {}

    def register(self, name, factory):
        if name in self._models:
            raise ValueError(f"{name!r} is already registered")
        self._models[name] = factory

    @property
    def models(self):
        return MappingProxyType(self._models)    # callers can look, not touch


registry = ModelRegistry()
registry.register("echo", lambda text: text)
view = registry.models

print(sorted(view), view["echo"]("hi"))
try:
    view["evil"] = print
except TypeError as exc:
    print("TypeError:", exc)

registry.register("upper", str.upper)        # the owner changes the data ...
print("the view sees it:", sorted(view))     # ... and the old view shows the change
snapshot = dict(view)                        # an independent shallow copy
registry.register("lower", str.lower)
print("snapshot keeps:", sorted(snapshot))
```

```output
['echo'] hi
TypeError: 'mappingproxy' object does not support item assignment
the view sees it: ['echo', 'upper']
snapshot keeps: ['echo', 'upper']
```

A proxy has two limits. It protects only the top level, so a list stored as a value can still be changed. And it cannot be copied or pickled, which matters when an object holding a proxy is deep-copied or sent to another process:

```python
import copy
import pickle
from types import MappingProxyType

options = MappingProxyType({"depth": 2})
for action in (copy.deepcopy, pickle.dumps):
    try:
        action(options)
    except TypeError as exc:
        print(action.__name__, "->", exc)

print("copy the data, not the proxy:", copy.deepcopy(dict(options)))
```

```output
deepcopy -> cannot pickle 'mappingproxy' object
dumps -> cannot pickle 'mappingproxy' object
copy the data, not the proxy: {'depth': 2}
```

> [!WARNING]
> A proxy is a live view, not a snapshot: if the owner changes the dict, every existing proxy shows the change. Take `dict(view)` when you need a copy that stays put. The proxy is also hashable only if the underlying mapping is, and a plain `dict` is not.

> [!TIP]
> Use a proxy for module-level constant tables and for getters that expose an internal registry. It costs one small object and no copying.

> [!IMPORTANT]
> Interview note: a `MappingProxyType` is a read-only *view*, not an immutable dict. The owner can still change the data, and the values can still be mutable.

### The built-in frozendict [3.15+] and a fallback for older versions

A **frozendict** is to a dict what a tuple is to a list: an immutable mapping that owns its data. [3.15+] Python has it as a built-in type (PEP 814, [frozendict in the documentation](https://docs.python.org/3/builtins/stdtypes.html#frozendict)). It has the read-only API of `dict` and none of the mutating methods (`update`, `pop`, `clear`, item assignment). It is hashable when all keys and values are hashable, so it can be a dict key or a set member. It is not a subclass of `dict`, but it is a `collections.abc.Mapping`. Equality ignores order, as for a dict, and `|` returns a new frozendict.

<!-- py: 3.15+ -->
```python
from collections.abc import Mapping

params = frozendict(temperature=0.2, stop=("\n",))
same = frozendict(stop=("\n",), temperature=0.2)      # same content, other order

print(params)
print("is a dict:", isinstance(params, dict), "| is a Mapping:", isinstance(params, Mapping))
try:
    params["temperature"] = 1.0
except TypeError as exc:
    print("assignment rejected:", type(exc).__name__)

answers = {("demo-1", "Hi", params): "answer #1"}     # hashable, so usable inside a key
print("cache hit:", answers[("demo-1", "Hi", same)], "| equal:", params == same)
print("merged:", params | {"temperature": 0.9})
try:
    hash(frozendict(items=[1, 2]))
except TypeError:
    print("a list value makes it unhashable")
```

```output
frozendict({'temperature': 0.2, 'stop': ('\n',)})
is a dict: False | is a Mapping: True
assignment rejected: TypeError
cache hit: answer #1 | equal: True
merged: frozendict({'temperature': 0.9, 'stop': ('\n',)})
a list value makes it unhashable
```

On Python 3.12 to 3.14 the name `frozendict` does not exist. Portable options are `MappingProxyType` (a view, see above), `frozenset(d.items())` as a hashable key (the values must be hashable), or a small class like this one, which runs on every version:

```python
from collections.abc import Mapping


class FrozenDict(Mapping):
    """Read-only, hashable mapping for Python versions before 3.15."""

    __slots__ = ("_data", "_hash")

    def __init__(self, *args, **kwargs):
        self._data = dict(*args, **kwargs)
        self._hash = None

    def __getitem__(self, key):
        return self._data[key]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)

    def __hash__(self):
        if self._hash is None:                        # computed once, then cached
            self._hash = hash(frozenset(self._data.items()))
        return self._hash

    def __repr__(self):
        return f"FrozenDict({self._data!r})"


params = FrozenDict(temperature=0.2, stop=("\n",))
same = FrozenDict(stop=("\n",), temperature=0.2)
print(params)
print("equal:", params == same, "| same hash:", hash(params) == hash(same))
answers = {("demo-1", "Hi", params): "answer #1"}
print("cache hit:", answers[("demo-1", "Hi", same)])
try:
    params["temperature"] = 1.0
except TypeError as exc:
    print("assignment rejected:", type(exc).__name__)
```

```output
FrozenDict({'temperature': 0.2, 'stop': ('\n',)})
equal: True | same hash: True
cache hit: answer #1
assignment rejected: TypeError
```

`Mapping` supplies `get`, `keys`, `items`, `values`, `in` and `==` once you define the three small methods `__getitem__`, `__iter__` and `__len__`.

> [!WARNING]
> A frozendict is shallow, like a tuple: a value that is a list can still change, and it also makes the whole frozendict unhashable. Because it is not a `dict` subclass, code that checks `isinstance(x, dict)` rejects it.

> [!TIP]
> Choose by purpose. Use `MappingProxyType` for a read-only *view* of a dict that you keep changing. Use a frozendict for an immutable *value*: a hashable key, a cached result, data shared between threads.

> [!IMPORTANT]
> Interview note: "How do you make a dict hashable?" Answer with `frozenset(d.items())` or `tuple(sorted(d.items()))` (all values must be hashable), and mention the built-in `frozendict` [3.15+].

### Defensive copies at the boundaries

A **boundary** is a place where data passes between two parts of a program: a constructor argument, a method's return value. A **defensive copy** is a copy you make when mutable data crosses a boundary, so the receiving object owns its data and nobody can change it behind its back. Analogy: you give a stranger a photocopy of a contract, never the original. [Shallow versus deep copying](#7-copying-shallow-vs-deep-intermediate) decides how far the protection reaches.

```python
class LeakyDataset:
    def __init__(self, samples):
        self._samples = samples                  # keeps the caller's list

    def samples(self):
        return self._samples                     # hands out the internal list


class SafeDataset:
    def __init__(self, samples):
        self._samples = tuple(samples)           # copy in: later changes by the caller stay outside

    def samples(self):
        return self._samples                     # a tuple cannot change, so no copy out is needed


raw = ["b", "a", "c"]
leaky, safe = LeakyDataset(raw), SafeDataset(raw)
raw.append("d")                                  # the caller keeps using its own list
leaky.samples().sort()                           # a consumer "just sorts" what it received
print("leaky:", leaky.samples())
print("safe: ", list(safe.samples()))

numbers = (1, 2, 3)
print("tuple(t) is t:", tuple(numbers) is numbers, "| list(l) is l:", list(raw) is raw)
```

```output
leaky: ['a', 'b', 'c', 'd']
safe:  ['b', 'a', 'c']
tuple(t) is t: True | list(l) is l: False
```

The last line explains why immutable data needs no defensive copy: `tuple(numbers)` returns the very same object, so "copying" costs nothing (the documentation says an existing tuple is returned unchanged). The rule is **freeze once, share many times**: build the tuple in the constructor, and every getter returns that one object for free.

> [!WARNING]
> A shallow copy protects the container, not the items. If the samples were dicts, `tuple(samples)` keeps the order safe but a consumer can still edit a dict. Use immutable records (a `namedtuple` or a frozen dataclass, see below) or a deep copy, which costs time and memory proportional to the data. Copy at public boundaries only, not between your own private helpers. Mutating an argument in place is also a boundary violation: return a new object or document it.

> [!TIP]
> When a method must return a mutable list, return a fresh copy (`list(self._items)`), and say so in the docstring. When it may return a view, prefer a tuple or a `MappingProxyType` and avoid the copy.

> [!IMPORTANT]
> Interview note (M1): a defensive copy is only as deep as the copy you make. Be ready to say when `copy.copy`, `copy.deepcopy`, `tuple(x)` or `dict(x)` is enough.

### Frozen dataclasses: a pointer

A **dataclass** generates `__init__`, `__repr__` and `__eq__` from annotated fields (tutorial 05 covers dataclasses in full). `@dataclass(frozen=True)` adds immutability: assigning to a field raises `FrozenInstanceError`, and the generated `__hash__` lets instances be dict keys. `dataclasses.replace(obj, field=value)` builds a modified copy.

```python
from dataclasses import FrozenInstanceError, dataclass, replace


@dataclass(frozen=True)
class GenerationParams:
    temperature: float = 0.7
    stop: tuple = ()


base = GenerationParams()
try:
    base.temperature = 0.0
except FrozenInstanceError as exc:
    print("FrozenInstanceError:", exc)

creative = replace(base, temperature=1.2)        # a modified copy; base is untouched
print(base, creative, sep="\n")
print({base: "cached"}[GenerationParams()])      # equal content, equal hash: a cache hit
```

```output
FrozenInstanceError: cannot assign to field 'temperature'
GenerationParams(temperature=0.7, stop=())
GenerationParams(temperature=1.2, stop=())
cached
```

> [!WARNING]
> `frozen=True` prevents rebinding an attribute, not changing the object the attribute refers to. A field that holds a list can still be changed with `append`, and it also makes `hash()` fail, so the instance is neither safe to share nor usable as a key. Use `tuple` or `frozenset` fields.

> [!IMPORTANT]
> Interview note (M3): a frozen dataclass whose fields are hashable can be a dict key; that is the cheapest way to get a hashable, readable key object.

### Typing for containers: generics, read-only types and TypedDict

A **type hint** is an annotation that says which type a value should have. Python does not check hints when the program runs. Static checkers (mypy, pyright) and editors read them to find mistakes before you run the code, and readers use them as documentation. Container hints name the contents: `list[int]`, `dict[str, list[str]]`, `set[str]`, `tuple[int, str]` (exactly two items) and `tuple[int, ...]` (any number of ints). The builtin forms work from 3.9; the old `typing.List` and `typing.Dict` are no longer needed.

A good rule for function signatures: **accept the most general read-only type, return the concrete type**. A parameter typed `Sequence[float]` or `Mapping[str, int]` (from `collections.abc`) accepts lists, tuples, ranges or any mapping, and tells the reader you will not modify the argument. A return type such as `dict[str, int]` tells the caller what they get.

```python
from collections.abc import Sequence
from typing import get_type_hints


def mean(values: Sequence[float]) -> float:
    return sum(values) / len(values)


def count_words(texts: Sequence[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for text in texts:
        for word in text.split():
            counts[word] = counts.get(word, 0) + 1
    return counts


print(mean((1, 2, 3)), mean([1.5, 2.5]), mean(range(4)))   # any sequence of numbers works
print(get_type_hints(count_words))


def count_items(items: list[int]) -> int:
    return len(items)


print(count_items(["not", "ints"]))                         # Python does not check the hint
try:
    isinstance([1], list[int])
except TypeError as exc:
    print("TypeError:", exc)
```

```output
2.0 2.0 1.5
{'texts': collections.abc.Sequence[str], 'return': dict[str, int]}
2
TypeError: isinstance() argument 2 cannot be a parameterized generic
```

A **TypedDict** describes a dict whose keys are known strings, which is exactly the shape of most JSON payloads. At runtime it is a plain dict with no validation:

```python
from typing import NotRequired, TypedDict


class ChatMessage(TypedDict):
    role: str
    content: str
    name: NotRequired[str]


def render(messages: list[ChatMessage]) -> str:
    return "\n".join(f"{m['role']}: {m['content']}" for m in messages)


history: list[ChatMessage] = [
    {"role": "system", "content": "Be brief."},
    {"role": "user", "content": "What is a TypedDict?"},
]
print(render(history))
print(type(history[0]).__name__, ChatMessage.__required_keys__ == {"role", "content"})
try:
    isinstance(history[0], ChatMessage)
except TypeError as exc:
    print("TypeError:", exc)
```

```output
system: Be brief.
user: What is a TypedDict?
dict True
TypeError: TypedDict does not support instance and class checks
```

> [!WARNING]
> Hints are not enforced, and a `TypedDict` does not validate data that comes from outside; check untrusted JSON explicitly before you trust its shape. Mutable containers are invariant for a type checker: a `list[int]` is not accepted where `list[float]` is required, because the function could append a float. A read-only `Sequence[float]` accepts it.

> [!IMPORTANT]
> Interview note: `list[int]` is metadata. At runtime it is just `list`, and `isinstance(x, list[int])` raises `TypeError`.

### JSON round-trip caveats

JSON is the text format of web APIs, configuration files and LLM tool calls. It has objects (with string keys), arrays, strings, numbers, booleans and null, and nothing else. When you `json.dumps` Python data and `json.loads` it back, you do not always get the same data:

| Python value | After `dumps` and `loads` | Note |
| --- | --- | --- |
| `tuple` | `list` | JSON has no tuples |
| `{1: "a"}` | `{"1": "a"}` | object keys are always strings, so `1` and `"1"` collide |
| `set`, `frozenset` | `TypeError` | convert to a sorted list first, for example with `default=sorted` |
| `float("nan")`, `inf` | `NaN`, `Infinity` | not valid JSON; `allow_nan=False` raises `ValueError` |
| `Decimal`, `datetime`, `bytes`, `MappingProxyType` | `TypeError` | convert them yourself or pass `default=` |

```python
import json

original = {"tags": ("a", "b"), "scores": {1: 0.5, 2: 0.75}}
restored = json.loads(json.dumps(original))
print(restored)
print("round trip equal:", restored == original)

try:
    json.dumps({"tags": {"a", "b"}})
except TypeError as exc:
    print("set:", exc)
print(json.dumps({"tags": {"b", "a"}}, default=sorted))

clash = json.dumps({1: "from int", "1": "from str"})   # two different keys, one JSON key
print(clash)
print(json.loads(clash))
```

```output
{'tags': ['a', 'b'], 'scores': {'1': 0.5, '2': 0.75}}
round trip equal: False
set: Object of type set is not JSON serializable
{"tags": ["a", "b"]}
{"1": "from int", "1": "from str"}
{'1': 'from str'}
```

JSON also gives you **canonical keys**. With `sort_keys=True` and fixed separators, two dicts with equal content produce the same text whatever their key order, and a hash of that text is a short, stable cache key:

```python
import hashlib
import json


def request_key(request):
    text = json.dumps(request, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


a = {"model": "demo-1", "params": {"temperature": 0, "stop": ["\n"]}}
b = {"params": {"stop": ["\n"], "temperature": 0}, "model": "demo-1"}
print("same key for the same content:", request_key(a) == request_key(b))
```

```output
same key for the same content: True
```

> [!WARNING]
> `json.loads(json.dumps(x))` is not a way to deep-copy data: it changes types (tuples, keys) and fails on sets and custom objects. `NaN` and `Infinity` are accepted by Python but are not valid JSON, so other parsers reject them. Integers above 2**53 are exact in Python but lose precision in JavaScript.

> [!TIP]
> Use `default=` to serialize custom types in one deterministic place, `sort_keys=True` whenever the text is hashed or compared, and an explicit `encoding="utf-8"` when you write JSON to a file.

> [!IMPORTANT]
> Interview note: a JSON round trip turns tuples into lists and integer keys into strings. Know it before someone asks why `restored != original`.

## 13. Production-grade practices (Production)

The earlier chapters taught what the containers are. This chapter is a short, opinionated list of habits that keep data-structure code correct and affordable in a service that runs for months, and each habit starts with a rule you can apply in a code review.

### Determinism: do not let set order or hash values reach an output

**Rule:** anything that leaves the process (a file, a log line, a prompt, a cache key, a test snapshot) must not depend on the iteration order of a set or on a `hash()` value.

A program is **deterministic** when the same input always gives the same output. Tests, caches, diffs and reproducible experiments all depend on it. A set has no defined order, and Python randomizes the hash of `str` and `bytes` objects in every new process, so the order of a set of strings changes from run to run. Dicts keep insertion order, so they are deterministic as long as you insert in a deterministic order: do not fill a dict by iterating a set or by collecting results in the order in which threads finish. The environment variable `PYTHONHASHSEED` controls the string hash seed, which lets this demo start three separate Python processes with three different seeds:

```python
import os
import subprocess
import sys

CODE = (
    "words = ['alpha', 'beta', 'gamma', 'delta', 'epsilon', 'zeta', 'eta', 'theta']\n"
    "print(list(set(words)))\n"
    "print(sorted(set(words)))\n"
)


def run_with_seed(seed):
    env = dict(os.environ, PYTHONHASHSEED=seed)
    result = subprocess.run([sys.executable, "-c", CODE], env=env,
                            capture_output=True, text=True, check=True)
    return result.stdout.splitlines()                # [unsorted line, sorted line]


runs = [run_with_seed(seed) for seed in ("1", "2", "3")]
print("set order differs between runs:", len({unsorted for unsorted, _ in runs}) > 1)
print("sorted order is identical:", len({ordered for _, ordered in runs}) == 1)
```

```output
set order differs between runs: True
sorted order is identical: True
```

The fix is to sort at the boundary: `sorted(tags)` before you join, write or hash. For identifiers that must survive the process (database keys, file names, cache keys on disk, shard numbers) never use `hash()`; use `hashlib` on a canonical text, as in the JSON section of [chapter 12](#12-immutability-and-safe-sharing-intermediate-to-advanced).

> [!CAUTION]
> Do not switch hash randomization off in production (for example with `PYTHONHASHSEED=0`) to get stable set order. The random seed protects against hash-flooding: an attacker who can choose dict keys, such as query-parameter names, and knows the hash function can force many collisions and turn O(1) inserts into O(n), which slows a server to a crawl. Fix the seed only to reproduce a bug on your own machine, and fix the code that depended on the order.

> [!TIP]
> In tests, compare sets with sets (`assert result == {...}`) or sort before comparing lists. When two runs of a pipeline produce different files, the first suspect is an unsorted set or a dict that was built from one.

> [!IMPORTANT]
> Interview note: "Why does the order of a set of strings change between runs, and why does that not happen for a dict?" Sets are hash-ordered and string hashes are salted per process; dicts keep insertion order (guaranteed since 3.7).

### Memory: generators, array, `__slots__` and tracemalloc

**Rule:** measure memory, do not guess it, and do not build a list you only loop over once.

Python objects carry overhead: on a 64-bit CPython a float is a separate 24-byte object, plus an 8-byte pointer in the list that holds it. `sys.getsizeof(x)` reports only the object itself (a shallow size), so it misses everything the object points to. `tracemalloc` is the standard-library tool that records what Python really allocates, including the **peak**, the highest memory use while a piece of code ran. Three levers reduce memory: a generator instead of a list, `array` for plain numbers, and `__slots__` for many small objects.

```python
import tracemalloc


def peak_bytes(function):
    tracemalloc.start()
    function()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


def sum_with_list():
    return sum([n * n for n in range(200_000)])      # builds a list of 200,000 ints first


def sum_with_generator():
    return sum(n * n for n in range(200_000))        # produces one value at a time


print("list peak above 1 MB:", peak_bytes(sum_with_list) > 1_000_000)
print("generator peak below 10 KB:", peak_bytes(sum_with_generator) < 10_000)
```

```output
list peak above 1 MB: True
generator peak below 10 KB: True
```

An embedding is a vector of floats. Stored as a Python list it costs several times more memory than a typed `array`. For many small objects (rows, messages, tokens), `__slots__` removes the per-instance dictionary and typically saves memory; tutorial 13 explains how. The `array` comparison:

```python
import sys
from array import array

dimensions = 768
as_list = [i / dimensions for i in range(dimensions)]
as_array = array("f", as_list)                       # 4-byte floats stored back to back
list_bytes = sys.getsizeof(as_list) + sum(sys.getsizeof(x) for x in as_list)
print("list is at least 5x larger than array('f'):", list_bytes > 5 * sys.getsizeof(as_array))
```

```output
list is at least 5x larger than array('f'): True
```

> [!WARNING]
> `sys.getsizeof` on a list counts the pointers but not the objects they point to, so for a list of floats it understates the real size several times over. `__slots__` forbids adding new attributes to an instance, and a generator can be read only once and has no `len()`. `tracemalloc` slows the program down: switch it on to investigate, not permanently.

> [!TIP]
> To find the line that allocates the most, call `tracemalloc.take_snapshot()` and read `snapshot.statistics("lineno")`; compare two snapshots with `compare_to` to find a leak. For large numeric data use `array` or a numerical library such as NumPy. Tutorial 13 explains `__slots__` and the object layout in depth.

> [!IMPORTANT]
> Interview note (M2): "Why does a list of a million floats use so much more memory than an `array('d')`?" Every float is a separate object, and the list stores a pointer to each.

### Streaming large data in chunks

**Rule:** process data piece by piece and keep running aggregates, not the raw data.

**Streaming** means reading, processing and discarding data in small pieces, so memory stays flat however large the input is. A file object is an iterator over lines. A generator function can `yield` one parsed record at a time. `itertools.batched` (3.12+) groups any iterable into tuples of at most `n` items, for example to send records to a model in batches. Everything is lazy: nothing is read until the loop asks for it, which the counter in this example proves.

```python
import json
import tempfile
from collections import Counter
from itertools import batched
from pathlib import Path


def read_jsonl(path, progress):
    with open(path, encoding="utf-8") as file:
        for line in file:                            # one line at a time, never the whole file
            progress["lines_read"] += 1
            yield json.loads(line)


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "docs.jsonl"
    rows = [{"id": i, "label": "spam" if i % 3 == 0 else "ham"} for i in range(10)]
    path.write_text("\n".join(json.dumps(row) for row in rows), encoding="utf-8")

    progress = {"lines_read": 0}
    counts = Counter()                               # the running aggregate: a few bytes per label
    for batch in batched(read_jsonl(path, progress), 4):
        counts.update(row["label"] for row in batch)
        print("batch of", len(batch), "| lines read so far:", progress["lines_read"])

print(dict(counts))
```

```output
batch of 4 | lines read so far: 4
batch of 4 | lines read so far: 8
batch of 2 | lines read so far: 10
{'spam': 4, 'ham': 6}
```

For binary files the same idea reads fixed-size chunks: `iter(lambda: file.read(65536), b"")` calls `read` until it returns an empty bytes object.

> [!WARNING]
> `list(generator)`, `file.read()` and `file.readlines()` undo the streaming, and so does a set of every distinct id when there are hundreds of millions of ids (memory grows with the number of distinct values, not with the number of lines). A generator can be consumed only once, and the last batch can be shorter than the others.

> [!IMPORTANT]
> Interview note: "How would you process a 50 GB file?" Stream it line by line or chunk by chunk, keep aggregates in `Counter`, sets or heaps whose size is bounded, and say what the memory complexity is.

### Defensive programming: no mutable defaults, bounded containers

**Rule:** never use a mutable default argument, and give every container that grows with traffic an upper bound.

A default argument is evaluated **once**, when the function is defined, so a mutable default is shared by every call that omits it:

```python
def add_message(message, history=[]):                # BUG: one list for all callers
    history.append(message)
    return history


print(add_message("from Ana"))
print(add_message("from Ben"))                       # Ben sees Ana's message
```

```output
['from Ana']
['from Ana', 'from Ben']
```

The fix is `history=None` followed by `history = [] if history is None else history` inside the function. Copying data at the boundaries was the subject of [chapter 12](#12-immutability-and-safe-sharing-intermediate-to-advanced).

The second habit is a bound for everything that can grow. A cache, a chat history or a job queue that has no limit is a memory leak waiting for enough traffic:

```python
import queue
from collections import deque
from functools import lru_cache


@lru_cache(maxsize=None)
def embed_unbounded(text):
    return [float(len(text))]


@lru_cache(maxsize=128)
def embed_bounded(text):
    return [float(len(text))]


for i in range(10_000):                              # 10,000 different user inputs
    embed_unbounded(f"document {i}")
    embed_bounded(f"document {i}")
print("unbounded cache entries:", embed_unbounded.cache_info().currsize)
print("bounded cache entries:", embed_bounded.cache_info().currsize)

history = deque(maxlen=3)                            # keeps only the 3 newest messages
for message in ("m1", "m2", "m3", "m4", "m5"):
    history.append(message)
print("chat history:", list(history))

jobs = queue.Queue(maxsize=2)                        # a full queue pushes back on producers
jobs.put("job-1")
jobs.put("job-2")
try:
    jobs.put_nowait("job-3")
except queue.Full:
    print("queue full: the producer must wait or drop the job")
```

```output
unbounded cache entries: 10000
bounded cache entries: 128
chat history: ['m3', 'm4', 'm5']
queue full: the producer must wait or drop the job
```

> [!CAUTION]
> Containers filled from untrusted input (request fields, uploaded files, lists in a JSON body) need an explicit size limit, checked before you build the container. Otherwise one request can use all the memory of the process.

> [!TIP]
> Make containers observable: log `len(cache)` and the hit rate (`cache_info()`) periodically and alert when a size keeps growing. A bound you cannot see is a bound you cannot tune.

> [!IMPORTANT]
> Interview note: "Why is `def f(x, items=[])` a bug?" The default is created once at definition time and shared between calls. Use `None` as the default and create the list inside.

### Complexity budgeting

**Rule:** estimate the number of operations before you write a loop, and count operations before you time them.

A **complexity budget** is a deliberate estimate: how large can N get, how many basic operations will the code perform, and is that affordable? Counting is deterministic and timing is not, so count first and measure second. For a million items, an `O(n^2)` algorithm performs about a trillion basic steps and an `O(n log n)` one about twenty million; that gap decides whether a job takes seconds or days.

A realistic case is joining orders to users. The nested loop checks every user for every order; a dict index built once makes each lookup O(1). The program counts the comparisons instead of timing them:

```python
users = [{"id": i, "name": f"user-{i}"} for i in range(2_000)]
orders = [{"order": j, "user_id": j} for j in range(2_000)]

comparisons = 0
nested = []
for order in orders:                                  # for each order, scan the users
    for user in users:
        comparisons += 1
        if user["id"] == order["user_id"]:
            nested.append((order["order"], user["name"]))
            break

by_id = {user["id"]: user for user in users}          # build an index once ...
indexed = [(order["order"], by_id[order["user_id"]]["name"]) for order in orders]   # ... then look up

print("same result:", nested == indexed)
print("nested loops:", f"{comparisons:,}", "comparisons")
print("index:", f"{len(users) + len(orders):,}", "operations")
```

```output
same result: True
nested loops: 2,001,000 comparisons
index: 4,000 operations
```

> [!WARNING]
> Budget memory as well as time: N items times the bytes per item. And do not optimize loops that run a few hundred times; first make the code correct, then find the real bottleneck with a profiler (tutorial 11).

> [!IMPORTANT]
> Interview note (M2): state the complexity of your first solution before you are asked, then say which structure removes the dominant term (a dict or set for lookups, a heap for "top k", a deque for queues).

### Choosing a structure in code review

**Rule:** when a diff contains a loop over data, ask what the structure costs, who may change it, and what bounds it.

| You see in a diff | Why it hurts | Prefer |
| --- | --- | --- |
| `if x in some_list` inside a loop | O(n) scan per check, O(n * m) overall | A `set` or `dict` built once outside the loop |
| `items.pop(0)` or `items.insert(0, x)` in a loop | Shifts every element each time | `collections.deque` |
| `result = result + [x]` in a loop | Copies the whole list each time | `result.append(x)` |
| Sorting inside a loop to get the smallest or largest | O(n log n) per iteration | `min`, `max` or `heapq` |
| A list of pairs searched by key | O(n) per lookup | A dict keyed by that field |
| `d.get(k, [])` followed by an append that is never stored | The new list is lost | `defaultdict(list)` or `setdefault` |
| A method that returns its internal list or dict | Callers can corrupt the state | A tuple, a copy or `MappingProxyType` |
| Output built by iterating a set | Order changes between runs | `sorted(...)` |
| A cache or queue with no bound | Memory grows with traffic | `maxsize`, `deque(maxlen=...)`, `Queue(maxsize=...)` |
| `file.readlines()` on input of unknown size | The whole file is in memory | Iterate the file |

Four questions to ask about any container in a diff: What is N, now and in a year? Who owns this object, and who may change it? Does the order of the output matter to anyone? What bounds its size? The join example in the previous section is the first row of the table in action: the index replaces a scan inside a loop.

> [!WARNING]
> Review comments about performance need evidence. Ask for the size of N or a measurement before you ask for a rewrite: for a handful of items the simplest structure is usually fast enough.

> [!TIP]
> Linters such as Ruff have a group of performance rules that catch some of these smells. Keep the checklist for the cases a tool cannot judge: ownership, ordering and bounds.

> [!IMPORTANT]
> Interview note: "Review this function" questions reward naming the structure and its cost: membership in a list, repeated `pop(0)`, an unbounded cache, a returned internal list.

### Testing data-structure code

**Rule:** test the edges on purpose, test properties that must always hold, and test that the input is not modified.

Data-structure code fails at the edges: empty input, one item, duplicates, the exact capacity, `None` values. Beyond examples, three techniques give a lot of coverage for little code. **Edge cases** are written down one by one. **Invariants** are properties that must hold for every input, such as "the chunks joined together give back the input". A **reference model** is a slower, obviously correct implementation that you compare against on random inputs (the LRU tests in chapter 11 did this). Seed the random generator, so a failure is reproducible, and check that the function did not modify its argument. In a real project the same checks live in pytest tests (tutorial 11); plain `assert` is enough to show the ideas:

```python
import copy
import random


def chunked(items, size):
    """Split a list into consecutive chunks of at most `size` items."""
    if size < 1:
        raise ValueError("size must be at least 1")
    return [items[i:i + size] for i in range(0, len(items), size)]


assert chunked([], 3) == []                          # edge cases, written down on purpose
assert chunked([1], 3) == [[1]]
assert chunked([1, 2, 3], 3) == [[1, 2, 3]]
assert chunked([1, 2, 3, 4], 3) == [[1, 2, 3], [4]]
try:
    chunked([1], 0)
except ValueError:
    pass
else:
    raise AssertionError("size 0 was accepted")

rng = random.Random(0)                               # seeded: a failure can be reproduced
for _ in range(1_000):
    items = [rng.randrange(100) for _ in range(rng.randrange(30))]
    size = rng.randrange(1, 10)
    before = copy.deepcopy(items)
    chunks = chunked(items, size)
    assert items == before, "the input was modified"
    assert [x for chunk in chunks for x in chunk] == items, "items lost, added or reordered"
    assert all(1 <= len(chunk) <= size for chunk in chunks), "bad chunk size"
    assert all(len(chunk) == size for chunk in chunks[:-1]), "only the last chunk may be short"
print("edge cases and 1,000 random invariants passed")
```

```output
edge cases and 1,000 random invariants passed
```

> [!WARNING]
> Tests that iterate a set or compare lists built from sets are flaky by construction (see the determinism section). Tests that only check the happy path miss the bugs that matter, and tests that assert on timing fail on a busy machine; compare operation counts or use a generous ratio.

> [!TIP]
> When a randomized test fails, print the seed and the smallest input that fails. Libraries such as Hypothesis generate inputs and shrink failures automatically (tutorial 11).

> [!IMPORTANT]
> Interview note: "How do you test an LRU cache, or any function on lists?" Edge cases, invariants, a reference model on seeded random input, and a check that the arguments were not modified.

## 14. AI engineer's lens

AI engineering code is mostly data plumbing around a model: counting tokens, filtering and deduplicating training rows, trimming a conversation to fit the model, ranking candidates, caching expensive calls, sending work in batches and merging configuration. Each section below applies a structure from chapters 1 to 13 to one of these jobs. Every example uses only the standard library and fake models or clients, so it runs offline and prints the same output every time. A **token** is a small piece of text, often a word or part of a word, that a language model reads and writes, and a model can handle only a limited number of tokens per request.

### Token counts and a vocabulary with Counter

A language model never sees text, only integer **token ids**. The **vocabulary** is the table that maps each known token to its id. You build one by counting how often each token occurs in a **corpus** (the collection of training texts) and keeping the frequent ones, which is exactly what a [`Counter`](#counter-counting-hashable-items) does. Two special entries are usual: `<pad>`, filler that makes short sequences equally long, and `<unk>`, the stand-in for any token that is not in the vocabulary.

```python
from collections import Counter

corpus = ["the cat sat on the mat", "the dog sat on the log", "a cat and a dog"]
counts = Counter(token for line in corpus for token in line.split())
print(counts.most_common(3), "| total tokens:", counts.total())

MIN_FREQ = 2
# Sorting by (-count, token) fixes the order of equal counts, so every token keeps its id
kept = sorted((t for t, n in counts.items() if n >= MIN_FREQ), key=lambda t: (-counts[t], t))
vocab = {token: i for i, token in enumerate(["<pad>", "<unk>", *kept])}
print(vocab)


def encode(text):
    return [vocab.get(token, vocab["<unk>"]) for token in text.split()]


ids = encode("the bird sat on the mat")
print(ids, "| unknown rate:", round(ids.count(vocab["<unk>"]) / len(ids), 2))
```

```output
[('the', 4), ('cat', 2), ('sat', 2)] | total tokens: 17
{'<pad>': 0, '<unk>': 1, 'the': 2, 'a': 3, 'cat': 4, 'dog': 5, 'on': 6, 'sat': 7}
[2, 1, 7, 6, 2, 1] | unknown rate: 0.33
```

> [!WARNING]
> `most_common()` lists equal counts in first-seen order, so the order depends on the order of the corpus. If token ids come from that order, the same data in another order gives another vocabulary, and a saved model would read every id wrongly. Sorting by `(-count, token)` removes the dependency. A vocabulary is part of the model: save it with the model and never rebuild it silently.

> [!TIP]
> To count a corpus that does not fit in memory, give each file its own `Counter` and add them with `+` or `update` ([streaming in chunks](#streaming-large-data-in-chunks)). Production tokenizers split words into smaller pieces, so they rarely meet an unknown token, but their vocabularies are built from counts too.

> [!IMPORTANT]
> Interview note (M4): counting is a `Counter` job. Know `most_common(k)`, the first-seen order of ties, that `update` adds, and that a missing item reads as 0.

### An inverted index with defaultdict(set)

Training data is filtered by attributes such as language, label and source. An **inverted index** maps each attribute value to the set of row ids that have it, the reverse of the usual "row, then its attributes" direction. A question like "English rows labelled toxic but not synthetic" then becomes [set operations](#set-operations-union-intersection-difference-and-more) on a few small sets, with no scan of the whole dataset. [`defaultdict(set)`](#defaultdict-grouping-and-counting-without-keyerror-checks) creates the empty set the first time an attribute appears.

```python
from collections import defaultdict

rows = {
    1: ["lang:en", "label:toxic", "source:forum"],
    2: ["lang:en", "label:safe", "source:forum"],
    3: ["lang:de", "label:toxic", "source:synthetic"],
    4: ["lang:en", "label:toxic", "source:synthetic"],
    5: ["lang:en", "label:safe", "source:synthetic"],
}
index = defaultdict(set)                      # attribute -> ids of the rows that have it
for row_id, attributes in rows.items():
    for attribute in attributes:
        index[attribute].add(row_id)


def select(include, exclude=()):
    """Ids of the rows that have ALL `include` attributes and NONE of the `exclude` ones."""
    ids = set.intersection(*(index.get(a, set()) for a in include))
    for attribute in exclude:
        ids = ids - index.get(attribute, set())
    return sorted(ids)


print(select(["lang:en", "label:toxic"]))
print(select(["lang:en", "label:toxic"], exclude=["source:synthetic"]))
print(select(["lang:fr"]), sorted(index["lang:en"] | index["lang:de"]))    # unknown value; OR
try:
    select([])                                # nothing to intersect
except TypeError as exc:
    print("select([]) raises", type(exc).__name__)
```

```output
[1, 4]
[1]
[] [1, 2, 3, 4, 5]
select([]) raises TypeError
```

> [!WARNING]
> Reading `index["lang:fr"]` on a `defaultdict` creates an empty entry, so queries use `index.get(key, set())`. `set.intersection()` without arguments raises `TypeError`, so decide what "no filters" means (usually all rows) and handle it before the call.

> [!TIP]
> Narrowing candidates with set operations first and scoring only the survivors is the standard way to combine metadata filters with ranking. [Chapter 15](#15-capstone-project) stores term counts instead of bare sets and uses the same structure for text search.

> [!IMPORTANT]
> Interview note (M2): `a & b` costs O(min(len(a), len(b))) on average, so intersecting small id sets is cheap, while the same job on two lists would need nested loops.

### Chat history that fits a context window

A model has a **context window**: the maximum number of tokens it can read per request, prompt and reply together. A chat application resends the conversation on every turn, so the oldest messages must go when it grows too long. A [`deque`](#deque-fast-ends-bounded-history-and-rotation) with `maxlen` looks perfect for this, and it has a trap:

```python
from collections import deque

history = deque(maxlen=3)                     # keep the last 3 messages
for message in ["system: be brief", "user: hi", "assistant: hello", "user: what is a deque?"]:
    history.append(message)
print(list(history))
```

```output
['user: hi', 'assistant: hello', 'user: what is a deque?']
```

The system prompt, the instruction that defines how the assistant behaves, was the oldest message, so it was the first to go. Counting messages is also a poor limit, because one message can have 5 tokens and another 500. The fix is to keep the system prompt apart and drop the oldest messages until the rest fits a **token budget**. A running total avoids recounting the whole history on every call.

```python
from collections import deque


def count_tokens(text):
    return len(text.split())                  # rough stand-in: real code uses the model's tokenizer


class ChatHistory:
    """The system prompt is always kept; the oldest messages are dropped until the rest fits."""

    def __init__(self, system_prompt, max_tokens):
        self.system = system_prompt
        self.budget = max_tokens - count_tokens(system_prompt)
        self.messages = deque()               # (role, text) pairs, oldest first
        self.used = 0                         # running token total

    def add(self, role, text):
        self.messages.append((role, text))
        self.used += count_tokens(text)
        while self.used > self.budget:        # over budget: drop from the old end
            _, oldest = self.messages.popleft()
            self.used -= count_tokens(oldest)

    def window(self):
        return [("system", self.system), *self.messages]


chat = ChatHistory("You are a helpful assistant", max_tokens=16)
chat.add("user", "What is a deque")
chat.add("assistant", "A double ended queue")
chat.add("user", "Show me an example please")
for role, text in chat.window():
    print(f"{role}: {text}")
```

```output
system: You are a helpful assistant
assistant: A double ended queue
user: Show me an example please
```

> [!WARNING]
> Words are not tokens: a real tokenizer usually produces more tokens than there are words, and every message adds a few formatting tokens, so use the model's own tokenizer and leave headroom. A single message larger than the whole budget is dropped as well (the loop empties the deque), so decide whether to truncate it or raise an error.

> [!IMPORTANT]
> Interview note (M4): `deque(maxlen=n)` is the standard "last n items" structure and `popleft()` is O(1), while `list.pop(0)` is O(n) ([why](#why-listpop0-is-slow-and-the-alternative)).

### Top-k tokens from logits with heapq

For every next token a model produces one raw score per vocabulary entry, called a **logit**. **Softmax** turns the logits into **probabilities** that add up to 1. **Top-k sampling** keeps only the k most probable tokens and draws one at random, weighted by probability, which avoids absurd low-probability words. Picking the k largest of tens of thousands of scores is a top-k problem, and [`heapq.nlargest`](#heaps-and-heapq-always-the-smallest-first) solves it in O(n log k) without sorting everything.

```python
import heapq
import math
import random


def softmax(logits):
    peak = max(logits)                        # subtracting the maximum keeps exp() from overflowing
    exps = [math.exp(x - peak) for x in logits]
    total = sum(exps)
    return [e / total for e in exps]


vocab = ["the", "cat", "sat", "mat", "dog", "ran"]
probs = softmax([2.0, 1.0, 0.1, 3.0, 0.5, 2.5])
top3 = heapq.nlargest(3, range(len(vocab)), key=probs.__getitem__)    # ids of the 3 largest probabilities
print([(vocab[i], round(probs[i], 3)) for i in top3])

rng = random.Random(0)                        # seeded: the same draws on every run
draws = rng.choices(top3, weights=[probs[i] for i in top3], k=5)
print([vocab[i] for i in draws])
print([round(p, 3) for p in softmax([1000.0, 999.0])])    # huge logits still work
```

```output
[('mat', 0.445), ('ran', 0.27), ('the', 0.164)]
['the', 'ran', 'mat', 'mat', 'ran']
[0.731, 0.269]
```

> [!WARNING]
> Without the subtraction, `math.exp(1000)` raises `OverflowError`. Subtracting the maximum does not change the probabilities, because the same factor cancels in every fraction. Equal scores come back in input order (the documentation defines `nlargest` as `sorted(..., reverse=True)[:n]`), so ties are deterministic. `random.choices` accepts weights that do not sum to 1.

> [!TIP]
> For k close to the vocabulary size, `sorted(...)[:k]` is faster, and for k = 1 `max` is. Array libraries provide a vectorized top-k for real models; this version is for plain Python lists, such as post-processing a few hundred candidates.

> [!IMPORTANT]
> Interview note: "the k largest of n items" means a min-heap of size k, O(n log k) time and O(k) memory ([chapter 10](#10-heaps-bisect-and-queues-intermediate-to-advanced)).

### Deduplicating dataset rows with a hash set

Duplicate rows waste compute and can leak evaluation data into training. Exact copies are easy to find. Copies that differ only in case, spacing or punctuation need a **normalization** step first. The loop is the seen-set from [Removing duplicates while keeping order](#removing-duplicates-while-keeping-order), applied to a **fingerprint**: a fixed-size value computed from the normalized text. A fingerprint from `hashlib` is the same in every run and on every machine, and it stays small however long the text is. The rows below are in JSONL (JSON Lines) format: one JSON object per line.

```python
import hashlib
import json
import re

JSONL = """\
{"id": 1, "text": "How do I reset my password?"}
{"id": 2, "text": "how do i   reset my password"}
{"id": 3, "text": "What is a dict?"}
{"id": 4, "text": "HOW DO I RESET MY PASSWORD!!!"}
{"id": 5, "text": "What is a set?"}
"""


def fingerprint(text):
    normalized = re.sub(r"\W+", " ", text.casefold()).strip()    # case, spacing and punctuation vanish
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


seen = set()
kept, dropped = [], []
for line in JSONL.splitlines():
    row = json.loads(line)
    fp = fingerprint(row["text"])
    if fp in seen:
        dropped.append(row["id"])
    else:
        seen.add(fp)
        kept.append(row["id"])
print("kept:", kept, "| dropped:", dropped)
```

```output
kept: [1, 3, 5] | dropped: [2, 4]
```

> [!WARNING]
> Never store `hash(text)` as a fingerprint: Python salts string hashes differently in every process ([determinism](#determinism-do-not-let-set-order-or-hash-values-reach-an-output)). Normalization is a policy: lowercasing merges "Python" and "python", which suits questions and damages code. This finds exact duplicates after normalization only. Near-duplicates need fuzzier techniques such as MinHash or embedding similarity (section 10-algorithms-and-problem-solving).

> [!IMPORTANT]
> Interview note (E2): "remove duplicates while keeping the first occurrence" is a seen-set loop in O(n). The set must hold hashable values, which is why fingerprints are strings.

### Caching embeddings with an LRU cache

An **embedding** is a list of floats that represents the meaning of a text: texts with similar meaning get similar lists. Embedding calls cost money and time, and the same text is requested again and again (a popular query, a document chunk that appears twice). A cache that keeps the most recently used results saves those calls. [Chapter 11](#11-lru-cache-from-scratch-advanced) builds an LRU cache by hand; for a pure function [`functools.lru_cache`](#comparing-with-functoolslru_cache) is enough. The fake API below counts its calls so you can see what the cache saves.

```python
import functools
import hashlib


class FakeEmbeddingAPI:
    """Stands in for a paid network call: a deterministic 4-number vector per (model, text)."""

    def __init__(self):
        self.calls = 0

    def embed(self, model, text):
        self.calls += 1
        digest = hashlib.sha256(f"{model}:{text}".encode("utf-8")).digest()
        return [round(b / 255, 3) for b in digest[:4]]


api = FakeEmbeddingAPI()


@functools.lru_cache(maxsize=2)               # the key is (model, text): vectors of two models never mix
def embed(model, text):
    return tuple(api.embed(model, text))      # a tuple: callers cannot change the cached vector


for text in ["red apple", "green pear", "red apple", "blue plum", "red apple", "green pear"]:
    embed("small-v1", text)
print("api calls:", api.calls)
print(embed.cache_info())
```

```output
api calls: 4
CacheInfo(hits=2, misses=4, maxsize=2, currsize=2)
```

The cache returns the stored object itself, not a copy. If it stored a list, one caller who changes its list would change what every later caller receives:

```python
import functools


@functools.lru_cache(maxsize=None)
def embed_as_list(text):
    return [0.5, 0.5]                         # one list object shared by every caller


vector = embed_as_list("hello")
vector[0] = 99.0                              # a caller normalizes "its" vector in place
print(embed_as_list("hello"))                 # the cache now holds the damaged vector
```

```output
[99.0, 0.5]
```

> [!WARNING]
> Return immutable values from a cache (a tuple, see [chapter 12](#12-immutability-and-safe-sharing-intermediate-to-advanced)) or copy on the way out. The key is the exact argument, so `"Red apple"` and `"red apple"` are two entries unless you normalize first. On a method, `lru_cache` keeps `self` alive (see [chapter 11](#comparing-with-functoolslru_cache)), so put it on a module-level function.

> [!TIP]
> Track the hit rate, `hits / (hits + misses)`, from `cache_info()`. Size the cache by memory as well as by entries: a vector of a thousand Python floats is far larger than its 8 KB of raw numbers ([Memory](#memory-generators-array-__slots__-and-tracemalloc)).

> [!IMPORTANT]
> Interview note (H3): name `functools.lru_cache` first, then say what it cannot do (invalidate one key, expire entries) and why you would write a class.

### Sending work in batches with itertools.batched

A provider accepts only a limited number of texts per request, and one request for 100 texts has far less overhead than 100 requests. **Batching** groups the items. [3.12+] `itertools.batched(iterable, n)` yields tuples of up to `n` items and reads its input lazily, so it also works on a file or a generator ([chunks](#streaming-large-data-in-chunks) use the same idea).

```python
from itertools import batched


class FakeEmbeddingAPI:
    """Stands in for a provider that accepts at most `max_batch` texts per request."""

    def __init__(self, max_batch):
        self.max_batch = max_batch
        self.requests = 0

    def embed(self, texts):
        if len(texts) > self.max_batch:
            raise ValueError(f"batch too large: {len(texts)} > {self.max_batch}")
        self.requests += 1
        return [[float(len(t)), float(len(t.split()))] for t in texts]    # 2-number fake vectors


texts = [f"document number {i}" for i in range(10)]
api = FakeEmbeddingAPI(max_batch=4)
vectors = []
for batch in batched(texts, 4):               # tuples of 4 texts; the last one is shorter
    vectors.extend(api.embed(list(batch)))    # this API wants a list
print(len(vectors), "vectors,", api.requests, "requests, batch sizes", [len(b) for b in batched(texts, 4)])
```

```output
10 vectors, 3 requests, batch sizes [4, 4, 2]
```

> [!WARNING]
> `batched` yields tuples, raises `ValueError` for `n < 1` and may end with a short batch. A generator can be read once: `batched(texts, 4)` is consumed by the first loop, so the example calls it again for the sizes. [3.13+] `strict=True` raises `ValueError` if the last batch is short; on 3.12 compare `len(batch)` with `n` yourself.

> [!TIP]
> Keep the batch index next to each result so that results go back in input order, and retry a failed batch on its own instead of restarting the whole job. Real limits are often counted in tokens, not texts: then fill each batch until the next text would exceed the budget, with a running total like `used` in `ChatHistory` above.

### Merging layered configuration dicts

A training or inference job takes its settings from layers: built-in defaults, a config file, command-line flags and environment variables, where later layers win. The `|` operator and `{**a, **b}` ([Merging dictionaries](#merging-dictionaries)) merge only the top level: an override of one nested value replaces the whole nested dict. A **deep merge** goes down into nested dicts and replaces only the values that the later layer sets.

```python
import copy


def _merge(base, override):
    merged = dict(base)                       # a new dict: the inputs are never modified
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge(merged[key], value)      # both sides are dicts: merge them
        else:
            merged[key] = value                           # anything else: the later layer wins
    return merged


def deep_merge(*layers):
    result = {}
    for layer in layers:
        result = _merge(result, layer)
    return copy.deepcopy(result)              # one copy at the end: the result shares nothing with the layers


defaults = {"model": {"name": "small", "temperature": 0.7, "max_tokens": 256}, "stop": ["\n\n"], "retries": 3}
file_cfg = {"model": {"temperature": 0.2}, "stop": ["END"]}
env_cfg = {"model": {"name": "large"}, "retries": 5}

print({**defaults, **file_cfg}["model"])      # shallow merge: max_tokens and name are lost
config = deep_merge(defaults, file_cfg, env_cfg)
print(config)
config["stop"].append("STOP")
print(defaults["stop"])                       # untouched: the result is independent
```

```output
{'temperature': 0.2}
{'model': {'name': 'large', 'temperature': 0.2, 'max_tokens': 256}, 'stop': ['END'], 'retries': 5}
['\n\n']
```

> [!WARNING]
> Decide the rules and test them: here lists are replaced, not concatenated (`stop` becomes `["END"]`), and `None` is an ordinary value that overwrites. Without the final `deepcopy`, the result would share nested lists with the layers, and changing the result would silently change the defaults ([Shallow copies](#shallow-copies-new-container-same-items)).

> [!TIP]
> Validate the merged config once at startup (types, ranges, unknown keys) and then treat it as read-only, for example with `types.MappingProxyType` ([chapter 12](#12-immutability-and-safe-sharing-intermediate-to-advanced)).

> [!IMPORTANT]
> Interview note (E4): `a | b` and `{**a, **b}` are shallow, and the right-hand side wins on conflicts. For nested data, write the recursion and say what happens to lists.

## 15. Capstone project

You will build `minisearch`, a small in-memory search engine: you add documents, ask a question in plain words and get the best-matching documents back. This is the **retrieval** step of many AI applications, which finds the passages to put into a prompt before the model answers. The program reuses the structures of this section:

| Part of the program | Structure | Chapter |
| --- | --- | --- |
| Stop words (words the search ignores) | `frozenset` | [4](#4-sets-and-frozensets-beginner-to-intermediate) |
| Term counts per document | `Counter` | [8](#8-the-collections-module-intermediate) |
| Inverted index: term to `{document id: count}` | dict of dicts, `defaultdict` | [5](#5-dictionaries-beginner-to-advanced), [8](#8-the-collections-module-intermediate) |
| The best k documents, equal scores in a fixed order | `heapq.nsmallest` with a key | [10](#10-heaps-bisect-and-queues-intermediate-to-advanced) |
| Cache of recent queries | `OrderedDict` LRU | [11](#11-lru-cache-from-scratch-advanced) |
| Answers that callers cannot change | tuples | [12](#12-immutability-and-safe-sharing-intermediate-to-advanced) |
| Tests | `assert` | [13](#13-production-grade-practices-production) |

Requirements: `add(doc_id, text)` indexes a document; `search(query, k)` returns at most `k` pairs `(doc_id, score)`, best first, with equal scores ordered by document id; repeated queries come from an LRU cache, and adding a document invalidates the cache.

### Step 1: tokenize and build the inverted index

A **tokenizer** cuts text into the units that are indexed. Ours lowercases the text, keeps letters and digits and drops **stop words**, very common words such as "the" that say nothing about a topic. The **inverted index** ([as in the AI-lens section](#an-inverted-index-with-defaultdictset)) maps each term to the documents that contain it, and here it also stores how often: `postings[term][doc_id] = count`. We keep each document's length too, because a term matters more in a short document.

```python
import re
from collections import Counter, defaultdict

STOP_WORDS = frozenset({"a", "an", "and", "is", "the", "to", "so", "in", "of", "when"})


def tokenize(text):
    """Lowercase words without stop words: 'The Cat!' -> ['cat']."""
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP_WORDS]


def build_index(docs):
    postings = defaultdict(dict)              # term -> {doc id: how often the term occurs}
    doc_len = {}                              # doc id -> number of indexed tokens
    for doc_id, text in docs.items():
        counts = Counter(tokenize(text))
        doc_len[doc_id] = sum(counts.values())
        for term, count in counts.items():
            postings[term][doc_id] = count
    return postings, doc_len


docs = {
    "d1": "A list keeps items in order and a list grows when you append items",
    "d2": "A dict maps each key to a value and a dict lookup is fast",
    "d3": "A set stores unique items and a set lookup is fast",
}
postings, doc_len = build_index(docs)
print(tokenize("The Cat sat in the MAT!"))
print(dict(postings["lookup"]), dict(postings["items"]))
print(doc_len)
```

```output
['cat', 'sat', 'mat']
{'d2': 1, 'd3': 1} {'d1': 2, 'd3': 1}
{'d1': 9, 'd2': 8, 'd3': 7}
```

### Step 2: score the documents and pick the top k

**Term frequency** is `tf = count / document length`: the share of the document that the term makes up. **Inverse document frequency** is `idf = log(1 + N / df)`, where `N` is the number of documents and `df` the number of documents that contain the term, so rare terms weigh more. A document's score is the sum of `tf * idf` over the query terms. The best `k` come from `heapq.nsmallest` with the key `(-score, doc_id)`: the smallest negative score is the largest score, and equal scores come out in id order. Visiting the terms in sorted order keeps the float additions in the same order on every run, so the ranking never depends on hash order.

```python
import heapq
import math
from collections import defaultdict

# The structure that step 1 builds (with one more document, d4): term -> {doc id: count}
postings = {
    "fast": {"d2": 1, "d3": 1, "d4": 1},
    "lookup": {"d2": 1, "d3": 1, "d4": 1},
    "items": {"d1": 2, "d3": 1},
}
doc_len = {"d1": 9, "d2": 8, "d3": 7, "d4": 8}


def rank(terms, k=3):
    scores = defaultdict(float)
    for term in sorted(set(terms)):
        posting = postings.get(term, {})      # .get: reading must not create entries
        if not posting:
            continue
        idf = math.log(1 + len(doc_len) / len(posting))
        for doc_id, count in posting.items():
            scores[doc_id] += count / doc_len[doc_id] * idf
    best = heapq.nsmallest(k, scores.items(), key=lambda item: (-item[1], item[0]))
    return [(doc_id, round(score, 3)) for doc_id, score in best]


print(rank(["fast", "lookup"]))               # d3 is shorter; d2 and d4 tie, so id order decides
print(rank(["items"], k=2))
print(rank(["unknown"]))
```

```output
[('d3', 0.242), ('d2', 0.212), ('d4', 0.212)]
[('d1', 0.244), ('d3', 0.157)]
[]
```

### Step 3: cache repeated queries

The same question often arrives again, so the engine keeps its recent answers in an LRU cache: the `OrderedDict` version from [chapter 11](#implementation-1-ordereddict) plus a `clear()` method and hit counters. The key is the **normalized** query, its sorted unique words, so `"fast lookup"` and `"lookup FAST"` share one entry. The stub below stands in for the ranking of step 2, so you can watch the cache alone:

```python
from collections import OrderedDict


class LRUCache:
    """Least recently used cache: an OrderedDict keeps the keys from oldest to newest."""

    def __init__(self, capacity):
        self.capacity = capacity
        self._data = OrderedDict()
        self.hits = self.misses = 0

    def get(self, key):
        if key in self._data:
            self._data.move_to_end(key)       # a hit makes the key the newest
            self.hits += 1
            return self._data[key]
        self.misses += 1
        return None

    def put(self, key, value):
        self._data[key] = value
        self._data.move_to_end(key)
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)    # evict the oldest key

    def clear(self):
        self._data.clear()


cache = LRUCache(capacity=2)
ranked = []                                   # the queries that really had to be ranked


def search(query):
    key = tuple(sorted(set(query.lower().split())))
    cached = cache.get(key)
    if cached is not None:
        return cached
    ranked.append(key)                        # the expensive work of step 2 would happen here
    result = ("top hit for " + " ".join(key),)
    cache.put(key, result)
    return result


for query in ["fast lookup", "heap queue", "lookup FAST", "lru cache", "fast lookup", "heap queue"]:
    search(query)
print("ranked:", ranked)
print("hits:", cache.hits, "misses:", cache.misses)
cache.clear()                                 # what add() does when the index changes
search("fast lookup")
print("ranked after clear:", len(ranked))
```

```output
ranked: [('fast', 'lookup'), ('heap', 'queue'), ('cache', 'lru'), ('heap', 'queue')]
hits: 2 misses: 4
ranked after clear: 5
```

### The complete program with tests

The three steps join into one class. Three details matter. `search` tests `cached is not None` because an empty answer `()` is falsy but valid. The result is a tuple, so a caller cannot change what the cache holds. `add` clears the cache, because old answers may miss the new document.

```python
import heapq
import math
import re
from collections import Counter, OrderedDict, defaultdict

STOP_WORDS = frozenset({"a", "an", "and", "is", "the", "to", "so", "in", "of", "when"})


def tokenize(text):
    """Lowercase words without stop words: 'The Cat!' -> ['cat']."""
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP_WORDS]


class LRUCache:
    """Least recently used cache: an OrderedDict keeps the keys from oldest to newest."""

    def __init__(self, capacity):
        self.capacity = capacity
        self._data = OrderedDict()
        self.hits = self.misses = 0

    def get(self, key):
        if key in self._data:
            self._data.move_to_end(key)          # a hit makes the key the newest
            self.hits += 1
            return self._data[key]
        self.misses += 1
        return None

    def put(self, key, value):
        self._data[key] = value
        self._data.move_to_end(key)
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)       # evict the oldest key

    def clear(self):
        self._data.clear()

    def __len__(self):
        return len(self._data)


class SearchEngine:
    def __init__(self, cache_size=128):
        self.postings = defaultdict(dict)        # term -> {doc id: how often the term occurs}
        self.doc_len = {}                        # doc id -> number of indexed tokens
        self.cache = LRUCache(cache_size)

    def add(self, doc_id, text):
        if doc_id in self.doc_len:
            raise ValueError(f"duplicate document id: {doc_id!r}")
        counts = Counter(tokenize(text))
        self.doc_len[doc_id] = sum(counts.values())
        for term, count in counts.items():
            self.postings[term][doc_id] = count
        self.cache.clear()                       # cached answers may be stale now

    def search(self, query, k=3):
        if k < 1:
            raise ValueError("k must be at least 1")
        terms = tuple(sorted(set(tokenize(query))))     # word order and repeats do not matter
        key = (terms, k)
        cached = self.cache.get(key)
        if cached is not None:                   # () is a valid cached answer: do not test truthiness
            return cached
        scores = defaultdict(float)
        for term in terms:                       # sorted: a fixed order makes float sums repeatable
            posting = self.postings.get(term, {})        # .get: reading must not create entries
            if not posting:
                continue
            idf = math.log(1 + len(self.doc_len) / len(posting))     # rare terms weigh more
            for doc_id, count in posting.items():
                scores[doc_id] += count / self.doc_len[doc_id] * idf
        best = heapq.nsmallest(k, scores.items(), key=lambda item: (-item[1], item[0]))
        result = tuple((doc_id, round(score, 3)) for doc_id, score in best)
        self.cache.put(key, result)
        return result


DOCS = {
    "d1": "A list keeps items in order and a list grows when you append items",
    "d2": "A dict maps each key to a value and a dict lookup is fast",
    "d3": "A set stores unique items and a set lookup is fast",
    "d4": "A heap keeps the smallest item first so a heap is a good priority queue",
    "d5": "An LRU cache keeps recent items and evicts the least recently used item",
}
engine = SearchEngine()
for doc_id, text in DOCS.items():
    engine.add(doc_id, text)

for query in ["fast lookup", "heap queue", "items"]:
    print(f"{query!r}: {engine.search(query)}")

# Tests
assert tokenize("The Cat, sat in the MAT!") == ["cat", "sat", "mat"]
assert tokenize("the of and") == []
assert engine.postings["items"] == {"d1": 2, "d3": 1, "d5": 1} and engine.doc_len["d2"] == 8

assert [d for d, _ in engine.search("LOOKUP, fast!")] == ["d3", "d2"]    # the shorter document scores higher
assert engine.cache.hits == 1                    # same terms in another order: answered from the cache
assert engine.search("zebra") == () and engine.search("zebra") == ()
assert engine.cache.hits == 2                    # the empty answer was cached as well
assert isinstance(engine.search("items"), tuple) and len(engine.search("items", k=2)) == 2

ties = SearchEngine()                            # equal scores are ordered by id, not by insertion order
ties.add("b", "red apple")
ties.add("a", "red apple")
assert [d for d, _ in ties.search("apple")] == ["a", "b"]
assert ties.search("pear") == ()
ties.add("c", "green pear")                      # add() clears the cache, so the new document is found
assert [d for d, _ in ties.search("pear")] == ["c"]

small = LRUCache(2)
small.put("x", 1)
small.put("y", 2)
small.get("x")
small.put("z", 3)                                # evicts "y", the least recently used
assert small.get("y") is None and small.get("x") == 1 and len(small) == 2

for bad_call in (lambda: engine.search("fast", k=0), lambda: engine.add("d1", "again")):
    try:
        bad_call()
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")
print("all tests passed")
```

```output
'fast lookup': (('d3', 0.358), ('d2', 0.313))
'heap queue': (('d4', 0.597),)
'items': (('d1', 0.218), ('d3', 0.14), ('d5', 0.098))
all tests passed
```

> [!WARNING]
> The tests pin down the decisions that are easy to get wrong: ties, the empty answer, cache invalidation and invalid input. The scores are small floats rounded to three digits, so never compare them for exact equality in a test without rounding or a tolerance such as `math.isclose`.

> [!TIP]
> Extensions, in the order of effort: stemming (so that "item" matches "items"), BM25 scoring (a refinement of tf-idf that limits the effect of repeated words), positions in the postings for phrase queries, saving the index as JSON (sets and tuple keys must be converted first, see [JSON round-trip caveats](#json-round-trip-caveats)), and embeddings with `heapq.nlargest` for similarity search ([chapter 10](#max-heaps-and-nearest-neighbors-with-a-bounded-heap)). Once the index no longer fits in memory, use SQLite full-text search or a search server.

## 16. Solving this section's programming problems

### 1. Remove Duplicates Keeping Order

**Question**
Given a list of integers `nums`, return a new list with duplicates removed.

Keep only the first occurrence of each value and preserve the original order.

**Example**
- Input: `nums = [3, 1, 3, 2, 1, 4]`
- Output: `[3, 1, 2, 4]`

**Hints.** (1) You need "have I seen this value already?" in O(1): that is a set. (2) Walk the list once and append a value only the first time you see it. (3) `dict.fromkeys(nums)` does the same in one line, because dicts keep insertion order.

**Edge cases.** An empty list; all values equal; unhashable items such as lists cannot go into a set or dict.

**Complexity.** O(n) time and O(n) extra space.

<details>
<summary>Reference solution</summary>

```python
def unique_in_order(nums):
    seen, result = set(), []
    for n in nums:
        if n not in seen:
            seen.add(n)
            result.append(n)
    return result

def unique_in_order_short(nums):
    return list(dict.fromkeys(nums))

assert unique_in_order([3, 1, 3, 2, 1, 4]) == [3, 1, 2, 4]
assert unique_in_order_short([3, 1, 3, 2, 1, 4]) == [3, 1, 2, 4]
assert unique_in_order([]) == [] and unique_in_order([7, 7, 7]) == [7]
print(unique_in_order([3, 1, 3, 2, 1, 4]))
```

```output
[3, 1, 2, 4]
```

</details>


### 2. Group Anagrams

**Question**
Given a list of strings, group the strings that are anagrams of each other.

Two strings are anagrams if they contain the same letters with the same counts.

The order of the groups and of the words inside a group does not matter.

**Example**
- Input: `words = ["eat", "tea", "tan", "ate", "nat", "bat"]`
- Output: `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`

**Hints.** (1) Anagrams become identical when their letters are sorted. (2) Use the sorted letters as a dictionary key and collect words under it. (3) `defaultdict(list)` removes the "is the key there yet" check.

**Edge cases.** Empty input; an empty string as a word; words that are their own anagram group; the order of groups and words does not matter, so compare sorted results in tests.

**Complexity.** O(n * k log k) with sorted keys, where k is the word length; O(n * k) with a 26-slot count tuple as the key (for lowercase letters).

<details>
<summary>Reference solution</summary>

```python
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())

def group_anagrams_counts(words):
    groups = defaultdict(list)
    for word in words:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
expected = [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
for solve in (group_anagrams, group_anagrams_counts):
    assert sorted(sorted(g) for g in solve(words)) == expected
assert group_anagrams([]) == []
print(group_anagrams(words))
```

```output
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

</details>


### 3. Top K Frequent Elements

**Question**
Given an integer array `nums` and an integer `k`, return the `k` most frequent elements.

The answer is guaranteed to be unique, and it may be returned in any order.

**Example**
- Input: `nums = [1, 1, 1, 2, 2, 3], k = 2`
- Output: `[1, 2]`

**Hints.** (1) Counting is a job for `collections.Counter`. (2) `Counter.most_common(k)` returns the k highest counts. (3) For large inputs, `heapq.nlargest(k, counts, key=counts.get)` is O(n log k), and a bucket array indexed by frequency is O(n).

**Edge cases.** `k` equal to the number of distinct values; negative numbers; a single element. The README guarantees the answer is unique, so ties do not matter.

**Complexity.** Counter: O(n) to count, O(n log k) to select. Bucket sort: O(n).

<details>
<summary>Reference solution</summary>

```python
import heapq
from collections import Counter

def top_k_frequent(nums, k):
    return [value for value, _ in Counter(nums).most_common(k)]

def top_k_heap(nums, k):
    counts = Counter(nums)
    return heapq.nlargest(k, counts, key=counts.get)

def top_k_bucket(nums, k):
    counts = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for value, count in counts.items():
        buckets[count].append(value)
    result = []
    for bucket in reversed(buckets):
        result.extend(bucket)
        if len(result) >= k:
            return result[:k]
    return result

nums = [1, 1, 1, 2, 2, 3]
for solve in (top_k_frequent, top_k_heap, top_k_bucket):
    assert sorted(solve(nums, 2)) == [1, 2]
assert top_k_frequent([5], 1) == [5]
print(top_k_frequent(nums, 2))
```

```output
[1, 2]
```

</details>


### 4. Rotate List

**Question**
Given a list `nums` and a non-negative integer `k`, rotate the list to the right by `k` steps.

Modify the list in place. `k` may be larger than the length of the list.

**Example**
- Input: `nums = [1, 2, 3, 4, 5], k = 2`
- Output: `nums = [4, 5, 1, 2, 3]`

**Hints.** (1) Rotating right by `k` steps moves the last `k % n` items to the front; `k` may exceed the length. (2) Slice assignment `nums[:] = ...` changes the list in place. (3) For O(1) extra space, reverse the whole list, then reverse the first `k` items and the rest separately.

**Edge cases.** Empty list (avoid dividing by zero); `k = 0`; `k` a multiple of the length; `k` larger than the length.

**Complexity.** Slice version: O(n) time, O(n) space. Three reversals: O(n) time, O(1) space.

<details>
<summary>Reference solution</summary>

```python
from collections import deque

def rotate_slice(nums, k):
    if nums:
        k %= len(nums)
        nums[:] = nums[-k:] + nums[:-k] if k else nums

def rotate_reverse(nums, k):
    if not nums:
        return
    k %= len(nums)

    def reverse(lo, hi):
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo, hi = lo + 1, hi - 1

    reverse(0, len(nums) - 1)
    reverse(0, k - 1)
    reverse(k, len(nums) - 1)

def rotate_deque(nums, k):
    d = deque(nums)
    d.rotate(k)
    nums[:] = d

for rotate in (rotate_slice, rotate_reverse, rotate_deque):
    data = [1, 2, 3, 4, 5]
    rotate(data, 2)
    assert data == [4, 5, 1, 2, 3]
    big = [1, 2, 3]
    rotate(big, 7)
    assert big == [3, 1, 2]
    empty = []
    rotate(empty, 3)
    assert empty == []
print("ok")
```

```output
ok
```

</details>


### Practice tasks from the README

The README lists: group anagrams, top-k frequent elements, rotate a list and implement a stack and queue. The first three are problems 2 to 4 above. A stack is last-in first-out and a queue is first-in first-out; a list is fine for a stack, but a queue needs `collections.deque` because `list.pop(0)` is O(n).

```python
from collections import deque

class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1]

    def __len__(self):
        return len(self._items)

class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def __len__(self):
        return len(self._items)

s, q = Stack(), Queue()
for n in (1, 2, 3):
    s.push(n)
    q.enqueue(n)
assert (s.pop(), s.peek(), len(s)) == (3, 2, 2)
assert (q.dequeue(), len(q)) == (1, 2)
print("stack and queue ok")
```

```output
stack and queue ok
```

## 17. Interview Q&A

Each answer has a short version you can say aloud, a link to the chapter that teaches the topic, and one follow-up that interviewers often ask next. The questions come from the section README, grouped by difficulty.

### Easy

#### What are the differences between list, tuple, set and dict?

**Short answer.** A `list` is an ordered, mutable sequence that allows duplicates; a `tuple` is the same but immutable. A `set` holds unique hashable items with no guaranteed order. A `dict` maps unique hashable keys to values and keeps insertion order (guaranteed since Python 3.7). Membership tests are O(n) on a list or tuple and O(1) on average on a set or dict.

**Go deeper:** [Chapter 1: Choosing a container](#1-choosing-a-container-list-tuple-set-or-dict-beginner)

**Follow-up:**
- When is a tuple better than a list? For fixed-size records and for hashable values: a tuple can be a dict key or set member, but only if all of its items are hashable.

#### How do you remove duplicates from a list while keeping order?

**Short answer.** Use `list(dict.fromkeys(items))`: dict keys are unique and keep insertion order, so the first occurrence of each item wins. The classic alternative is a loop that appends an item only if it is not yet in a `seen` set. Both are O(n) and need hashable items; `list(set(items))` removes duplicates too but loses the order.

**Go deeper:** [Chapter 4: Sets and frozensets](#4-sets-and-frozensets-beginner-to-intermediate)

**Follow-up:**
- What if the items are unhashable, such as lists? Convert each item to a hashable key first (for example `tuple(item)`), or compare against the results so far, which is O(n^2).

#### What is the difference between `append`, `extend` and `insert`?

**Short answer.** `append(x)` adds one item at the end, so `a.append([1, 2])` adds a single nested list. `extend(iterable)` adds every item of the iterable at the end, so `a.extend([1, 2])` adds two items. `insert(i, x)` adds one item at index `i` and shifts the later items right, which is O(n). All three change the list in place and return `None`.

**Go deeper:** [Chapter 2: Lists](#2-lists-beginner-to-intermediate)

**Follow-up:**
- Is `a += b` the same as `a = a + b`? No: `+=` extends the existing list in place, while `a + b` builds a new list, which matters when other names refer to the same list.

#### How do you merge two dictionaries?

**Short answer.** `merged = a | b` (3.9+) builds a new dict; `a |= b` and `a.update(b)` change `a` in place; `{**a, **b}` is the older spelling of `a | b`. For duplicate keys the right-hand value wins, and keys keep first-seen order. All of these are shallow: a nested dict from `b` replaces the one from `a` instead of being merged.

**Go deeper:** [Chapter 5: Dictionaries](#5-dictionaries-beginner-to-advanced)

**Follow-up:**
- How do you merge nested dicts recursively? Write a small recursive function that merges when both values are dicts; `collections.ChainMap` only layers lookups, it does not merge.

#### What is a list comprehension? Write one with a condition.

**Short answer.** A list comprehension builds a new list from an iterable in one expression: `[expr for item in iterable if condition]`. For example, `[n * n for n in range(10) if n % 2 == 0]` gives `[0, 4, 16, 36, 64]`. It is usually shorter and clearer than a `for` loop with `append`, and its loop variable does not leak into the surrounding scope.

**Go deeper:** [Chapter 6: Comprehensions and unpacking in depth](#6-comprehensions-and-unpacking-in-depth-intermediate)

**Follow-up:**
- When would you use a generator expression instead? When you loop over the results only once, as in `sum(n * n for n in range(1_000_000))`, because it never builds the whole list in memory.

### Medium

#### What is the difference between shallow copy and deep copy?

**Short answer.** A shallow copy (`copy.copy(x)`, `x.copy()`, `x[:]`, `list(x)`) makes a new outer container but reuses the same inner objects, so changing a nested list through one copy shows up in the other. A deep copy (`copy.deepcopy(x)`) copies the inner objects recursively, using a memo dict to cope with cycles, at a higher cost. Plain assignment copies nothing: both names refer to the same object.

**Go deeper:** [Chapter 7: Copying: shallow vs deep](#7-copying-shallow-vs-deep-intermediate)

**Follow-up:**
- Is a shallow copy enough for a list of ints or strings? Yes: immutable items can be shared safely, so `deepcopy` would only waste time.

#### What is the time complexity of common operations on list, dict and set?

**Short answer.** List: index, `append` and `pop()` are O(1) (`append` is amortized); `insert`, `pop(0)`, `remove` and `x in list` are O(n); sorting is O(n log n). Dict and set: lookup, insert and delete are O(1) on average and O(n) in the worst case (many hash collisions). A `deque` is O(1) at both ends. Iterating over any of them is O(n).

**Go deeper:** [Chapter 9: Time and space complexity of containers](#9-time-and-space-complexity-of-containers-intermediate)

**Follow-up:**
- What does amortized O(1) mean? An occasional expensive resize is spread over many cheap appends, so the average cost per append is constant.

#### Why must dict keys be hashable? Can a tuple be a key?

**Short answer.** A dict finds a key's slot from `hash(key)`, so the hash must not change while the key is stored, and equal keys must have equal hashes. Immutable built-ins such as `int`, `str`, `tuple` and `frozenset` are hashable; `list`, `dict` and `set` are not. A tuple can be a key only if all its items are hashable: `(1, 2)` works, `(1, [2])` raises `TypeError`.

**Go deeper:** [Chapter 5: Dictionaries](#5-dictionaries-beginner-to-advanced)

**Follow-up:**
- Why does `{1: 'a', 1.0: 'b', True: 'c'}` have one key? Because `1 == 1.0 == True` and they hash alike, so they are the same key: the result is `{1: 'c'}`.

#### When would you use `defaultdict`, `Counter`, `deque` or `OrderedDict`?

**Short answer.** `defaultdict(list)` or `defaultdict(int)` groups or accumulates without checking whether the key exists. `Counter` counts hashable items and answers `most_common(k)`. `deque` gives O(1) appends and pops at both ends: queues and sliding windows (`maxlen`). `OrderedDict` offers `move_to_end` and `popitem(last=False)` (LRU caches) and order-sensitive equality; otherwise a plain dict is enough.

**Go deeper:** [Chapter 8: The collections module](#8-the-collections-module-intermediate)

**Follow-up:**
- What is the gotcha with `defaultdict`? Reading a missing key creates it, so use `key in d` or `d.get(key)` when you only want to look.

#### How does `sorted()` differ from `list.sort()`? What is a `key` function?

**Short answer.** `sorted(iterable)` accepts any iterable and returns a new list; `list.sort()` sorts a list in place and returns `None`. Both are stable, take `key=` and `reverse=`, and run in O(n log n) (Timsort). A `key` function is called once per item and its result is what gets compared, as in `sorted(words, key=len)`.

**Go deeper:** [Chapter 2: Lists](#2-lists-beginner-to-intermediate)

**Follow-up:**
- What does stable mean? Items with equal keys keep their original relative order, so you can sort by several criteria by sorting repeatedly, least important key first.

#### How do you flatten a nested list?

**Short answer.** For one level, use `[x for sub in nested for x in sub]` or `list(itertools.chain.from_iterable(nested))`. For any depth, write a recursive function (or use an explicit stack) that descends into lists and yields everything else. Avoid `sum(nested, [])`: every `+` builds a new list, so it is O(n^2). [3.15+] `[*sub for sub in nested]` is valid too.

**Go deeper:** [Chapter 2: Lists](#2-lists-beginner-to-intermediate) and [Chapter 6: Comprehensions and unpacking in depth](#6-comprehensions-and-unpacking-in-depth-intermediate)

**Follow-up:**
- What if the nested data contains strings? A string is iterable, so a recursive flattener must treat `str` as a single item, or it recurses forever on one-character strings.

### Hard

#### How are dicts implemented internally, and since which version are they ordered?

**Short answer.** CPython dicts are hash tables with open addressing: a collision is resolved by probing other slots. Since 3.6 a compact layout keeps a small sparse index array that points into a dense array of (hash, key, value) entries in insertion order; that dense array is why iteration follows insertion order and why dicts use less memory. The order was a CPython 3.6 implementation detail and became a language guarantee in 3.7. The table resizes as it fills; the worst case for a lookup is O(n).

**Go deeper:** [Chapter 5: Dictionaries](#5-dictionaries-beginner-to-advanced)

**Follow-up:**
- What happens if you add or remove keys while looping over a dict? It raises `RuntimeError: dictionary changed size during iteration`; loop over `list(d)` or build a new dict instead.

#### Why is `list.pop(0)` slow and what is the alternative?

**Short answer.** A list is a dynamic array of pointers. `pop(0)` removes the first pointer and shifts every other one left by one slot, so it is O(n) (and so is `insert(0, x)`), while `pop()` at the end is O(1). Use `collections.deque`: `popleft()` and `appendleft()` are O(1). The trade-off is that indexing into the middle of a deque is O(n).

**Go deeper:** [Chapter 2: Lists](#2-lists-beginner-to-intermediate) and [Chapter 8: The collections module](#8-the-collections-module-intermediate)

**Follow-up:**
- How would you implement a queue in Python? With a `deque` (`append` and `popleft`), or with `queue.Queue` when several threads share it.

#### Implement an LRU cache using `OrderedDict` or a dict plus linked list.

**Short answer.** An LRU (least recently used) cache holds at most `capacity` items and evicts the one used longest ago when it is full; `get` and `put` must both be O(1). With `OrderedDict`, call `move_to_end(key)` on every hit and `popitem(last=False)` to evict. The manual version pairs a dict (key to node) with a doubly linked list ordered by recency, using sentinel head and tail nodes to avoid special cases. The `OrderedDict` version, with tests:

```python
from collections import OrderedDict


class LRUCache:
    """Least recently used cache: get and put are O(1)."""

    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self._items = OrderedDict()  # oldest entry first, newest last

    def get(self, key, default=None):
        if key not in self._items:
            return default
        self._items.move_to_end(key)  # a hit makes the key the newest
        return self._items[key]

    def put(self, key, value):
        self._items[key] = value
        self._items.move_to_end(key)
        if len(self._items) > self.capacity:
            self._items.popitem(last=False)  # evict the oldest entry

    def __contains__(self, key):
        return key in self._items  # a membership test does not count as use

    def __len__(self):
        return len(self._items)

    def keys_oldest_first(self):
        return list(self._items)


cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
assert cache.get("a") == 1  # "a" is now newer than "b"
cache.put("c", 3)  # over capacity: evicts "b"
assert "b" not in cache and cache.get("b") is None
assert cache.keys_oldest_first() == ["a", "c"]
cache.put("a", 10)  # updating a key also refreshes it
cache.put("d", 4)  # evicts "c"
assert cache.keys_oldest_first() == ["a", "d"]
assert cache.get("a") == 10 and len(cache) == 2

single = LRUCache(1)
single.put("x", 1)
single.put("y", 2)
assert "x" not in single and single.get("y") == 2
print(cache.keys_oldest_first(), len(cache))
```

```output
['d', 'a'] 2
```

**Go deeper:** [Chapter 11: LRU cache from scratch](#11-lru-cache-from-scratch-advanced)

**Follow-up:**
- How does it differ from `functools.lru_cache`? The decorator memoizes a function's results with the same eviction policy; a class gives you explicit control over keys, size and extras such as a time-to-live.

#### What happens if you modify a list while iterating over it?

**Short answer.** A list iterator tracks an index, not a snapshot. Removing an item shifts the later items left, so the loop skips the next one; appending inside the loop can make it run forever. No exception is raised. Safe patterns: loop over a copy (`for x in items[:]`), build a new list with a comprehension, or assign it back with `items[:] = [...]`.

**Go deeper:** [Chapter 2: Lists](#2-lists-beginner-to-intermediate)

**Follow-up:**
- And for dicts and sets? They raise `RuntimeError` when their size changes during iteration (`dictionary changed size during iteration`, `Set changed size during iteration`).

## 18. Cheat sheet, common mistakes and further reading

### Containers at a glance

| Type | Ordered | Mutable | Duplicates | Items must be hashable | `x in c` | Typical use |
| --- | --- | --- | --- | --- | --- | --- |
| `list` | yes | yes | yes | no | O(n) | ordered collection that grows and shrinks |
| `tuple` | yes | no | yes | no | O(n) | fixed-size record; dict key if all items are hashable |
| `set` | no | yes | no | yes | O(1) average | membership tests, de-duplication, set algebra |
| `frozenset` | no | no | no | yes | O(1) average | hashable set, for example a dict key |
| `dict` | insertion order | yes | keys are unique | keys only | O(1) average (keys) | mapping from key to value |
| `deque` | yes | yes | yes | no | O(n) | queue, sliding window with `maxlen` |

### Cost of common operations

| Operation | `list` | `deque` | `set` | `dict` |
| --- | --- | --- | --- | --- |
| Add at the end | O(1) amortized | O(1) | O(1) average | O(1) average |
| Remove from the end | O(1) | O(1) | - | O(1) (`popitem`) |
| Insert or remove at the front | O(n) | O(1) | - | - |
| Insert or remove in the middle | O(n) | O(n) | - | - |
| Index by position | O(1) | O(1) at the ends, O(n) in the middle | - | - |
| Membership (`in`) | O(n) | O(n) | O(1) average | O(1) average |
| Iterate over all items | O(n) | O(n) | O(n) | O(n) |
| Sort | O(n log n) worst case | - | - | - |

Hash-based averages degrade to O(n) in the worst case. Also: `heapq.heappush` and `heappop` are O(log n), `heapify` is O(n), and `bisect` searches in O(log n) while `insort` is O(n) because of the shift.

### Everyday idioms

| Task | Idiom |
| --- | --- |
| Remove duplicates, keep order | `list(dict.fromkeys(items))` |
| Merge dicts, right side wins | `{**a, **b}` (or the dict union operator on 3.9+) |
| Count items, top k | `Counter(items).most_common(k)` |
| Group items by key | `groups = defaultdict(list)`, then `groups[key].append(item)` |
| k largest or smallest | `heapq.nlargest(k, items)`, `heapq.nsmallest(k, items)` |
| Flatten one level | `list(itertools.chain.from_iterable(nested))` |
| Independent copy of nested data | `copy.deepcopy(data)` |
| Sort by a key, descending | `sorted(items, key=func, reverse=True)` |
| Queue, or the last n items | `deque` with `append` and `popleft`; `deque(maxlen=n)` |
| Insert into a sorted list | `bisect.insort(items, x)` |
| Read-only view of a dict | `types.MappingProxyType(d)` |
| Empty set, one-item tuple | `set()` (not `{}`), `(x,)` |

### Common mistakes

1. **Aliasing with `[[0] * 3] * 3`.** The three rows are the same list. Fix: `[[0] * 3 for _ in range(3)]`.
2. **Mutable default arguments** such as `def add(item, bucket=[])`: one list is shared by every call. Fix: default to `None` and create the list inside the function.
3. **Removing items from a list while looping over it** skips elements. Fix: build a new list with a comprehension, or loop over a copy.
4. **`items = items.sort()`** sets `items` to `None`. Fix: call `items.sort()` on its own, or write `items = sorted(items)`.
5. **`{}` is an empty dict**, not an empty set. Fix: `set()`.
6. **Unhashable keys.** A list or dict as a dict key or set member raises `TypeError`. Fix: convert it to a tuple or `frozenset`.
7. **Treating a shallow copy as independent.** `b = a.copy()` still shares the nested objects. Fix: `copy.deepcopy(a)`, or copy the nested level yourself.
8. **Using a list as a queue** with `pop(0)` or `insert(0, x)`: O(n) per operation. Fix: `collections.deque`.
9. **Testing `x in big_list` inside a loop** makes the loop O(n^2). Fix: build a `set` once.
10. **Changing a dict's size while iterating** raises `RuntimeError`. Fix: loop over `list(d)` or build a new dict.
11. **Depending on set order** in output or tests. Fix: `sorted(my_set)` before printing or serializing.
12. **`d[key]` on a missing key** raises `KeyError`. Fix: `d.get(key, default)`, `setdefault`, or `defaultdict` (which inserts the key on read).
13. **Flattening with `sum(lists, [])`** is O(n^2). Fix: `itertools.chain.from_iterable`.
14. **`(1)` is just the number 1.** Fix: write `(1,)` for a one-item tuple.

### Further reading

- [Data Structures (Python tutorial)](https://docs.python.org/3/tutorial/datastructures.html): lists, tuples, sets, dictionaries and looping techniques.
- [Time complexity of operations on built-in types](https://docs.python.org/3/builtins/time-complexity.html): the official costs of `list`, `tuple`, `dict`, `set` and `str` operations.
- [Sorting Techniques (HOWTO)](https://docs.python.org/3/howto/sorting.html): `sorted`, `list.sort`, key functions and stability.
- [copy](https://docs.python.org/3/library/copy.html): shallow and deep copy operations.
- [heapq](https://docs.python.org/3/library/heapq.html): the heap queue algorithm and priority queues.
- [bisect](https://docs.python.org/3/library/bisect.html): array bisection for sorted lists.

### Related sections

- 01-basics: names, mutability, truthiness and `is` versus `==`.
- 03-strings: strings as immutable, hashable sequences.
- 04-functions: mutable default arguments and `functools.lru_cache`.
- 05-oop: `__hash__` and `__eq__`, dataclasses as record types.
- 08-iterators-generators-decorators: iterators, generators and `itertools` for processing containers lazily.
- 09-concurrency-and-async: thread-safe queues and shared mutable state.
- 10-algorithms-and-problem-solving: using these containers to solve interview problems.
- 12-standard-library: `collections`, `heapq`, `bisect` and `itertools` in a wider tour.
- 13-advanced-python-internals: memory layout, reference counting and `__slots__`.
