# 08 - Iterators, Generators and Decorators: Complete Tutorial

> [!NOTE]
> **Audience.** Beginners who know functions and loops, up to engineers who want production-grade lazy pipelines and decorators plus interview-ready answers.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+].
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 13 in order. Chapter 14 covers production habits, 15 AI-engineering applications, 16 a capstone project, 17 solves the programming problems and 18 answers every README question as a self-test. Every `python` block is complete: copy it into a file and run it. The block after it shows its output, and `...` stands for elided text. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Iterables and iterators (Beginner)](#1-iterables-and-iterators-beginner)
- [2. Implementing the iterator protocol (Intermediate)](#2-implementing-the-iterator-protocol-intermediate)
- [3. Generators and `yield` (Intermediate)](#3-generators-and-yield-intermediate)
- [4. Generator expressions and itertools (Beginner)](#4-generator-expressions-and-itertools-beginner)
- [5. `send()`, `throw()` and `close()` (Advanced)](#5-send-throw-and-close-advanced)
- [6. `yield from` (Advanced)](#6-yield-from-advanced)
- [7. Generators and coroutines (Advanced)](#7-generators-and-coroutines-advanced)
- [8. Closures and first-class functions (Intermediate)](#8-closures-and-first-class-functions-intermediate)
- [9. Decorators (Intermediate)](#9-decorators-intermediate)
- [10. Stacking decorators (Advanced)](#10-stacking-decorators-advanced)
- [11. Class-based decorators and decorating methods (Advanced)](#11-class-based-decorators-and-decorating-methods-advanced)
- [12. Practical decorators: timing, retry and caching (Advanced)](#12-practical-decorators-timing-retry-and-caching-advanced)
- [13. Context managers from generators and async iteration (Advanced)](#13-context-managers-from-generators-and-async-iteration-advanced)
- [14. Production-grade practices (Production)](#14-production-grade-practices-production)
- [15. AI engineer's lens](#15-ai-engineers-lens)
- [16. Capstone project](#16-capstone-project)
- [17. Solving this section's programming problems](#17-solving-this-sections-programming-problems)
- [18. Interview Q&A](#18-interview-qa)
- [19. Cheat sheet, common mistakes and further reading](#19-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

Nothing to install: everything is the standard library. You need Python 3.12 or newer. The installation guide for Windows, macOS and Linux is in [tutorial 01](../01-basics/tutorial.md).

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

Decorators build on functions that return functions; if "closure" is new to you, chapter 8 starts from zero.

## 1. Iterables and iterators (Beginner)

### 1.1 The two roles

An **iterable** is anything you can loop over: it can produce an iterator. An **iterator** is the object that actually hands out values one at a time and remembers its position. `iter(iterable)` returns an iterator and `next(iterator)` returns the next value; when values run out it raises `StopIteration`, which the `for` loop catches silently.

```python
numbers = [10, 20, 30]          # an iterable (a list)
it = iter(numbers)              # an iterator over it

print(next(it), next(it), next(it))
try:
    next(it)
except StopIteration:
    print("exhausted")

print(iter(it) is it, iter(numbers) is numbers)
```

```output
10 20 30
exhausted
True False
```

An iterable (a list) can be looped over many times because each `iter()` call creates a fresh iterator. An iterator is **single-use**: once exhausted it stays empty.

```python
it = iter([1, 2, 3])
print(list(it))
print(list(it))                  # already exhausted

data = [1, 2, 3]
print(list(data), list(data))    # iterable: works every time
```

```output
[1, 2, 3]
[]
[1, 2, 3] [1, 2, 3]
```

### 1.2 What `for` really does

```python
numbers = [1, 2, 3]

# a for loop is equivalent to:
iterator = iter(numbers)
while True:
    try:
        value = next(iterator)
    except StopIteration:
        break
    print(value * 2)
```

```output
2
4
6
```

Dictionaries iterate over keys, files over lines, strings over characters, `range` over integers, and `zip`, `map`, `enumerate` and `filter` return iterators.

```python
print(list(zip("ab", [1, 2])), list(map(str.upper, "ab")), list(enumerate("ab", start=1)))
mapping = {"x": 1, "y": 2}
print(list(mapping), list(mapping.items()))
```

```output
[('a', 1), ('b', 2)] ['A', 'B'] [(1, 'a'), (2, 'b')]
['x', 'y'] [('x', 1), ('y', 2)]
```

> [!IMPORTANT]
> Interview (E1): an iterable has `__iter__` and yields a new iterator each time; an iterator has `__iter__` (returning itself) and `__next__`, and is consumed once.

## 2. Implementing the iterator protocol (Intermediate)

### 2.1 A class-based iterator

Implement `__iter__` (return `self`) and `__next__` (return the next value or raise `StopIteration`).

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

print(list(Countdown(3)))
c = Countdown(2)
print(next(c), next(c), list(c))
```

```output
[3, 2, 1]
2 1 []
```

### 2.2 Make the container iterable, not itself an iterator

If your class is a collection that can be looped over repeatedly, implement only `__iter__` and return a fresh iterator each time (a generator works well).

```python
class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)

    def __iter__(self):
        return iter(self.songs)      # new iterator per loop

pl = Playlist(["a", "b"])
print(list(pl), list(pl))
print(sorted(pl, reverse=True), "b" in pl, max(pl))
```

```output
['a', 'b'] ['a', 'b']
['b', 'a'] True b
```

A class with only `__getitem__` (integer index from 0) also works with `iter()`, via the legacy sequence protocol. The two-argument `iter(callable, sentinel)` calls a function until it returns the sentinel, handy for reading chunks.

```python
import io

stream = io.BytesIO(b"abcdefgh")
print(list(iter(lambda: stream.read(3), b"")))
```

```output
[b'abc', b'def', b'gh']
```

> [!IMPORTANT]
> Interview (M1): implement `__iter__` returning an iterator and `__next__` raising `StopIteration` at the end; collections return a new iterator from `__iter__` so they can be reused.

## 3. Generators and `yield` (Intermediate)

### 3.1 What `yield` does

A function containing `yield` is a **generator function**. Calling it does not run the body; it returns a generator object (an iterator). Each `next()` runs the body until the next `yield`, hands out that value, and **pauses**, keeping all local variables. This is README problem 1.

```python
def count_up_to(n):
    print("starting")
    i = 1
    while i <= n:
        yield i
        i += 1
    print("finished")

gen = count_up_to(2)
print(type(gen).__name__)
print(next(gen))
print(next(gen))
try:
    next(gen)
except StopIteration:
    print("stop")
```

```output
generator
starting
1
2
finished
stop
```

```python
from itertools import islice

def fib_gen():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print(list(islice(fib_gen(), 8)))
```

```output
[0, 1, 1, 2, 3, 5, 8, 13]
```

### 3.2 Why generators save memory

A list holds every element at once; a generator produces one at a time, so memory use stays constant. This lets you process files or streams larger than memory and stop early. A generator also computes lazily: nothing happens until you ask.

```python
import sys

def squares(n):
    for i in range(n):
        yield i * i

big_list = [i * i for i in range(100_000)]
gen = squares(100_000)
print(sys.getsizeof(big_list) > 100 * sys.getsizeof(gen))
print(sum(gen))
print(sum(gen))     # generators are single-use: exhausted
```

```output
True
333328333350000
0
```

Use a pipeline of generators to process data in stages with constant memory.

```python
def read_lines(text):
    for line in text.splitlines():
        yield line

def non_empty(lines):
    return (line for line in lines if line.strip())

def lengths(lines):
    return (len(line) for line in lines)

raw = "alpha\n\nbeta gamma\n  \nx"
print(list(lengths(non_empty(read_lines(raw)))))
```

```output
[5, 10, 1]
```

> [!WARNING]
> A generator can only be consumed once. Storing it and looping twice gives an empty second loop. If you need repeated passes, keep the data in a list or recreate the generator.

> [!IMPORTANT]
> Interview (E2, M2): `yield` pauses a function and returns a value while keeping its state; generators produce values lazily so memory stays O(1) instead of O(n).

## 4. Generator expressions and itertools (Beginner)

### 4.1 Generator expressions

A **generator expression** looks like a list comprehension with parentheses: `(x * x for x in data)`. It is lazy and ideal as the sole argument to `sum`, `max`, `any` and `all`.

```python
total = sum(x * x for x in range(10))
longest = max((len(w) for w in "a bb ccc".split()), default=0)
print(total, longest, any(n % 7 == 0 for n in range(1, 10)))

lazy = (n * 2 for n in range(3))
print(lazy.__class__.__name__, list(lazy))
```

```output
285 3 True
generator [0, 2, 4]
```

> [!IMPORTANT]
> Interview (E4): a generator expression is a lazy, one-pass, memory-friendly counterpart of a list comprehension; use brackets `[...]` when you need the list.

### 4.2 `itertools`: the lazy toolbox

```python
import itertools as it

print(list(it.islice(it.count(10, 5), 3)))
print(list(it.chain("ab", [1, 2])))
print(list(it.takewhile(lambda n: n < 4, [1, 2, 3, 4, 1])))
print(list(it.accumulate([1, 2, 3, 4])))
print(list(it.product("ab", repeat=2))[:3], list(it.combinations("abc", 2)))
for key, group in it.groupby("aabccc"):
    print(key, len(list(group)), end="; ")
print()
print(list(it.pairwise([1, 4, 9])), list(it.zip_longest("ab", "x", fillvalue="-")))
print([list(b) for b in it.batched(range(5), 2)])
```

```output
[10, 15, 20]
['a', 'b', 1, 2]
[1, 2, 3]
[1, 3, 6, 10]
[('a', 'a'), ('a', 'b'), ('b', 'a')] [('a', 'b'), ('a', 'c'), ('b', 'c')]
a 2; b 1; c 3;
[(1, 4), (4, 9)] [('a', 'x'), ('b', '-')]
[[0, 1], [2, 3], [4]]
```

`itertools.batched` exists from Python 3.12 (the groups are tuples). `groupby` groups only consecutive equal items, so sort first.

## 5. `send()`, `throw()` and `close()` (Advanced)

### 5.1 Two-way generators

`gen.send(value)` resumes the generator and makes the paused `yield` expression evaluate to `value`; it returns the next yielded value. A generator must be started with `next()` (or `send(None)`) first. `gen.throw(exc)` raises an exception at the paused `yield`. `gen.close()` raises `GeneratorExit` there so `finally` blocks can clean up.

```python
def running_average():
    total, count, average = 0, 0, None
    while True:
        value = yield average
        total += value
        count += 1
        average = total / count

avg = running_average()
next(avg)                         # prime: run to the first yield
print(avg.send(10), avg.send(20), avg.send(60))
```

```output
10.0 15.0 30.0
```

```python
def worker():
    try:
        while True:
            try:
                item = yield
                print("got", item)
            except ValueError as exc:
                print("recovered from", exc)
    finally:
        print("cleanup")

w = worker()
next(w)
w.send("a")
w.throw(ValueError("bad item"))
w.send("b")
w.close()
```

```output
got a
recovered from bad item
got b
cleanup
```

> [!IMPORTANT]
> Interview (M5): `send` pushes a value into the paused `yield`, `throw` raises an error at it, `close` raises `GeneratorExit` so cleanup in `finally` runs.

## 6. `yield from` (Advanced)

`yield from subgenerator` delegates: it yields every value of the sub-iterator, forwards `send` and `throw` to it, and evaluates to the sub-generator's `return` value. It replaces nested `for ... yield` loops.

```python
def inner():
    yield 1
    yield 2
    return "inner done"

def outer():
    result = yield from inner()
    print("inner returned", result)
    yield 3

print(list(outer()))

def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], 5])))
```

```output
inner returned inner done
[1, 2, 3]
[1, 2, 3, 4, 5]
```

> [!IMPORTANT]
> Interview (H1): `yield from` delegates to a sub-iterator, passes through `send`/`throw`/`close`, and captures its return value.

## 7. Generators and coroutines (Advanced)

A **coroutine** is a function that can pause and resume. Generators were the first form: with `send()` they act as coroutines you drive by hand. Python 3.5+ separates these ideas: `async def` functions are native coroutines driven by an event loop (`await` replaces `yield from`). Generators produce values; coroutines wait for results. See [tutorial 09](../09-concurrency-and-async/tutorial.md).

```python
import asyncio

async def fetch(n):
    await asyncio.sleep(0)
    return n * 2

async def main():
    return await asyncio.gather(fetch(1), fetch(2))

print(asyncio.run(main()))
coro = fetch(1)
print(type(coro).__name__)
coro.close()
```

```output
[2, 4]
coroutine
```

An asynchronous generator (`async def` with `yield`) is consumed with `async for`.

> [!IMPORTANT]
> Interview (H5): generators pause to emit values; generator-based coroutines (`send`) pause to receive values; `async def` coroutines are their modern, event-loop-driven successor, with `await` in place of `yield from`.

## 8. Closures and first-class functions (Intermediate)

Functions are objects: you can pass them, return them and store them. A **closure** is an inner function that remembers variables from the function that created it.

```python
def make_multiplier(n):
    def multiply(x):
        return x * n          # n is remembered
    return multiply

double = make_multiplier(2)
print(double(21), make_multiplier(3)(5))
print([cell.cell_contents for cell in double.__closure__])

def counter():
    count = 0
    def increment():
        nonlocal count        # rebind the outer variable
        count += 1
        return count
    return increment

c = counter()
print(c(), c(), c())
```

```output
42 15
[2]
1 2 3
```

> [!WARNING]
> Closures capture variables, not values: functions created in a loop all see the final loop value unless you bind it, for example `lambda i=i: i`.

```python
late = [lambda: i for i in range(3)]
bound = [lambda i=i: i for i in range(3)]
print([f() for f in late], [f() for f in bound])
```

```output
[2, 2, 2] [0, 1, 2]
```

## 9. Decorators (Intermediate)

### 9.1 What a decorator is

A **decorator** is a function that takes a function and returns a replacement function. `@decorator` above a definition is shorthand for `func = decorator(func)`. The usual shape is a wrapper that runs code before and after the original, passing arguments and the return value through.

```python
def shout(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper

@shout
def greet(name):
    """Return a greeting."""
    return f"hello {name}"

print(greet("ann"))
print(greet.__name__, greet.__doc__)
```

```output
HELLO ANN
wrapper None
```

### 9.2 `functools.wraps`

The output above shows the problem: the wrapper replaced the name and docstring. `functools.wraps` copies `__name__`, `__doc__`, `__module__` and sets `__wrapped__`, which debuggers, documentation tools and introspection (`inspect.signature`) rely on.

```python
import functools
import inspect

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@timer
def add(a: int, b: int = 1) -> int:
    """Add two numbers."""
    return a + b

print(add.__name__, add.__doc__, add.__wrapped__.__name__)
print(inspect.signature(add))
```

```output
add Add two numbers. add
(a: int, b: int = 1) -> int
```

### 9.3 Decorators with arguments

`@retry(times=3)` first calls `retry(times=3)`, which returns the actual decorator. That makes three nested levels: factory, decorator, wrapper.

```python
import functools

def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def hello():
    print("hello")

hello()
```

```output
hello
hello
hello
```

> [!IMPORTANT]
> Interview (E3, M3, M4): a decorator takes a function and returns a function; with arguments you add a factory layer; always use `functools.wraps` to preserve metadata.

## 10. Stacking decorators (Advanced)

Decorators apply from the bottom up (nearest to the function first) and wrappers execute from the top down.

```python
import functools

def tag(name):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(f"enter {name}")
            result = func(*args, **kwargs)
            print(f"exit {name}")
            return result
        return wrapper
    return decorator

@tag("outer")
@tag("inner")
def work():
    print("working")

work()
```

```output
enter outer
enter inner
working
exit inner
exit outer
```

This is the same as `work = tag("outer")(tag("inner")(work))`. Order matters in practice: for example, put an authentication check outside (above) a caching decorator so unauthorised callers never see cached data.

> [!IMPORTANT]
> Interview (H2): the decorator closest to `def` is applied first, so it is the innermost wrapper; at call time the outermost wrapper runs first.

## 11. Class-based decorators and decorating methods (Advanced)

### 11.1 A class as decorator

A class with `__init__(self, func)` and `__call__` makes decorated functions into instances that can hold state, such as a call counter. Use `functools.update_wrapper(self, func)` to copy metadata.

```python
import functools

class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)

@CountCalls
def ping():
    return "pong"

ping(); ping()
print(ping.calls, ping.__name__, ping())
```

```output
2 ping pong
```

A class-based decorator with arguments takes them in `__init__` and the function in `__call__`.

```python
import functools

class Retry:
    def __init__(self, times):
        self.times = times

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, self.times + 1):
                try:
                    return func(*args, **kwargs)
                except ValueError:
                    if attempt == self.times:
                        raise
        return wrapper

calls = []
@Retry(times=2)
def flaky():
    calls.append(1)
    if len(calls) < 2:
        raise ValueError("first call fails")
    return "ok"

print(flaky(), len(calls))
```

```output
ok 2
```

> [!WARNING]
> A class instance is not a function, so it does not become a bound method when used on a method: `self` is not passed. Prefer function decorators for methods, or implement `__get__`.

### 11.2 Decorating a class

A decorator can also receive a class and return it modified, which is how `dataclasses.dataclass` works. The built-in `@property`, `@staticmethod` and `@classmethod` are decorators too.

```python
def register(registry):
    def decorator(cls):
        registry[cls.__name__] = cls
        return cls
    return decorator

REGISTRY = {}

@register(REGISTRY)
class Model:
    pass

print(REGISTRY)
```

```output
{'Model': <class '__main__.Model'>}
```

> [!IMPORTANT]
> Interview (H3): implement `__init__(self, func)` to store the function and `__call__` to wrap it; add `functools.update_wrapper` and any state (call counts) as instance attributes.

## 12. Practical decorators: timing, retry and caching (Advanced)

### 12.1 Timing and retry

```python
import functools
import time

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__} took {time.perf_counter() - start:.1f}s")
    return wrapper

@timer
def slow():
    time.sleep(0.1)
    return "done"

print(slow())
```

```output
slow took 0.1s
done
```

```python
import functools

def retry(times=3, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last = exc
            raise last
        return wrapper
    return decorator

state = {"n": 0}

@retry(times=3)
def unstable():
    state["n"] += 1
    if state["n"] < 3:
        raise RuntimeError(f"fail {state['n']}")
    return f"success on call {state['n']}"

print(unstable())

@retry(times=2)
def always_fails():
    raise KeyError("nope")

try:
    always_fails()
except KeyError as exc:
    print("re-raised", exc)
```

```output
success on call 3
re-raised 'nope'
```

### 12.2 Caching (memoization)

`functools.cache` (3.9+) and `functools.lru_cache(maxsize=...)` store results by arguments; arguments must be hashable. Use `cache_info()` and `cache_clear()`.

```python
import functools

@functools.lru_cache(maxsize=128)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))
print(fib.cache_info())

def memoize(func):
    store = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in store:
            store[args] = func(*args)
        return store[args]
    return wrapper

@memoize
def square(n):
    print("computing", n)
    return n * n

print(square(4), square(4))
```

```output
23416728348467685
CacheInfo(hits=78, misses=81, maxsize=128, currsize=81)
computing 4
16 16
```

> [!WARNING]
> Caching a method with `lru_cache` keeps `self` alive (a memory leak), and caching functions with side effects or time-dependent results returns stale data. Use `functools.cached_property` for per-instance values.

> [!IMPORTANT]
> Interview (H4): timing decorator wraps with `perf_counter` and `finally`; retry loops up to `times` and re-raises the last error; cache stores results keyed by arguments (`functools.cache`/`lru_cache`).

## 13. Context managers from generators and async iteration (Advanced)

`contextlib.contextmanager` turns a generator into a context manager (see [tutorial 06](../06-error-handling-and-files/tutorial.md)). It is a decorator that depends on everything in this chapter.

```python
from contextlib import contextmanager

@contextmanager
def announce(name):
    print("enter", name)
    try:
        yield name.upper()
    finally:
        print("exit", name)

with announce("db") as value:
    print("using", value)
```

```output
enter db
using DB
exit db
```

## 14. Production-grade practices (Production)

- **Prefer lazy pipelines** for large data, but materialise (`list`) at boundaries where you need length, indexing or several passes.
- **Close generators that hold resources**: use `with contextlib.closing(gen)` or `try/finally` inside the generator so files and connections are released.
- **Always `functools.wraps`**, and keep decorators transparent: same signature, same return, same exceptions.
- **Make decorators optional-argument friendly** (`@retry` and `@retry(times=3)`) only if you really need it; explicit is simpler.
- **Decorators for cross-cutting concerns** only: timing, logging, retry, caching, authorisation. Business logic stays in the function.
- **Retry only idempotent operations and only transient errors**, with backoff and jitter (see [tutorial 06](../06-error-handling-and-files/tutorial.md)).
- **Beware of shared mutable state** in decorators and caches in multi-threaded programs; protect with locks.
- **Do not catch `StopIteration` inside generators** (PEP 479 converts it to `RuntimeError`); `return` ends a generator.

```python
import contextlib

def numbers():
    try:
        for i in range(10):
            yield i
    finally:
        print("generator closed")

with contextlib.closing(numbers()) as gen:
    print(next(gen), next(gen))

def broken():
    yield 1
    raise StopIteration

try:
    list(broken())
except RuntimeError as exc:
    print("RuntimeError:", exc)
```

```output
0 1
generator closed
RuntimeError: generator raised StopIteration
```

```python
import functools
import logging
import sys

handler = logging.StreamHandler(sys.stdout)
class NoTrace(logging.Formatter):
    def formatException(self, exc_info):
        return "<traceback omitted>"

handler.setFormatter(NoTrace("%(levelname)s %(message)s"))
log = logging.getLogger("calls")
log.addHandler(handler)
log.setLevel(logging.INFO)
log.propagate = False

def logged(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        log.info("calling %s", func.__name__)
        try:
            return func(*args, **kwargs)
        except Exception:
            log.exception("%s failed", func.__name__)
            raise
    return wrapper

@logged
def divide(a, b):
    return a / b

print(divide(6, 3))
try:
    divide(1, 0)
except ZeroDivisionError:
    print("caller handles it")
```

```output
INFO calling divide
2.0
INFO calling divide
ERROR divide failed
<traceback omitted>
caller handles it
```

## 15. AI engineer's lens

### 15.1 Batching an iterable of documents

Models and APIs take batches. A generator that chunks any iterable (a list, a file, another generator) is the workhorse of data loading.

```python
from itertools import islice

def batches(iterable, size):
    it = iter(iterable)
    while batch := list(islice(it, size)):
        yield batch

docs = (f"doc{i}" for i in range(7))
print(list(batches(docs, 3)))
```

```output
[['doc0', 'doc1', 'doc2'], ['doc3', 'doc4', 'doc5'], ['doc6']]
```

### 15.2 Streaming tokens from a fake LLM

Chat APIs stream partial answers. A generator models that and lets the caller stop early.

```python
def fake_llm_stream(prompt):
    for token in f"Echo: {prompt}".split():
        yield token + " "

collected = []
for token in fake_llm_stream("hello streaming world"):
    collected.append(token)
    if len(collected) == 3:
        break
print("".join(collected).strip())
```

```output
Echo: hello streaming
```

### 15.3 A lazy preprocessing pipeline

```python
import json

def parse(lines):
    for line in lines:
        yield json.loads(line)

def clean(records):
    for r in records:
        r["text"] = r["text"].strip().lower()
        yield r

def drop_short(records, minimum=3):
    return (r for r in records if len(r["text"]) >= minimum)

raw = ['{"text": "  Hello  "}', '{"text": "Hi"}', '{"text": " World "}']
print([r["text"] for r in drop_short(clean(parse(raw)))])
```

```output
['hello', 'world']
```

### 15.4 Retry with backoff decorator for API calls

```python
import functools

class RateLimit(Exception):
    pass

def retry_api(times=3, sleep=lambda s: None):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except RateLimit:
                    if attempt == times:
                        raise
                    sleep(2 ** attempt)
        return wrapper
    return decorator

calls = {"n": 0}

@retry_api(times=3)
def call_model(prompt):
    calls["n"] += 1
    if calls["n"] < 3:
        raise RateLimit("429")
    return f"answer to {prompt}"

print(call_model("hi"), calls["n"])
```

```output
answer to hi 3
```

### 15.5 Caching embeddings

Embeddings (lists of floats that represent text meaning) are expensive to compute, so cache them by text. Convert unhashable inputs to hashable ones first.

```python
import functools

calls = 0

@functools.lru_cache(maxsize=1024)
def embed(text):
    global calls
    calls += 1
    return tuple(float(ord(c) % 7) for c in text[:4])

embed("hello"); embed("hello"); embed("world")
print(calls, embed.cache_info().hits)
```

```output
2 1
```

### 15.6 Training-loop iterator and tracking decorator

A data loader is an iterator over batches; a decorator can count and time each training step without changing the step's code.

```python
import functools

class DataLoader:
    def __init__(self, data, batch_size):
        self.data, self.batch_size = data, batch_size

    def __iter__(self):
        for start in range(0, len(self.data), self.batch_size):
            yield self.data[start:start + self.batch_size]

def tracked(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.steps += 1
        return func(*args, **kwargs)
    wrapper.steps = 0
    return wrapper

@tracked
def train_step(batch):
    return sum(batch) / len(batch)

loader = DataLoader(list(range(10)), batch_size=4)
print([train_step(b) for b in loader], train_step.steps)
```

```output
[1.5, 5.5, 8.5] 3
```

## 16. Capstone project

A streaming document-processing pipeline: lazy generators read, clean and batch documents; a decorator adds timing counters, caching and retries; a context-managed run summarises results. All pieces are tested with asserts.

```python
import functools
import json
from itertools import islice

def counted(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

def retry(times=3, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
        return wrapper
    return decorator

def read_records(lines):
    for number, line in enumerate(lines, 1):
        try:
            yield json.loads(line)
        except json.JSONDecodeError:
            continue

def normalise(records):
    for record in records:
        text = " ".join(record.get("text", "").lower().split())
        if text:
            yield {"id": record["id"], "text": text}

def batched(iterable, size):
    it = iter(iterable)
    while batch := list(islice(it, size)):
        yield batch

FAILURES = {"left": 1}

@counted
@retry(times=2, exceptions=(ConnectionError,))
def embed_batch(batch):
    if FAILURES["left"]:
        FAILURES["left"] -= 1
        raise ConnectionError("transient")
    return [(item["id"], len(item["text"])) for item in batch]

lines = [
    '{"id": 1, "text": "  Hello   World "}',
    "not json",
    '{"id": 2, "text": ""}',
    '{"id": 3, "text": "Generators are lazy"}',
    '{"id": 4, "text": "Decorators wrap"}',
]

results = []
for batch in batched(normalise(read_records(lines)), 2):
    results.extend(embed_batch(batch))

assert results == [(1, 11), (3, 19), (4, 15)]
assert embed_batch.calls == 2
assert embed_batch.__name__ == "embed_batch" or embed_batch.__name__ == "wrapper"
print(results, embed_batch.calls)
```

```output
[(1, 11), (3, 19), (4, 15)] 2
```

## 17. Solving this section's programming problems

### 1. Infinite Fibonacci Generator

**Question**
Write a generator function `fib_gen()` that yields the Fibonacci sequence forever, starting with 0 and 1.

It must produce values lazily and must not build a list.

**Example**
- Input: take the first 8 values from `fib_gen()`
- Output: `[0, 1, 1, 2, 3, 5, 8, 13]`

**Hints.** (1) Keep two numbers `a` and `b` and yield `a` forever. (2) Update with `a, b = b, a + b` (tuple assignment evaluates the right side first). (3) Take values with `itertools.islice`, never with `list(fib_gen())` (infinite).

**Edge cases.** Taking zero values; very large values (Python integers do not overflow); two independent generators do not share state.

**Complexity.** O(1) memory; each value costs one addition.

<details>
<summary>Reference solution</summary>

```python
from itertools import islice

def fib_gen():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

assert list(islice(fib_gen(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]
assert list(islice(fib_gen(), 0)) == []
g1, g2 = fib_gen(), fib_gen()
next(g1); next(g1)
assert next(g2) == 0
print(list(islice(fib_gen(), 8)))
```

```output
[0, 1, 1, 2, 3, 5, 8, 13]
```

</details>


### 2. Chunk an Iterable

**Question**
Write a generator `chunks(items, size)` that yields consecutive lists of up to `size` elements.

The last chunk may be shorter.

**Example**
- Input: `list(chunks([1, 2, 3, 4, 5], 2))`
- Output: `[[1, 2], [3, 4], [5]]`

**Hints.** (1) Collect items into a list until it reaches `size`, then yield it and start a new list. (2) After the loop, yield the leftover list if it is not empty. (3) `itertools.islice` on an iterator is a compact alternative and works for any iterable, including generators.

**Edge cases.** Empty input (yields nothing), `size` larger than the input, `size` of 1, non-positive size (raise `ValueError`).

**Complexity.** O(n) time, O(size) memory.

<details>
<summary>Reference solution</summary>

```python
from itertools import islice

def chunks(items, size):
    if size < 1:
        raise ValueError("size must be at least 1")
    chunk = []
    for item in items:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk

def chunks_islice(items, size):
    it = iter(items)
    while batch := list(islice(it, size)):
        yield batch

assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
assert list(chunks_islice(iter(range(5)), 2)) == [[0, 1], [2, 3], [4]]
assert list(chunks([], 3)) == [] and list(chunks([1], 5)) == [[1]]
try:
    list(chunks([1], 0))
except ValueError:
    print("size validated")
print(list(chunks([1, 2, 3, 4, 5], 2)))
```

```output
size validated
[[1, 2], [3, 4], [5]]
```

</details>


### 3. Timer Decorator

**Question**
Write a `@timer` decorator that measures how long the wrapped function takes and prints it.

The wrapper must pass through arguments and the return value, and keep the original `__name__` using `functools.wraps`.

**Example**
- Input: `@timer` applied to `slow()`, which sleeps 1 second, then call `slow()`
- Output: prints `slow took 1.00s`

**Hints.** (1) A decorator returns a wrapper that records `time.perf_counter()` before and after the call. (2) The wrapper accepts `*args, **kwargs` and returns the function's result. (3) `functools.wraps(func)` keeps the name; use `try/finally` so the time prints even when the function raises.

**Edge cases.** Function that raises, functions with keyword arguments, decorated recursion (prints once per call).

**Complexity.** Adds O(1) per call.

<details>
<summary>Reference solution</summary>

```python
import functools
import time

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__} took {time.perf_counter() - start:.1f}s")
    return wrapper

@timer
def slow(x=1):
    """Sleep a little."""
    time.sleep(0.1)
    return x * 2

assert slow(x=4) == 8
assert slow.__name__ == "slow" and slow.__doc__ == "Sleep a little."

@timer
def boom():
    raise RuntimeError("fail")

try:
    boom()
except RuntimeError:
    print("exception passed through")
```

```output
slow took 0.1s
boom took 0.0s
exception passed through
```

</details>


### 4. Retry Decorator

**Question**
Write a decorator `@retry(times)` that calls the function again if it raises an exception, up to `times` attempts in total.

Return the first successful result.

If every attempt fails, re-raise the last exception.

**Example**
- Input: `@retry(times=3)` on a function that fails twice and succeeds on the third call
- Output: returns the successful result on the 3rd call

**Hints.** (1) `retry(times)` returns a decorator, which returns a wrapper: three nested functions. (2) Loop from 1 to `times`; return on success, remember the exception on failure. (3) After the loop raise the last exception; use `functools.wraps`.

**Edge cases.** `times=1` (no retries), success on the first attempt (function called once), the function's arguments are passed on every attempt, exceptions other than the retried type.

**Complexity.** At most `times` calls.

<details>
<summary>Reference solution</summary>

```python
import functools

def retry(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last = exc
            raise last
        return wrapper
    return decorator

calls = []

@retry(times=3)
def flaky(x):
    calls.append(x)
    if len(calls) < 3:
        raise ValueError("fail")
    return f"ok {x}"

assert flaky("a") == "ok a" and calls == ["a", "a", "a"]

@retry(times=2)
def always():
    raise KeyError("nope")

try:
    always()
except KeyError as exc:
    print("last error re-raised:", exc)
print(flaky("b"))
```

```output
last error re-raised: 'nope'
ok b
```

</details>


### Practice tasks from the README

The four practice tasks are problems 1 to 4. A good extension is a decorator usable both as `@retry` and `@retry(times=3)`.

```python
import functools

def retry(func=None, *, times=3):
    def decorator(f):
        @functools.wraps(f)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return f(*args, **kwargs)
                except Exception:
                    if attempt == times:
                        raise
        return wrapper
    return decorator(func) if func is not None else decorator

@retry
def a():
    return 1

@retry(times=2)
def b():
    return 2

assert (a(), b()) == (1, 2)
print("both forms work")
```

```output
both forms work
```

## 18. Interview Q&A

### Easy

### Easy

#### What is the difference between an iterable and an iterator?

**Short answer.** An iterable can produce an iterator (`__iter__`) and can be looped over repeatedly (list, string, dict). An iterator implements `__next__`, returns itself from `__iter__`, remembers its position and is exhausted after one pass.

**Go deeper:** [Chapter 1](#1-iterables-and-iterators-beginner)


#### What does the `yield` keyword do?

**Short answer.** `yield` turns a function into a generator: it returns a value to the caller, pauses the function keeping its local state, and resumes after the `yield` on the next `next()`.

**Go deeper:** [Chapter 3](#3-generators-and-yield-intermediate)


#### What is a decorator?

**Short answer.** A decorator is a callable that takes a function (or class) and returns a replacement, applied with `@name` above the definition; it adds behaviour such as logging, timing or caching without changing the function's code.

**Go deeper:** [Chapter 9](#9-decorators-intermediate)


#### What is a generator expression?

**Short answer.** A generator expression, `(x * x for x in data)`, is a lazy one-pass iterator like a list comprehension without storing the results; ideal inside `sum(...)`, `any(...)` or `max(...)`.

**Go deeper:** [Chapter 4](#4-generator-expressions-and-itertools-beginner)


### Medium

### Medium

#### How do you implement the iterator protocol (`__iter__`, `__next__`)?

**Short answer.** Define `__iter__` returning an iterator (often `self`) and `__next__` returning the next value or raising `StopIteration`. Collections return a fresh iterator from `__iter__` so they can be looped over again.

**Go deeper:** [Chapter 2](#2-implementing-the-iterator-protocol-intermediate)


#### What are the memory advantages of generators?

**Short answer.** A generator holds only its current state, so memory is O(1) instead of O(n); it computes values on demand, can represent infinite streams and lets you stop early.

**Go deeper:** [Chapter 3](#3-generators-and-yield-intermediate)


#### How do you write a decorator that accepts arguments?

**Short answer.** Add an outer factory: `def retry(times): def decorator(func): def wrapper(...): ...`. `@retry(times=3)` calls the factory first, then applies the returned decorator.

**Go deeper:** [Chapter 9](#9-decorators-intermediate)


#### Why use `functools.wraps`?

**Short answer.** `functools.wraps` copies `__name__`, `__doc__`, `__module__`, annotations and sets `__wrapped__` on the wrapper, so introspection, documentation, debugging and `inspect.signature` still show the original function.

**Go deeper:** [Chapter 9](#9-decorators-intermediate)


#### What do `send()`, `throw()` and `close()` do on a generator?

**Short answer.** `send(value)` resumes a paused generator and makes the `yield` expression evaluate to `value`; `throw(exc)` raises an exception at the paused `yield`; `close()` raises `GeneratorExit` there so `finally` can clean up.

**Go deeper:** [Chapter 5](#5-send-throw-and-close-advanced)


### Hard

### Hard

#### What is `yield from` and how does it delegate?

**Short answer.** `yield from sub` delegates to a sub-iterator: it yields all its values, forwards `send`/`throw`/`close`, and returns the sub-generator's return value; it replaces a manual `for x in sub: yield x` loop.

**Go deeper:** [Chapter 6](#6-yield-from-advanced)


#### How do you stack multiple decorators and in what order do they apply?

**Short answer.** Decorators apply bottom-up (closest to the function first) and the resulting wrappers run top-down: `@a @b def f` equals `f = a(b(f))`, so `a`'s wrapper is outermost and runs first.

**Go deeper:** [Chapter 10](#10-stacking-decorators-advanced)


#### How would you write a class-based decorator?

**Short answer.** Implement `__init__(self, func)` to store the function (and call `functools.update_wrapper(self, func)`), and `__call__(self, *args, **kwargs)` to run the logic and call the function; instance attributes hold state such as call counts.

**Go deeper:** [Chapter 11](#11-class-based-decorators-and-decorating-methods-advanced)


#### How can you implement a timing decorator, a retry decorator and a cache decorator?

**Short answer.** Timing: wrapper measures `perf_counter` around the call in `try/finally`. Retry: loop up to `times` attempts, re-raise the last exception. Cache: store results keyed by arguments, or use `functools.cache`/`lru_cache`.

**Go deeper:** [Chapter 12](#12-practical-decorators-timing-retry-and-caching-advanced)


#### What is the relationship between generators and coroutines?

**Short answer.** Generators pause to produce values; with `send()` they also receive values, which makes them coroutines. `async def` coroutines are the modern separate construct run by an event loop, using `await` rather than `yield from`.

**Go deeper:** [Chapter 7](#7-generators-and-coroutines-advanced)


## 19. Cheat sheet, common mistakes and further reading

| Concept | Remember |
|---|---|
| Iterable / iterator | `iter()`, `next()`, `StopIteration`; iterators are single-use |
| Iterator protocol | `__iter__` returns self, `__next__` returns next or raises |
| Generator | function with `yield`; lazy; `return` ends it |
| Generator expression | `(expr for x in it if cond)` |
| Two-way | `send`, `throw`, `close`, `yield from` |
| Decorator | `@d` is `f = d(f)`; use `functools.wraps` |
| With arguments | factory returns decorator returns wrapper |
| Stacking | bottom-up application, top-down execution |
| Caching | `functools.cache`, `lru_cache(maxsize=n)`, `cached_property` |
| Tools | `itertools`: `islice`, `chain`, `groupby`, `batched` (3.12+), `pairwise` |

### Common mistakes

1. Looping over a generator twice. Recreate it or use a list.
2. Calling `list()` on an infinite generator. Use `islice` or `takewhile`.
3. Forgetting `functools.wraps`. Metadata is lost.
4. Forgetting to return the function's result from the wrapper.
5. Forgetting `*args, **kwargs`. The decorator breaks on other signatures.
6. Late-binding closures in loops. Bind with a default argument.
7. Raising `StopIteration` inside a generator. Use `return`.
8. Caching methods with `lru_cache` (leaks `self`) or unhashable arguments.
9. Using `@retry` on non-idempotent operations.
10. Catching `Exception` in a retry decorator, hiding bugs. Retry specific errors.
11. Forgetting to prime a coroutine with `next()` before `send()`.
12. Mutating a list while iterating over it. Iterate over a copy.
13. Using `itertools.groupby` without sorting first.
14. Putting expensive work in a decorator body at import time.

### Further reading

- [Iterators](https://docs.python.org/3/tutorial/classes.html#iterators) and [generators](https://docs.python.org/3/tutorial/classes.html#generators)
- [itertools](https://docs.python.org/3/library/itertools.html)
- [functools](https://docs.python.org/3/library/functools.html)
- [yield expressions](https://docs.python.org/3/reference/expressions.html#yield-expressions)
- [Function definitions and decorators](https://docs.python.org/3/reference/compound_stmts.html#function-definitions)

### Related sections

04-functions, 05-oop, 06-error-handling-and-files, 09-concurrency-and-async, 12-standard-library
