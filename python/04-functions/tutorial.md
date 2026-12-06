# 04 - Functions: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who know variables, strings, lists, dictionaries, `if` and `for`, and anyone preparing for function questions in an interview.
> **Python version:** 3.12 or newer. Everything uses the standard library, so there is nothing to install.
> **Self-contained:** every code block is a complete program. Practice questions for this section live in the [README](README.md).

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `python` block yourself and compare your result with the `output` block under it.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the programming problems from the [README](README.md), then compare with chapter 15.

Chapter titles end with a level tag: Beginner, Intermediate, Advanced or Production. In a hurry for an interview? Read chapters 1 to 11 quickly, then chapters 15 and 16.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup](#0-setup)
- [1. Defining and calling functions (Beginner)](#1-defining-and-calling-functions-beginner)
- [2. Defaults, *args and **kwargs (Beginner)](#2-defaults-args-and-kwargs-beginner)
- [3. Keyword-only and positional-only parameters (Intermediate)](#3-keyword-only-and-positional-only-parameters-intermediate)
- [4. The mutable default argument trap (Intermediate)](#4-the-mutable-default-argument-trap-intermediate)
- [5. Scope and the LEGB rule (Intermediate)](#5-scope-and-the-legb-rule-intermediate)
- [6. Closures and late binding (Intermediate)](#6-closures-and-late-binding-intermediate)
- [7. Lambda, map, filter and reduce (Intermediate)](#7-lambda-map-filter-and-reduce-intermediate)
- [8. Type hints for functions (Intermediate)](#8-type-hints-for-functions-intermediate)
- [9. Functions as first-class objects (Intermediate)](#9-functions-as-first-class-objects-intermediate)
- [10. functools: partial, lru_cache and wraps (Advanced)](#10-functools-partial-lru_cache-and-wraps-advanced)
- [11. Recursion and its limits (Advanced)](#11-recursion-and-its-limits-advanced)
- [12. Production-grade practices (Production)](#12-production-grade-practices-production)
- [13. AI engineer's lens](#13-ai-engineers-lens)
- [14. Capstone project](#14-capstone-project)
- [15. Solving this section's programming problems](#15-solving-this-sections-programming-problems)
- [16. Interview Q&A](#16-interview-qa)
- [17. Cheat sheet, common mistakes and further reading](#17-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

You only need Python 3.12 or newer and a text editor. For installing Python and creating a virtual environment, follow [section 01](../01-basics/tutorial.md). Save any example as `demo.py` and run it:

```powershell
py demo.py
```

```bash
python3 demo.py
```

This script prints `True` when your Python is new enough:

```python
import sys

print(sys.version_info >= (3, 12))
```

```output
True
```

## 1. Defining and calling functions (Beginner)

### 1.1 Analogy: a recipe card

A recipe card has a name, a list of ingredients you must bring, steps, and a finished dish. You can cook it any number of times with different ingredients. A **function** is a named, reusable block of code: it takes inputs, does work and hands back a result.

```python
def area(width, height):
    return width * height

print(area(3, 4))
print(area(10, 2))
```

```output
12
20
```

Reading it: `def` starts the definition, `area` is the name, `width` and `height` are the inputs, the indented block is the body, and `return` hands the result back to whoever called the function. Defining a function does not run it; the call `area(3, 4)` does.

### 1.2 Parameters versus arguments

A **parameter** is the name in the definition. An **argument** is the actual value you pass in a call. Arguments can be matched by position or by name:

```python
def describe(name, age, city):
    return f"{name} ({age}) lives in {city}"

print(describe("Ann", 30, "Paris"))
print(describe(city="Rome", name="Ben", age=25))
print(describe("Cara", 41, city="Oslo"))
```

```output
Ann (30) lives in Paris
Ben (25) lives in Rome
Cara (41) lives in Oslo
```

Positional arguments go first, keyword arguments after. A missing, extra or duplicated value raises `TypeError`:

```python
def area(width, height):
    return width * height

try:
    area(3)
except TypeError as error:
    print(error)

try:
    area(3, 4, width=5)
except TypeError as error:
    print(error)
```

```output
area() missing 1 required positional argument: 'height'
area() got multiple values for argument 'width'
```

### 1.3 Return values

Without a `return` statement a function returns `None`. Returning several values really returns one tuple:

```python
def min_max(numbers):
    return min(numbers), max(numbers)

def shout(text):
    print(text.upper())

low, high = min_max([4, 9, 1, 7])
print(low, high)
print(min_max([4, 9, 1, 7]))

result = shout("hi")
print(result)
```

```output
1 9
(1, 9)
HI
None
```

> [!TIP]
> Put a one-line docstring right under the `def`. It becomes `fn.__doc__` and shows up in `help(fn)`:
> `def area(w, h):` then `"""Return the area of a rectangle."""`.

**Common mistake:** printing instead of returning. `print(total)` shows a value on screen, but the caller receives `None` and cannot use it. Return the value; print at the edge of your program. A related trap: `x = items.sort()` makes `x` `None` because `sort` changes the list in place and returns nothing.

**Your turn:** write `is_even(n)` that returns `True` for even numbers and `False` otherwise, then print `is_even(4)` and `is_even(7)`.

<details>
<summary>Answer</summary>

```python
def is_even(n):
    return n % 2 == 0

print(is_even(4))
print(is_even(7))
```

```output
True
False
```

</details>

## 2. Defaults, *args and **kwargs (Beginner)

### 2.1 Default values

**Analogy:** a coffee order. Say nothing and you get a medium; ask for a large and you get a large.

```python
def make_coffee(size="medium", sugar=0):
    return f"{size} coffee with {sugar} sugar"

print(make_coffee())
print(make_coffee("large"))
print(make_coffee(sugar=2))
```

```output
medium coffee with 0 sugar
large coffee with 0 sugar
medium coffee with 2 sugar
```

Parameters with defaults must come after those without. Chapter 4 explains why mutable defaults such as `[]` are dangerous.

### 2.2 `*args`: any number of positional arguments

**Analogy:** a shopping bag. You do not say in advance how many items go in. Python packs the extra positional arguments into a **tuple**.

```python
def sum_all(*args):
    print(type(args), args)
    total = 0
    for number in args:
        total += number
    return total

print(sum_all(1, 2, 3, 4))
print(sum_all())
```

```output
<class 'tuple'> (1, 2, 3, 4)
10
<class 'tuple'> ()
0
```

### 2.3 `**kwargs`: any number of named arguments

`**kwargs` packs extra keyword arguments into a **dict**, which is handy for options you want to pass along.

```python
def build_tag(tag, **attributes):
    pairs = " ".join(f'{key}="{value}"' for key, value in attributes.items())
    return f"<{tag} {pairs}>"

print(build_tag("a", href="/home", title="Home"))
print(build_tag("img", src="cat.png"))
```

```output
<a href="/home" title="Home">
<img src="cat.png">
```

The names `args` and `kwargs` are only a convention. The stars are what matter.

### 2.4 Unpacking in a call

In a call, `*` and `**` do the reverse: they spread a sequence or a dict into separate arguments.

```python
def area(width, height):
    return width * height

size = (3, 4)
options = {"width": 5, "height": 6}
numbers = [1, 2, 3]

print(area(*size))
print(area(**options))
print(max(*numbers), [*numbers, 4], {**options, "height": 10})
```

```output
12
30
3 [1, 2, 3, 4] {'width': 5, 'height': 10}
```

**Common mistake:** forgetting the star. `sum_all([1, 2, 3])` passes one list, so the function receives a tuple holding a list. Write `sum_all(*[1, 2, 3])`.

**Your turn:** write `average(*numbers)` that returns the mean, or `0` when called with nothing.

<details>
<summary>Answer</summary>

```python
def average(*numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(average(2, 4, 9))
print(average())
```

```output
5.0
0
```

</details>

## 3. Keyword-only and positional-only parameters (Intermediate)

### 3.1 Keyword-only: force names at the call site

**Analogy:** a form with labelled boxes. `connect(host, True, False)` tells you nothing, while `connect(host, secure=True, retry=False)` explains itself. Parameters after a bare `*` (or after `*args`) can only be passed by name.

```python
def connect(host, *, secure=True, retries=3):
    return f"{host} secure={secure} retries={retries}"

print(connect("db.local"))
print(connect("db.local", secure=False))

try:
    connect("db.local", False)
except TypeError as error:
    print(error)
```

```output
db.local secure=True retries=3
db.local secure=False retries=3
connect() takes 1 positional argument but 2 were given
```

### 3.2 Positional-only: names are not part of the API

Parameters before a `/` can only be passed by position. Use it when the name is meaningless or you want freedom to rename it later. Built-ins such as `len(obj, /)` work this way.

```python
def clamp(value, low, high, /):
    return max(low, min(value, high))

print(clamp(15, 0, 10))

try:
    clamp(value=15, low=0, high=10)
except TypeError as error:
    print(error)
```

```output
10
clamp() got some positional-only arguments passed as keyword arguments: 'value, low, high'
```

## 4. The mutable default argument trap (Intermediate)

### 4.1 Analogy: one shared notepad

Imagine a restaurant that leaves a single notepad on the counter as the "default order form". Every customer who does not bring their own form writes on the same pad, so the next customer sees the previous orders. A default value behaves like that pad: it is created **once**, when `def` runs, and reused by every call.

```python
def add_item(item, basket=[]):
    basket.append(item)
    return basket

print(add_item("apple"))
print(add_item("pear"))
print(add_item("plum"))
print(add_item.__defaults__)
```

```output
['apple']
['apple', 'pear']
['apple', 'pear', 'plum']
(['apple', 'pear', 'plum'],)
```

Nobody passed a basket, yet the items piled up in the one list stored on the function object.

### 4.2 The fix: default to `None`

Use `None` as a signal for "nothing given" and create a fresh list inside the function.

```python
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket

print(add_item("apple"))
print(add_item("pear"))
print(add_item("plum", ["kiwi"]))
```

```output
['apple']
['pear']
['kiwi', 'plum']
```

Immutable defaults (`0`, `""`, `None`, tuples) are safe because they cannot be changed in place. In a dataclass, write `items: list = field(default_factory=list)`.

> [!NOTE]
> Test with `is None`, not `if not basket`. An empty list the caller passed deliberately is falsy, and `if not basket` would silently replace it.

**Common mistake:** applying the same trap to dicts, sets and objects such as `datetime.now()` as defaults (a timestamp frozen at definition time). Default to `None` and compute inside.

**Your turn:** fix `def tag(name, tags=[])` so that `tag("a")` and `tag("b")` each return their own one-item list.

<details>
<summary>Answer</summary>

```python
def tag(name, tags=None):
    if tags is None:
        tags = []
    tags.append(name)
    return tags

print(tag("a"))
print(tag("b"))
```

```output
['a']
['b']
```

</details>

## 5. Scope and the LEGB rule (Intermediate)

### 5.1 Analogy: looking for a book

You look for a book on your desk first, then in your room's shelf, then in the house library, and finally in the public library. Python looks a name up in four places, in this order: **L**ocal (the current function), **E**nclosing (outer functions), **G**lobal (the module) and **B**uilt-ins (`len`, `print`, ...). The first match wins.

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()
    print(x)

outer()
print(x)
print(len("abc"))
```

```output
local
enclosing
global
3
```

Reading a name from an outer scope works without any declaration. The trouble starts with assignment.

### 5.2 Assignment makes a name local

If a function assigns to a name anywhere in its body, that name is local for the **whole** body. Reading it before the assignment fails:

```python
counter = 0

def increment():
    counter += 1
    return counter

try:
    increment()
except UnboundLocalError as error:
    print(error)
```

```output
cannot access local variable 'counter' where it is not associated with a value
```

### 5.3 `global` and `nonlocal`

`global name` makes assignments target the module-level name. `nonlocal name` targets the nearest enclosing **function's** name.

```python
counter = 0

def increment():
    global counter
    counter += 1

def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    inner()
    return count

increment()
increment()
print(counter)
print(outer())
```

```output
2
2
```

Mutating an object (`items.append(1)`) does not rebind the name, so it needs neither keyword. Only rebinding does.

> [!TIP]
> Prefer returning a value over using `global`. Functions that read and write module-level state are hard to test and surprising to reuse.

**Common mistake:** shadowing a built-in. After `list = [1, 2]` or `sum = 0`, a later `list(...)` or `sum(...)` fails with `TypeError` because your name wins the LEGB lookup. Pick names like `items` and `total`.

**Your turn:** what does this print? Decide first, then check. (The assignment inside `show` creates a separate local `n`.)

<details>
<summary>Answer</summary>

```python
n = 5


def show():
    n = 10
    return n


print(show(), n)
```

```output
10 5
```

</details>

## 6. Closures and late binding (Intermediate)

### 6.1 Analogy: a backpack

A function created inside another function carries a backpack with the outer variables it uses. Even after the outer function has returned, the inner function still has the backpack. That pairing is a **closure**.

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor

    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5), triple(5))
print(double.__closure__[0].cell_contents)
```

```output
10 15
2
```

`factor` is a **free variable**: not local to `multiply`, yet remembered. Each call to `make_multiplier` makes a fresh backpack, so `double` and `triple` do not interfere.

### 6.2 Private state with `nonlocal`

A closure can hold state that nothing outside can touch. This is a tiny class without the `class`.

```python
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter

a = make_counter()
b = make_counter()
print(a(), a(), a())
print(b())
```

```output
1 2 3
1
```

### 6.3 Late binding: the loop trap

A closure remembers the **variable**, not its value at that moment. The variable is looked up when the function **runs**.

```python
functions = []
for i in range(3):
    functions.append(lambda: i)

print([f() for f in functions])
```

```output
[2, 2, 2]
```

All three lambdas share one `i`, which is 2 when the loop ends. Two common fixes: bind the current value as a default argument, or use a factory function (or `functools.partial`).

```python
from functools import partial

by_default = [lambda i=i: i for i in range(3)]

def make(i):
    return lambda: i

by_factory = [make(i) for i in range(3)]
by_partial = [partial(int, i) for i in range(3)]

print([f() for f in by_default])
print([f() for f in by_factory])
print([f() for f in by_partial])
```

```output
[0, 1, 2]
[0, 1, 2]
[0, 1, 2]
```

**Common mistake:** creating callbacks in a loop (buttons, scheduled jobs, handlers) with a plain `lambda` and getting the last value every time. Use one of the fixes above.

**Your turn:** write `make_adder(n)` that returns a function adding `n` to its argument, and print `make_adder(10)(5)`.

<details>
<summary>Answer</summary>

```python
def make_adder(n):
    def add(x):
        return x + n

    return add

print(make_adder(10)(5))
```

```output
15
```

</details>

## 7. Lambda, map, filter and reduce (Intermediate)

### 7.1 Lambda: a function with no name

**Analogy:** a sticky note instead of a recipe card, written once and thrown away. `lambda x: x * 2` is an anonymous function whose body is a single expression (no statements, no annotations). It shines as a short argument, such as a sort key:

```python
products = [("pen", 3.5), ("book", 12.0), ("cap", 8.25)]

print(sorted(products, key=lambda item: item[1]))
print(max(products, key=lambda item: item[1]))
```

```output
[('pen', 3.5), ('cap', 8.25), ('book', 12.0)]
('book', 12.0)
```

If it needs a name, a docstring or more than one expression, write a `def`. PEP 8 discourages `f = lambda x: x` because tracebacks then show `<lambda>` instead of a useful name.

### 7.2 `map` and `filter`, versus comprehensions

`map(f, items)` applies `f` to every item; `filter(p, items)` keeps items where `p` is true. Both return **lazy iterators**, which produce values on demand and can be consumed only once.

```python
numbers = [1, 2, 3, 4, 5, 6]

squares = map(lambda n: n * n, numbers)
evens = filter(lambda n: n % 2 == 0, numbers)
print(list(squares))
print(list(squares))
print(list(evens))

print([n * n for n in numbers])
print([n for n in numbers if n % 2 == 0])
```

```output
[1, 4, 9, 16, 25, 36]
[]
[2, 4, 6]
[1, 4, 9, 16, 25, 36]
[2, 4, 6]
```

The second `list(squares)` is empty because the iterator was already used up. Comprehensions say the same thing without `lambda` and are the usual choice. `map` reads well when you already have a named function: `map(str.strip, lines)`.

### 7.3 `reduce`: fold many values into one

`functools.reduce(f, items, start)` combines items from left to right: `f(f(f(start, a), b), c)`.

```python
from functools import reduce

numbers = [1, 2, 3, 4]
print(reduce(lambda total, n: total + n, numbers, 0))
print(reduce(lambda total, n: total * n, numbers, 1))
print(reduce(lambda a, b: a + b, [], 0))
```

```output
10
24
0
```

Always pass the start value: without it, `reduce` on an empty list raises `TypeError`. For sums and products, `sum()` and `math.prod()` are clearer.

**Common mistake:** reading a `map` result twice or printing it directly. `print(map(...))` shows `<map object ...>`; wrap it in `list()`.

**Your turn:** use `filter` and `map` to get the squares of the odd numbers in `[1, 2, 3, 4, 5]`.

<details>
<summary>Answer</summary>

```python
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda n: n * n, filter(lambda n: n % 2 == 1, numbers)))
print(result)
```

```output
[1, 9, 25]
```

</details>

## 8. Type hints for functions (Intermediate)

### 8.1 Analogy: labels on the ingredient jars

Labels do not stop anyone from putting salt in the sugar jar, but they help the next cook and the tools that check your kitchen. **Type hints** describe what a function expects and returns.

```python
def repeat(text: str, times: int = 2) -> str:
    return text * times

print(repeat("ab"))
print(repeat.__annotations__)
```

```output
abab
{'text': <class 'str'>, 'times': <class 'int'>, 'return': <class 'str'>}
```

### 8.2 Optional values, unions and callables

`X | None` means "an `X` or nothing". `Callable[[int], int]` means "a function taking an int and returning an int".

```python
from collections.abc import Callable

def find_user(user_id: int) -> str | None:
    users = {1: "Ann", 2: "Ben"}
    return users.get(user_id)

def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))

print(find_user(1), find_user(9))
print(apply_twice(lambda n: n + 3, 10))
```

```output
Ann None
16
```

### 8.3 Hints are not enforced

Python ignores annotations at run time. A static checker such as mypy or pyright reads them before you run the code; the interpreter does not.

```python
def double(n: int) -> int:
    return n * 2

print(double("ab"))
```

```output
abab
```

**Common mistake:** assuming `n: int` validates anything. If input comes from outside your program (a file, an API, a user), check it explicitly, as chapter 12 shows.

**Your turn:** annotate `def full_name(first, last)` so both parameters and the result are strings, and print `full_name("Ann", "Lee")`.

<details>
<summary>Answer</summary>

```python
def full_name(first: str, last: str) -> str:
    return f"{first} {last}"


print(full_name("Ann", "Lee"))
```

```output
Ann Lee
```

</details>

## 9. Functions as first-class objects (Intermediate)

### 9.1 Analogy: tools on a pegboard

A hammer on a pegboard is not hammering anything yet. You can pick it up, hand it to someone or put it in a different spot. In Python a function is an object like any other: you can store it in a variable, pass it as an argument, return it from another function, or keep it in a list or dict.

```python
def shout(text):
    return text.upper()

def whisper(text):
    return text.lower()

def apply(func, text):
    return func(text)

speak = shout
print(speak("Hello"))
print(apply(whisper, "Hello"))
print(shout.__name__, callable(shout), type(shout).__name__)
```

```output
HELLO
hello
shout True function
```

`apply(whisper, ...)` passes the function itself: no parentheses. Writing `whisper()` would call it first and pass its result.

### 9.2 Dispatch tables

Instead of a long `if / elif` chain, map names to functions.

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

operations = {"add": add, "sub": subtract, "mul": lambda a, b: a * b}

def calculate(op, a, b):
    if op not in operations:
        raise ValueError(f"unknown operation: {op}")
    return operations[op](a, b)

print(calculate("add", 6, 3))
print(calculate("mul", 6, 3))

try:
    calculate("pow", 6, 3)
except ValueError as error:
    print(error)
```

```output
9
18
unknown operation: pow
```

Adding a new operation is one new dictionary entry instead of another branch.

### 9.3 Composition

Because functions are values, you can build new functions from old ones. `compose(f, g)` returns a function that computes `f(g(x))`.

```python
def compose(f, g):
    def composed(x):
        return f(g(x))

    return composed

add_one = lambda x: x + 1
times_two = lambda x: x * 2

print(compose(add_one, times_two)(5))
print(compose(times_two, add_one)(5))
```

```output
11
12
```

The right-hand function runs first, as in maths. Objects with a `__call__` method are also callable; `callable(obj)` tells you whether something can be called.

**Common mistake:** `Thread(target=work())` or `button.on_click(handler())` calls the function immediately and passes its result. Pass `work`, not `work()`.

**Your turn:** build a dispatch dict `converters` mapping `"upper"` to `str.upper` and `"title"` to `str.title`, and print `converters["title"]("ada lovelace")`.

<details>
<summary>Answer</summary>

```python
converters = {"upper": str.upper, "title": str.title}
print(converters["title"]("ada lovelace"))
```

```output
Ada Lovelace
```

</details>

## 10. functools: partial, lru_cache and wraps (Advanced)

### 10.1 `partial`: pre-fill some arguments

**Analogy:** a stamp with the date already set. `functools.partial(f, ...)` makes a new function with some arguments fixed in advance.

```python
from functools import partial

def power(base, exponent):
    return base**exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)
print(square(5), cube(5))
print(square.func.__name__, square.keywords)
```

```output
25 125
power {'exponent': 2}
```

`partial` is also the clean fix for late binding in loops (chapter 6).

### 10.2 `lru_cache`: remember results

**Analogy:** a cheat sheet. The first time you work out an answer you write it down; next time you just read it. `lru_cache` does that for a function's return values, keyed by its arguments. LRU means that when the cache is full, the Least Recently Used entry is dropped.

```python
from functools import lru_cache

calls = 0

@lru_cache(maxsize=None)
def slow_square(n):
    global calls
    calls += 1
    return n * n

print(slow_square(9), slow_square(9), slow_square(9))
print("real calls:", calls)
print(slow_square.cache_info())
```

```output
81 81 81
real calls: 1
CacheInfo(hits=2, misses=1, maxsize=None, currsize=1)
```

`functools.cache` is the same as `lru_cache(maxsize=None)`.

> [!WARNING]
> Cache only **pure** functions (same input, same output, no side effects) whose arguments are **hashable**. Passing a list raises `TypeError: unhashable type`; pass a tuple instead. An unbounded cache also grows forever, so set `maxsize` for long-running programs.

### 10.3 `wraps`: keep the original identity

A wrapper function (the core of a decorator) replaces the original, and with it the name and docstring. `functools.wraps` copies them over.

```python
from functools import wraps

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}{args}")
        return func(*args, **kwargs)

    return wrapper

@log_calls
def add(a, b):
    """Add two numbers."""
    return a + b

print(add(2, 3))
print(add.__name__, "-", add.__doc__)
```

```output
calling add(2, 3)
5
add - Add two numbers.
```

`@log_calls` above `def add` is shorthand for `add = log_calls(add)`. Section 08 covers decorators in depth.

**Common mistake:** a decorator without `@wraps`. Debuggers, `help()` and tracebacks then show `wrapper` instead of your function.

**Your turn:** use `partial` to build `to_binary` from `int` so that `to_binary("101")` returns 5.

<details>
<summary>Answer</summary>

```python
from functools import partial

to_binary = partial(int, base=2)
print(to_binary("101"))
```

```output
5
```

</details>

## 11. Recursion and its limits (Advanced)

### 11.1 Analogy: Russian nesting dolls

To count the dolls, open one, add 1, and ask the same question of the doll inside. When you reach a solid doll, stop. A **recursive** function calls itself on a smaller problem and needs a **base case** that stops the chain.

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def countdown(n):
    if n == 0:
        print("liftoff")
        return
    print(n)
    countdown(n - 1)

print(factorial(5))
countdown(3)
```

```output
120
3
2
1
liftoff
```

Each call gets its own frame on the call stack, with its own `n`. The frames pile up until the base case answers, then unwind.

### 11.2 The recursion limit and no tail-call optimization

Python stops runaway recursion at a limit, about 1000 frames by default, raising `RecursionError`. A **tail call** is a call that is the very last thing a function does; some languages reuse the frame for it. CPython deliberately does not, partly to keep full tracebacks and simple frames, so deep recursion must become a loop.

```python
import sys

def depth(n):
    return 0 if n == 0 else 1 + depth(n - 1)

print(sys.getrecursionlimit())
print(depth(500))

try:
    depth(100_000)
except RecursionError as error:
    print("RecursionError:", error)
```

```output
1000
500
RecursionError: maximum recursion depth exceeded
```

> [!WARNING]
> `sys.setrecursionlimit(n)` only moves the guard rail. Go too high and the interpreter itself can crash from a real stack overflow.

### 11.3 Memoization

A loop avoids the depth limit entirely, and naive recursion can also repeat work. `fib(n)` calls `fib(n - 1)` and `fib(n - 2)`, which overlap massively, so the cost doubles with each step. Caching fixes that:

```python
from functools import lru_cache

def slow_fib(n):
    return n if n < 2 else slow_fib(n - 1) + slow_fib(n - 2)

@lru_cache(maxsize=None)
def fast_fib(n):
    return n if n < 2 else fast_fib(n - 1) + fast_fib(n - 2)

print(slow_fib(20))
print(fast_fib(80))
```

```output
6765
23416728348467685
```

`slow_fib(20)` already makes over 20,000 calls; `slow_fib(50)` would take hours. `fast_fib(80)` makes 81.

**Common mistake:** forgetting the base case or never moving toward it, which ends in `RecursionError`. Ask two questions of every recursive function: what stops it, and does each call get closer?

**Your turn:** write a recursive `total(items)` that sums a list without using `sum`, with `total([])` returning 0.

<details>
<summary>Answer</summary>

```python
def total(items):
    if not items:
        return 0
    return items[0] + total(items[1:])


print(total([1, 2, 3, 4]))
print(total([]))
```

```output
10
0
```

</details>

## 12. Production-grade practices (Production)

### 12.1 One job per function, a pure core and a thin shell

A **pure** function depends only on its arguments and has no side effects, so it is trivial to test. Keep the logic pure and put input and output in a thin outer layer.

```python
def parse_price(text: str) -> float:
    """Convert '$1,234.50' to 1234.5."""
    return float(text.replace("$", "").replace(",", ""))

def total_price(lines: list[str]) -> float:
    return round(sum(parse_price(line) for line in lines), 2)

def main():
    print(f"Total: {total_price(['$1,234.50', '$20.00', '$5.25'])}")

main()
```

```output
Total: 1259.75
```

### 12.2 Clear signatures and validation at the boundary

Make options keyword-only, hint the types, and check input where it enters your program, then trust it inside. Raise an exception for bad input instead of returning a magic value.

```python
def discount(price: float, *, percent: float) -> float:
    """Return price after a percentage discount."""
    if price < 0:
        raise ValueError(f"price must be >= 0, got {price}")
    if not 0 <= percent <= 100:
        raise ValueError(f"percent must be 0-100, got {percent}")
    return round(price * (1 - percent / 100), 2)

print(discount(80, percent=25))

try:
    discount(80, percent=125)
except ValueError as error:
    print("rejected:", error)
```

```output
60.0
rejected: percent must be 0-100, got 125
```

Production checklist: small functions, a docstring that says what and why, keyword-only options, no mutable defaults, no hidden global state, and tests.

## 13. AI engineer's lens

AI code is mostly small functions glued together. Two patterns come up constantly: pipelines and retries. (Caching with `lru_cache` from chapter 10 is the third.)

### 13.1 Pipelines: compose steps and bind options with `partial`

```python
from functools import partial, reduce

def clean(text: str) -> str:
    return " ".join(text.split())

def truncate(text: str, *, limit: int) -> str:
    return text[:limit]

def pipeline(*steps):
    return lambda value: reduce(lambda acc, step: step(acc), steps, value)

prepare = pipeline(str.lower, clean, partial(truncate, limit=20))
print(prepare("  Hello   WORLD,   this is a   long   prompt  "))
```

```output
hello world, this is
```

### 13.2 Retry flaky calls with a higher-order function

```python
from functools import wraps

def retry(times: int):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as error:
                    print(f"attempt {attempt} failed: {error}")
                    if attempt == times:
                        raise

        return wrapper

    return decorator

state = {"calls": 0}

@retry(times=3)
def call_api():
    state["calls"] += 1
    if state["calls"] < 3:
        raise ConnectionError("timeout")
    return "ok"

print(call_api())
```

```output
attempt 1 failed: timeout
attempt 2 failed: timeout
ok
```

> [!TIP]
> Real retry code adds a delay with exponential backoff and a cap, and only retries errors that are safe to repeat.

## 14. Capstone project

Build a tiny **tool registry**, the heart of most AI agents. A decorator registers functions; `call_tool` takes a JSON request from a model, checks the arguments against the function's signature and runs it. It uses closures (the registry), decorators with `wraps`, `inspect`, `*args`/`**kwargs`, and error handling.

```python
import inspect
import json
from functools import wraps

TOOLS = {}

def tool(func):
    """Register a function as a callable tool."""
    TOOLS[func.__name__] = func

    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper

@tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b

@tool
def shout(text: str, times: int = 1) -> str:
    """Upper-case a text and repeat it."""
    return " ".join([text.upper()] * times)

def call_tool(request: str) -> str:
    data = json.loads(request)
    name, arguments = data["tool"], data.get("arguments", {})
    if name not in TOOLS:
        return f"error: unknown tool {name!r}"
    try:
        inspect.signature(TOOLS[name]).bind(**arguments)
    except TypeError as error:
        return f"error: bad arguments ({error})"
    return str(TOOLS[name](**arguments))

requests = [
    '{"tool": "add", "arguments": {"a": 2, "b": 3}}',
    '{"tool": "shout", "arguments": {"text": "hi", "times": 2}}',
    '{"tool": "add", "arguments": {"a": 2}}',
    '{"tool": "delete_all"}',
]
for request in requests:
    print(call_tool(request))
```

```output
5
HI HI
error: bad arguments (missing a required argument: 'b')
error: unknown tool 'delete_all'
```

Ideas to extend it: describe each tool to the model from `inspect.signature` and its docstring, convert argument types using the annotations, and add the `retry` decorator.

> [!CAUTION]
> Never run `eval` on model output, and only expose tools you are happy for the model to call. A registry with an allow-list, as above, is the safe shape.

## 15. Solving this section's programming problems

### 1. Memoized Fibonacci

**Hints:** the plain recursive definition recomputes the same values over and over. Cache the results so each `n` is computed once.

**Edge cases:** `fib(0) = 0`, `fib(1) = 1`; reject negative input; very large `n` hits the recursion limit with a recursive version (use a loop beyond about 900).

<details>
<summary>Reference solution</summary>

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(0), fib(1), fib(10))
print(fib(50))
```

```output
0 1 55
12586269025
```

</details>

### 2. Variadic Sum

**Hints:** `*args` arrives as a tuple, so you can loop over it or hand it to `sum`.

**Edge cases:** no arguments returns `0` (`sum` of an empty tuple is `0`); floats work; passing one list needs `sum_all(*numbers)`.

<details>
<summary>Reference solution</summary>

```python
def sum_all(*args):
    return sum(args)

print(sum_all(1, 2, 3, 4))
print(sum_all())
print(sum_all(*[5, 6]), sum_all(0.5, 0.25))
```

```output
10
0
11 0.75
```

</details>

### 3. Counter Using Closure

**Hints:** keep `count` in the enclosing function and rebind it in the inner function with `nonlocal`. Each call to `make_counter` creates a new `count`.

**Edge cases:** two counters must not share state; the first call returns `1`, not `0`.

<details>
<summary>Reference solution</summary>

```python
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter

c = make_counter()
d = make_counter()
print(c(), c(), c())
print(d())
```

```output
1 2 3
1
```

</details>

### 4. Function Composition

**Hints:** return an inner function that calls `g` first, then `f`.

**Edge cases:** the order matters (`compose(f, g)(x)` is `f(g(x))`); the composed function should accept any single argument the inner function accepts.

<details>
<summary>Reference solution</summary>

```python
def compose(f, g):
    def composed(x):
        return f(g(x))

    return composed

print(compose(lambda x: x + 1, lambda x: x * 2)(5))
print(compose(lambda x: x * 2, lambda x: x + 1)(5))
```

```output
11
12
```

</details>

## 16. Interview Q&A

Answer in this order: the short answer first, then a detail or example if the interviewer keeps asking. The questions are copied from the section [README](README.md).

### Easy

**What is the difference between parameters and arguments?**

A parameter is the name in the function definition (`width` in `def area(width, height)`). An argument is the value you pass in a call (`3` in `area(3, 4)`). Each call binds arguments to parameters by position, by name, or from defaults. Mismatches raise `TypeError`. See [chapter 1](#1-defining-and-calling-functions-beginner).

**What do `*args` and `**kwargs` do?**

In a `def`, `*args` collects extra positional arguments into a tuple and `**kwargs` collects extra keyword arguments into a dict. In a call, `*` and `**` unpack a sequence or dict into arguments. The names are convention; the stars matter. Order: `def f(a, /, b, *args, c, **kwargs)`. See [chapter 2](#2-defaults-args-and-kwargs-beginner).

**What is a lambda function and when should you use one?**

`lambda x: x * 2` is an anonymous function whose body is one expression. Use it for short throwaway functions passed as arguments, such as `sorted(items, key=lambda i: i.price)`. If it needs a name, a docstring or several statements, write a `def`. See [chapter 7](#7-lambda-map-filter-and-reduce-intermediate).

**What does a function return if there is no `return` statement?**

`None`. Reaching the end of the body, or a bare `return`, gives `None`. That is why `x = my_list.sort()` leaves `x` as `None`. `return 1, 2` returns one tuple. See [chapter 1](#1-defining-and-calling-functions-beginner).

### Medium

**Why is a mutable default argument (`def f(x=[])`) dangerous?**

Defaults are evaluated once, when `def` runs, and stored on the function. Every call that omits the argument shares that one list, so changes leak between calls. Default to `None` and create the list inside (`if x is None: x = []`). Immutable defaults are safe. See [chapter 4](#4-the-mutable-default-argument-trap-intermediate).

**Explain the LEGB scope rule. What do `global` and `nonlocal` do?**

Names are looked up in Local, Enclosing, Global and Built-in scopes, in that order. Assigning to a name inside a function makes it local for the whole body (hence `UnboundLocalError` on `count += 1`). `global x` makes assignments target the module-level `x`; `nonlocal x` targets the nearest enclosing function's `x`. See [chapter 5](#5-scope-and-the-legb-rule-intermediate).

**What is a closure? Give an example.**

A closure is a function that remembers variables from the enclosing function where it was defined, even after that function returned. Example: `def make_counter(): count = 0; def inc(): nonlocal count; count += 1; return count; return inc`. Each `make_counter()` call gets its own private `count`. See [chapter 6](#6-closures-and-late-binding-intermediate).

**What are keyword-only and positional-only parameters?**

Parameters after a bare `*` (or `*args`) are keyword-only: callers must name them. Parameters before `/` are positional-only: callers cannot name them. Keyword-only avoids boolean traps; positional-only keeps parameter names out of the public API. See [chapter 3](#3-keyword-only-and-positional-only-parameters-intermediate).

**How do `map`, `filter` and `reduce` work? Compare with comprehensions.**

`map(f, xs)` applies `f` to each item and `filter(p, xs)` keeps items where `p` is true; both return lazy, single-use iterators. `functools.reduce(f, xs, start)` folds all items into one value. A list comprehension (`[f(x) for x in xs if p(x)]`) does map and filter in one readable expression and is usually preferred. See [chapter 7](#7-lambda-map-filter-and-reduce-intermediate).

### Hard

**What is late binding in closures and how do you fix it in a loop?**

A closure looks up its free variables when it runs, not when it is defined. Lambdas created in a loop all see the loop variable's final value (`[lambda: i for i in range(3)]` returns `2, 2, 2`). Fix it by binding the value at creation: `lambda i=i: i`, a factory function, or `functools.partial`. See [chapter 6](#6-closures-and-late-binding-intermediate).

**How does recursion depth work in Python? Why is there no tail-call optimization?**

Each call adds a frame to the call stack, and CPython raises `RecursionError` at a limit of about 1000 frames (`sys.getrecursionlimit()`). CPython does not eliminate tail calls, a choice by Guido van Rossum and the core team, who value complete tracebacks and simple, predictable frames. Convert deep recursion to a loop or an explicit stack; do not just raise the limit. See [chapter 11](#11-recursion-and-its-limits-advanced).

**What is `functools.partial` and `functools.lru_cache`?**

`partial(f, *args, **kwargs)` returns a new callable with some arguments pre-filled (`partial(int, base=2)`). `lru_cache(maxsize=...)` memoizes a function by its arguments and evicts the least recently used entry when full; `cache_info()` shows hits and misses. Use it only for pure functions with hashable arguments. See [chapter 10](#10-functools-partial-lru_cache-and-wraps-advanced).

**Are functions first-class objects? What can you do with that?**

Yes. A function is an object, so you can assign it to a variable, store it in a list or dict, pass it as an argument, return it from a function and give it attributes. That enables callbacks, dispatch tables, decorators, closures and composition. See [chapter 9](#9-functions-as-first-class-objects-intermediate).

## 17. Cheat sheet, common mistakes and further reading

### Parameter kinds

| Kind | Written as | Caller passes it | Collected into |
|---|---|---|---|
| Positional-only | names before `/` | by position | one value each |
| Normal | plain names | by position or name | one value each |
| Variadic positional | `*args` | extra positional arguments | a `tuple` |
| Keyword-only | names after `*` or `*args` | by name | one value each |
| Variadic keyword | `**kwargs` | extra named arguments | a `dict` |

### Scope and tools

| Topic | Rule |
|---|---|
| Lookup order | Local, Enclosing, Global, Built-in |
| Assignment in a function | makes the name local unless `global` or `nonlocal` is declared |
| Closure variables | looked up when the function runs (late binding) |
| `map`, `filter` | lazy, single-use iterators |
| `reduce` | pass the start value |
| `partial` | pre-fills arguments |
| `lru_cache` | pure functions and hashable arguments only |
| `wraps` | keeps name and docstring on a wrapper |

### Common mistakes

1. Mutable default argument (`def f(x=[])`): default to `None` ([chapter 4](#4-the-mutable-default-argument-trap-intermediate)).
2. Printing instead of returning: return the value ([chapter 1](#1-defining-and-calling-functions-beginner)).
3. Using the result of an in-place method such as `list.sort()`: it is `None`.
4. Assigning to an outer name without `global` or `nonlocal`: `UnboundLocalError` ([chapter 5](#5-scope-and-the-legb-rule-intermediate)).
5. Late binding in a loop: use `lambda i=i: i` or a factory ([chapter 6](#6-closures-and-late-binding-intermediate)).
6. Calling when you meant to pass: `target=work()` instead of `target=work` ([chapter 9](#9-functions-as-first-class-objects-intermediate)).
7. Shadowing built-ins such as `list` or `sum` ([chapter 5](#5-scope-and-the-legb-rule-intermediate)).
8. Forgetting the star when unpacking: `sum_all(*numbers)` ([chapter 2](#2-defaults-args-and-kwargs-beginner)).
9. Boolean flags by position: make them keyword-only ([chapter 3](#3-keyword-only-and-positional-only-parameters-intermediate)).
10. Caching impure functions or passing unhashable arguments to `lru_cache` ([chapter 10](#10-functools-partial-lru_cache-and-wraps-advanced)).
11. Recursion without a base case, or too deep: use a loop ([chapter 11](#11-recursion-and-its-limits-advanced)).
12. Expecting type hints to be enforced at run time ([chapter 8](#8-type-hints-for-functions-intermediate)).

### Further reading

- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: more on defining functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions)
- [Language reference: resolution of names](https://docs.python.org/3/reference/executionmodel.html#resolution-of-names)
- [functools module](https://docs.python.org/3/library/functools.html)

### Related sections

- [01 - Basics](../01-basics/tutorial.md): setup, variables and control flow.
- Section 08: decorators and generators in depth.
- Section 10: recursion and memoization on algorithm problems.
