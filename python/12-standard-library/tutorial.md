# 12 - Python Standard Library: Complete Tutorial

> [!NOTE]
> **Audience.** Beginners who know the language basics, up to engineers who want to use the "batteries included" standard library fluently in production and interviews.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+].
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 13 in order. Chapter 14 covers production habits, 15 AI-engineering applications, 16 a capstone project, 17 solves the programming problems and 18 answers every README question as a self-test. Every `python` block is complete: copy it into a file and run it. The block after it shows its output, and `...` stands for elided text. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Dates and times: datetime and zoneinfo (Beginner)](#1-dates-and-times-datetime-and-zoneinfo-beginner)
- [2. os, sys, shutil and the environment (Beginner)](#2-os-sys-shutil-and-the-environment-beginner)
- [3. random, secrets, math, statistics, decimal (Beginner)](#3-random-secrets-math-statistics-decimal-beginner)
- [4. json, re, text tools (Beginner)](#4-json-re-text-tools-beginner)
- [5. itertools and functools (Intermediate)](#5-itertools-and-functools-intermediate)
- [6. collections, dataclasses and enum (Intermediate)](#6-collections-dataclasses-and-enum-intermediate)
- [7. argparse and logging (Intermediate)](#7-argparse-and-logging-intermediate)
- [8. pathlib, glob and tempfile (Intermediate)](#8-pathlib-glob-and-tempfile-intermediate)
- [9. subprocess: run other programs safely (Intermediate)](#9-subprocess-run-other-programs-safely-intermediate)
- [10. heapq and bisect (Advanced)](#10-heapq-and-bisect-advanced)
- [11. typing: Protocol, TypedDict, Generic (Advanced)](#11-typing-protocol-typeddict-generic-advanced)
- [12. pickle, hashlib and serialization (Advanced)](#12-pickle-hashlib-and-serialization-advanced)
- [13. More modules worth knowing (Intermediate)](#13-more-modules-worth-knowing-intermediate)
- [14. Production-grade practices (Production)](#14-production-grade-practices-production)
- [15. AI engineer's lens](#15-ai-engineers-lens)
- [16. Capstone project](#16-capstone-project)
- [17. Solving this section's programming problems](#17-solving-this-sections-programming-problems)
- [18. Interview Q&A](#18-interview-qa)
- [19. Cheat sheet, common mistakes and further reading](#19-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

Everything here is in the standard library, with one exception: on Windows the `zoneinfo` module needs the `tzdata` package because Windows has no built-in time-zone database. Install it into your virtual environment (see [tutorial 07](../07-modules-and-packages/tutorial.md)).

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install tzdata
```

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install tzdata
```

Explore any module from the REPL with `help(module)`, `dir(module)` and the official documentation at docs.python.org/3/library/.

## 1. Dates and times: datetime and zoneinfo (Beginner)

### 1.1 The datetime types

| Type | Holds |
|---|---|
| `date` | year, month, day |
| `time` | hour, minute, second, microsecond |
| `datetime` | date and time (naive or timezone-aware) |
| `timedelta` | a duration |

```python
from datetime import date, datetime, timedelta

d = date(2024, 1, 31)
print(d.isoformat(), d.weekday(), d.strftime("%d %B %Y"))
print(d + timedelta(days=30), d.replace(day=1))
dt = datetime.strptime("2024-03-05 14:30", "%Y-%m-%d %H:%M")
print(dt.isoformat(), dt.hour, dt.strftime("%b %d, %I:%M %p"))
print(datetime.fromisoformat("2024-03-05T14:30:00") == dt)
```

```output
2024-01-31 2 31 January 2024
2024-03-01 2024-01-01
2024-03-05T14:30:00 14 Mar 05, 02:30 PM
True
```

Differences of dates give a `timedelta`. This is README problem 1.

```python
from datetime import date

def days_between(a, b):
    return (date.fromisoformat(b) - date.fromisoformat(a)).days

print(days_between("2024-01-01", "2024-03-01"), days_between("2024-03-01", "2024-01-01"))
```

```output
60 -60
```

### 1.2 Time zones: do it correctly

A **naive** datetime has no time zone and is ambiguous; an **aware** datetime carries one. Rules: store and compute in UTC, convert to local time only for display, and always attach zones with `zoneinfo` (the IANA database, e.g. `"America/New_York"`), never by adding hours by hand because daylight-saving rules change. Avoid `datetime.utcnow()` (deprecated) and use `datetime.now(timezone.utc)`.

<!-- requires: tzdata -->
```python
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

utc = datetime(2024, 3, 10, 6, 30, tzinfo=timezone.utc)
ny = ZoneInfo("America/New_York")
print(utc.astimezone(ny).isoformat())

before = datetime(2024, 3, 10, 1, 30, tzinfo=ny)
after = before + timedelta(hours=1)           # wall-clock arithmetic ignores the DST jump
print(after.isoformat(), (after.astimezone(timezone.utc) - before.astimezone(timezone.utc)))

print(datetime.now(timezone.utc).tzinfo)
```

```output
2024-03-10T01:30:00-05:00
2024-03-10T02:30:00-05:00 1:00:00
UTC
```

> [!WARNING]
> Adding a `timedelta` to an aware datetime does wall-clock arithmetic and can land on a time that does not exist (spring forward) or is ambiguous (fall back). Convert to UTC, do the arithmetic, convert back. Mixing naive and aware datetimes raises `TypeError`. Python's `datetime` has no leap seconds.

> [!IMPORTANT]
> Interview (E1, H3): `date`, `time`, `datetime`, `timedelta`; parse with `strptime` or `fromisoformat`; store UTC, use `zoneinfo.ZoneInfo` for conversions and attach tzinfo instead of using naive datetimes.

## 2. os, sys, shutil and the environment (Beginner)

`sys` talks to the interpreter (arguments, path, exit, streams, version); `os` talks to the operating system (environment, processes, directories); `shutil` copies, moves and archives trees; `platform` identifies the machine.

```python
import os
import platform
import sys

print(sys.version_info >= (3, 12), type(sys.argv).__name__, sys.platform in {"win32", "linux", "darwin"})
print(os.name in {"nt", "posix"}, platform.system() in {"Windows", "Linux", "Darwin"})
os.environ["APP_MODE"] = "test"
print(os.environ.get("APP_MODE"), os.environ.get("MISSING", "default"), os.getenv("MISSING") is None)
print(os.cpu_count() >= 1, os.sep in "/\\", os.path.basename("/a/b/c.txt"))
sys.stdout.write("written to stdout\n")
sys.stderr.write("")
```

```output
True list True
True True
test default True
True True c.txt
written to stdout
```

```python
import os
import shutil
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "src").mkdir()
    (root / "src" / "a.txt").write_text("hello", encoding="utf-8")
    shutil.copytree(root / "src", root / "copy")
    shutil.move(root / "copy" / "a.txt", root / "copy" / "b.txt")
    archive = shutil.make_archive(str(root / "bundle"), "zip", root / "src")
    print(sorted(p.name for p in (root / "copy").iterdir()), Path(archive).suffix)
    print(shutil.which("python") is not None, shutil.disk_usage(root).total > 0)
    shutil.rmtree(root / "copy")
    print(os.path.exists(root / "copy"))
```

```output
['b.txt'] .zip
True True
False
```

`sys.exit(code)` ends the program with an exit code, `sys.path` and `sys.modules` drive imports (tutorial 07), `sys.getsizeof` reports object size, `sys.stdin` reads input. Prefer `pathlib` for paths and `argparse` for arguments.

> [!IMPORTANT]
> Interview (E2): `os` for operating-system interaction (environment, files, processes), `sys` for interpreter state (argv, path, exit, streams, version).

## 3. random, secrets, math, statistics, decimal (Beginner)

### 3.1 random

`random` is a deterministic pseudo-random generator: seeding it makes sequences reproducible, which is essential for experiments and tests. Create your own `random.Random(seed)` instance instead of relying on the shared global one.

```python
import random

rng = random.Random(42)
print(rng.random() < 1, rng.randint(1, 6), rng.choice("abc"))
print(rng.sample(range(10), 3), rng.choices(["a", "b"], weights=[9, 1], k=3))
items = [1, 2, 3, 4]
rng.shuffle(items)
print(items, rng.gauss(0, 1) is not None)
print(random.Random(1).random() == random.Random(1).random())
```

```output
True 1 c
[4, 3, 8] ['a', 'a', 'a']
[4, 2, 3, 1] True
True
```

> [!CAUTION]
> `random` is not secure: its output is predictable. For tokens, passwords and keys use `secrets` (`secrets.token_hex(16)`, `secrets.choice`, `secrets.compare_digest`).

```python
import secrets

token = secrets.token_urlsafe(16)
print(len(token) >= 16, secrets.compare_digest("abc", "abc"), len(secrets.token_hex(8)))
```

```output
True True 16
```

### 3.2 Numbers: math, statistics, decimal, fractions

```python
import math
import statistics
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

print(math.sqrt(16), math.floor(-2.5), math.ceil(2.1), math.gcd(12, 18), math.isclose(0.1 + 0.2, 0.3))
print(math.comb(5, 2), math.factorial(5), math.hypot(3, 4), math.log2(8), math.isqrt(17))
data = [2, 4, 4, 4, 5, 5, 7, 9]
print(statistics.mean(data), statistics.median(data), statistics.mode(data), round(statistics.stdev(data), 3))
print(Decimal("0.1") + Decimal("0.2"), Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
print(Fraction(1, 3) + Fraction(1, 6), round(2.5), round(3.5))
```

```output
4.0 -3 3 6 True
10 120 5.0 3.0 4
5 4.5 4 2.138
0.3 2.68
1/2 2 4
```

> [!IMPORTANT]
> Interview (E3): `random` is seeded and pseudo-random (use `random.Random(seed)` for reproducibility; `secrets` for security); use `Decimal` for money and `math.isclose` for float comparison.

## 4. json, re, text tools (Beginner)

### 4.1 json

`json.loads(text)` parses a string and `json.load(file)` reads a file; `dumps` and `dump` write. Objects become dicts, arrays lists, `null` is `None`. Invalid input raises `json.JSONDecodeError` (a `ValueError`). More options and file formats are in [tutorial 06](../06-error-handling-and-files/tutorial.md).

```python
import json

text = '{"name": "Ann", "tags": ["a", "b"], "score": 9.5, "active": true, "extra": null}'
data = json.loads(text)
print(data["tags"][1], data["active"], data["extra"])
print(json.dumps(data, indent=2, sort_keys=True)[:40].replace("\n", " "))
try:
    json.loads("{'single': 'quotes'}")
except json.JSONDecodeError as exc:
    print("invalid JSON at column", exc.colno)
```

```output
b True None
{   "active": true,   "extra": null,   "
invalid JSON at column 2
```

### 4.2 Regular expressions with re

A **regular expression** describes a text pattern. Use raw strings (`r"..."`). Core functions: `search` (first match anywhere), `match` (at the start), `fullmatch` (whole string), `findall`, `finditer`, `sub`, `split`, `compile`. Groups `(...)` capture, `(?P<name>...)` names them, `?` after a quantifier makes it non-greedy.

```python
import re

log = "2024-03-05 ERROR disk full; 2024-03-06 INFO ok"
print(re.findall(r"\d{4}-\d{2}-\d{2}", log))
m = re.search(r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<level>[A-Z]+)", log)
print(m.group("date"), m.group("level"), m.span())
print(re.sub(r"\s+", " ", "too   many    spaces"), re.split(r"[;,]\s*", "a; b,c"))
print(re.fullmatch(r"[\w.+-]+@[\w-]+\.[\w.]+", "ann@example.com") is not None)
pattern = re.compile(r"(\w+)@(\w+)\.com", re.IGNORECASE)
print(pattern.sub(r"\2:\1", "Ann@Example.com"), re.findall(r"<.+?>", "<a><b>"))
```

```output
['2024-03-05', '2024-03-06']
2024-03-05 ERROR (0, 16)
too many spaces ['a', 'b', 'c']
True
Example:Ann ['<a>', '<b>']
```

> [!WARNING]
> Nested quantifiers such as `(a+)+$` can take exponential time on crafted input (ReDoS). Keep patterns simple and bound input length for untrusted text.

### 4.3 Text helpers

```python
import difflib
import string
import textwrap

print(textwrap.fill("The quick brown fox jumps over the lazy dog", width=20))
print(string.ascii_lowercase[:5], string.Template("Hello $name").substitute(name="Ann"))
print(difflib.get_close_matches("pyhton", ["python", "pytest", "java"], n=1))
print(list(difflib.unified_diff(["a", "b"], ["a", "c"], lineterm=""))[2:])
```

```output
The quick brown fox
jumps over the lazy
dog
abcde Hello Ann
['python']
['@@ -1,2 +1,2 @@', ' a', '-b', '+c']
```

> [!IMPORTANT]
> Interview (E4): `json.loads`/`json.load` parse; failures raise `JSONDecodeError`; mention what JSON cannot represent (tuples, sets, datetimes).

## 5. itertools and functools (Intermediate)

### 5.1 itertools

`itertools` provides fast, lazy building blocks for loops.

```python
from itertools import chain, combinations, groupby, islice, permutations, product, count, accumulate, starmap

print(list(chain([1, 2], "ab")), list(combinations([1, 2, 3], 2)))
print(list(permutations("abc", 2))[:3], list(product([0, 1], repeat=2)))
rows = sorted([("a", 1), ("b", 2), ("a", 3)])
print({k: [v for _, v in g] for k, g in groupby(rows, key=lambda r: r[0])})
print(list(islice(count(5), 3)), list(accumulate([1, 2, 3, 4])), list(starmap(pow, [(2, 3), (3, 2)])))
```

```output
[1, 2, 'a', 'b'] [(1, 2), (1, 3), (2, 3)]
[('a', 'b'), ('a', 'c'), ('b', 'a')] [(0, 0), (0, 1), (1, 0), (1, 1)]
{'a': [1, 3], 'b': [2]}
[5, 6, 7] [1, 3, 6, 10] [8, 9]
```

`combinations` (README problem 2) emits tuples in the order of the input, without repeats; `permutations` cares about order; `product` is the Cartesian product; `groupby` groups only consecutive equal keys, so sort first.

### 5.2 functools

- **`reduce(func, iterable, initial)`** folds a sequence into one value (`reduce(operator.mul, nums, 1)`); often a plain loop or `sum`/`math.prod` is clearer.
- **`cache` / `lru_cache(maxsize)`** memoise results by arguments (hashable); `cache` is unbounded, `lru_cache` evicts the least recently used.
- **`singledispatch`** chooses a function implementation by the type of the first argument (function overloading by type).
- **`partial`** freezes some arguments; **`wraps`** copies metadata in decorators; **`cached_property`** computes an attribute once per instance; **`total_ordering`** fills in comparison methods.

```python
import operator
from functools import cache, partial, reduce, singledispatch

print(reduce(operator.mul, [1, 2, 3, 4], 1), reduce(lambda acc, x: acc + [x * 2], [1, 2], []))

@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(60), fib.cache_info().currsize)

@singledispatch
def describe(x):
    return f"object {x!r}"

@describe.register
def _(x: int):
    return f"int {x}"

@describe.register
def _(x: list):
    return f"list of {len(x)}"

print(describe(3), describe([1, 2]), describe("s"))
square = partial(pow, exp=2)
print(square(7))
```

```output
24 [2, 4]
1548008755920 61
int 3 list of 2 object 's'
49
```

> [!IMPORTANT]
> Interview (M1, H1): `chain`, `groupby`, `product`, `combinations` build lazy iterators; `reduce` folds, `cache` memoises, `singledispatch` dispatches on the argument type.

## 6. collections, dataclasses and enum (Intermediate)

### 6.1 collections

| Type | Purpose |
|---|---|
| `Counter` | count hashables; `most_common`, arithmetic |
| `defaultdict` | dict with a default factory for missing keys |
| `deque` | O(1) appends and pops at both ends, `maxlen` |
| `namedtuple` | tuple with named fields |
| `OrderedDict` | ordering methods such as `move_to_end` |
| `ChainMap` | layered lookup across several dicts |

```python
from collections import ChainMap, Counter, defaultdict, deque, namedtuple

lines = ["ERROR a", "INFO b", "ERROR c"]
print(Counter(line.split()[0] for line in lines))
print(Counter("mississippi").most_common(2), Counter("aab") + Counter("abc"))
groups = defaultdict(list)
for word in ["apple", "avocado", "banana"]:
    groups[word[0]].append(word)
print(dict(groups))
window = deque(maxlen=3)
for n in range(5):
    window.append(n)
print(list(window), ChainMap({"a": 1}, {"a": 0, "b": 2})["b"])
Point = namedtuple("Point", "x y")
print(Point(1, 2), Point(1, 2)._replace(x=9))
```

```output
Counter({'ERROR': 2, 'INFO': 1})
[('i', 4), ('s', 4)] Counter({'a': 3, 'b': 2, 'c': 1})
{'a': ['apple', 'avocado'], 'b': ['banana']}
[2, 3, 4] 2
Point(x=1, y=2) Point(x=9, y=2)
```

### 6.2 dataclasses and enum

A **dataclass** generates `__init__`, `__repr__` and `__eq__` from annotated fields (`frozen=True` for immutability, `field(default_factory=list)` for mutable defaults, `slots=True` for memory). An **Enum** defines a fixed set of named constants.

```python
from dataclasses import dataclass, field, asdict
from enum import Enum, auto

class Status(Enum):
    ACTIVE = auto()
    DONE = auto()

@dataclass(frozen=True, order=True)
class Task:
    priority: int
    title: str = field(compare=False)
    tags: tuple = ()

tasks = [Task(2, "b"), Task(1, "a", ("x",))]
print(sorted(tasks)[0], asdict(tasks[0]), Status["DONE"].value, Status(1).name)
```

```output
Task(priority=1, title='a', tags=('x',)) {'priority': 2, 'title': 'b', 'tags': ()} 2 ACTIVE
```

> [!IMPORTANT]
> Interview (M2): `Counter`, `defaultdict`, `deque`, `namedtuple`, `OrderedDict`, `ChainMap` add counting, default values, fast ends, named fields and ordered or layered mappings.

## 7. argparse and logging (Intermediate)

`argparse` builds command-line interfaces: positional arguments, options with defaults and types, flags, choices, subcommands and automatic `--help`; errors print usage and exit with code 2. More patterns (console scripts, `main(argv)`) are in [tutorial 07](../07-modules-and-packages/tutorial.md).

```python
import argparse

parser = argparse.ArgumentParser(prog="organize", description="Sort files into folders")
parser.add_argument("path", help="folder to organize")
parser.add_argument("--by", choices=["extension", "date"], default="extension")
parser.add_argument("-n", "--dry-run", action="store_true")
parser.add_argument("--limit", type=int, default=100)

args = parser.parse_args(["downloads", "--by", "date", "-n", "--limit", "5"])
print(args.path, args.by, args.dry_run, args.limit)
try:
    parser.parse_args(["--by", "size"])
except SystemExit as exc:
    print("exit code", exc.code)
```

```output
downloads date True 5
usage: organize [-h] [--by {extension,date}] [-n] [--limit LIMIT] path
organize: error: argument --by: invalid choice: 'size' (choose from 'extension', 'date')
exit code 2
```

`logging` (levels, handlers, formatters) is explained in [tutorial 11](../11-testing-and-debugging/tutorial.md).

> [!IMPORTANT]
> Interview (M3): create an `ArgumentParser`, `add_argument` for each input (type, default, choices, `action="store_true"`), call `parse_args`; errors exit with status 2.

## 8. pathlib, glob and tempfile (Intermediate)

`pathlib.Path` is the modern file-system API (details in [tutorial 06](../06-error-handling-and-files/tutorial.md)). `rglob("*.py")` lists files recursively; `glob("*.txt")` does one level; `fnmatch` matches names against patterns.

```python
from pathlib import Path
import fnmatch
import tempfile

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    for name in ("a.py", "docs/b.py", "docs/c.md", "docs/deep/d.py"):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x", encoding="utf-8")
    print(sorted(p.relative_to(root).as_posix() for p in root.rglob("*.py")))
    print(sorted(p.name for p in root.glob("*")), [p.suffix for p in sorted(root.rglob("*")) if p.is_file()])
    print(fnmatch.filter(["a.py", "b.md", "c.py"], "*.py"))
    sizes = sum(p.stat().st_size for p in root.rglob("*") if p.is_file())
    print(sizes)
```

```output
['a.py', 'docs/b.py', 'docs/deep/d.py']
['a.py', 'docs'] ['.py', '.py', '.md', '.py']
['a.py', 'c.py']
4
```

> [!IMPORTANT]
> Interview (M4): `pathlib.Path` objects; `p.rglob("*.ext")` for recursive search, `p.glob` for one level, `p.iterdir()` for direct children, `Path.walk()` [3.12+] for directory trees.

## 9. subprocess: run other programs safely (Intermediate)

`subprocess.run` starts another program. Safe usage: pass the command as a **list** (no shell), set `check=True` to raise on failure, `capture_output=True, text=True` to read output, `timeout=` to avoid hanging, and use `sys.executable` to call the same Python.

```python
import subprocess
import sys

result = subprocess.run([sys.executable, "-c", "print('hello from child')"],
                        capture_output=True, text=True, timeout=10, check=True)
print(result.stdout.strip(), result.returncode)

try:
    subprocess.run([sys.executable, "-c", "import sys; sys.exit(3)"], check=True)
except subprocess.CalledProcessError as exc:
    print("failed with", exc.returncode)

try:
    subprocess.run([sys.executable, "-c", "import time; time.sleep(5)"], timeout=0.3)
except subprocess.TimeoutExpired:
    print("timed out and killed")
```

```output
hello from child 0
failed with 3
timed out and killed
```

> [!CAUTION]
> `shell=True` with a string built from user input allows **command injection**: a filename such as `x; rm -rf ~` becomes a second command. Use argument lists. When you must build a shell string, quote every piece with `shlex.quote`; `shlex.split` splits a string the way a shell would.

```python
import shlex

user_input = "report.txt; echo INJECTED"
print(shlex.quote(user_input))
print(shlex.split("grep -i 'hello world' file.txt"))
print(["ls", user_input])      # as a list element it is one harmless argument
```

```output
'report.txt; echo INJECTED'
['grep', '-i', 'hello world', 'file.txt']
['ls', 'report.txt; echo INJECTED']
```

> [!IMPORTANT]
> Interview (M5): `subprocess.run([...], check=True, capture_output=True, text=True, timeout=...)`; avoid `shell=True` with untrusted input to prevent command injection.

## 10. heapq and bisect (Advanced)

`heapq` implements a **min-heap** on a plain list: `heappush` and `heappop` are O(log n), `heapify` is O(n), `nsmallest` and `nlargest` select k items without sorting everything (O(n log k)); a heap is the basis of priority queues and schedulers. Store `(priority, counter, item)` tuples so equal priorities do not compare the items. `bisect` does binary search on a sorted list: `bisect_left`, `bisect_right` find insertion points in O(log n), `insort` inserts keeping order.

```python
import bisect
import heapq
import itertools

nums = [5, 1, 8, 3, 2]
print(heapq.nsmallest(3, nums), heapq.nlargest(2, nums))

heap, counter = [], itertools.count()
for priority, task in [(2, "write"), (1, "plan"), (2, "test")]:
    heapq.heappush(heap, (priority, next(counter), task))
print([heapq.heappop(heap)[2] for _ in range(3)])

grades = [60, 70, 80, 90]
def letter(score):
    return "FDCBA"[bisect.bisect(grades, score)]
print([letter(s) for s in (55, 70, 95)], bisect.bisect_left([1, 2, 2, 3], 2))
sorted_list = [1, 3, 5]
bisect.insort(sorted_list, 4)
print(sorted_list)
```

```output
[1, 2, 3] [8, 5]
['plan', 'write', 'test']
['F', 'C', 'A'] 1
[1, 3, 4, 5]
```

> [!IMPORTANT]
> Interview (H2): `heapq` gives O(log n) priority-queue operations and k-smallest selection; `bisect` gives O(log n) search and ordered insertion on sorted lists.

## 11. typing: Protocol, TypedDict, Generic (Advanced)

Type hints document intent and let tools (mypy, pyright, editors) find bugs; they are not enforced at run time. Core ideas: `list[int]`, `dict[str, int]`, `X | None` (3.10+), `Callable`, `Protocol` (structural typing: any object with the right methods fits, "duck typing for type checkers"), `TypedDict` (a dict with known keys), `Generic` or the [3.12+] `class Box[T]:` syntax (reusable typed containers), `Literal`, `Final`, `Self`, `@overload`, `TypeVar` and `TYPE_CHECKING`.

```python
from typing import Callable, Literal, Protocol, TypedDict, runtime_checkable

@runtime_checkable
class Speaker(Protocol):
    def speak(self) -> str: ...

class Dog:
    def speak(self) -> str:
        return "woof"

def talk(x: Speaker) -> str:
    return x.speak()

class User(TypedDict):
    name: str
    age: int

class Box[T]:                      # PEP 695 generic class syntax, Python 3.12+
    def __init__(self, item: T) -> None:
        self.item = item

    def get(self) -> T:
        return self.item

def first[T](items: list[T]) -> T:
    return items[0]

user: User = {"name": "Ann", "age": 30}
mode: Literal["r", "w"] = "r"
apply: Callable[[int], int] = lambda n: n + 1
print(talk(Dog()), isinstance(Dog(), Speaker), user["name"], Box(5).get(), first(["a", "b"]), apply(1), mode)
```

```output
woof True Ann 5 a 2 r
```

Check types with `python -m pip install mypy` then `mypy file.py`; see the typing documentation for the full list. [3.14+] annotations are evaluated lazily by default.

> [!IMPORTANT]
> Interview (H4): `Protocol` is structural typing, `TypedDict` types dictionary shapes, `Generic[T]` (or `class C[T]` on 3.12+) parameterises containers; all are checked by static tools, not at run time.

## 12. pickle, hashlib and serialization (Advanced)

`pickle` serialises almost any Python object to bytes (`dumps`) and back (`loads`). It stores instructions the interpreter executes while rebuilding the object, which includes calling arbitrary callables via `__reduce__`. Therefore unpickling data from an untrusted source can run arbitrary code.

```python
import pickle

data = {"a": [1, 2, 3], "b": (4, 5), "c": {6, 7}}
blob = pickle.dumps(data)
print(pickle.loads(blob) == data, type(blob).__name__)

class Harmless:
    def __reduce__(self):
        return (print, ("code ran while unpickling",))   # a real attacker would run a shell command

pickle.loads(pickle.dumps(Harmless()))
```

```output
True bytes
code ran while unpickling
```

> [!CAUTION]
> Never call `pickle.loads` (or `torch.load` without `weights_only=True`, or `joblib.load`) on data you did not produce. Use JSON, MessagePack, protobuf or safetensors for data that crosses a trust boundary, and sign or hash files you do load.

```python
import hashlib
import hmac

print(hashlib.sha256(b"hello").hexdigest()[:16], hashlib.md5(b"x", usedforsecurity=False).hexdigest()[:8])
key, message = b"secret", b"payload"
signature = hmac.new(key, message, "sha256").hexdigest()
print(hmac.compare_digest(signature, hmac.new(key, message, "sha256").hexdigest()))
```

```output
2cf24dba5fb0a30e 9dd4e461
True
```

Other serialisation modules: `json` (text, safe), `marshal` (internal), `shelve` (dict-like persistent store), `sqlite3` (relational storage), `csv`, `struct` (binary layouts).

> [!IMPORTANT]
> Interview (H5): pickle serialises objects by recording how to rebuild them; unpickling can execute arbitrary code, so only unpickle trusted data.

## 13. More modules worth knowing (Intermediate)

```python
import sqlite3
import time
import zipfile
import io
import urllib.parse

conn = sqlite3.connect(":memory:")
conn.execute("create table users(id integer primary key, name text)")
conn.executemany("insert into users(name) values (?)", [("ann",), ("bob",)])   # parameters, never string formatting
print(conn.execute("select name from users order by id").fetchall())
conn.close()

buf = io.BytesIO()
with zipfile.ZipFile(buf, "w") as z:
    z.writestr("a.txt", "hello")
print(zipfile.ZipFile(buf).namelist())
print(urllib.parse.urlparse("https://example.com/a/b?q=1&x=2").netloc, urllib.parse.parse_qs("q=1&x=2"))
start = time.perf_counter()
print(time.perf_counter() - start >= 0, time.monotonic() > 0)
```

```output
[('ann',), ('bob',)]
['a.txt']
example.com {'q': ['1'], 'x': ['2']}
True True
```

| Module | Use |
|---|---|
| `sqlite3` | embedded SQL database (parameterise queries) |
| `urllib`, `http.server` | URLs, simple HTTP client and test server |
| `zipfile`, `tarfile`, `gzip` | archives and compression |
| `csv`, `configparser`, `tomllib` | tabular and config files |
| `time`, `timeit`, `sched` | clocks (`perf_counter`, `monotonic`), benchmarks |
| `uuid`, `base64`, `struct` | ids, encodings, binary data |
| `contextlib`, `weakref`, `abc`, `inspect` | tooling and introspection |
| `unittest`, `doctest`, `pdb`, `cProfile` | testing, debugging, profiling |

## 14. Production-grade practices (Production)

- **Standard library first.** Prefer `pathlib`, `json`, `argparse`, `logging`, `dataclasses`, `collections`, `itertools`, `functools` before adding dependencies; fewer dependencies mean fewer vulnerabilities and upgrades.
- **Time:** store UTC, use aware datetimes and `zoneinfo`, never `utcnow()`; use `time.monotonic()` or `perf_counter()` for durations, not `time.time()`.
- **Secrets and randomness:** `secrets` for tokens, `random.Random(seed)` for experiments, never `random` for security.
- **Subprocesses:** lists not strings, `check=True`, `timeout`, no `shell=True` with untrusted input.
- **Serialisation:** JSON for data that crosses trust boundaries; never unpickle untrusted bytes.
- **Text and encodings:** always pass `encoding="utf-8"`; validate and bound regular expression input.
- **Configuration:** read environment variables with defaults and validation in one place; do not scatter `os.environ` through the code.
- **Logging, not print**, in anything that runs unattended.
- **Know the cost** (see [tutorial 10](../10-algorithms-and-problem-solving/tutorial.md)): `deque` for queues, `set` for membership, `heapq` for top-k.

```python
import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    mode: str
    workers: int
    timeout: float

    @classmethod
    def from_env(cls, env=os.environ):
        mode = env.get("APP_MODE", "dev")
        if mode not in {"dev", "prod"}:
            raise ValueError(f"APP_MODE must be dev or prod, got {mode!r}")
        return cls(mode, int(env.get("APP_WORKERS", "2")), float(env.get("APP_TIMEOUT", "5.0")))

print(Settings.from_env({}))
print(Settings.from_env({"APP_MODE": "prod", "APP_WORKERS": "8"}))
try:
    Settings.from_env({"APP_MODE": "staging"})
except ValueError as exc:
    print(exc)
```

```output
Settings(mode='dev', workers=2, timeout=5.0)
Settings(mode='prod', workers=8, timeout=5.0)
APP_MODE must be dev or prod, got 'staging'
```

## 15. AI engineer's lens

### 15.1 Counting tokens and top terms with Counter

```python
import re
from collections import Counter

docs = ["The model reads the text", "The text is the data", "Data drives the model"]
tokens = [t for d in docs for t in re.findall(r"[a-z]+", d.lower())]
counts = Counter(tokens)
print(counts.most_common(3), len(counts))
```

```output
[('the', 5), ('model', 2), ('text', 2)] 7
```

### 15.2 Reading a JSONL dataset with a dataclass schema

```python
import json
from dataclasses import dataclass

@dataclass
class Example:
    text: str
    label: str

lines = ['{"text": "great", "label": "pos"}', '{"text": "bad", "label": "neg"}', '{"text": "oops"}']
examples, errors = [], 0
for line in lines:
    try:
        examples.append(Example(**json.loads(line)))
    except TypeError:
        errors += 1
print(examples[0], len(examples), errors)
```

```output
Example(text='great', label='pos') 2 1
```

### 15.3 Experiment folders with timestamps and config hashes

```python
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

config = {"lr": 0.001, "epochs": 3, "seed": 42}
digest = hashlib.sha256(json.dumps(config, sort_keys=True).encode("utf-8")).hexdigest()[:8]
stamp = datetime(2026, 1, 5, 9, 30, tzinfo=timezone.utc).strftime("%Y%m%dT%H%M%SZ")
run_dir = Path("runs") / f"{stamp}-{digest}"
print(run_dir.as_posix())
```

```output
runs/20260105T093000Z-d42e535b
```

### 15.4 Reproducible shuffling and batching

```python
import random
from itertools import batched

def make_batches(items, size, seed):
    order = list(items)
    random.Random(seed).shuffle(order)
    return [list(b) for b in batched(order, size)]

print(make_batches(range(7), 3, seed=0) == make_batches(range(7), 3, seed=0), len(make_batches(range(7), 3, seed=0)))
```

```output
True 3
```

`itertools.batched` is available from Python 3.12.

### 15.5 Priority queue for evaluation jobs

```python
import heapq
import itertools

queue, order = [], itertools.count()

def submit(priority, job):
    heapq.heappush(queue, (priority, next(order), job))

for priority, job in [(2, "eval-large"), (0, "smoke-test"), (1, "eval-small"), (1, "eval-medium")]:
    submit(priority, job)
print([heapq.heappop(queue)[2] for _ in range(len(queue))])
```

```output
['smoke-test', 'eval-small', 'eval-medium', 'eval-large']
```

### 15.6 Typed configuration for a model service

```python
from typing import Literal, Protocol, TypedDict

class ModelConfig(TypedDict):
    name: str
    temperature: float
    backend: Literal["local", "api"]

class Model(Protocol):
    def predict(self, text: str) -> str: ...

class EchoModel:
    def __init__(self, config: ModelConfig):
        self.config = config

    def predict(self, text: str) -> str:
        return text.upper() if self.config["temperature"] == 0 else text

def run(model: Model, text: str) -> str:
    return model.predict(text)

print(run(EchoModel({"name": "echo", "temperature": 0.0, "backend": "local"}), "hello"))
```

```output
HELLO
```

## 16. Capstone project

A log analyzer: parse structured log lines with a regular expression, aggregate by level and by hour with `Counter` and `defaultdict`, find the slowest requests with `heapq`, and expose a `main(argv)` command line that prints JSON. The code is one module with assert-based tests that call `main`.

```python
import argparse
import heapq
import io
import json
import re
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from datetime import datetime

LINE = re.compile(r"^(?P<ts>\S+) (?P<level>[A-Z]+) (?P<path>\S+) (?P<ms>\d+)ms$")

def parse(lines):
    for number, line in enumerate(lines, 1):
        m = LINE.match(line)
        if not m:
            yield number, None
            continue
        yield number, {
            "ts": datetime.fromisoformat(m["ts"]),
            "level": m["level"],
            "path": m["path"],
            "ms": int(m["ms"]),
        }

def analyze(lines, top=2):
    levels, per_hour, slow, bad = Counter(), defaultdict(int), [], []
    for number, record in parse(lines):
        if record is None:
            bad.append(number)
            continue
        levels[record["level"]] += 1
        per_hour[record["ts"].strftime("%Y-%m-%d %H:00")] += 1
        slow.append((record["ms"], record["path"]))
    return {
        "levels": dict(levels),
        "per_hour": dict(sorted(per_hour.items())),
        "slowest": heapq.nlargest(top, slow),
        "bad_lines": bad,
    }

def main(argv=None, stdin_lines=None):
    parser = argparse.ArgumentParser(prog="logstat")
    parser.add_argument("--top", type=int, default=2)
    args = parser.parse_args(argv)
    print(json.dumps(analyze(stdin_lines or [], args.top), sort_keys=True))
    return 0

SAMPLE = [
    "2026-01-05T09:01:00 INFO /home 120ms",
    "2026-01-05T09:30:00 ERROR /pay 950ms",
    "garbage line",
    "2026-01-05T10:05:00 INFO /home 80ms",
    "2026-01-05T10:06:00 WARNING /search 400ms",
]

result = analyze(SAMPLE)
assert result["levels"] == {"INFO": 2, "ERROR": 1, "WARNING": 1}
assert result["per_hour"] == {"2026-01-05 09:00": 2, "2026-01-05 10:00": 2}
assert result["slowest"] == [(950, "/pay"), (400, "/search")]
assert result["bad_lines"] == [3]

buffer = io.StringIO()
with redirect_stdout(buffer):
    assert main(["--top", "1"], SAMPLE) == 0
assert json.loads(buffer.getvalue())["slowest"] == [[950, "/pay"]]
print(buffer.getvalue().strip()[:60])
```

```output
{"bad_lines": [3], "levels": {"ERROR": 1, "INFO": 2, "WARNIN
```

## 17. Solving this section's programming problems

### 1. Days Between Dates

**Question**
Given two dates as strings in `YYYY-MM-DD` format, return the number of days between them.

Use the `datetime` module. The result is positive when the second date is later.

**Example**
- Input: `"2024-01-01", "2024-03-01"`
- Output: `60`

**Hints.** (1) Parse each string with `date.fromisoformat` (or `datetime.strptime`). (2) Subtracting two dates gives a `timedelta`. (3) Its `.days` attribute is the answer; the sign is positive when the second date is later, so subtract first from second.

**Edge cases.** Same date (0), reversed order (negative), leap years (2024-02-29), dates years apart.

**Complexity.** O(1).

<details>
<summary>Reference solution</summary>

```python
from datetime import date

def days_between(first, second):
    return (date.fromisoformat(second) - date.fromisoformat(first)).days

assert days_between("2024-01-01", "2024-03-01") == 60
assert days_between("2024-03-01", "2024-01-01") == -60
assert days_between("2024-05-05", "2024-05-05") == 0
assert days_between("2024-02-28", "2024-03-01") == 2
print(days_between("2024-01-01", "2024-03-01"))
```

```output
60
```

</details>


### 2. Combinations

**Question**
Given a list and a number `r`, return all unique combinations of `r` elements, without regard to order.

Use `itertools`.

**Example**
- Input: `list(combinations([1, 2, 3], 2))`
- Output: `[(1, 2), (1, 3), (2, 3)]`

**Hints.** (1) `itertools.combinations(items, r)` yields tuples in input order without repeats. (2) Wrap in `list` to materialise. (3) If the input may contain duplicates, deduplicate first (`sorted(set(items))`) to get unique combinations of values.

**Edge cases.** `r = 0` gives one empty tuple, `r` larger than the list gives none, empty list.

**Complexity.** The output has C(n, r) tuples, so time and space are O(C(n, r) * r).

<details>
<summary>Reference solution</summary>

```python
from itertools import combinations

def unique_combinations(items, r):
    return list(combinations(sorted(set(items)), r))

assert list(combinations([1, 2, 3], 2)) == [(1, 2), (1, 3), (2, 3)]
assert unique_combinations([1, 2, 2, 3], 2) == [(1, 2), (1, 3), (2, 3)]
assert unique_combinations([1, 2], 0) == [()]
assert unique_combinations([1, 2], 3) == []
print(list(combinations([1, 2, 3], 2)))
```

```output
[(1, 2), (1, 3), (2, 3)]
```

</details>


### 3. Log Parser

**Question**
Given log lines that start with a level such as `ERROR` or `INFO`, count how many lines exist for each level.

Use `collections.Counter`.

**Example**
- Input: `["ERROR a", "INFO b", "ERROR c"]`
- Output: `Counter({'ERROR': 2, 'INFO': 1})`

**Hints.** (1) The level is the first word of each line. (2) `line.split(maxsplit=1)[0]` extracts it safely. (3) `Counter(generator)` counts without a manual loop.

**Edge cases.** Empty list, blank lines (skip them), lowercase levels (normalise if needed).

**Complexity.** O(n).

<details>
<summary>Reference solution</summary>

```python
from collections import Counter

def count_levels(lines):
    return Counter(line.split(maxsplit=1)[0] for line in lines if line.strip())

result = count_levels(["ERROR a", "INFO b", "ERROR c"])
assert result == Counter({"ERROR": 2, "INFO": 1})
assert count_levels([]) == Counter() and count_levels(["", "  "]) == Counter()
print(result)
```

```output
Counter({'ERROR': 2, 'INFO': 1})
```

</details>


### 4. K Smallest With heapq

**Question**
Given an integer list `nums` and an integer `k`, return the `k` smallest values in ascending order.

Use the `heapq` module instead of sorting the whole list.

**Example**
- Input: `nums = [5, 1, 8, 3, 2], k = 3`
- Output: `[1, 2, 3]`

**Hints.** (1) `heapq.nsmallest(k, nums)` returns the k smallest in ascending order. (2) For a manual version `heapify` a copy and `heappop` k times (O(n + k log n)). (3) A max-heap of size k (push negated values) works for streams.

**Edge cases.** `k = 0`, `k` larger than the list, duplicates, negative numbers.

**Complexity.** `nsmallest`: O(n log k).

<details>
<summary>Reference solution</summary>

```python
import heapq

def k_smallest(nums, k):
    return heapq.nsmallest(k, nums)

def k_smallest_pop(nums, k):
    heap = list(nums)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(min(k, len(heap)))]

nums = [5, 1, 8, 3, 2]
assert k_smallest(nums, 3) == k_smallest_pop(nums, 3) == [1, 2, 3]
assert k_smallest(nums, 0) == [] and k_smallest(nums, 10) == sorted(nums)
assert k_smallest([-1, -1, 4], 2) == [-1, -1]
print(k_smallest(nums, 3))
```

```output
[1, 2, 3]
```

</details>


### Practice tasks from the README

1. **CLI file organiser:** group files into folders by extension; `--dry-run` shows the plan. Outline: `argparse` for path and flags, `pathlib` to scan, a plan (list of moves) separated from the action so it is testable.
2. **Log parser with `re` and `Counter`:** problem 3 plus the capstone.
3. **Scheduler with `heapq`:** chapter 15.5, extended with run times.

```python
import tempfile
from pathlib import Path

def plan_moves(files):
    return sorted((name, (Path(name).suffix.lstrip(".") or "no_extension")) for name in files)

def organize(folder, dry_run=False):
    folder = Path(folder)
    moves = plan_moves(p.name for p in folder.iterdir() if p.is_file())
    if not dry_run:
        for name, bucket in moves:
            (folder / bucket).mkdir(exist_ok=True)
            (folder / name).rename(folder / bucket / name)
    return moves

with tempfile.TemporaryDirectory() as tmp:
    for name in ("a.txt", "b.py", "c.txt", "README"):
        (Path(tmp) / name).write_text("x", encoding="utf-8")
    assert organize(tmp, dry_run=True) == [("README", "no_extension"), ("a.txt", "txt"), ("b.py", "py"), ("c.txt", "txt")]
    assert (Path(tmp) / "a.txt").exists()
    organize(tmp)
    assert (Path(tmp) / "txt" / "a.txt").exists() and not (Path(tmp) / "a.txt").exists()
    print(sorted(p.name for p in Path(tmp).iterdir()))
```

```output
['no_extension', 'py', 'txt']
```

```python
import heapq
import itertools

class Scheduler:
    def __init__(self):
        self._heap, self._ids = [], itertools.count()

    def add(self, run_at, name):
        heapq.heappush(self._heap, (run_at, next(self._ids), name))

    def due(self, now):
        ready = []
        while self._heap and self._heap[0][0] <= now:
            ready.append(heapq.heappop(self._heap)[2])
        return ready

s = Scheduler()
for t, n in [(5, "backup"), (1, "email"), (3, "report")]:
    s.add(t, n)
assert s.due(0) == [] and s.due(3) == ["email", "report"] and s.due(10) == ["backup"]
print("scheduler ok")
```

```output
scheduler ok
```

## 18. Interview Q&A

### Easy

### Easy

#### How do you work with dates and times using `datetime`?

**Short answer.** Use `date`, `time`, `datetime` and `timedelta`; parse with `strptime` or `fromisoformat`, format with `strftime` or `isoformat`, subtract datetimes to get a `timedelta`. For time zones use aware datetimes with `zoneinfo`.

**Go deeper:** [Chapter 1](#1-dates-and-times-datetime-and-zoneinfo-beginner)


#### What do `os` and `sys` provide?

**Short answer.** `sys` exposes the interpreter (argv, path, modules, exit, stdin/stdout, version); `os` exposes operating-system services (environment variables, directories, processes, file operations). `shutil` and `pathlib` add higher-level file handling.

**Go deeper:** [Chapter 2](#2-os-sys-shutil-and-the-environment-beginner)


#### How do you generate random numbers with `random`?

**Short answer.** `random` gives seedable pseudo-random numbers (`random()`, `randint`, `choice`, `sample`, `shuffle`); use `random.Random(seed)` for reproducibility. It is not secure: use `secrets` for tokens and keys.

**Go deeper:** [Chapter 3](#3-random-secrets-math-statistics-decimal-beginner)


#### How do you parse JSON with `json`?

**Short answer.** `json.loads(text)` or `json.load(file)` parse JSON into dicts, lists, strings, numbers, booleans and `None`; invalid input raises `JSONDecodeError`. `dumps`/`dump` write JSON.

**Go deeper:** [Chapter 4](#4-json-re-text-tools-beginner)


### Medium

### Medium

#### What useful tools does `itertools` offer (`chain`, `groupby`, `product`, `combinations`)?

**Short answer.** Lazy, fast iterator tools: `chain` concatenates, `groupby` groups consecutive equal keys (sort first), `product` is the Cartesian product, `combinations` and `permutations` enumerate selections, plus `islice`, `accumulate`, `count`, `batched` (3.12+).

**Go deeper:** [Chapter 5](#5-itertools-and-functools-intermediate)


#### How does `collections` extend the built-in containers?

**Short answer.** `Counter` counts, `defaultdict` supplies missing values, `deque` has O(1) operations at both ends, `namedtuple` adds field names, `OrderedDict` has ordering methods, `ChainMap` layers dictionaries.

**Go deeper:** [Chapter 6](#6-collections-dataclasses-and-enum-intermediate)


#### How do you parse command-line arguments with `argparse`?

**Short answer.** Create an `ArgumentParser`, add positional and optional arguments with types, defaults, choices and flags (`action="store_true"`), then `parse_args()`. It builds `--help` and exits with code 2 on invalid input.

**Go deeper:** [Chapter 7](#7-argparse-and-logging-intermediate)


#### What is `pathlib` and how do you list files recursively?

**Short answer.** `pathlib` represents paths as objects with `/` joining and methods such as `exists`, `read_text`, `glob`. List recursively with `Path(root).rglob("*")` or `rglob("*.py")`; `Path.walk()` [3.12+] gives directory trees.

**Go deeper:** [Chapter 8](#8-pathlib-glob-and-tempfile-intermediate)


#### How do you use `subprocess` safely?

**Short answer.** Use `subprocess.run` with an argument list (no shell), `check=True`, `capture_output=True`, `text=True` and a `timeout`; never interpolate untrusted input into a shell string (command injection); use `shlex.quote` if a shell is unavoidable.

**Go deeper:** [Chapter 9](#9-subprocess-run-other-programs-safely-intermediate)


### Hard

### Hard

#### What is the difference between `functools.reduce`, `cache` and `singledispatch`?

**Short answer.** `reduce` folds a sequence into one value with a binary function; `cache` memoises results by arguments (unbounded; `lru_cache` is bounded); `singledispatch` selects an implementation by the type of the first argument.

**Go deeper:** [Chapter 5](#5-itertools-and-functools-intermediate)


#### How do `heapq` and `bisect` work and when are they useful?

**Short answer.** `heapq` keeps a min-heap in a list: push and pop in O(log n), `nsmallest`/`nlargest` for top-k, good for priority queues and schedulers. `bisect` does binary search and ordered insertion on sorted lists in O(log n), good for ranges and lookup tables.

**Go deeper:** [Chapter 10](#10-heapq-and-bisect-advanced)


#### How do you handle time zones correctly with `zoneinfo`?

**Short answer.** Attach zones with `zoneinfo.ZoneInfo("Area/City")` (install `tzdata` on Windows), store and compute in UTC, convert only for display, avoid naive datetimes and `utcnow()`, and beware that wall-clock arithmetic across daylight-saving changes can be ambiguous.

**Go deeper:** [Chapter 1](#1-dates-and-times-datetime-and-zoneinfo-beginner)


#### What are `typing` constructs (`Protocol`, `TypedDict`, `Generic`)?

**Short answer.** `Protocol` defines structural interfaces (any object with the methods fits), `TypedDict` describes the keys and value types of a dict, `Generic[T]` (or `class C[T]` on 3.12+) parameterises containers. They are used by static checkers; Python does not enforce them at run time.

**Go deeper:** [Chapter 11](#11-typing-protocol-typeddict-generic-advanced)


#### How does `pickle` work and why is it a security risk?

**Short answer.** `pickle` serialises objects as a stream of instructions that the unpickler executes to rebuild them, including calling arbitrary callables through `__reduce__`. Unpickling untrusted data can run arbitrary code, so only load pickles you created; use JSON or other data-only formats otherwise.

**Go deeper:** [Chapter 12](#12-pickle-hashlib-and-serialization-advanced)


## 19. Cheat sheet, common mistakes and further reading

| Task | Tool |
|---|---|
| Parse or format dates | `datetime.fromisoformat`, `strftime`, `timedelta` |
| Time zones | `zoneinfo.ZoneInfo`, store UTC |
| Environment and paths | `os.environ`, `pathlib`, `shutil` |
| Reproducible randomness | `random.Random(seed)` |
| Secure tokens | `secrets` |
| Text patterns | `re` (raw strings, `fullmatch`, named groups) |
| Count things | `collections.Counter` |
| Combinatorics | `itertools.combinations`, `product` |
| Memoise | `functools.cache` |
| Top-k, priority | `heapq` |
| Sorted lookup | `bisect` |
| CLI | `argparse` |
| Run programs | `subprocess.run([...], check=True)` |
| Hashing and signing | `hashlib`, `hmac` |

### Common mistakes

1. Naive datetimes and `utcnow()`. Use aware UTC datetimes.
2. Adding hours by hand across daylight saving. Convert via UTC.
3. `random` for security. Use `secrets`.
4. Unseeded randomness in experiments. Seed a `random.Random`.
5. `subprocess` with `shell=True` and user input. Use lists.
6. Unpickling untrusted data.
7. Greedy or nested regex quantifiers on untrusted input (ReDoS).
8. Using `re.match` when you mean `re.search` or `fullmatch`.
9. `groupby` without sorting.
10. Mutable default values in dataclasses. Use `field(default_factory=...)`.
11. Using `float` for money. Use `Decimal`.
12. `list.pop(0)` for queues. Use `deque`.
13. Comparing floats with `==`. Use `math.isclose`.
14. Forgetting `encoding="utf-8"` when opening text files.

### Further reading

- [datetime](https://docs.python.org/3/library/datetime.html) and [zoneinfo](https://docs.python.org/3/library/zoneinfo.html)
- [itertools](https://docs.python.org/3/library/itertools.html), [functools](https://docs.python.org/3/library/functools.html), [collections](https://docs.python.org/3/library/collections.html)
- [re](https://docs.python.org/3/library/re.html) and the [Regular Expression HOWTO](https://docs.python.org/3/howto/regex.html)
- [subprocess](https://docs.python.org/3/library/subprocess.html)
- [typing](https://docs.python.org/3/library/typing.html)
- [pickle](https://docs.python.org/3/library/pickle.html)
- [The Python Standard Library](https://docs.python.org/3/library/index.html)

### Related sections

06-error-handling-and-files, 07-modules-and-packages, 10-algorithms-and-problem-solving, 11-testing-and-debugging
