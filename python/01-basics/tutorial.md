# 01 - Python Basics: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who have never programmed, and anyone preparing for Python basics questions in an interview.
> **Python version:** 3.12 or newer.
> **Self-contained:** every `python` block is complete; copy it into a `.py` file and run it, then compare your result with the `output` block below it.
> Practice questions for this section live in the [README](README.md).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every example yourself and compare with the shown output.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems in chapter 12, then test yourself with the Q&A in chapter 13.

Chapter titles carry a level tag: **Beginner** (needs nothing earlier), **Intermediate** (combines earlier ideas), **Advanced** (internals interviewers probe), **Production** (habits for code other people run). In the output blocks, a line with only `...` stands for omitted lines.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup](#0-setup)
- [1. Running Python and reading errors (Beginner)](#1-running-python-and-reading-errors-beginner)
- [2. Names, objects and dynamic typing (Beginner)](#2-names-objects-and-dynamic-typing-beginner)
- [3. Numbers and the built-in types (Beginner)](#3-numbers-and-the-built-in-types-beginner)
- [4. Control flow and loops (Beginner)](#4-control-flow-and-loops-beginner)
- [5. Truthiness, short-circuiting and the walrus operator (Intermediate)](#5-truthiness-short-circuiting-and-the-walrus-operator-intermediate)
- [6. Mutability, references and argument passing (Intermediate)](#6-mutability-references-and-argument-passing-intermediate)
- [7. Floats, big integers and match (Advanced)](#7-floats-big-integers-and-match-advanced)
- [8. Production-grade practices (Production)](#8-production-grade-practices-production)
- [9. AI engineer's lens](#9-ai-engineers-lens)
- [10. Capstone project](#10-capstone-project)
- [11. Solving this section's programming problems](#11-solving-this-sections-programming-problems)
- [12. Interview Q&A](#12-interview-qa)
- [13. Cheat sheet, common mistakes and further reading](#13-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

This tutorial uses **Visual Studio Code** (VS Code) as its only editor. You need Python 3.12 or newer and VS Code.

1. Install Python 3.12 or newer from the official downloads page or your system package manager.
2. Install VS Code, open it, and install the **Python** extension (publisher: Microsoft) from the Extensions view (`Ctrl+Shift+X`).
3. Open your project folder (**File > Open Folder**), then open the integrated terminal with `` Ctrl+` ``.
4. Create a **virtual environment**: a private folder of packages for one project, so projects never disturb each other.

On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
```

On macOS and Linux (bash or zsh):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

5. Press `Ctrl+Shift+P`, run **Python: Select Interpreter** and choose the one inside `.venv`. VS Code now uses it for running, linting and debugging.
6. Create `hello.py`, then run it with the **Run Python File** button (the triangle at the top right) or with `python hello.py` in the terminal.
7. To debug, click in the gutter left of a line number to set a breakpoint, then press `F5`. Step with `F10` (over) and `F11` (into) and watch variables in the side panel.

Inside an activated environment the command is `python` on every system. Check that it works:

```python
import sys

assert sys.version_info >= (3, 12), "please upgrade Python"
print("Python 3.12+ is ready")
```

```output
Python 3.12+ is ready
```

> [!TIP]
> Put `.venv/` in your `.gitignore`. A virtual environment is rebuilt from a requirements file, never committed.

## 1. Running Python and reading errors (Beginner)

### 1.1 Analogy: a calculator, then a recipe

The **REPL** (read-eval-print loop) is a calculator: you type a line, Python answers at once. A **script** is a recipe saved in a file: Python follows it top to bottom. Start the REPL with `python` and leave it with `exit()`.

```pycon
>>> 2 + 3
5
>>> "py" * 3
'pypypy'
>>> name = "Ada"
>>> f"Hello, {name}!"
'Hello, Ada!'
```

Type only the text after `>>>`. Use the REPL to try ideas; use a file for anything you want to keep. An f-string (`f"..."`) puts the value of any expression inside `{}` into the text.

```python
# latency_report.py
latencies_ms = [120, 95, 240, 80]
average = sum(latencies_ms) / len(latencies_ms)
print(f"requests: {len(latencies_ms)}")
print(f"average: {average:.1f} ms")
print(f"slowest: {max(latencies_ms)} ms")
```

```output
requests: 4
average: 133.8 ms
slowest: 240 ms
```

Run it with `python latency_report.py`. The `:.1f` inside the braces means "one digit after the decimal point".

**Common mistake:** typing a shell command such as `python script.py` inside the REPL, or typing Python code in the terminal prompt. If you see `>>>` you are in Python; if not, you are in the shell.

**Your turn:** write a script that prints `Total: 6` using the list `[1, 2, 3]` and an f-string.

<details>
<summary>Answer</summary>

```python
numbers = [1, 2, 3]
print(f"Total: {sum(numbers)}")
```

</details>

### 1.2 Reading a traceback

An error message is a map to the bug. Python prints a **traceback**: the chain of calls that led to the error, oldest first, with the actual error on the last line. Read it from the bottom.

```text
Traceback (most recent call last):
  File "broken.py", line 6, in <module>
    print(average([]))
  File "broken.py", line 3, in average
    return sum(values) / len(values)
ZeroDivisionError: division by zero
```

1. Last line: the error type (`ZeroDivisionError`) and message.
2. The line just above the last one: where it happened (`broken.py`, line 3).
3. Lines above it: how the program got there. Your own file names matter more than library ones.

You can catch an error you expect and keep going:

```python
def average(values):
    return sum(values) / len(values)


try:
    average([])
except ZeroDivisionError as exc:
    print("cannot average nothing:", exc)
```

```output
cannot average nothing: division by zero
```

**Common mistake:** a bare `except:` or `except Exception: pass` hides bugs. Catch the specific error you expect.

**Your turn:** in the traceback above, which line number holds the faulty division?

<details>
<summary>Answer</summary>

Line 3, in `average`: the line directly above the error message.

</details>

## 2. Names, objects and dynamic typing (Beginner)

### 2.1 Analogy: sticky notes on boxes

In Python a variable is a **name**, like a sticky note stuck onto a box (the **object**). `b = a` sticks a second note on the same box; it does not copy the box.

```python
a = [1, 2, 3]
b = a            # two names, one list
b.append(4)
print(a)
print(a is b)
```

```output
[1, 2, 3, 4]
True
```

Assignment never copies an object. It only makes a name point at an object. This one idea explains most Python surprises.

**Common mistake:** expecting `b = a` to give an independent copy. Use `b = a.copy()` (or `list(a)`) for a separate list.

**Your turn:** make `c` an independent copy of `a`, append `99` to `c`, and show that `a` did not change.

<details>
<summary>Answer</summary>

```python
a = [1, 2, 3]
c = a.copy()
c.append(99)
print(a, c)
```

</details>

### 2.2 `is` versus `==`

`==` asks "do these have equal **values**?" `is` asks "are these the **same object**?" Two identical-looking sheets of paper are `==`; only one sheet is `is` itself.

```python
x = [1, 2]
y = [1, 2]
print(x == y)   # equal values
print(x is y)   # different objects
print(x is x)
value = None
print(value is None)
```

```output
True
False
True
True
```

Use `==` for values. Use `is` only for singletons, above all `None`: `x is None`. A class can redefine `==` to say anything, but nobody can redefine `is`.

**Common mistake:** `if x is 5` or `if name is "bob"`. It may work by accident and Python warns about it. Use `==`.

**Your turn:** are `"ab" + "c"` and `"abc"` equal? Print the `==` result.

<details>
<summary>Answer</summary>

```python
print("ab" + "c" == "abc")
```

</details>

### 2.3 Dynamic typing

In **dynamic typing** a name has no fixed type; the *object* has one, and Python checks it when the operation runs. In **static typing** (Java, Rust, Go) the variable's type is declared and checked before the program runs. Python is also **strongly typed**: it refuses to guess, so `"1" + 1` is an error rather than `2` or `"11"`.

```python
x = 10
print(type(x).__name__)
x = "ten"             # legal: the name now points at a str
print(type(x).__name__)

try:
    "1" + 1
except TypeError as exc:
    print("TypeError:", exc)

def double(n: int) -> int:   # type hints are documentation for tools
    return n * 2

print(double("ab"))          # hints are not enforced at run time
```

```output
int
str
TypeError: can only concatenate str (not "int") to str
abab
```

Tools such as `mypy` or `pyright` read hints and report mistakes before you run the code. Python itself ignores them.

**Common mistake:** believing hints enforce types. They do not.

**Your turn:** convert the string `"5"` to a number and add 1 to it.

<details>
<summary>Answer</summary>

```python
print(int("5") + 1)
```

</details>

## 3. Numbers and the built-in types (Beginner)

### 3.1 Analogy: a toolbox with labelled drawers

Every value belongs to a type, and each type is a drawer of tools. Python has no separate "primitive" category: even `5` is an object. These are the built-in scalar types:

| Type | Example | Notes |
| --- | --- | --- |
| `int` | `42` | No size limit |
| `float` | `3.14` | 64-bit binary floating point |
| `complex` | `2+3j` | Rarely needed |
| `bool` | `True` | A subclass of `int` |
| `str` | `"hi"` | Immutable Unicode text |
| `bytes` | `b"hi"` | Immutable raw bytes |
| `NoneType` | `None` | "No value" |

```python
for value in (42, 3.14, 2 + 3j, True, "hi", b"hi", None):
    print(f"{value!r:>8}  {type(value).__name__}")

print(isinstance(True, int), True + True)
```

```output
      42  int
    3.14  float
  (2+3j)  complex
    True  bool
    'hi'  str
   b'hi'  bytes
    None  NoneType
True 2
```

`list`, `tuple`, `dict` and `set` are built-in **containers**, not primitives.

**Common mistake:** calling `bool` a separate world from numbers. It is an `int`, so `True + True` is `2`.

**Your turn:** print the type name of `10 / 2`. Is it `int`?

<details>
<summary>Answer</summary>

```python
print(type(10 / 2).__name__)
```

It is `float`: `/` always returns a float.

</details>

### 3.2 Division: `/`, `//` and `%`

Sharing 7 sweets between 2 children: `7 / 2` is the exact share (3.5), `7 // 2` is whole sweets each (3), and `7 % 2` is what is left over (1).

```python
print(7 / 2, 7 // 2, 7 % 2)
print(-7 // 2, -7 % 2)       # // rounds toward negative infinity
print(divmod(17, 5))         # both at once
print(7.5 // 2, 7.5 % 2)     # work on floats too

a, b = -17, 5
assert a == (a // b) * b + a % b   # the identity that ties them together
```

```output
3.5 3 1
-4 1
(3, 2)
3.0 1.5
```

`//` rounds down (toward negative infinity), not toward zero, so `-7 // 2` is `-4`. `%` pairs with `//` and takes the sign of the divisor, so `-7 % 2` is `1`. Common uses: `n % 2 == 0` tests even numbers, `n % 10` is the last digit, `n // 10` drops it.

**Common mistake:** assuming `-7 // 2` is `-3` as in C or Java.

**Your turn:** use `divmod` to turn 135 minutes into hours and minutes.

<details>
<summary>Answer</summary>

```python
hours, minutes = divmod(135, 60)
print(hours, minutes)
```

</details>

## 4. Control flow and loops (Beginner)

### 4.1 Analogy: a fork in the road

`if` chooses a path. Python marks blocks with **indentation** (four spaces), not braces, and a colon opens each block.

```python
def grade(score):
    if score >= 90:
        return "A"
    elif score >= 70:
        return "B"
    else:
        return "C"


print([grade(s) for s in (95, 80, 40)])
```

```output
['A', 'B', 'C']
```

Conditions are tested top to bottom and the first true branch wins, so order them from most specific to least.

**Common mistake:** mixing tabs and spaces, or forgetting the colon. Both give `IndentationError` or `SyntaxError`.

**Your turn:** write `is_adult(age)` that returns `True` for 18 and over.

<details>
<summary>Answer</summary>

```python
def is_adult(age):
    return age >= 18


print(is_adult(17), is_adult(18))
```

</details>

### 4.2 `for` loops and `range(start, stop, step)`

A `for` loop is a conveyor belt: it hands you each item in turn. `range(start, stop, step)` produces integers from `start`, stepping by `step`, and stops **before** `stop`. The defaults are `start=0` and `step=1`.

```python
print(list(range(5)))
print(list(range(2, 8)))
print(list(range(10, 0, -3)))   # negative step counts down

for i, word in enumerate(["a", "b", "c"], start=1):
    print(i, word)

r = range(10**9)                # lazy: stores only three numbers
print(len(r), 999_999_999 in r, r[5])
```

```output
[0, 1, 2, 3, 4]
[2, 3, 4, 5, 6, 7]
[10, 7, 4, 1]
1 a
2 b
3 c
1000000000 True 5
```

A `range` is an immutable, lazy sequence, so a huge one costs almost no memory. The step may be negative but never 0 (that raises `ValueError`). Loop over items directly, and use `enumerate` when you also need the position.

**Common mistake:** `for i in range(len(items))` just to read items. Write `for item in items`.

**Your turn:** print the even numbers from 2 to 10 inclusive.

<details>
<summary>Answer</summary>

```python
for n in range(2, 11, 2):
    print(n)
```

</details>

### 4.3 `while` loops

A `while` loop repeats while its condition is true, like stirring until the sauce thickens. Use it when you do not know in advance how many turns you need.

```python
n = 27
steps = 0
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    steps += 1
print(steps)
```

```output
111
```

Always make sure something inside the loop moves the condition toward false, otherwise it runs forever (stop it with Ctrl+C).

**Common mistake:** forgetting to update the variable in the condition, which creates an infinite loop.

**Your turn:** count how many times you can halve 100 (integer division) before reaching 0.

<details>
<summary>Answer</summary>

```python
n, count = 100, 0
while n > 0:
    n //= 2
    count += 1
print(count)
```

</details>

### 4.4 `break`, `continue` and `pass`

- `break` leaves the innermost loop immediately.
- `continue` skips the rest of this turn and starts the next.
- `pass` does nothing; it is a placeholder where a statement is required.

```python
for n in range(1, 10):
    if n % 2 == 0:
        continue        # skip even numbers
    if n > 7:
        break           # stop the loop
    print(n)


def todo():
    pass                # body to be written later


print(todo())
```

```output
1
3
5
7
None
```

`break` and `continue` affect only the innermost loop. To leave two nested loops, move them into a function and `return`.

**Common mistake:** using `pass` where you meant `continue`. `pass` does not skip anything.

**Your turn:** print numbers 1 to 20 but stop at the first multiple of 7.

<details>
<summary>Answer</summary>

```python
for n in range(1, 21):
    if n % 7 == 0:
        break
    print(n)
```

</details>

### 4.5 `for ... else` and `while ... else`

The `else` of a loop means "no `break` happened". Think of a search party: `else` runs only if the whole area was searched without finding anything. It works identically for `for` and `while`: the `else` runs when the iterable is exhausted (`for`) or the condition turns false (`while`).

```python
def find_first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            print("found", n)
            break
    else:
        print("no even number")


find_first_even([3, 5, 8, 9])
find_first_even([3, 5])
find_first_even([])        # an empty loop also finishes normally

i = 0
while i < 3:
    i += 1
else:
    print("while finished without break, i =", i)
```

```output
found 8
no even number
no even number
while finished without break, i = 3
```

A `break` skips the `else`, and so does a `return` or an exception.

**Common mistake:** reading `else` as "if the loop did not run". It runs when the loop did not `break`, even with zero iterations.

**Your turn:** use `for ... else` to print `prime` or `not prime` for 7.

<details>
<summary>Answer</summary>

```python
n = 7
for d in range(2, n):
    if n % d == 0:
        print("not prime")
        break
else:
    print("prime")
```

</details>

## 5. Truthiness, short-circuiting and the walrus operator (Intermediate)

### 5.1 Truthiness: what counts as false

Any object can sit in an `if`. Think of a light switch: "empty" or "zero" or "nothing" is off, everything else is on. The **falsy** values are `None`, `False`, zero of any numeric type (`0`, `0.0`, `0j`, `Decimal(0)`) and empty containers (`""`, `b""`, `[]`, `()`, `{}`, `set()`, `range(0)`). Everything else is truthy, including `"0"`, `"False"` and `[0]`.

```python
for value in (None, False, 0, 0.0, "", [], {}, set(), "0", [0], " "):
    print(f"{value!r:>6} -> {bool(value)}")

items = []
if not items:
    print("nothing to process")
```

```output
  None -> False
 False -> False
     0 -> False
   0.0 -> False
    '' -> False
    [] -> False
    {} -> False
 set() -> False
   '0' -> True
   [0] -> True
   ' ' -> True
nothing to process
```

Your own classes are truthy unless they define `__bool__` (returning `False`) or `__len__` (returning `0`).

**Common mistake:** `if count:` when `0` is a valid count. It treats 0 like "missing". Write `if count is not None:`.

**Your turn:** which of `[]`, `[[]]`, `0.0` and `"None"` are truthy? Check with `bool`.

<details>
<summary>Answer</summary>

```python
print([bool(v) for v in ([], [[]], 0.0, "None")])
```

`[[]]` (a list holding one item) and `"None"` (a non-empty string) are truthy.

</details>

### 5.2 Short-circuit evaluation with `and` / `or`

`and` and `or` stop as soon as the answer is known, like a security guard who stops checking as soon as one ID fails. They **return one of the operands**, not necessarily a `bool`.

- `a and b`: if `a` is falsy return `a` (and never evaluate `b`), otherwise return `b`.
- `a or b`: if `a` is truthy return `a`, otherwise return `b`.

```python
print(0 or [], [] or 0, 1 and 2, 0 and 1)
print("" or "anonymous")


def noisy(label):
    print("evaluated", label)
    return label


noisy("left") or noisy("right")      # right is never evaluated
noisy(0) and noisy("never")

user = None
print(user is not None and user.upper())   # guard: no AttributeError
```

```output
[] 0 2 0
anonymous
evaluated left
evaluated 0
False
```

That makes two idioms: **guards** (`x is not None and x.attr`) and **defaults** (`name or "anonymous"`).

**Common mistake:** `timeout = user_timeout or 30` replaces a valid `0` with 30. When falsy values are legal, use `30 if user_timeout is None else user_timeout`.

**Your turn:** what does `"" or 0 or "x"` return?

<details>
<summary>Answer</summary>

```python
print("" or 0 or "x")
```

It returns the first truthy operand, `x`.

</details>

### 5.3 The walrus operator `:=`

`name := expression` is an **assignment expression**: it stores the value *and* hands it back, so you can test and reuse it in one go. It looks like a walrus lying on its side.

```python
data = [4, 9, 16, 25]

if (n := len(data)) > 3:          # compute once, use twice
    print(f"{n} items is too many")

lines = iter(["a", "b", "", "never reached"])
while line := next(lines):        # stops at the first empty string
    print("got", line)

squares = [y for x in data if (y := x * x) > 100]
print(squares)
```

```output
4 items is too many
got a
got b
[256, 625]
```

It has the lowest precedence, so wrap it in parentheses inside larger expressions. A bare `x := 5` statement is a `SyntaxError`; write `x = 5`. Classic uses: `while chunk := f.read(8192):` and filtering plus transforming in a comprehension.

**Common mistake:** using `:=` where plain `=` is clearer. If it does not save a repeated computation, skip it.

**Your turn:** print the length of `"hello"` only when it is longer than 3, computing it once.

<details>
<summary>Answer</summary>

```python
if (size := len("hello")) > 3:
    print(size)
```

</details>

## 6. Mutability, references and argument passing (Intermediate)

### 6.1 Mutable and immutable types

An immutable object is a printed photo: to change it you make a new one. A mutable object is a whiteboard: you edit it in place.

- **Immutable:** `int`, `float`, `complex`, `bool`, `str`, `bytes`, `tuple`, `frozenset`, `None`.
- **Mutable:** `list`, `dict`, `set`, `bytearray`, and most instances of your own classes.

```python
s = "abc"
t = s.upper()                 # new object; s is untouched
print(s, t)

nums = [1, 2]
before = id(nums)
nums.append(3)                # same object, changed in place
print(nums, id(nums) == before)

try:
    s[0] = "z"
except TypeError as exc:
    print("TypeError:", exc)

box = ([1], 2)                # immutability is shallow
box[0].append(99)
print(box)
```

```output
abc ABC
[1, 2, 3] True
TypeError: 'str' object does not support item assignment
([1, 99], 2)
```

The tuple still holds the same list, and that list changed inside it: immutability is shallow.

**Common mistake:** thinking a tuple can never "change". It cannot rebind its slots, but a mutable object inside it can still change. Only hashable (immutable) keys work in a `dict` or `set`.

**Your turn:** is `frozenset({1, 2})` mutable? Try calling `.add(3)` on it.

<details>
<summary>Answer</summary>

```python
try:
    frozenset({1, 2}).add(3)
except AttributeError as exc:
    print("immutable:", exc)
```

</details>

### 6.2 Argument passing: by object reference

Python passes neither "by value" nor "by reference". It passes **object references by assignment**: the parameter name is a new sticky note on the caller's object. Mutating the object is visible to the caller; rebinding the parameter name is not.

```python
def mutate(items):
    items.append("added")      # same object: caller sees it


def rebind(items):
    items = ["new list"]       # only the local name moves


def safe(items):
    items = list(items)        # work on a copy
    items.append("added")
    return items


original = ["x"]
mutate(original)
print(original)
rebind(original)
print(original)
print(safe(["x"]), original)
```

```output
['x', 'added']
['x', 'added']
['x', 'added'] ['x', 'added']
```

The same rule creates the famous **mutable default argument** trap: a default value is built once, when the function is defined.

```python
def add_tag(tag, tags=[]):       # one shared list for every call
    tags.append(tag)
    return tags


print(add_tag("a"), add_tag("b"))


def add_tag_fixed(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print(add_tag_fixed("a"), add_tag_fixed("b"))
```

```output
['a', 'b'] ['a', 'b']
['a'] ['b']
```

**Common mistake:** the mutable default above. Use `None` as the default and create the list inside.

**Your turn:** write `append_one(items)` that returns a new list with `1` added and leaves the argument unchanged.

<details>
<summary>Answer</summary>

```python
def append_one(items):
    return [*items, 1]


data = [5]
print(append_one(data), data)
```

</details>

### 6.3 Integer caching (small int interning)

CPython keeps one shared object for each small integer, from -5 to 256, like a shop with a shelf of ready-made pocket change. Two such values made at run time are the very same object; bigger numbers are built fresh each time.

```python
a = int("100")
b = int("100")
print(a is b)       # small: shared

c = int("5000")
d = int("5000")
print(c is d)       # large: separate objects
print(c == d)       # always compare numbers with ==
```

```output
True
False
True
```

This is an implementation detail and an optimization, not a language rule. It is the reason `is` gives confusing answers for numbers.

**Common mistake:** testing numbers with `is`. It works for 100 and fails for 5000. Always use `==`.

**Your turn:** what do you expect from `int("256") is int("256")` and `int("257") is int("257")`?

<details>
<summary>Answer</summary>

```python
print(int("256") is int("256"), int("257") is int("257"))
```

`True False`: 256 is the largest cached integer.

</details>

## 7. Floats, big integers and match (Advanced)

### 7.1 Why `0.1 + 0.2 != 0.3`

A float stores a number in binary, like writing 1/3 in decimal: `0.333...` never ends, so you keep a rounded version. `0.1` has no finite binary form either. Each of `0.1`, `0.2` and `0.3` is stored as the nearest representable 64-bit value, and the errors do not cancel.

```python
import math
from decimal import Decimal
from fractions import Fraction

print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))          # compare with a tolerance
print(math.isclose(1e-10, 0.0))              # relative tolerance fails near 0
print(math.isclose(1e-10, 0.0, abs_tol=1e-9))

print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))   # exact decimal
print(Fraction(1, 10) + Fraction(2, 10) == Fraction(3, 10))
```

```output
0.30000000000000004
False
True
False
True
True
True
```

Floats are fine for measurements and scores. For money use `Decimal` built from **strings**, or integer cents. `Decimal(0.1)` would copy the float's error.

> [!NOTE]
> The comparison fails because of how computers store numbers, not because of a Python bug. Every language using IEEE-754 doubles does the same.

**Common mistake:** `if total == 0.3`. Use `math.isclose`, and give `abs_tol` when one side can be exactly `0`.

**Your turn:** add `0.1` ten times and compare the sum to `1.0` with `==` and with `math.isclose`.

<details>
<summary>Answer</summary>

```python
import math

total = sum([0.1] * 10)
print(total == 1.0, math.isclose(total, 1.0))
```

</details>

### 7.2 Arbitrarily large integers

Python integers never overflow. An `int` is a variable-length object: a sign plus an array of 30-bit chunks that grows as needed, so the only limit is memory. Addition is linear in the number of chunks; multiplication costs more.

```python
import math
import sys

big = 2**200
print(big)
print(big.bit_length(), "bits")
print(sys.int_info.bits_per_digit, "bits per internal digit")
print(len(str(math.factorial(100))), "digits in 100!")

try:
    int("9" * 5000)
except ValueError as exc:
    print("ValueError: digit limit")
```

```output
1606938044258990275541962092341162602522202993782792835301376
201 bits
30 bits per internal digit
158 digits in 100!
ValueError: digit limit
```

Since Python 3.11, converting an `int` to or from a decimal `str` is capped at 4300 digits to prevent denial-of-service attacks. Hex, octal and binary conversions are not limited, and `sys.set_int_max_str_digits` changes the cap.

**Common mistake:** assuming 64-bit overflow. Python code such as `2**64 + 1` is exact; it is just slower than fixed-size arithmetic.

**Your turn:** print how many digits `2**1000` has.

<details>
<summary>Answer</summary>

```python
print(len(str(2**1000)))
```

</details>

### 7.3 `match` / `case` in one paragraph

`match subject:` evaluates the subject once and tries each `case` pattern from top to bottom; the first that matches (and passes its optional `if` guard) runs and the rest are skipped. Patterns describe a shape and bind names while matching: literals, a capture name, the wildcard `_`, `a | b` alternatives, sequences like `[first, *rest]`, mappings like `{"type": "tool_call"}` (extra keys allowed) and class patterns like `Point(x=0, y=y)`. It arrived in Python 3.10.

```python
def describe(message):
    match message:
        case {"type": "text", "content": str(text)}:
            return f"text: {text}"
        case {"type": "tool_call", "name": name}:
            return f"tool: {name}"
        case [first, *rest]:
            return f"list starting with {first}, {len(rest)} more"
        case "quit" | "exit":
            return "bye"
        case _:
            return "unknown"


print(describe({"type": "text", "content": "hi"}))
print(describe({"type": "tool_call", "name": "search", "id": 1}))
print(describe([1, 2, 3]))
print(describe("exit"))
print(describe(42))
```

```output
text: hi
tool: search
list starting with 1, 2 more
bye
unknown
```

**Common mistake:** `case RED:` with a bare name is a capture pattern that matches everything and rebinds `RED`. Use a dotted name such as `Color.RED` to compare with a constant.

**Your turn:** add a case for the empty list `[]` that returns `"empty"`. Where must it go for `[]` to reach it?

<details>
<summary>Answer</summary>

```python
def describe(message):
    match message:
        case []:
            return "empty"
        case [first, *rest]:
            return f"starts with {first}"
        case _:
            return "other"


print(describe([]), describe([7]))
```

`[first, *rest]` needs at least one item, so `[]` falls through to `case _` unless an explicit `[]` case exists; order only matters when patterns overlap.

</details>

## 8. Production-grade practices (Production)

A script that works once is not production code. These habits are cheap and pay back fast.

- **Guard the entry point.** Put work in functions and call `main()` under `if __name__ == "__main__":`, so importing the file has no side effects.
- **Name constants, validate input early,** and raise specific errors with clear messages.
- **Log instead of `print`** for anything that runs unattended: levels, timestamps and files come for free.
- **Add type hints and run a checker** (`mypy`, `pyright`) and a linter and formatter (`ruff`).
- **Never hard-code secrets.** Read them from environment variables.
- **Write small tests** for the edge cases (`assert` or `pytest`).

```python
import logging
import os

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger("app")

MAX_RETRIES = 3


def parse_port(raw: str) -> int:
    port = int(raw)                      # ValueError for non-numbers
    if not 1 <= port <= 65535:
        raise ValueError(f"port out of range: {port}")
    return port


def main() -> None:
    api_key = os.environ.get("API_KEY")  # secrets come from the environment
    log.info("api key configured: %s", api_key is not None)
    log.info("port: %d, retries: %d", parse_port("8080"), MAX_RETRIES)


if __name__ == "__main__":
    main()
```

```output
INFO: api key configured: False
INFO: port: 8080, retries: 3
```

> [!CAUTION]
> Never paste API keys into code or commit a `.env` file. Keep keys in the environment and list `.env` in `.gitignore`.

## 9. AI engineer's lens

The basics show up constantly in AI code:

- **Truthiness and `or` defaults** decide whether a model setting of `0` (temperature `0.0`) survives. Use `is None` checks.
- **Floats** hold scores and probabilities, so compare with `math.isclose` or a threshold. Cost in money belongs in `Decimal` or integer micro-dollars.
- **Mutable defaults** in a config or message-history function leak state between conversations.
- **Reference semantics** mean two agents sharing one history list will see each other's messages. Copy when you need isolation.
- **`match`** is a natural way to dispatch on message shapes, such as text versus tool calls.

```python
def pick_temperature(user_value=None, default=0.7):
    return default if user_value is None else user_value


def pick_temperature_buggy(user_value=None, default=0.7):
    return user_value or default


print(pick_temperature(0.0), pick_temperature_buggy(0.0))

history = [{"role": "user", "content": "hi"}]
agent_b = list(history)                     # a separate list, same message dicts
agent_b.append({"role": "assistant", "content": "hello"})
print(len(history), len(agent_b))
```

```output
0.0 0.7
1 2
```

The buggy version silently turns deterministic output (`0.0`) into a random one (`0.7`).

## 10. Capstone project

Build a small **token cost estimator**: given requests with token counts, compute each cost exactly with `Decimal`, skip bad rows with clear messages, and print a report. It uses functions, loops, `for ... else`, the walrus operator, dictionaries, f-strings and exact money arithmetic.

```python
from decimal import Decimal

PRICE_PER_1K = {"small": Decimal("0.0005"), "large": Decimal("0.0100")}

requests = [
    {"model": "small", "tokens": 1200},
    {"model": "large", "tokens": 800},
    {"model": "huge", "tokens": 50},       # unknown model
    {"model": "small", "tokens": -5},      # invalid count
    {"model": "large", "tokens": 2500},
]


def cost(model: str, tokens: int) -> Decimal:
    if model not in PRICE_PER_1K:
        raise ValueError(f"unknown model {model!r}")
    if tokens < 0:
        raise ValueError(f"negative tokens: {tokens}")
    return PRICE_PER_1K[model] * tokens / 1000


def main() -> None:
    total = Decimal(0)
    for number, req in enumerate(requests, start=1):
        try:
            amount = cost(req["model"], req["tokens"])
        except ValueError as exc:
            print(f"request {number}: skipped ({exc})")
            continue
        total += amount
        print(f"request {number}: {req['model']:<5} {req['tokens']:>5} tokens  ${amount:.4f}")
    print(f"total: ${total:.4f}")
    if (avg := total / len(requests)) > Decimal("0.005"):
        print(f"average per request is high: ${avg:.4f}")


if __name__ == "__main__":
    main()
```

```output
request 1: small  1200 tokens  $0.0006
request 2: large   800 tokens  $0.0080
request 3: skipped (unknown model 'huge')
request 4: skipped (negative tokens: -5)
request 5: large  2500 tokens  $0.0250
total: $0.0336
average per request is high: $0.0067
```

**Your turn:** extend it so a model name given in any case (`"Small"`) still works, and add a `"medium"` price of `0.002`.

<details>
<summary>Answer</summary>

```python
from decimal import Decimal

PRICE_PER_1K = {"small": Decimal("0.0005"), "medium": Decimal("0.002")}


def cost(model, tokens):
    price = PRICE_PER_1K[model.lower()]
    return price * tokens / 1000


print(cost("Medium", 1000))
```

</details>

## 11. Solving this section's programming problems

Every problem follows one routine: read the task, try the hints one at a time, list the edge cases, then open the reference solution. Each solution ends with `assert` statements that mirror the README, so a silent run means the tests passed.

### 1. FizzBuzz

Print the numbers 1 to `n` separated by spaces, with `Fizz` for multiples of 3, `Buzz` for multiples of 5 and `FizzBuzz` for both.

**Hints**

1. `i` is a multiple of `k` exactly when `i % k == 0` (chapter 3).
2. Build the word by concatenation: add `Fizz` for 3, add `Buzz` for 5. An empty word is falsy, so `word or str(i)` falls back to the number. No separate branch for 15 is needed.
3. Collect the parts in a list and `" ".join(parts)`.

**Edge cases:** `n = 0` and negative `n` (empty result), `n = 1`, `n = 3` (ends with `Fizz`), `n = 5`, `n = 15`. Complexity: O(n) time.

<details>
<summary>Reference solution</summary>

```python
def fizzbuzz(n):
    parts = []
    for i in range(1, n + 1):
        word = ""
        if i % 3 == 0:
            word += "Fizz"
        if i % 5 == 0:
            word += "Buzz"
        parts.append(word or str(i))
    return " ".join(parts)


expected = "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz"
assert fizzbuzz(15) == expected
assert fizzbuzz(0) == "" and fizzbuzz(1) == "1" and fizzbuzz(-3) == ""
assert fizzbuzz(5).endswith("Buzz") and fizzbuzz(3).endswith("Fizz")
print(fizzbuzz(15))
```

```output
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz
```

</details>

### 2. Leap Year Check

Return `True` if a year is divisible by 4, except years divisible by 100, which count only when also divisible by 400.

**Hints**

1. Three nested rules: 4 is the rule, 100 the exception, 400 the exception to the exception.
2. Use `and` / `or` in one expression (chapter 5), or an `if` chain that tests the most specific rule first.
3. Return the boolean expression itself instead of `if ...: return True else: return False`.

**Edge cases:** 1900 and 2100 (`False`), 2000 and 2400 (`True`), 2024, 2023, 4, 100. Complexity: O(1).

<details>
<summary>Reference solution</summary>

```python
import calendar


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


cases = {2024: True, 1900: False, 2000: True, 2100: False, 2400: True, 2023: False, 4: True, 100: False}
assert all(is_leap_year(y) is r for y, r in cases.items())
assert all(is_leap_year(y) == calendar.isleap(y) for y in range(1, 5001))
print([is_leap_year(y) for y in (2024, 1900, 2000)])
```

```output
[True, False, True]
```

</details>

### 3. Sum of Digits

Return the sum of the decimal digits of a non-negative integer without converting it to a string.

**Hints**

1. `n % 10` is the last digit and `n // 10` is the number without it (chapter 3).
2. Repeat "take the last digit, drop it" until the number is 0. `divmod(n, 10)` gives both at once.
3. Reject negative input explicitly with `ValueError`.

**Edge cases:** `0` (loop never runs, answer 0), single digits, zeros inside (`1001` gives 2), huge values such as `10**30`, negative input. Complexity: O(d) steps for d digits.

<details>
<summary>Reference solution</summary>

```python
def digit_sum(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    total = 0
    while n:
        n, digit = divmod(n, 10)
        total += digit
    return total


assert digit_sum(12345) == 15
assert digit_sum(0) == 0 and digit_sum(7) == 7 and digit_sum(1001) == 2
assert digit_sum(10**30) == 1
assert all(digit_sum(n) == sum(map(int, str(n))) for n in range(5000))  # str only in the test
try:
    digit_sum(-5)
except ValueError as exc:
    print("negative input:", exc)
print(digit_sum(12345))
```

```output
negative input: n must be non-negative
15
```

</details>

### 4. Swap Without Temp Variable

Swap two variables without a third and print `a = 7, b = 3` for `a = 3, b = 7`.

**Hints**

1. Python evaluates the whole right-hand side before binding any name on the left (chapter 2).
2. Pack into a tuple and unpack: `a, b = b, a`. Arithmetic and XOR tricks also work, but only for numbers and add risk.
3. A function cannot swap the caller's variables, because rebinding its parameters changes only its local names (chapter 6). Return the swapped pair instead.

**Edge cases:** equal values, other types (strings, lists), two elements of one list, swapping inside a function. Complexity: O(1).

<details>
<summary>Reference solution</summary>

```python
a, b = 3, 7
a, b = b, a
print(f"a = {a}, b = {b}")
assert (a, b) == (7, 3)

first, second = "left", "right"      # any types work
first, second = second, first
assert (first, second) == ("right", "left")

items = [10, 20, 30]
items[0], items[2] = items[2], items[0]
assert items == [30, 20, 10]


def broken_swap(x, y):
    x, y = y, x                       # rebinds local names only


p, q = 3, 7
broken_swap(p, q)
assert (p, q) == (3, 7)


def swap_arithmetic(x, y):
    x = x + y
    y = x - y
    x = x - y
    return x, y


print(swap_arithmetic(1e16, 1.0))     # float precision: the 1.0 is lost
```

```output
a = 7, b = 3
(0.0, 1e+16)
```

</details>

> [!WARNING]
> The arithmetic swap loses precision with floats and XOR fails for non-integers. Neither is faster in Python, so answer with `a, b = b, a`.

## 12. Interview Q&A

Every README question appears below, grouped by difficulty. Each answer has a short version you can say aloud, a link to the chapter that teaches it, and a likely follow-up.

### Easy

**What are Python's built-in primitive types?**

**Short answer.** Python has no separate "primitive" category: every value is an object. The built-in scalar types are `int` (unlimited size), `float` (64-bit IEEE-754), `complex`, `bool` (a subclass of `int`), `str` (immutable Unicode text), `bytes` and `NoneType` (the single value `None`). `list`, `tuple`, `dict` and `set` are containers, not primitives.

- **Go deeper:** [Chapter 3](#3-numbers-and-the-built-in-types-beginner).
- **Follow-up:** "Is `bool` really an `int`?" Yes: `isinstance(True, int)` is `True` and `True + True` is `2`.

**What is the difference between `is` and `==`?**

**Short answer.** `==` compares values (it calls `__eq__`). `is` checks whether two names refer to the very same object, the same as comparing `id()` values. Use `==` for values and `is` only for singletons such as `None`.

- **Go deeper:** [Chapter 2](#2-names-objects-and-dynamic-typing-beginner).
- **Follow-up:** "Why `x is None` instead of `x == None`?" A class can override `__eq__` to answer `True` for anything; nothing can override `is`.

**What is dynamic typing? How does it differ from static typing?**

**Short answer.** In Python the type belongs to the object, not the name, and is checked when an operation runs: `x = 1` then `x = "a"` is legal, while `1 + "a"` raises `TypeError` at run time. Statically typed languages such as Java or Rust fix each variable's type at compile time and reject mismatches before the program starts. Python is dynamically but strongly typed (no silent `"1" + 1`), and type hints are checked by tools like mypy, not the interpreter.

- **Go deeper:** [Chapter 2](#2-names-objects-and-dynamic-typing-beginner).
- **Follow-up:** "What is duck typing?" Code works with any object that has the methods it calls; the class name does not matter.

**What is the difference between `/`, `//` and `%`?**

**Short answer.** `/` is true division and always returns a `float` (`7 / 2` is `3.5`). `//` is floor division, rounding toward negative infinity (`-7 // 2` is `-4`). `%` is the matching remainder, so `a == (a // b) * b + a % b`, and it takes the sign of the divisor (`-7 % 2` is `1`). `divmod(a, b)` returns both.

- **Go deeper:** [Chapter 3](#3-numbers-and-the-built-in-types-beginner).
- **Follow-up:** "Do `//` and `%` work on floats?" Yes: `7.5 // 2` is `3.0` and `7.5 % 2` is `1.5`.

**What values are considered falsy in Python?**

**Short answer.** `None`, `False`, zero of any numeric type (`0`, `0.0`, `0j`) and empty containers (`""`, `[]`, `()`, `{}`, `set()`, `range(0)`). A user-defined object is truthy unless its class defines `__bool__` returning `False` or `__len__` returning `0`.

- **Go deeper:** [Chapter 5](#5-truthiness-short-circuiting-and-the-walrus-operator-intermediate).
- **Follow-up:** "Why is `if count:` a bug when `0` is valid?" It treats `0` like missing; write `if count is not None:`.

**How do `break`, `continue` and `pass` differ?**

**Short answer.** `break` leaves the innermost loop at once and skips its `else`. `continue` abandons the current iteration and jumps to the next. `pass` does nothing; it is a placeholder where a statement is required.

- **Go deeper:** [Chapter 4](#4-control-flow-and-loops-beginner).
- **Follow-up:** "How do you leave two nested loops?" Put them in a function and `return`, or use a flag.

**What does `range(start, stop, step)` produce?**

**Short answer.** An immutable, lazy sequence of integers starting at `start`, advancing by `step` and stopping before `stop` (`step` defaults to 1, may be negative, never 0). It stores only three numbers, so `range(10**9)` is cheap, and it supports `len()`, indexing, slicing and fast membership tests.

- **Go deeper:** [Chapter 4](#4-control-flow-and-loops-beginner).
- **Follow-up:** "Is a `range` an iterator?" No, it is a reusable sequence; `iter(range(3))` gives an iterator.

### Medium

**What are mutable and immutable types? Give examples of each.**

**Short answer.** Immutable objects cannot change after creation: `int`, `float`, `bool`, `str`, `bytes`, `tuple`, `frozenset`, `None`; operations build new objects. Mutable objects change in place: `list`, `dict`, `set`, `bytearray` and most user-defined class instances. Immutability is shallow: a tuple can hold a list that still changes.

- **Go deeper:** [Chapter 6](#6-mutability-references-and-argument-passing-intermediate).
- **Follow-up:** "What does `t[0] += [3]` do for `t = ([1], 2)`?" The list is extended in place, then storing back into the tuple raises `TypeError`: an error and a changed list.

**How does Python pass arguments: by value or by reference?**

**Short answer.** Neither exactly: Python passes object references by assignment ("call by object reference"). The parameter becomes another name for the caller's object. Mutating it (`items.append(1)`) is visible to the caller; rebinding it (`items = []`) only changes the local name.

- **Go deeper:** [Chapter 6](#6-mutability-references-and-argument-passing-intermediate).
- **Follow-up:** "How do you protect the caller's list?" Copy it (`list(items)`, `copy.deepcopy` for nested data) or accept a tuple.

**What is the difference between `for ... else` and `while ... else`?**

**Short answer.** There is none in behavior: the `else` block runs when the loop ends without `break`, that is when the iterable is exhausted (`for`) or the condition becomes false (`while`). A `break`, `return` or exception skips it. The classic use is search: `else` means "not found".

- **Go deeper:** [Chapter 4](#4-control-flow-and-loops-beginner).
- **Follow-up:** "Does `else` run if the body never executes?" Yes, an empty loop finishes normally.

**How does short-circuit evaluation work with `and` / `or`?**

**Short answer.** `a and b` returns `a` if it is falsy (never evaluating `b`), else `b`. `a or b` returns `a` if it is truthy, else `b`. They return an operand, not necessarily a `bool`. That enables guards (`node is not None and node.value`) and defaults (`name or "anonymous"`), whose pitfall is replacing valid falsy values such as `0`.

- **Go deeper:** [Chapter 5](#5-truthiness-short-circuiting-and-the-walrus-operator-intermediate).
- **Follow-up:** "What do `0 or []`, `[] or 0` and `1 and 2` return?" `[]`, `0` and `2`.

**What is integer caching (small int interning)?**

**Short answer.** CPython keeps one shared object per small integer (-5 to 256), so such values created at run time are the same object: `int("100") is int("100")` is `True` but `int("5000") is int("5000")` is `False`. It is an implementation detail and optimization; compare numbers with `==`, never `is`.

- **Go deeper:** [Chapter 6](#6-mutability-references-and-argument-passing-intermediate).
- **Follow-up:** "Why does `x is 256` warn?" `is` with a literal tests an interpreter detail, so the compiler emits a `SyntaxWarning`.

**What is the walrus operator `:=` and when is it useful?**

**Short answer.** `name := expression` (Python 3.8+) is an assignment expression: it binds the value and returns it, so you avoid computing it twice in a condition, a comprehension or a `while` header: `while chunk := f.read(8192):`, `if (n := len(items)) > 10:`. It has the lowest precedence, so it usually needs parentheses.

- **Go deeper:** [Chapter 5](#5-truthiness-short-circuiting-and-the-walrus-operator-intermediate).
- **Follow-up:** "Where is it not allowed?" A bare `x := 5` statement is a `SyntaxError`; write `x = 5` or `(x := 5)`.

### Hard

**Why does `0.1 + 0.2 != 0.3`? How do you compare floats safely?**

**Short answer.** Floats are IEEE-754 binary64 numbers. `0.1`, `0.2` and `0.3` have no finite binary expansion, so each is stored as the nearest representable double and the sum rounds to `0.30000000000000004`, a different double from the stored `0.3`. Compare with a tolerance (`math.isclose`, adding `abs_tol` when one side can be `0`) and use `Decimal` or `Fraction` for exact decimal or rational results such as money.

- **Go deeper:** [Chapter 7](#7-floats-big-integers-and-match-advanced).
- **Follow-up:** "Why is `math.isclose(1e-10, 0.0)` false?" The default tolerance is relative, so against `0` only `abs_tol` helps.

**Explain how `match` / `case` structural pattern matching works.**

**Short answer.** `match subject:` evaluates the subject once and tries each `case` top to bottom; the first pattern that matches (and whose optional `if` guard holds) runs. Patterns describe shape and bind names: literals, captures, `_`, `|` alternatives, sequences like `[first, *rest]`, mappings like `{"type": "tool_call"}` (extra keys allowed) and class patterns like `Point(x=0, y=y)`. Added in Python 3.10.

- **Go deeper:** [Chapter 7](#7-floats-big-integers-and-match-advanced).
- **Follow-up:** "Why does `case RED:` match everything?" A bare name is a capture pattern; use a dotted name such as `Color.RED` for a constant.

**How does Python handle arbitrarily large integers internally?**

**Short answer.** CPython's `int` is a variable-length object: a sign plus an array of 30-bit "digits" (see `sys.int_info`), allocating as many as the value needs, so only memory limits it. Addition is linear in the number of digits; multiplication and division cost more. Since 3.11, decimal string conversion of huge ints is capped at 4300 digits by default (`sys.set_int_max_str_digits`) to prevent denial-of-service attacks.

- **Go deeper:** [Chapter 7](#7-floats-big-integers-and-match-advanced).
- **Follow-up:** "Is `2**64 + 1` exact?" Yes, with no overflow, only slower arithmetic than fixed-size integers.

## 13. Cheat sheet, common mistakes and further reading

### Cheat sheet

| Topic | Remember |
| --- | --- |
| Names | Assignment binds a name to an object; it never copies |
| `is` / `==` | `==` for values, `is` for `None` |
| Division | `/` float, `//` floors, `%` pairs with `//`, `divmod` gives both |
| Falsy | `None`, `False`, zeros, empty containers |
| `and` / `or` | Return an operand; short-circuit |
| `range` | `range(start, stop, step)`, stop excluded, lazy |
| Loop `else` | Runs when no `break` happened |
| Mutable | `list`, `dict`, `set`; immutable: `int`, `str`, `tuple` |
| Arguments | Object references by assignment |
| Floats | `math.isclose`; `Decimal("0.1")` for money |
| Big ints | No overflow, 4300-digit string limit |

### Common mistakes

1. `b = a` expecting a copy of a list.
2. `is` instead of `==` for numbers and strings.
3. Mutable default arguments (`def f(x=[])`).
4. `value or default` when `0` or `""` is valid.
5. `==` on floats instead of `math.isclose`.
6. Bare `except:` that hides real errors.
7. Using `range(len(items))` instead of looping over items.

### Further reading

- The official Python tutorial and the language reference chapters on data model and expressions.
- The documentation of the `decimal`, `fractions` and `math` modules.
- The next section in this series, the `python` folder [README](../README.md).
