# 06 - Error Handling and Files: Complete Tutorial

> [!NOTE]
> **Audience.** Beginners who know functions, dictionaries and strings, up to engineers who want production-grade error handling and file I/O plus interview-ready answers.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+].
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 12 in order. Chapter 13 covers production habits, 14 AI-engineering applications, 15 a capstone project, 16 solves the programming problems and 17 answers every README question as a self-test. Every `python` block is complete: copy it into a file and run it. The block after it shows its output, and `...` stands for elided text. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Errors and exceptions: the model (Beginner)](#1-errors-and-exceptions-the-model-beginner)
- [2. try, except, else and finally (Beginner)](#2-try-except-else-and-finally-beginner)
- [3. Raising, chaining and custom exceptions (Intermediate)](#3-raising-chaining-and-custom-exceptions-intermediate)
- [4. finally, return and exception groups (Advanced)](#4-finally-return-and-exception-groups-advanced)
- [5. Warnings, logging and error reporting (Intermediate)](#5-warnings-logging-and-error-reporting-intermediate)
- [6. Reading and writing files (Beginner)](#6-reading-and-writing-files-beginner)
- [7. pathlib versus os.path (Intermediate)](#7-pathlib-versus-ospath-intermediate)
- [8. JSON, CSV and other formats (Intermediate)](#8-json-csv-and-other-formats-intermediate)
- [9. Safe file handling (Advanced)](#9-safe-file-handling-advanced)
- [10. Context managers (Advanced)](#10-context-managers-advanced)
- [11. Retry, timeouts and resilience (Advanced)](#11-retry-timeouts-and-resilience-advanced)
- [12. Signals, shutdown and cleanup (Advanced)](#12-signals-shutdown-and-cleanup-advanced)
- [13. Production-grade practices (Production)](#13-production-grade-practices-production)
- [14. AI engineer's lens](#14-ai-engineers-lens)
- [15. Capstone project](#15-capstone-project)
- [16. Solving this section's programming problems](#16-solving-this-sections-programming-problems)
- [17. Interview Q&A](#17-interview-qa)
- [18. Cheat sheet, common mistakes and further reading](#18-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

Nothing to install: everything is the standard library. You need Python 3.12 or newer and a terminal. The full installation guide for Windows, macOS and Linux is in [tutorial 01](../01-basics/tutorial.md). Examples that create files do it in a temporary directory so they never touch your own files.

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

> [!NOTE]
> Use a real text editor (VS Code, PyCharm). Files created on Windows end lines with `\r\n`, on macOS and Linux with `\n`; Python's text mode hides the difference (see chapter 6).

## 1. Errors and exceptions: the model (Beginner)

### 1.1 Three kinds of mistakes

A **syntax error** means Python cannot even read your program; nothing runs. A **runtime error** (an **exception**) happens while the program runs, for example dividing by zero. A **logic error** runs fine but gives the wrong answer; only tests find those.

```python
try:
    compile("print('hi'", "<demo>", "exec")
except SyntaxError as exc:
    print("syntax error:", exc.msg)

try:
    1 / 0
except ZeroDivisionError as exc:
    print("runtime error:", exc)

def average(nums):
    return sum(nums) / len(nums) + 1   # logic error: no exception, wrong result

print(average([2, 4]))
```

```output
syntax error: '(' was never closed
runtime error: division by zero
4.0
```

### 1.2 The exception hierarchy

Every exception is an object whose class inherits from `BaseException`. Almost everything you handle inherits from its child `Exception`. `KeyboardInterrupt` (Ctrl+C), `SystemExit` (`sys.exit()`) and `GeneratorExit` inherit from `BaseException` directly, so a handler for `Exception` does not swallow them.

```python
for cls in (ZeroDivisionError, KeyError, FileNotFoundError, KeyboardInterrupt):
    print(cls.__name__, "->", " -> ".join(c.__name__ for c in cls.__mro__[1:-1]))

print(issubclass(KeyboardInterrupt, Exception), issubclass(ValueError, Exception))
```

```output
ZeroDivisionError -> ArithmeticError -> Exception -> BaseException
KeyError -> LookupError -> Exception -> BaseException
FileNotFoundError -> OSError -> Exception -> BaseException
KeyboardInterrupt -> BaseException
False True
```

| Exception | Typical cause |
|---|---|
| `ValueError` | right type, unacceptable value: `int("abc")` |
| `TypeError` | wrong type: `"a" + 1` |
| `KeyError` / `IndexError` | missing dict key / list index out of range |
| `AttributeError` | object has no such attribute |
| `FileNotFoundError`, `PermissionError` | file problems; both inherit from `OSError` |
| `ZeroDivisionError` | division or modulo by zero |
| `StopIteration` | an iterator is exhausted |
| `ImportError` | a module cannot be imported |
| `RecursionError` | recursion too deep |
| `AssertionError` | a failed `assert` |
| `NotImplementedError` | abstract method not overridden |

### 1.3 Reading a traceback

A **traceback** lists the calls that were active when the error happened. Read it bottom-up: the last line names the exception and message, the line above shows where it was raised, and earlier entries show who called whom.

```python
import traceback

def parse_age(text):
    return int(text)

def load(record):
    return parse_age(record["age"])

try:
    load({"age": "twenty"})
except ValueError:
    lines = traceback.format_exc().splitlines()
    print(lines[0])
    print(lines[-1])
    print(sum(1 for line in lines if line.startswith("  File")), "stack frames")
```

```output
Traceback (most recent call last):
ValueError: invalid literal for int() with base 10: 'twenty'
3 stack frames
```

### 1.4 EAFP versus LBYL

**LBYL** ("look before you leap") checks first; **EAFP** ("easier to ask forgiveness than permission") tries and handles failure. EAFP is the Python habit: it avoids race conditions (a file can disappear between the check and the use) and is as fast when failures are rare, since `try` costs nothing in the normal path from Python 3.11.

```python
config = {"port": "8080"}

# LBYL
if "port" in config and config["port"].isdigit():
    port = int(config["port"])
else:
    port = 80

# EAFP
try:
    port2 = int(config["port"])
except (KeyError, ValueError):
    port2 = 80

print(port, port2)
```

```output
8080 8080
```

> [!IMPORTANT]
> Interview: explain EAFP versus LBYL and name the race condition (time-of-check to time-of-use) that makes `if os.path.exists(p): open(p)` unsafe.

## 2. try, except, else and finally (Beginner)

### 2.1 The four clauses

```text
try:      code that might fail
except X: runs if the try block raised X (checked top to bottom, first match wins)
else:     runs only if the try block raised nothing
finally:  always runs: success, handled error, unhandled error, even return
```

```python
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("cannot divide by zero")
        return None
    else:
        print("division worked")
        return result
    finally:
        print("done")

print(divide(10, 2))
print(divide(1, 0))
```

```output
division worked
done
5.0
cannot divide by zero
done
None
```

Put only the code that can raise the error you handle inside `try`. Code that must run only on success goes in `else`, so a bug there is not accidentally caught by your `except`.

### 2.2 Several handlers, tuples and the `as` name

List specific exceptions before general ones. A tuple handles several types with the same code. The name after `as` exists only inside the handler and is deleted afterwards, to avoid reference cycles.

```python
def parse(value):
    try:
        return int(value)
    except (TypeError, ValueError) as exc:
        return f"bad input ({type(exc).__name__})"

print(parse("42"), parse("x"), parse(None))

try:
    {}["missing"]
except KeyError as exc:
    saved = exc
print("exc" in dir(), type(saved).__name__)
```

```output
42 bad input (ValueError) bad input (TypeError)
False KeyError
```

[3.14+] `except A, B:` without parentheses is allowed (PEP 758) when there is no `as`. On 3.12 and 3.13 it is a `SyntaxError`, so the parenthesized tuple stays the portable form.

<!-- py: 3.14+ -->
```python
try:
    int("x")
except TypeError, ValueError:
    print("caught without parentheses")
```

```output
caught without parentheses
```

### 2.3 Bare `except:` versus `except Exception`

A bare `except:` also catches `KeyboardInterrupt` and `SystemExit`, so Ctrl+C stops working and `sys.exit()` is silently cancelled.

```python
def risky():
    raise SystemExit(3)

try:
    try:
        risky()
    except Exception:
        print("not reached: SystemExit is not an Exception")
except SystemExit as exc:
    print("exit code", exc.code)

try:
    risky()
except:  # noqa: E722 - demonstrates the danger
    print("bare except swallowed SystemExit")
```

```output
exit code 3
bare except swallowed SystemExit
```

> [!WARNING]
> Never write `except: pass`. It hides real bugs and makes programs impossible to stop or debug. Catch the narrowest type you can handle.

> [!IMPORTANT]
> Interview (M3): bare `except:` catches `BaseException`; `except Exception` does not catch `KeyboardInterrupt`, `SystemExit` or `GeneratorExit`.

## 3. Raising, chaining and custom exceptions (Intermediate)

### 3.1 Raising and re-raising

`raise ExceptionType("message")` raises an exception. A bare `raise` inside a handler re-raises the active one with its original traceback, which is how you log something and still let the caller decide.

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise ValueError(f"insufficient funds: balance {balance}, requested {amount}")
    return balance - amount

try:
    withdraw(50, 80)
except ValueError as exc:
    print("caught:", exc)

def logged(func, *args):
    try:
        return func(*args)
    except ValueError as exc:
        print("logging:", exc)
        raise

try:
    logged(withdraw, 50, -1)
except ValueError as exc:
    print("caller still sees:", exc)
```

```output
caught: insufficient funds: balance 50, requested 80
logging: amount must be positive
caller still sees: amount must be positive
```

### 3.2 Chaining: `raise ... from ...`

Raising inside an `except` block links the new exception to the old one as `__context__` (implicit). `raise New from old` sets `__cause__` explicitly and tells the reader "this error was caused by that one". `from None` hides the context.

```python
class ConfigError(Exception):
    pass

def read_port(text):
    try:
        return int(text)
    except ValueError as exc:
        raise ConfigError(f"invalid port {text!r}") from exc

try:
    read_port("http")
except ConfigError as exc:
    print(exc, "| cause:", repr(exc.__cause__))

def hide(text):
    try:
        return int(text)
    except ValueError:
        raise ConfigError("invalid port") from None

try:
    hide("x")
except ConfigError as exc:
    print(exc.__cause__, exc.__suppress_context__)
```

```output
invalid port 'http' | cause: ValueError("invalid literal for int() with base 10: 'http'")
None True
```

`add_note()` [3.11+] attaches extra text shown under the traceback, handy for adding context while an exception propagates.

```python
try:
    try:
        int("abc")
    except ValueError as exc:
        exc.add_note("while parsing row 7")
        raise
except ValueError as exc:
    print(exc.__notes__)
```

```output
['while parsing row 7']
```

> [!IMPORTANT]
> Interview (M6): `raise ... from ...` sets `__cause__`, keeps the original error visible in the traceback and marks the link as deliberate; `from None` suppresses the earlier context.

### 3.3 Custom exceptions

Create your own exception by subclassing `Exception`. Give a library or application one base class and specific subclasses so callers can catch the whole family or one case; end names with `Error`; carry data as attributes.

```python
class BankError(Exception):
    """Base class for every error raised on purpose by this module."""

class InsufficientFundsError(BankError):
    def __init__(self, balance, requested):
        super().__init__(f"balance {balance} is less than requested {requested}")
        self.balance = balance
        self.requested = requested

class AccountClosedError(BankError):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

for amount in (30, 500):
    try:
        print(withdraw(100, amount))
    except InsufficientFundsError as exc:
        print("short by", exc.requested - exc.balance)
    except BankError:
        print("other bank error")
```

```output
70
short by 400
```

> [!TIP]
> Translate low-level errors at module boundaries (a `KeyError` from a cache becomes `NotFoundError`) and chain with `from`, so callers depend on your API instead of your internals.

### 3.4 `assert` is not validation

`assert condition, message` raises `AssertionError` when the condition is false, and is removed entirely when Python runs with `-O`. Use it for internal sanity checks and tests, never for checking user input.

```python
def set_age(age):
    if not isinstance(age, int) or age < 0:
        raise ValueError("age must be a non-negative integer")
    return age

print(set_age(30))
assert set_age(5) == 5, "internal invariant"
```

```output
30
```

## 4. finally, return and exception groups (Advanced)

### 4.1 What really runs: `finally` with `return`

The `finally` block runs even when the `try` block returns. A `return` inside `finally` replaces the earlier return value and discards a pending exception.

```python
import warnings

def order():
    try:
        print("try")
        return "from try"
    finally:
        print("finally runs before the function actually returns")

print(order())

SOURCE = '''
def swallow():
    try:
        raise RuntimeError("lost")
    finally:
        return "finally wins"
'''
namespace = {}
with warnings.catch_warnings():
    warnings.simplefilter("ignore")      # 3.14+ warns about this pattern, see below
    exec(SOURCE, namespace)

print(namespace["swallow"]())

def counter():
    n = 1
    try:
        return n
    finally:
        n = 99   # return value was already evaluated

print(counter())
```

```output
try
finally runs before the function actually returns
from try
finally wins
1
```

> [!WARNING]
> Leaving a `finally` block with `return`, `break` or `continue` hides exceptions. [3.14+] this is a `SyntaxWarning` (PEP 765) and it is expected to become an error in a future release. Compile the code below to see the difference.

<!-- py: 3.14+ -->
```python
import warnings

src = "def f():\n    try:\n        pass\n    finally:\n        return 1\n"
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    compile(src, "<demo>", "exec")
print([w.category.__name__ for w in caught])
```

```output
['SyntaxWarning']
```

> [!IMPORTANT]
> Interview (H2): `return` in `finally` overrides any value returned in `try`, and swallows any exception in flight. `finally` always runs first, then the function returns.

### 4.2 Exception groups and `except*`

An **exception group** (`ExceptionGroup`, Python 3.11+) bundles several unrelated exceptions, which happens when concurrent tasks fail together. `except*` handles the matching subset; several `except*` clauses can run for one group, and unhandled members are re-raised as a new group.

```python
def validate(record):
    errors = []
    if "name" not in record:
        errors.append(KeyError("name"))
    if not isinstance(record.get("age"), int):
        errors.append(TypeError("age must be int"))
    if errors:
        raise ExceptionGroup("invalid record", errors)

try:
    validate({})
except* KeyError as eg:
    print("missing keys:", [repr(e) for e in eg.exceptions])
except* TypeError as eg:
    print("type errors:", [str(e) for e in eg.exceptions])
```

```output
missing keys: ["KeyError('name')"]
type errors: ['age must be int']
```

`split` and `subgroup` partition a group by type or predicate. You cannot mix `except` and `except*` in one `try`, and `return`, `break` and `continue` are not allowed inside `except*`.

```python
eg = ExceptionGroup("batch", [ValueError("a"), TypeError("b"), ValueError("c")])
matched, rest = eg.split(ValueError)
print(len(matched.exceptions), len(rest.exceptions))
print(type(eg.subgroup(TypeError)).__name__)
```

```output
2 1
ExceptionGroup
```

> [!NOTE]
> `asyncio.TaskGroup` (chapter 9 of tutorial [09](../09-concurrency-and-async/tutorial.md)) raises `ExceptionGroup`. On Python older than 3.11 the `exceptiongroup` package is a backport.

> [!IMPORTANT]
> Interview (H3): `ExceptionGroup` wraps several errors; `except*` matches by type inside the group, can run multiple handlers, and re-raises what is left.

## 5. Warnings, logging and error reporting (Intermediate)

### 5.1 Warnings

Use `warnings.warn` for "something is deprecated or suspicious, but not fatal". Warnings are filtered by category and location; tests often turn them into errors.

```python
import warnings

def old_api():
    warnings.warn("old_api is deprecated, use new_api", DeprecationWarning, stacklevel=2)
    return 1

with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    old_api()
print(caught[0].category.__name__, str(caught[0].message))

with warnings.catch_warnings():
    warnings.simplefilter("error")
    try:
        old_api()
    except DeprecationWarning as exc:
        print("raised as error:", exc)
```

```output
DeprecationWarning old_api is deprecated, use new_api
raised as error: old_api is deprecated, use new_api
```

### 5.2 Logging exceptions

`print` is for user output; **logging** is for operators. `logger.exception(...)` inside a handler logs the message with the full traceback at `ERROR` level. Never log and re-raise at every layer, which duplicates noise: log once, where you finally handle it.

```python
import logging
import sys

handler = logging.StreamHandler(sys.stdout)
class NoTrace(logging.Formatter):
    def formatException(self, exc_info):
        return "<traceback omitted>"

handler.setFormatter(NoTrace("%(levelname)s %(name)s: %(message)s"))
log = logging.getLogger("demo")
log.addHandler(handler)
log.setLevel(logging.INFO)
log.propagate = False

try:
    int("abc")
except ValueError:
    log.exception("failed to parse")
    log.info("continuing")
```

```output
ERROR demo: failed to parse
<traceback omitted>
INFO demo: continuing
```

> [!CAUTION]
> Tracebacks and messages can contain secrets (tokens, passwords, personal data). Redact before logging and never show a raw traceback to end users.

### 5.3 Last-resort handler

`sys.excepthook` runs for an exception nothing caught, before the interpreter exits; services use it to log a final fatal record.

```python
import sys

def hook(exc_type, exc, tb):
    print("fatal:", exc_type.__name__, exc)

old = sys.excepthook
sys.excepthook = hook
sys.excepthook(RuntimeError, RuntimeError("boom"), None)
sys.excepthook = old
```

```output
fatal: RuntimeError boom
```

## 6. Reading and writing files (Beginner)

### 6.1 `open`, modes and `with`

`open(path, mode, encoding=...)` returns a file object. The mode says what you may do:

| Mode | Meaning |
|---|---|
| `r` | read text, file must exist (default) |
| `w` | write text, creates the file or **erases** it |
| `a` | append text at the end, creates if missing |
| `x` | create, fail with `FileExistsError` if it exists |
| `rb`, `wb` | read or write **bytes** (images, archives, pickles) |
| `+` | add reading and writing, for example `r+` |

Always pass `encoding="utf-8"` for text. [3.15+] UTF-8 is the default; before that the default came from the operating system (often `cp1252` on Windows), so omitting it gave different results on different machines.

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write("first line\n")
        f.writelines(["second line\n", "third line\n"])
    with open(path, "a", encoding="utf-8") as f:
        f.write("appended\n")
    with open(path, "r", encoding="utf-8") as f:
        print(f.readline().rstrip())
        print([line.rstrip() for line in f])
    with open(path, "rb") as f:
        print(f.read(5))
```

```output
first line
['second line', 'third line', 'appended']
b'first'
```

### 6.2 Why `with`

A file left open leaks an operating-system handle, may keep unflushed data in memory, and on Windows blocks deleting the file. `with` closes the file when the block ends, even if an exception happens inside, which is the same guarantee as `try/finally`.

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "data.txt"
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write("hello")
            raise RuntimeError("crash inside the block")
    except RuntimeError:
        pass
    print("closed:", f.closed, "| content kept:", path.read_text(encoding="utf-8"))
```

```output
closed: True | content kept: hello
```

> [!IMPORTANT]
> Interview (M1): `with` calls `__exit__` on the file object, closing it on success and on error; no manual `close()` or `try/finally` needed.

### 6.3 Errors, seek and newlines

Handle `FileNotFoundError` and `PermissionError` (both are `OSError`) where you can recover. `seek` and `tell` move within a file. In text mode `\r\n` is translated to `\n` on reading; use `newline=""` when you must keep line endings (CSV).

```python
from pathlib import Path
import tempfile

try:
    open("does-not-exist.txt", encoding="utf-8")
except FileNotFoundError as exc:
    print(type(exc).__name__, exc.errno is not None)

with tempfile.TemporaryDirectory() as folder:
    p = Path(folder) / "t.txt"
    p.write_bytes(b"a\r\nb\r\n")
    with open(p, encoding="utf-8") as f:
        print(f.read().splitlines())
        f.seek(0)
        print(f.tell(), repr(f.read(2)))
    with open(p, encoding="utf-8", newline="") as f:
        print(repr(f.read()))
```

```output
FileNotFoundError True
['a', 'b']
0 'a\n'
'a\r\nb\r\n'
```

### 6.4 Large files and streaming

Iterating over a file object reads one line at a time, so memory stays constant however large the file is. `read(size)` reads fixed chunks for binary data; `itertools.islice` takes the first n lines.

```python
from itertools import islice
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "big.txt"
    with open(path, "w", encoding="utf-8") as f:
        for i in range(10_000):
            f.write(f"line {i}\n")

    total = 0
    with open(path, encoding="utf-8") as f:
        for line in f:              # lazy: one line in memory
            total += len(line)
    print("characters:", total)

    with open(path, encoding="utf-8") as f:
        print([l.strip() for l in islice(f, 3)])

    chunks = 0
    with open(path, "rb") as f:
        while chunk := f.read(16_384):
            chunks += 1
    print("chunks of 16 KiB:", chunks)
```

```output
characters: 98890
['line 0', 'line 1', 'line 2']
chunks of 16 KiB: 7
```

Compressed logs can be streamed the same way: `gzip.open(path, "rt", encoding="utf-8")` yields text lines without unpacking the whole file.

> [!IMPORTANT]
> Interview (M4): iterate over the file object (or read in chunks, or use a generator pipeline) instead of `read()` or `readlines()`, which load everything.

## 7. pathlib versus os.path (Intermediate)

### 7.1 Paths as objects

`pathlib.Path` represents a path as an object. The `/` operator joins parts with the right separator for the operating system, and common operations are methods. `os.path` does the same with strings and functions.

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    sub = root / "data" / "raw"
    sub.mkdir(parents=True, exist_ok=True)
    file = sub / "report.final.csv"
    file.write_text("a,b\n1,2\n", encoding="utf-8")
    print(file.name, file.stem, file.suffix, file.parent.name)
    print(file.with_suffix(".json").name, file.exists(), file.is_file(), sub.is_dir())
    print(file.relative_to(root).as_posix())
    print(sorted(p.name for p in root.rglob("*.csv")))
```

```output
report.final.csv report.final .csv raw
report.final.json True True True
data/raw/report.final.csv
['report.final.csv']
```

### 7.2 Walking directories

`iterdir` lists one level, `glob` and `rglob` match patterns, and `Path.walk()` [3.12+] is the `os.walk` equivalent returning `(dirpath, dirnames, filenames)`.

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    for name in ("a/x.txt", "a/b/y.txt", "c/z.log"):
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("data", encoding="utf-8")
    print(sorted(p.name for p in root.iterdir()))
    print(sorted(p.relative_to(root).as_posix() for p in root.rglob("*.txt")))
    for dirpath, dirnames, filenames in root.walk():
        dirnames.sort()
        print(dirpath.relative_to(root).as_posix(), sorted(filenames))
```

```output
['a', 'c']
['a/b/y.txt', 'a/x.txt']
. []
a ['x.txt']
a/b ['y.txt']
c ['z.log']
```

### 7.3 Why pathlib wins, and Windows pitfalls

| Task | `os.path` | `pathlib` |
|---|---|---|
| join | `os.path.join(a, "b")` | `Path(a) / "b"` |
| file name | `os.path.basename(p)` | `p.name` |
| extension | `os.path.splitext(p)[1]` | `p.suffix` |
| exists | `os.path.exists(p)` | `p.exists()` |
| read all | `open(p).read()` | `p.read_text(encoding=...)` |
| absolute | `os.path.abspath(p)` | `p.resolve()` |

On Windows, use raw strings or forward slashes (`r"C:\data\file.txt"`), remember drive letters, and avoid reserved names such as `CON` and `NUL`. `PurePath` classes compute with paths without touching the disk. [3.14+] `Path.copy()` and `Path.move()` exist; `shutil.copy2` and `shutil.move` work on every version.

```python
from pathlib import PurePosixPath, PureWindowsPath
import shutil, tempfile
from pathlib import Path

print(PureWindowsPath(r"C:\data\file.txt").parts)
print(PurePosixPath("/data") / "file.txt")
with tempfile.TemporaryDirectory() as folder:
    src = Path(folder) / "a.txt"
    src.write_text("x", encoding="utf-8")
    shutil.copy2(src, Path(folder) / "b.txt")
    print(sorted(p.name for p in Path(folder).iterdir()))
```

```output
('C:\\', 'data', 'file.txt')
/data/file.txt
['a.txt', 'b.txt']
```

> [!IMPORTANT]
> Interview (H4): `pathlib` is object-oriented, cross-platform, composable with `/`, and has built-in reading, writing and globbing; `os.path` is string-based and verbose.

## 8. JSON, CSV and other formats (Intermediate)

### 8.1 JSON

`json.dumps` and `json.loads` convert between Python objects and strings; `dump` and `load` use files. JSON has no tuples, no sets, no datetimes, and keys are always strings.

```python
import json

data = {"name": "Ann", "scores": (1, 2), "active": True, "note": None, 1: "int key"}
text = json.dumps(data, indent=2, sort_keys=False)
print(text)
back = json.loads(text)
print(back["scores"], back["1"], type(back["scores"]).__name__)

try:
    json.loads("{bad json}")
except json.JSONDecodeError as exc:
    print("line", exc.lineno, "col", exc.colno)
```

```output
{
  "name": "Ann",
  "scores": [
    1,
    2
  ],
  "active": true,
  "note": null,
  "1": "int key"
}
[1, 2] int key list
line 1 col 2
```

Use `default=` to serialise unsupported types and `allow_nan=False` to refuse `NaN`, which is not valid JSON.

```python
import json
from datetime import date

def encode(obj):
    if isinstance(obj, date):
        return obj.isoformat()
    raise TypeError(f"cannot serialise {type(obj).__name__}")

print(json.dumps({"day": date(2026, 1, 31)}, default=encode))
print(json.dumps(float("nan")))
try:
    json.dumps(float("nan"), allow_nan=False)
except ValueError as exc:
    print("refused:", exc)
```

```output
{"day": "2026-01-31"}
NaN
refused: Out of range float values are not JSON compliant: nan
```

For very large data use **JSON Lines**: one JSON object per line, written and read as a stream.

```python
import json
from pathlib import Path
import tempfile

rows = [{"id": i, "text": f"doc {i}"} for i in range(3)]
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "data.jsonl"
    with open(path, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    with open(path, encoding="utf-8") as f:
        print([json.loads(line)["id"] for line in f])
```

```output
[0, 1, 2]
```

### 8.2 CSV

`csv.DictReader` yields one dictionary per row using the header. Open CSV files with `newline=""` so the csv module handles line endings and quoted newlines. All values are strings; convert them yourself. Excel needs `utf-8-sig` to show non-ASCII text correctly.

```python
import csv
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "people.csv"
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "note"])
        writer.writeheader()
        writer.writerow({"name": "Ann", "note": 'says "hi", twice'})
        writer.writerow({"name": "Bob", "note": "plain"})
    print(path.read_text(encoding="utf-8").splitlines()[1])
    with open(path, encoding="utf-8", newline="") as f:
        print(list(csv.DictReader(f)))
```

```output
Ann,"says ""hi"", twice"
[{'name': 'Ann', 'note': 'says "hi", twice'}, {'name': 'Bob', 'note': 'plain'}]
```

### 8.3 TOML, INI and others

`tomllib` (3.11+) reads TOML, the format of `pyproject.toml`; it cannot write. `configparser` reads INI files. YAML needs the third-party `PyYAML` and always `yaml.safe_load`. Never load untrusted `pickle` data (see tutorial [12](../12-standard-library/tutorial.md)).

```python
import configparser
import tomllib

cfg = tomllib.loads('[server]\nhost = "localhost"\nport = 8080\ndebug = true\n')
print(cfg["server"]["port"], cfg["server"]["debug"])

ini = configparser.ConfigParser()
ini.read_string("[db]\nname = app\npool = 5\n")
print(ini["db"]["name"], ini.getint("db", "pool"))
```

```output
8080 True
app 5
```

> [!IMPORTANT]
> Interview (M5): `json` for nested data (`load/dump` files, `loads/dumps` strings), `csv` for tabular data (`DictReader`/`DictWriter`, `newline=""`); mention what JSON cannot represent.

## 9. Safe file handling (Advanced)

### 9.1 Temporary files

`tempfile.TemporaryDirectory()` creates a directory deleted on exit. On Windows an open `NamedTemporaryFile` cannot be opened a second time by name; pass `delete_on_close=False` [3.12+] and close it before reading it back.

```python
import os
import tempfile

with tempfile.NamedTemporaryFile("w", suffix=".txt", delete_on_close=False, encoding="utf-8") as tmp:
    tmp.write("hello")
    tmp.close()                      # closed but not yet deleted
    with open(tmp.name, encoding="utf-8") as f:
        print(f.read())
print(os.path.exists(tmp.name))
```

```output
hello
False
```

### 9.2 Atomic writes

If your program crashes halfway through writing a file, readers see a half-written file. Write to a temporary file in the same directory, flush it to disk, then `os.replace` it over the target: the replacement is atomic, so readers see the old or the new file, never a mixture.

```python
import json
import os
import tempfile
from pathlib import Path

def atomic_write_text(path, text):
    path = Path(path)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        os.unlink(tmp_name)
        raise

with tempfile.TemporaryDirectory() as folder:
    target = Path(folder) / "state.json"
    atomic_write_text(target, json.dumps({"step": 1}))
    atomic_write_text(target, json.dumps({"step": 2}))
    print(json.loads(target.read_text(encoding="utf-8")), len(list(Path(folder).iterdir())))
```

```output
{'step': 2} 1
```

### 9.3 Path traversal, archives and integrity

When a user supplies a file name, `../../etc/passwd` can escape your folder. Resolve the path and verify it stays inside the base directory. The same idea defeats "zip-slip" in archives. Use `hashlib` checksums to detect corruption.

```python
import hashlib
from pathlib import Path
import tempfile

def safe_join(base, user_path):
    base = Path(base).resolve()
    target = (base / user_path).resolve()
    if not target.is_relative_to(base):
        raise PermissionError(f"path escapes base directory: {user_path}")
    return target

with tempfile.TemporaryDirectory() as folder:
    print(safe_join(folder, "reports/a.txt").name)
    try:
        safe_join(folder, "../../secret.txt")
    except PermissionError as exc:
        print("blocked:", exc)

print(hashlib.sha256(b"hello").hexdigest()[:16])
```

```output
a.txt
blocked: path escapes base directory: ../../secret.txt
2cf24dba5fb0a30e
```

> [!CAUTION]
> Never extract untrusted archives blindly. For `tarfile` use `extractall(path, filter="data")` (available on current 3.12 patch releases and 3.14+, the default filter in 3.14) and for `zipfile` check each member name as above.

## 10. Context managers (Advanced)

### 10.1 The protocol

A **context manager** is an object with `__enter__` and `__exit__`. `with` calls `__enter__` first, binds its return value after `as`, and always calls `__exit__(exc_type, exc, tb)` when the block ends. If `__exit__` returns a true value the exception is suppressed. This is the README Timer problem.

```python
import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.1f}s")
        return False           # do not suppress exceptions

with Timer() as t:
    time.sleep(0.1)

try:
    with Timer():
        raise ValueError("boom")
except ValueError:
    print("exception still propagated")
```

```output
Elapsed: 0.1s
Elapsed: 0.0s
exception still propagated
```

### 10.2 `contextlib`

`@contextmanager` turns a generator into a context manager: code before `yield` is `__enter__`, code after is `__exit__`; wrap the `yield` in `try/finally` so cleanup runs on errors.

```python
from contextlib import contextmanager, suppress, ExitStack, closing, nullcontext, redirect_stdout
import io
import os

@contextmanager
def working_directory(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)

import tempfile
with tempfile.TemporaryDirectory() as d:
    before = os.getcwd()
    with working_directory(d):
        inside = os.getcwd()
    print(inside != before, os.getcwd() == before)

with suppress(FileNotFoundError):
    os.remove("no-such-file")

buf = io.StringIO()
with redirect_stdout(buf):
    print("captured")
print(buf.getvalue().strip())

with ExitStack() as stack:
    for i in range(3):
        stack.callback(print, "cleanup", i)
    print("body")
```

```output
True True
captured
body
cleanup 2
cleanup 1
cleanup 0
```

`ExitStack` manages a dynamic number of resources, `nullcontext` is a do-nothing placeholder for optional context managers, and `closing` calls `close()` on objects that lack `__exit__`. Several managers can share one `with` line, and [3.10+] parentheses allow line breaks.

> [!IMPORTANT]
> Interview (H1): class-based means `__enter__`/`__exit__`; `contextlib.contextmanager` means a generator with one `yield` inside `try/finally`.

## 11. Retry, timeouts and resilience (Advanced)

### 11.1 Retry with exponential backoff

Networks and APIs fail temporarily. **Retry** only transient errors (timeouts, rate limits, 5xx), never permanent ones (bad request, authentication), and only for **idempotent** operations (repeating them has no extra effect). Wait longer after each failure (**exponential backoff**) with random **jitter** so many clients do not retry in lockstep. Inject the `sleep` function so tests run instantly.

```python
import random
import time

class TransientError(Exception):
    pass

def retry(func, attempts=4, base=0.5, cap=8.0, retry_on=(TransientError,), sleep=time.sleep, rng=random.random):
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except retry_on:
            if attempt == attempts:
                raise
            delay = min(cap, base * 2 ** (attempt - 1)) * (0.5 + rng() / 2)
            sleep(delay)

calls = {"n": 0}
def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise TransientError("try again")
    return "ok"

delays = []
print(retry(flaky, sleep=delays.append, rng=lambda: 1.0), calls["n"], delays)

def permanent():
    raise ValueError("bad request")
try:
    retry(permanent, sleep=delays.append)
except ValueError as exc:
    print("not retried:", exc)
```

```output
ok 3 [0.5, 1.0]
not retried: bad request
```

Add an overall deadline and a **circuit breaker** (stop calling a failing service for a while) in production. Libraries such as `tenacity` package these patterns.

## 12. Signals, shutdown and cleanup (Advanced)

### 12.1 Graceful shutdown

Long-running programs receive signals: `SIGINT` (Ctrl+C) raises `KeyboardInterrupt`, `SIGTERM` is what orchestrators send to stop a service. Set a flag in the handler, let the loop finish its current unit of work, then clean up. `atexit` registers functions that run at normal interpreter exit. On Windows only `SIGINT` and a few others work.

```python
import atexit
import signal

stop = False

def handler(signum, frame):
    global stop
    stop = True

signal.signal(signal.SIGINT, handler)
atexit.register(lambda: print("cleanup at exit"))

processed = 0
for item in range(5):
    if stop:
        break
    processed += 1
    if item == 2:
        signal.raise_signal(signal.SIGINT)   # simulate Ctrl+C
print("processed", processed, "stop flag", stop)
```

```output
processed 3 stop flag True
cleanup at exit
```

```python
import sys

def main():
    try:
        raise RuntimeError("fatal configuration error")
    except RuntimeError as exc:
        print("error:", exc)
        return 2
    return 0

code = main()
print("exit code would be", code)    # a real program calls sys.exit(code)
```

```output
error: fatal configuration error
exit code would be 2
```

> [!TIP]
> Use distinct exit codes (0 success, 1 failure, 2 usage error) so scripts and schedulers can react. `faulthandler.enable()` prints a traceback on fatal crashes such as segmentation faults.

## 13. Production-grade practices (Production)

### 13.1 The rules

1. **Classify errors.** User errors (bad input) get a clear message; system errors (disk full, network) are retried or reported; programmer errors (bugs) crash loudly and are fixed.
2. **Fail fast, catch at boundaries.** Validate input at the edge of the program and handle exceptions at one place (the request handler, the batch loop), not in every function.
3. **Never swallow.** `except Exception: pass` is a defect. At minimum log with `logger.exception`.
4. **Narrow `try` blocks** and use `else` for the success path.
5. **Wrap and chain** low-level errors in domain errors with `raise ... from exc`.
6. **Always pass an encoding**, use `with`, stream large files and write outputs atomically.
7. **Redact secrets** before logging, and do not leak internals to users.
8. **Test the error paths** as carefully as the happy path.

```python
import logging
import sys

class AppError(Exception):
    """Base for deliberate application errors."""

class InputError(AppError):
    """The caller supplied bad data (do not retry)."""

handler = logging.StreamHandler(sys.stdout)
class NoTrace(logging.Formatter):
    def formatException(self, exc_info):
        return "<traceback omitted>"

handler.setFormatter(NoTrace("%(levelname)s %(message)s"))
log = logging.getLogger("service")
log.addHandler(handler)
log.setLevel(logging.INFO)
log.propagate = False

def handle_request(payload):
    try:
        if "user" not in payload:
            raise InputError("missing field: user")
        return {"status": 200, "body": f"hello {payload['user']}"}
    except InputError as exc:
        return {"status": 400, "body": str(exc)}
    except Exception:
        log.exception("unexpected failure")
        return {"status": 500, "body": "internal error"}

print(handle_request({"user": "ann"}))
print(handle_request({}))
print(handle_request(None)["status"])
```

```output
{'status': 200, 'body': 'hello ann'}
{'status': 400, 'body': 'missing field: user'}
ERROR unexpected failure
<traceback omitted>
500
```

### 13.2 Test error paths

Check that the right exception, with the right message, is raised.

```python
def parse_port(text):
    port = int(text)
    if not 0 < port < 65536:
        raise ValueError(f"port out of range: {port}")
    return port

def expect_error(func, exc_type, *args):
    try:
        func(*args)
    except exc_type as exc:
        return str(exc)
    raise AssertionError(f"{exc_type.__name__} not raised")

assert parse_port("8080") == 8080
assert "out of range" in expect_error(parse_port, ValueError, "70000")
assert "invalid literal" in expect_error(parse_port, ValueError, "abc")
print("error paths tested")
```

```output
error paths tested
```

Testing frameworks (pytest `raises`, `unittest` `assertRaises`) are covered in tutorial [11](../11-testing-and-debugging/tutorial.md).

## 14. AI engineer's lens

### 14.1 Stream a dataset as JSONL

Training and evaluation data often exceeds memory. A generator reads one record at a time and skips bad lines while counting them.

```python
import json
from pathlib import Path
import tempfile

def read_jsonl(path):
    bad = 0
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                bad += 1
    print("bad lines:", bad)

with tempfile.TemporaryDirectory() as folder:
    p = Path(folder) / "train.jsonl"
    p.write_text('{"text": "a"}\n{broken\n{"text": "b"}\n', encoding="utf-8")
    print([r["text"] for r in read_jsonl(p)])
```

```output
bad lines: 1
['a', 'b']
```

### 14.2 Atomic checkpoint

Save training state so a crash never leaves a corrupt checkpoint.

```python
import json
import os
import tempfile
from pathlib import Path

def save_checkpoint(path, state):
    tmp = Path(str(path) + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)

with tempfile.TemporaryDirectory() as folder:
    ckpt = Path(folder) / "ckpt.json"
    for step in (100, 200):
        save_checkpoint(ckpt, {"step": step, "loss": 1 / step})
    print(json.loads(ckpt.read_text(encoding="utf-8")))
```

```output
{'step': 200, 'loss': 0.005}
```

### 14.3 Retry rate limits but not bad requests

A fake LLM client raises HTTP-like errors. Rate limits (429) and server errors (5xx) are transient; a 400 is a bug in the request and must not be retried.

```python
class APIError(Exception):
    def __init__(self, status):
        super().__init__(f"HTTP {status}")
        self.status = status

class FakeLLM:
    def __init__(self, failures):
        self.failures = list(failures)

    def complete(self, prompt):
        if self.failures:
            raise APIError(self.failures.pop(0))
        return f"answer to {prompt!r}"

def call_with_retry(client, prompt, attempts=4, sleep=lambda s: None):
    for attempt in range(1, attempts + 1):
        try:
            return client.complete(prompt)
        except APIError as exc:
            retryable = exc.status == 429 or exc.status >= 500
            if not retryable or attempt == attempts:
                raise
            sleep(2 ** attempt)

print(call_with_retry(FakeLLM([429, 503]), "hi"))
try:
    call_with_retry(FakeLLM([400]), "hi")
except APIError as exc:
    print("not retried:", exc)
```

```output
answer to 'hi'
not retried: HTTP 400
```

### 14.4 Validate model JSON: parse, repair, fall back

Models return text that should be JSON but often is not (fenced in Markdown, trailing commas). Parse strictly, try a cheap repair, then fall back to a safe default.

```python
import json
import re

def parse_model_json(text, default=None):
    candidates = [text]
    fenced = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if fenced:
        candidates.append(fenced.group(1))
    candidates.append(re.sub(r",\s*([}\]])", r"\1", text))
    for candidate in candidates:
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            continue
    return default

print(parse_model_json('{"label": "spam"}'))
print(parse_model_json('Sure!\n```json\n{"label": "ham"}\n```'))
print(parse_model_json('{"label": "ham",}'))
print(parse_model_json("not json", default={"label": "unknown"}))
```

```output
{'label': 'spam'}
{'label': 'ham'}
{'label': 'ham'}
{'label': 'unknown'}
```

### 14.5 Dead-letter file and `ExceptionGroup`

Process a batch, keep going after failures, write failed items to a dead-letter file for later analysis and raise one group at the end.

```python
import json
from pathlib import Path
import tempfile

def process(item):
    if item % 3 == 0:
        raise ValueError(f"cannot process {item}")
    return item * 2

with tempfile.TemporaryDirectory() as folder:
    dead = Path(folder) / "dead.jsonl"
    results, errors = [], []
    with open(dead, "w", encoding="utf-8") as sink:
        for item in range(1, 8):
            try:
                results.append(process(item))
            except ValueError as exc:
                errors.append(exc)
                sink.write(json.dumps({"item": item, "error": str(exc)}) + "\n")
    print(results, len(dead.read_text(encoding="utf-8").splitlines()))
    try:
        if errors:
            raise ExceptionGroup("batch failures", errors)
    except* ValueError as eg:
        print("failed items:", len(eg.exceptions))
```

```output
[2, 4, 8, 10, 14] 2
failed items: 2
```

### 14.6 Deterministic file order and untrusted model files

`Path.glob` returns files in arbitrary order: always `sorted(...)` before building datasets so runs are reproducible. Loading a model with `pickle` (or `torch.load` without `weights_only=True`) can execute arbitrary code, so only load files you trust or use data-only formats such as safetensors or JSON.

```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as folder:
    for name in ("b.txt", "c.txt", "a.txt"):
        (Path(folder) / name).write_text(name, encoding="utf-8")
    print([p.name for p in sorted(Path(folder).glob("*.txt"))])
```

```output
['a.txt', 'b.txt', 'c.txt']
```

> [!CAUTION]
> Never unpickle data from an untrusted source: `pickle.loads` runs code chosen by the sender.

## 15. Capstone project

A resilient batch processor: read JSONL, call a flaky fake API with retries, write results atomically, send failures to a dead-letter file and return a summary. The program is split into one runnable block.

```python
import json
import os
import tempfile
from pathlib import Path

class TransientError(Exception):
    pass

class PermanentError(Exception):
    pass

class FlakyAPI:
    """Fails the first call for ids divisible by 3, always fails id 5 permanently."""
    def __init__(self):
        self.seen = set()

    def predict(self, record):
        rid = record["id"]
        if rid == 5:
            raise PermanentError(f"bad record {rid}")
        if rid % 3 == 0 and rid not in self.seen:
            self.seen.add(rid)
            raise TransientError("temporary failure")
        return {"id": rid, "label": "even" if rid % 2 == 0 else "odd"}

def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)

def with_retry(func, record, attempts=3):
    for attempt in range(1, attempts + 1):
        try:
            return func(record)
        except TransientError:
            if attempt == attempts:
                raise

def atomic_write_jsonl(path, rows):
    tmp = Path(str(path) + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    os.replace(tmp, path)

def run_batch(input_path, output_path, dead_path, api):
    results, dead = [], []
    for record in read_jsonl(input_path):
        try:
            results.append(with_retry(api.predict, record))
        except (TransientError, PermanentError) as exc:
            dead.append({"record": record, "error": str(exc)})
    atomic_write_jsonl(output_path, results)
    atomic_write_jsonl(dead_path, dead)
    return {"ok": len(results), "failed": len(dead)}

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    inp = root / "in.jsonl"
    inp.write_text("".join(json.dumps({"id": i}) + "\n" for i in range(1, 8)), encoding="utf-8")
    summary = run_batch(inp, root / "out.jsonl", root / "dead.jsonl", FlakyAPI())
    assert summary == {"ok": 6, "failed": 1}
    out_ids = [r["id"] for r in read_jsonl(root / "out.jsonl")]
    assert out_ids == [1, 2, 3, 4, 6, 7]
    dead = list(read_jsonl(root / "dead.jsonl"))
    assert dead[0]["record"]["id"] == 5
    assert not list(root.glob("*.tmp"))
    print(summary)
```

```output
{'ok': 6, 'failed': 1}
```

## 16. Solving this section's programming problems

### 1. Safe Division

**Question**
Implement `safe_div(a, b)` that returns `a / b`.

If `b` is zero, catch the `ZeroDivisionError` and return `None` instead of raising.

**Example**
- Input: `safe_div(10, 2)`, `safe_div(1, 0)`
- Output: `5.0`, `None`

**Hints.** (1) Only `ZeroDivisionError` should be handled; other errors (such as `TypeError` for `"a" / 1`) must still surface. (2) Put just the division inside `try`. (3) The LBYL alternative is `if b == 0`, but EAFP also covers `0.0` and other zero-like values.

**Edge cases.** `b == 0.0`, negative numbers, `a == 0`, wrong types.

**Complexity.** O(1).

<details>
<summary>Reference solution</summary>

```python
def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

assert safe_div(10, 2) == 5.0
assert safe_div(1, 0) is None and safe_div(1, 0.0) is None
assert safe_div(0, 5) == 0.0
try:
    safe_div("a", 1)
except TypeError:
    print("TypeError still propagates")
print(safe_div(10, 2), safe_div(1, 0))
```

```output
TypeError still propagates
5.0 None
```

</details>


### 2. Word Count in a File

**Question**
Given a path to a text file, count how many times each word appears and return a dictionary.

Read the file with a `with` statement, treat words as case-insensitive and split on whitespace.

**Example**
- Input: file `a.txt` containing `"the cat the dog"`
- Output: `{'the': 2, 'cat': 1, 'dog': 1}`

**Hints.** (1) Open with `with` and an explicit encoding. (2) Lowercase each line and `split()` (no argument splits on any whitespace and drops empties). (3) Count with `collections.Counter`, streaming line by line so large files work.

**Edge cases.** Empty file, repeated spaces and newlines, mixed case, punctuation (this task splits only on whitespace, so `cat,` and `cat` differ; strip punctuation if you need to).

**Complexity.** O(n) time, O(k) memory for k distinct words.

<details>
<summary>Reference solution</summary>

```python
from collections import Counter
from pathlib import Path
import tempfile

def word_count(path):
    counts = Counter()
    with open(path, encoding="utf-8") as f:
        for line in f:
            counts.update(line.lower().split())
    return dict(counts)

with tempfile.TemporaryDirectory() as folder:
    p = Path(folder) / "a.txt"
    p.write_text("the cat the dog", encoding="utf-8")
    assert word_count(p) == {"the": 2, "cat": 1, "dog": 1}
    p.write_text("", encoding="utf-8")
    assert word_count(p) == {}
    p.write_text("The  THE\nthe", encoding="utf-8")
    assert word_count(p) == {"the": 3}
    print(word_count(Path(folder) / "a.txt"))
```

```output
{'the': 3}
```

</details>


### 3. CSV to JSON

**Question**
Given a CSV file with a header row, convert it to a JSON list where each row becomes an object keyed by the header names.

Values stay as strings.

**Example**
- Input: CSV `name,age\nAnn,30\nBob,25`
- Output: `[{"name": "Ann", "age": "30"}, {"name": "Bob", "age": "25"}]`

**Hints.** (1) `csv.DictReader` already turns the header row into keys. (2) Convert the reader to a list of `dict`s and pass it to `json.dumps`. (3) Open the CSV with `newline=""` and an encoding; values stay strings.

**Edge cases.** Header only (empty list), quoted commas, blank trailing line, non-ASCII text (use `ensure_ascii=False` if you want it readable).

**Complexity.** O(n) time and memory; stream rows to a JSON Lines file if the CSV is huge.

<details>
<summary>Reference solution</summary>

```python
import csv
import json
from pathlib import Path
import tempfile

def csv_to_json(csv_path):
    with open(csv_path, encoding="utf-8", newline="") as f:
        return json.dumps(list(csv.DictReader(f)))

with tempfile.TemporaryDirectory() as folder:
    p = Path(folder) / "people.csv"
    p.write_text("name,age\nAnn,30\nBob,25\n", encoding="utf-8")
    result = csv_to_json(p)
    assert json.loads(result) == [{"name": "Ann", "age": "30"}, {"name": "Bob", "age": "25"}]
    p.write_text("name,age\n", encoding="utf-8")
    assert json.loads(csv_to_json(p)) == []
    print(csv_to_json(Path(folder) / "people.csv"))
```

```output
[]
```

</details>


### 4. Custom Context Manager Timer

**Question**
Implement a `Timer` context manager that records the time when the block starts and prints the elapsed seconds when it exits.

It must still print the time if the block raises an exception.

**Example**
- Input: `with Timer(): time.sleep(1)`
- Output: prints about `Elapsed: 1.0s`

**Hints.** (1) A context manager needs `__enter__` and `__exit__`. (2) Record `time.perf_counter()` on entry and print the difference in `__exit__`, which also runs when the block raises. (3) Return `False` from `__exit__` so exceptions are not hidden; `@contextmanager` with `try/finally` is the shorter form.

**Edge cases.** Exception inside the block, nested timers, very short blocks. Compare timings with tolerance in tests.

**Complexity.** O(1).

<details>
<summary>Reference solution</summary>

```python
import time
from contextlib import contextmanager

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.1f}s")
        return False

@contextmanager
def timer():
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"Elapsed: {time.perf_counter() - start:.1f}s")

with Timer() as t:
    time.sleep(0.1)
assert 0.09 <= t.elapsed < 1.0

try:
    with timer():
        raise RuntimeError("boom")
except RuntimeError:
    print("exception propagated and time printed")
```

```output
Elapsed: 0.1s
Elapsed: 0.0s
exception propagated and time printed
```

</details>


### Practice tasks from the README

The README lists four practice tasks. Each outline below ends in a tested skeleton.

1. **Word counter for a file:** problem 2 above.
2. **Safe division with custom errors:** raise your own error class instead of returning `None`.
3. **CSV-to-JSON converter:** problem 3 above.
4. **A retry helper:** the `retry` function of chapter 11, with only transient errors retried.

```python
class DivisionError(Exception):
    def __init__(self, a):
        super().__init__(f"cannot divide {a} by zero")
        self.a = a

def strict_div(a, b):
    try:
        return a / b
    except ZeroDivisionError as exc:
        raise DivisionError(a) from exc

assert strict_div(6, 3) == 2.0
try:
    strict_div(1, 0)
except DivisionError as exc:
    assert isinstance(exc.__cause__, ZeroDivisionError)
    print(exc)

class Transient(Exception):
    pass

def retry_helper(func, attempts=3):
    last = None
    for _ in range(attempts):
        try:
            return func()
        except Transient as exc:
            last = exc
    raise last

state = {"n": 0}
def sometimes():
    state["n"] += 1
    if state["n"] < 3:
        raise Transient()
    return "done"

assert retry_helper(sometimes) == "done" and state["n"] == 3
print("retry ok")
```

```output
cannot divide 1 by zero
retry ok
```

## 17. Interview Q&A

### Easy

### Easy

#### How does `try` / `except` / `else` / `finally` work?

**Short answer.** `try` runs the risky code. `except` handles matching errors, checked top to bottom. `else` runs only if nothing was raised. `finally` always runs, even after `return` or an unhandled error, so it is the place for cleanup.

**Go deeper:** [Chapter 2](#2-try-except-else-and-finally-beginner)


#### How do you read and write a file?

**Short answer.** Use `with open(path, "r", encoding="utf-8") as f: text = f.read()` to read and `with open(path, "w", encoding="utf-8") as f: f.write(text)` to write. For short files `Path.read_text` and `Path.write_text` do the same.

**Go deeper:** [Chapter 6](#6-reading-and-writing-files-beginner)


#### What is the difference between `r`, `w`, `a` and `rb` modes?

**Short answer.** `r` reads text and requires the file to exist. `w` writes text and erases existing content. `a` appends to the end. `rb` reads raw bytes with no decoding, for binary data.

**Go deeper:** [Chapter 6](#6-reading-and-writing-files-beginner)


#### How do you raise an exception?

**Short answer.** `raise ValueError("message")` raises an exception instance; a bare `raise` inside an `except` block re-raises the current one. Use `raise ... from exc` to chain.

**Go deeper:** [Chapter 3](#3-raising-chaining-and-custom-exceptions-intermediate)


### Medium

### Medium

#### Why use the `with` statement for files?

**Short answer.** `with` guarantees the file is closed when the block ends, even if an exception occurs, because it calls `__exit__`. That prevents leaked handles and lost buffered data and replaces a manual `try/finally`.

**Go deeper:** [Chapter 6](#6-reading-and-writing-files-beginner)


#### How do you create a custom exception class?

**Short answer.** Subclass `Exception` (ideally from a shared base such as `AppError`), name it with an `Error` suffix, and store useful data as attributes, for example `class InsufficientFundsError(BankError)` with `balance` and `requested`.

**Go deeper:** [Chapter 3](#3-raising-chaining-and-custom-exceptions-intermediate)


#### What is the difference between catching `Exception` and a bare `except:`?

**Short answer.** A bare `except:` catches `BaseException`, including `KeyboardInterrupt` and `SystemExit`, so you cannot interrupt or exit the program. `except Exception` leaves those alone. Prefer the narrowest exception you can handle.

**Go deeper:** [Chapter 2](#2-try-except-else-and-finally-beginner)


#### How do you read a large file without loading it all into memory?

**Short answer.** Iterate over the file object line by line (`for line in f`), read in fixed chunks with `f.read(size)`, or build a generator pipeline. Memory use stays constant regardless of file size.

**Go deeper:** [Chapter 6](#6-reading-and-writing-files-beginner)


#### How do you work with JSON and CSV files?

**Short answer.** Use `json.load`/`json.dump` for files and `loads`/`dumps` for strings; use `csv.DictReader`/`DictWriter` with `newline=""` for CSV. JSON cannot represent tuples, sets or datetimes directly, and CSV values are always strings.

**Go deeper:** [Chapter 8](#8-json-csv-and-other-formats-intermediate)


#### What does `raise ... from ...` do?

**Short answer.** `raise NewError(...) from exc` sets `__cause__` on the new exception, so the traceback shows the original error as the direct cause. `from None` suppresses the implicit context.

**Go deeper:** [Chapter 3](#3-raising-chaining-and-custom-exceptions-intermediate)


### Hard

### Hard

#### How do you write your own context manager (class-based and `contextlib`)?

**Short answer.** Class-based: define `__enter__` (acquire, return the resource) and `__exit__(exc_type, exc, tb)` (release; return `True` only to suppress the error). With `contextlib`: decorate a generator that does setup, yields, then cleans up inside `try/finally`.

**Go deeper:** [Chapter 10](#10-context-managers-advanced)


#### What is the order of execution when `finally` contains a `return`?

**Short answer.** `finally` runs before the function returns, and a `return` inside `finally` replaces the earlier return value and discards any exception in flight. It is a bug magnet; Python 3.14 warns about it (PEP 765).

**Go deeper:** [Chapter 4](#4-finally-return-and-exception-groups-advanced)


#### What are exception groups and `except*`?

**Short answer.** An `ExceptionGroup` bundles several exceptions (for example from concurrent tasks). `except*` matches by type inside the group, may run several handlers, and re-raises the remainder. You cannot mix `except` and `except*` in one `try`.

**Go deeper:** [Chapter 4](#4-finally-return-and-exception-groups-advanced)


#### How does `pathlib` improve on `os.path`?

**Short answer.** `pathlib` models paths as objects: join with `/`, use `.name`, `.suffix`, `.parent`, `.exists()`, `.read_text()`, `.glob()` and `.mkdir(parents=True)`. It is cross-platform and shorter than string-based `os.path` calls.

**Go deeper:** [Chapter 7](#7-pathlib-versus-ospath-intermediate)


## 18. Cheat sheet, common mistakes and further reading

| Need | Use |
|---|---|
| Handle an error | `try: ... except SpecificError as e: ...` |
| Always clean up | `finally:` or `with` |
| Chain errors | `raise New(...) from exc` |
| Custom error | `class XError(AppError): ...` |
| Several errors at once | `ExceptionGroup`, `except*` |
| Read text file | `Path(p).read_text(encoding="utf-8")` |
| Stream lines | `for line in open(p, encoding="utf-8")` inside `with` |
| JSON | `json.dumps(obj)`, `json.loads(text)` |
| CSV | `csv.DictReader(f)` with `newline=""` |
| Temp data | `tempfile.TemporaryDirectory()` |
| Atomic file update | write temp file, then `os.replace` |
| Retry | exponential backoff, jitter, only transient errors |

### Common mistakes

1. `except:` or `except Exception: pass` hides bugs. Catch specific errors and log.
2. A huge `try` block catches unrelated errors. Keep it small and use `else`.
3. Forgetting `encoding="utf-8"`. Always pass it.
4. Reading a large file with `read()`. Iterate over lines.
5. Opening with `"w"` and erasing data by mistake. Use `"a"` or `"x"` deliberately.
6. Returning from `finally`. Never do it.
7. Using `assert` for input validation (removed by `-O`). Raise `ValueError`.
8. Building paths with string concatenation. Use `Path` and `/`.
9. Writing results straight to the final file. Write a temp file and `os.replace`.
10. Retrying non-idempotent or permanent failures. Retry only transient errors.
11. Raising a new exception without `from`, losing the cause. Chain it.
12. Trusting user paths (`../`). Resolve and check `is_relative_to`.
13. Logging secrets in tracebacks. Redact first.
14. Forgetting `newline=""` for CSV. Rows with embedded newlines break.

### Further reading

- [Errors and exceptions (tutorial)](https://docs.python.org/3/tutorial/errors.html)
- [Built-in exceptions](https://docs.python.org/3/library/exceptions.html)
- [Reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [pathlib](https://docs.python.org/3/library/pathlib.html)
- [contextlib](https://docs.python.org/3/library/contextlib.html)
- [json](https://docs.python.org/3/library/json.html) and [csv](https://docs.python.org/3/library/csv.html)
- [tempfile](https://docs.python.org/3/library/tempfile.html)

### Related sections

04-functions, 05-oop, 09-concurrency-and-async, 11-testing-and-debugging, 12-standard-library
