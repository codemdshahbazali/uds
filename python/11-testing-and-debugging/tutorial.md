# 11 - Testing and Debugging: Complete Tutorial

> [!NOTE]
> **Audience.** Beginners who can write functions and classes, up to engineers who need production-grade test suites, debugging and profiling skills, and interview-ready answers.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+].
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 12 in order. Chapter 13 covers production habits, 14 AI-engineering applications, 15 a capstone project, 16 solves the programming problems and 17 answers every README question as a self-test. Every `python` block is complete. Examples that run `pytest` create the test files in a temporary folder and run them in a child process, then print the summary line, so you see exactly what the command would report. Blocks that need a third-party package say so and install it in a throw-away environment when the tutorial is verified. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Why test, `assert` and unittest (Beginner)](#1-why-test-assert-and-unittest-beginner)
- [2. pytest basics (Beginner)](#2-pytest-basics-beginner)
- [3. Fixtures (Intermediate)](#3-fixtures-intermediate)
- [4. Parametrized tests (Intermediate)](#4-parametrized-tests-intermediate)
- [5. Mocking (Intermediate)](#5-mocking-intermediate)
- [6. Testing time, randomness, files and network (Advanced)](#6-testing-time-randomness-files-and-network-advanced)
- [7. Testing async code (Advanced)](#7-testing-async-code-advanced)
- [8. Coverage (Intermediate)](#8-coverage-intermediate)
- [9. Property-based testing (Advanced)](#9-property-based-testing-advanced)
- [10. Logging (Intermediate)](#10-logging-intermediate)
- [11. Debugging with pdb and VS Code (Intermediate)](#11-debugging-with-pdb-and-vs-code-intermediate)
- [12. Profiling and timing (Advanced)](#12-profiling-and-timing-advanced)
- [13. Production-grade practices (Production)](#13-production-grade-practices-production)
- [14. AI engineer's lens](#14-ai-engineers-lens)
- [15. Capstone project](#15-capstone-project)
- [16. Solving this section's programming problems](#16-solving-this-sections-programming-problems)
- [17. Interview Q&A](#17-interview-qa)
- [18. Cheat sheet, common mistakes and further reading](#18-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

`unittest`, `logging`, `pdb`, `cProfile`, `timeit` and `unittest.mock` are in the standard library. `pytest`, `coverage` and `hypothesis` are third-party packages. Install them into a virtual environment (see [tutorial 07](../07-modules-and-packages/tutorial.md)).

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install pytest coverage hypothesis
python -m pytest --version
```

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest coverage hypothesis
python -m pytest --version
```

> [!NOTE]
> Run pytest as `python -m pytest` so it uses the interpreter of the active environment and adds the current folder to the import path. In VS Code, open the Testing panel and choose pytest as the framework.

The helper used by the runnable pytest examples writes files to a temporary folder, runs pytest and prints the final summary line without timing.

<!-- requires: pytest -->
```python
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

def pytest_summary(files, *args):
    with tempfile.TemporaryDirectory() as folder:
        for name, body in files.items():
            (Path(folder) / name).write_text(textwrap.dedent(body), encoding="utf-8")
        proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
                              cwd=folder, capture_output=True, text=True, encoding="utf-8")
    return re.sub(r" in [\d.]+s.*", "", proc.stdout.strip().splitlines()[-1])

print(pytest_summary({"test_ok.py": "def test_ok():\n    assert 1 + 1 == 2\n"}))
```

```output
1 passed
```

## 1. Why test, `assert` and unittest (Beginner)

### 1.1 Why write tests

A **unit test** runs a small piece of code with known input and checks the output. Tests catch bugs early, document intended behaviour, let you refactor without fear, and make code reviews and deployments safer. The cost of a bug grows the later you find it.

### 1.2 `assert`

`assert condition, "message"` raises `AssertionError` when the condition is false. Test frameworks build on it. `assert` statements are removed when Python runs with `-O`, which is fine for tests but not for validating user input.

```python
def add(a, b):
    return a + b

assert add(2, 3) == 5
try:
    assert add(2, 2) == 5, "expected 5"
except AssertionError as exc:
    print("failed:", exc)
```

```output
failed: expected 5
```

### 1.3 `unittest`

`unittest` (xUnit style) is in the standard library: subclass `TestCase`, name methods `test_*`, and use `self.assertEqual`, `assertRaises` and friends. `setUp` runs before each test and `tearDown` after.

```python
import io
import unittest

def divide(a, b):
    return a / b

class DivideTests(unittest.TestCase):
    def setUp(self):
        self.numbers = (10, 2)

    def test_divides(self):
        self.assertEqual(divide(*self.numbers), 5)

    def test_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

suite = unittest.defaultTestLoader.loadTestsFromTestCase(DivideTests)
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
print(result.testsRun, result.wasSuccessful())
```

```output
2 True
```

> [!IMPORTANT]
> Interview (E1, E4): tests catch regressions, document behaviour and enable refactoring; `assert` raises `AssertionError` when its condition is false and is stripped by `-O`.

## 2. pytest basics (Beginner)

`pytest` finds files named `test_*.py` or `*_test.py` and functions named `test_*`, runs them and reports. You write plain functions with plain `assert`; on failure pytest shows the values of both sides (assertion rewriting). Compared with `unittest`: less boilerplate, powerful fixtures and parametrization, rich plugins, and it also runs `unittest` tests.

| | `unittest` | `pytest` |
|---|---|---|
| Install | built in | third party |
| Test style | classes, `self.assertX` | functions, `assert` |
| Setup | `setUp`/`tearDown` | fixtures |
| Many inputs | `subTest` loops | `parametrize` |
| Output | basic | detailed diffs |

This is README problem 1: test a calculator, including an expected exception with `pytest.raises`.

<!-- requires: pytest -->
```python
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

def pytest_summary(files, *args):
    with tempfile.TemporaryDirectory() as folder:
        for name, body in files.items():
            (Path(folder) / name).write_text(textwrap.dedent(body), encoding="utf-8")
        proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
                              cwd=folder, capture_output=True, text=True, encoding="utf-8")
    return re.sub(r" in [\d.]+s.*", "", proc.stdout.strip().splitlines()[-1])

files = {
    "calculator.py": """
        def add(a, b):
            return a + b

        def divide(a, b):
            return a / b
    """,
    "test_calculator.py": """
        import pytest
        from calculator import add, divide

        def test_add():
            assert add(2, 3) == 5

        def test_divide_by_zero():
            with pytest.raises(ZeroDivisionError):
                divide(4, 0)

        def test_float_comparison():
            assert divide(1, 3) == pytest.approx(0.3333, abs=1e-3)
    """,
}
print(pytest_summary(files))
```

```output
3 passed
```

Useful command-line options: `-k expr` (select by name), `-x` (stop at first failure), `-v` (verbose), `--lf` (rerun last failures), `-s` (show prints), `--durations=5` (slowest tests), `-m marker`.

> [!IMPORTANT]
> Interview (E2): pytest uses plain functions and `assert` with detailed failure output, fixtures and parametrization; unittest is the built-in xUnit-style framework.

## 3. Fixtures (Intermediate)

A **fixture** is a function decorated with `@pytest.fixture` that prepares something a test needs (data, a temporary file, a database connection). A test asks for it by naming it as a parameter; pytest runs the fixture and passes the result. Code after `yield` is teardown. **Scope** controls how often it is created: `function` (default), `class`, `module`, `session`. Shared fixtures live in `conftest.py`. Built-in fixtures include `tmp_path`, `monkeypatch`, `capsys` and `caplog`.

<!-- requires: pytest -->
```python
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

def pytest_summary(files, *args):
    with tempfile.TemporaryDirectory() as folder:
        for name, body in files.items():
            (Path(folder) / name).write_text(textwrap.dedent(body), encoding="utf-8")
        proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
                              cwd=folder, capture_output=True, text=True, encoding="utf-8")
    return re.sub(r" in [\d.]+s.*", "", proc.stdout.strip().splitlines()[-1])

files = {
    "conftest.py": """
        import pytest

        @pytest.fixture
        def account():
            data = {"balance": 100}
            yield data              # test runs here
            data.clear()            # teardown
    """,
    "test_account.py": """
        def test_deposit(account):
            account["balance"] += 50
            assert account["balance"] == 150

        def test_fresh_each_time(account):
            assert account["balance"] == 100

        def test_tmp_path(tmp_path):
            f = tmp_path / "a.txt"
            f.write_text("hi", encoding="utf-8")
            assert f.read_text(encoding="utf-8") == "hi"

        def test_capture(capsys):
            print("hello")
            assert capsys.readouterr().out == "hello\\n"
    """,
}
print(pytest_summary(files))
```

```output
4 passed
```

> [!TIP]
> Prefer small focused fixtures over large shared ones, and function scope unless creation is expensive. A test should not depend on another test's side effects.

> [!IMPORTANT]
> Interview (M1): fixtures provide setup and teardown through dependency injection by parameter name, with scopes and `yield` for cleanup; `conftest.py` shares them.

## 4. Parametrized tests (Intermediate)

`@pytest.mark.parametrize` runs one test function with many inputs; each combination is reported separately, so you see which one failed. This is README problem 2.

<!-- requires: pytest -->
```python
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

def pytest_summary(files, *args):
    with tempfile.TemporaryDirectory() as folder:
        for name, body in files.items():
            (Path(folder) / name).write_text(textwrap.dedent(body), encoding="utf-8")
        proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
                              cwd=folder, capture_output=True, text=True, encoding="utf-8")
    return re.sub(r" in [\d.]+s.*", "", proc.stdout.strip().splitlines()[-1])

files = {
    "pal.py": """
        def is_palindrome(s):
            s = "".join(c.lower() for c in s if c.isalnum())
            return s == s[::-1]
    """,
    "test_pal.py": """
        import pytest
        from pal import is_palindrome

        @pytest.mark.parametrize("s,exp", [
            ("aba", True),
            ("ab", False),
            ("", True),
            ("A man, a plan, a canal: Panama", True),
        ])
        def test_is_palindrome(s, exp):
            assert is_palindrome(s) is exp
    """,
}
print(pytest_summary(files))
```

```output
4 passed
```

Use `ids=` for readable names, stack decorators for the cross product, and `pytest.param(..., marks=pytest.mark.xfail)` for known failures. With `unittest` use `with self.subTest(case=case):` inside a loop.

> [!IMPORTANT]
> Interview (M2): `parametrize` feeds argument sets to a test; each case is an independent test item.

## 5. Mocking (Intermediate)

A **mock** is a stand-in object that records how it was called and returns what you tell it to. Use mocks to isolate the code under test from slow or unpredictable dependencies (network, clock, database). `unittest.mock.MagicMock` creates objects that accept any attribute or call; `patch("module.name")` temporarily replaces a name **where it is looked up** (the module that imports it), restoring it afterwards.

```python
from unittest.mock import MagicMock, patch
import json
import urllib.request

def get_name(user_id):
    with urllib.request.urlopen(f"http://api.invalid/users/{user_id}") as resp:
        return json.load(resp)["name"]

fake = MagicMock()
fake.__enter__.return_value = fake
fake.read.return_value = b'{"name": "Ann"}'

with patch("urllib.request.urlopen", return_value=fake) as mocked:
    print(get_name(1))
    print(mocked.call_args.args[0])
    mocked.assert_called_once()
```

```output
Ann
http://api.invalid/users/1
```

README problem 3 patches `requests.get` the same way, with the main caveats: patch the name where it is used, set `return_value` and `side_effect` (an exception or a sequence of results) and verify calls with `assert_called_once_with`.

```python
from unittest.mock import MagicMock, patch

class Service:
    def __init__(self, client):
        self.client = client

    def user_name(self, user_id):
        response = self.client.get(f"/users/{user_id}")
        response.raise_for_status()
        return response.json()["name"]

client = MagicMock()
client.get.return_value.json.return_value = {"name": "Bob"}
print(Service(client).user_name(7))
client.get.assert_called_once_with("/users/7")

client.get.side_effect = [ConnectionError("down"), client.get.return_value]
try:
    Service(client).user_name(7)
except ConnectionError as exc:
    print("first call:", exc)
print(Service(client).user_name(7))
```

```output
Bob
first call: down
Bob
```

> [!WARNING]
> A `MagicMock` accepts any call, even misspelled ones, so typos pass silently. Use `create_autospec(real_object)` or `spec=` so the mock rejects attributes the real object lacks. Over-mocking tests the mocks, not the code: prefer dependency injection with small fakes.

> [!IMPORTANT]
> Interview (M3): `patch` replaces a name for the duration of a test, `MagicMock` records calls and returns configurable values; patch where the name is looked up.

## 6. Testing time, randomness, files and network (Advanced)

The rule: make non-determinism a parameter. Inject the clock, the random generator, the sleep function, the HTTP client and the file path; tests pass fakes, production passes the real thing.

```python
import random
from datetime import datetime, timedelta

def is_expired(token_time, now=datetime.now, ttl=timedelta(minutes=5)):
    return now() - token_time > ttl

fixed = datetime(2026, 1, 1, 12, 0)
assert is_expired(fixed, now=lambda: fixed + timedelta(minutes=6)) is True
assert is_expired(fixed, now=lambda: fixed + timedelta(minutes=1)) is False

def sample_ids(items, k, rng):
    return rng.sample(items, k)

assert sample_ids(range(10), 3, random.Random(42)) == sample_ids(range(10), 3, random.Random(42))

def retry(func, attempts, sleep):
    for i in range(attempts):
        try:
            return func()
        except ConnectionError:
            sleep(2 ** i)
    raise ConnectionError("gave up")

waits = []
state = iter([ConnectionError(), ConnectionError(), "ok"])
def flaky():
    value = next(state)
    if isinstance(value, Exception):
        raise value
    return value

assert retry(flaky, 5, waits.append) == "ok" and waits == [1, 2]
print("deterministic tests passed")
```

```output
deterministic tests passed
```

For code you cannot change, `monkeypatch` (pytest) or `patch` temporarily replace things such as `time.time`, environment variables or `random.random`. Test file handling with `tmp_path`. For networking use a local test server or a fake client, never the real internet.

```python
import os
from unittest.mock import patch

def greeting():
    return f"hello {os.environ.get('APP_USER', 'guest')}"

with patch.dict(os.environ, {"APP_USER": "ann"}):
    print(greeting())
print(greeting())

with patch("time.time", return_value=1_700_000_000.0):
    import time
    print(time.time())
```

```output
hello ann
hello guest
1700000000.0
```

> [!IMPORTANT]
> Interview (H1): inject dependencies (clock, RNG, client) or patch them; seed random generators; use temp directories and local fakes instead of the real network.

## 7. Testing async code (Advanced)

Coroutines need an event loop. Without extra plugins use `unittest.IsolatedAsyncioTestCase`, which runs `async def test_*` methods; with pytest, the `pytest-asyncio` or `anyio` plugins add `async def` test support. Fake slow awaits with `asyncio.sleep(0)` or by injecting a fake client.

```python
import asyncio
import unittest

async def fetch_all(client, ids):
    return await asyncio.gather(*(client.get(i) for i in ids))

class FakeClient:
    async def get(self, i):
        await asyncio.sleep(0)
        if i == 3:
            raise KeyError(i)
        return i * 2

class AsyncTests(unittest.IsolatedAsyncioTestCase):
    async def test_fetch_all(self):
        self.assertEqual(await fetch_all(FakeClient(), [1, 2]), [2, 4])

    async def test_error_propagates(self):
        with self.assertRaises(KeyError):
            await fetch_all(FakeClient(), [1, 3])

suite = unittest.defaultTestLoader.loadTestsFromTestCase(AsyncTests)
result = unittest.TestResult()
suite.run(result)
print(result.testsRun, result.wasSuccessful())
```

```output
2 True
```

Use `AsyncMock` (stdlib) to fake awaitable functions.

```python
import asyncio
from unittest.mock import AsyncMock

client = AsyncMock()
client.get.return_value = {"name": "Ann"}
print(asyncio.run(client.get(1)))
client.get.assert_awaited_once_with(1)
```

```output
{'name': 'Ann'}
```

> [!IMPORTANT]
> Interview (H3): run coroutines on an event loop in tests via `IsolatedAsyncioTestCase` or `pytest-asyncio`; use `AsyncMock` and fake clients instead of real network.

## 8. Coverage (Intermediate)

**Test coverage** is the share of your code that runs during tests. `coverage run -m pytest` records it and `coverage report -m` lists lines not executed. Branch coverage (`--branch`) also checks both sides of every `if`. Coverage shows what is **not** tested; it does not show that the tested code is **correct**: a test with no assertion gives full coverage and no protection. Aim for meaningful coverage of important logic (often 80 to 90 percent), not 100 percent for its own sake.

<!-- requires: coverage -->
```python
import subprocess
import sys
import tempfile
from pathlib import Path

CODE = '''def classify(n):
    if n < 0:
        return "negative"
    if n == 0:
        return "zero"
    return "positive"

classify(5)
classify(-1)
'''

with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "mod.py").write_text(CODE, encoding="utf-8")
    run = lambda *a: subprocess.run([sys.executable, "-m", "coverage", *a], cwd=folder, capture_output=True, text=True)
    run("run", "mod.py")
    lines = run("report", "-m").stdout.strip().splitlines()
    print(lines[-1].split())
```

```output
['TOTAL', '8', '1', '88%']
```

The `Missing` column shows line 5 or 4-5: the `n == 0` branch never ran. Add `[tool.coverage.report] fail_under = 85` in `pyproject.toml` to fail CI below a threshold.

> [!IMPORTANT]
> Interview (H2): coverage measures which lines or branches ran, not whether assertions are strong; 100 percent coverage can still hide bugs (missing assertions, missing inputs, integration problems).

## 9. Property-based testing (Advanced)

Instead of hand-picked examples, a **property-based test** states a rule that must hold for all inputs and a library (`hypothesis`) generates many random and edge-case inputs, then **shrinks** a failing input to the simplest counter-example. Typical properties: round trips (`decode(encode(x)) == x`), idempotence (`sort(sort(x)) == sort(x)`), invariants (length preserved), and agreement with a simple reference implementation.

<!-- requires: hypothesis -->
```python
from hypothesis import given, strategies as st

def run_length_encode(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append((s[i], j - i))
        i = j
    return out

def run_length_decode(pairs):
    return "".join(ch * n for ch, n in pairs)

@given(st.text())
def test_round_trip(s):
    assert run_length_decode(run_length_encode(s)) == s

@given(st.lists(st.integers()))
def test_sorted_is_idempotent_and_ordered(xs):
    once = sorted(xs)
    assert sorted(once) == once
    assert all(a <= b for a, b in zip(once, once[1:]))
    assert len(once) == len(xs)

test_round_trip()
test_sorted_is_idempotent_and_ordered()
print("properties hold for 100 generated cases each")
```

```output
properties hold for 100 generated cases each
```

> [!IMPORTANT]
> Interview (H4): property-based testing checks general rules over generated inputs and shrinks failures to minimal examples; `hypothesis` is the standard Python tool.

## 10. Logging (Intermediate)

### 10.1 `print` versus `logging`

`print` is quick for a script you are watching. **Logging** is for real programs: levels let you silence or enable detail without editing code, formats add timestamps and module names, handlers send output to the console, files or services, and logs can be filtered and aggregated.

| Level | Number | Use |
|---|---|---|
| `DEBUG` | 10 | detailed diagnostics |
| `INFO` | 20 | normal events |
| `WARNING` | 30 | something unexpected, still working (default threshold) |
| `ERROR` | 40 | an operation failed |
| `CRITICAL` | 50 | the program may stop |

### 10.2 Configure a logger

A logger has a level; a **handler** has its own level and a **formatter**. `logging.getLogger(__name__)` creates a per-module logger; messages travel to the root logger's handlers (propagation). This is README problem 4.

```python
import logging
import sys

logger = logging.getLogger("app")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter("%(levelname)s:%(message)s"))
logger.addHandler(handler)
logger.propagate = False

logger.info("start")
logger.debug("x")                  # below INFO: not shown
logger.warning("careful %s", "now")  # lazy formatting with arguments
```

```output
INFO:start
WARNING:careful now
```

```python
import logging
import sys

import io

buffer = io.StringIO()
logging.basicConfig(level=logging.DEBUG, format="%(levelname)s:%(name)s:%(message)s", stream=buffer, force=True)
log = logging.getLogger("pipeline.step")
log.debug("details")
try:
    1 / 0
except ZeroDivisionError:
    log.exception("failed")          # message plus the full traceback
lines = buffer.getvalue().splitlines()
print(lines[:2], lines[-1])
```

```output
['DEBUG:pipeline.step:details', 'ERROR:pipeline.step:failed'] ZeroDivisionError: division by zero
```

> [!TIP]
> Use `logger.info("x=%s", x)` (lazy formatting) rather than f-strings, configure logging once at program start (libraries only attach a `NullHandler`), log structured data (JSON) in services, and never log secrets. Use `dictConfig` for larger setups.

> [!IMPORTANT]
> Interview (E3, M4): levels are DEBUG, INFO, WARNING, ERROR, CRITICAL; configure with `basicConfig` or logger, handler and formatter; prefer logging to `print` in anything beyond a quick script.

## 11. Debugging with pdb and VS Code (Intermediate)

Debugging steps: reproduce reliably, read the traceback (bottom first), form a hypothesis, check it (print, log or debugger), fix, add a test that fails without the fix. A **debugger** stops the program at a **breakpoint** so you can inspect variables and step through code. Call `breakpoint()` anywhere to start `pdb`, or run `python -m pdb script.py`. Set `PYTHONBREAKPOINT=0` to disable all `breakpoint()` calls.

| `pdb` command | Meaning |
|---|---|
| `l` / `ll` | list code around the current line / whole function |
| `n` | next line (step over calls) |
| `s` | step into a call |
| `c` | continue to the next breakpoint |
| `b 12`, `b func` | set a breakpoint |
| `p expr`, `pp expr` | print / pretty-print |
| `w` / `u` / `d` | show stack, move up, move down |
| `r` | run until the current function returns |
| `q` | quit |

```python
import io
import pdb

def total(prices):
    result = 0
    for p in prices:
        result += p
    return result

out = io.StringIO()
debugger = pdb.Pdb(stdin=io.StringIO("b 8\nc\np p\np result\nc\n"), stdout=out)
print(debugger.runcall(total, [5, 7]))
print([line for line in out.getvalue().splitlines() if line.startswith("(Pdb) ") and line[6:].isdigit()])
```

```output
12
['(Pdb) 7', '(Pdb) 12']
```

In VS Code: click the gutter to set a breakpoint, press F5 ("Python Debugger: Current File"), use Step Over (F10), Step Into (F11), the Variables, Watch and Call Stack panels, conditional breakpoints (right-click the red dot), logpoints (print without editing code) and "Debug Test" in the Testing panel. After a crash, `python -m pdb -c continue script.py` drops into the debugger at the failing line (post-mortem).

> [!IMPORTANT]
> Interview (M5): use `breakpoint()` or `python -m pdb` with `n`, `s`, `c`, `p`, `b`, `l`; in VS Code set breakpoints, step, watch variables and use conditional breakpoints and "Debug Test".

## 12. Profiling and timing (Advanced)

Measure before optimising. `timeit` runs a snippet many times and reports the time: use it for micro-benchmarks. `cProfile` counts calls and time per function: use it to find which functions dominate a program. [3.15+] `profiling.sampling` is a low-overhead sampling profiler (see the 3.15 documentation); `py-spy` and the VS Code profiler are alternatives for running programs. `tracemalloc` tracks memory.

```python
import cProfile
import pstats
import timeit

def slow_sum(n):
    total = 0
    for i in range(n):
        total += i * i
    return total

def work():
    return [slow_sum(2000) for _ in range(50)]

profiler = cProfile.Profile()
profiler.enable()
work()
profiler.disable()
stats = pstats.Stats(profiler)
names = sorted(func[2] for func in stats.stats if func[2] in ("slow_sum", "work"))
calls = dict(sorted((func[2], v[1]) for func, v in stats.stats.items() if func[2] in ("slow_sum", "work")))
print(names, calls)

t_list = timeit.timeit("[i * i for i in range(1000)]", number=200)
t_gen = timeit.timeit("sum(i * i for i in range(1000))", number=200)
print(t_list > 0, t_gen > 0)
```

```output
['slow_sum', 'work'] {'slow_sum': 50, 'work': 1}
True True
```

```python
import tracemalloc

tracemalloc.start()
data = [str(i) * 10 for i in range(10_000)]
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print("memory tracked:", current > 100_000, peak >= current)
```

```output
memory tracked: True True
```

Command line: `python -m cProfile -o out.prof -s cumtime script.py` and `python -m timeit "..."`. Read `cumtime` (time including callees) for hot paths and `tottime` for time inside the function itself. Optimise the algorithm first (see tutorial [10](../10-algorithms-and-problem-solving/tutorial.md)), then data structures, then native libraries.

> [!IMPORTANT]
> Interview (H5): `timeit` for small snippets; `cProfile` with `pstats` (or a visualiser such as `snakeviz`) for function-level profiling; `tracemalloc` for memory; always measure before and after.

## 13. Production-grade practices (Production)

- **Test pyramid.** Many fast unit tests, fewer integration tests (real database or service in a container), very few end-to-end tests. Keep unit tests under a second in total per module.
- **Arrange, Act, Assert.** One behaviour per test, a name that states the behaviour (`test_withdraw_rejects_overdraft`), no logic (loops, `if`) in tests.
- **Independent and deterministic.** No shared state, no order dependence, no real clock, network or randomness without a seed.
- **Run tests in CI** on every change, on every supported Python version, with coverage and a minimum threshold; fail the build on warnings you care about (`-W error`).
- **Static checks next to tests**: `ruff`, `mypy` or `pyright`, formatting, `pip-audit` (see tutorial [07](../07-modules-and-packages/tutorial.md)).
- **Fix the bug with a test first** (regression test), then the code.
- **Logging and observability**: structured logs with request ids, metrics, error tracking, and tests that assert important log lines with `caplog`.
- **Mark slow or external tests** (`@pytest.mark.slow`, `integration`) and select them with `-m`.
- **Quarantine flaky tests** immediately and fix the cause (time, ordering, shared state); do not just rerun.

```python
import logging

def process(items, logger):
    ok = 0
    for item in items:
        try:
            if item < 0:
                raise ValueError(f"negative item {item}")
            ok += 1
        except ValueError as exc:
            logger.warning("skipped: %s", exc)
    return ok

class ListHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.records = []

    def emit(self, record):
        self.records.append(record.getMessage())

logger = logging.getLogger("tested")
handler = ListHandler()
logger.addHandler(handler)
logger.propagate = False

assert process([1, -2, 3], logger) == 2
assert handler.records == ["skipped: negative item -2"]
print(handler.records)
```

```output
['skipped: negative item -2']
```

## 14. AI engineer's lens

### 14.1 Test LLM-calling code with a fake client

Never call a paid, slow, non-deterministic API in unit tests. Inject a client object and use a fake that returns canned answers and records prompts.

```python
class FakeLLM:
    def __init__(self, answers):
        self.answers, self.prompts = list(answers), []

    def complete(self, prompt):
        self.prompts.append(prompt)
        return self.answers.pop(0)

def classify(client, text):
    reply = client.complete(f"Label as spam or ham: {text}").strip().lower()
    return reply if reply in {"spam", "ham"} else "unknown"

fake = FakeLLM([" Spam ", "ham", "maybe?"])
assert [classify(fake, t) for t in ("win money", "hi mom", "???")] == ["spam", "ham", "unknown"]
assert "win money" in fake.prompts[0]
print(fake.prompts[1])
```

```output
Label as spam or ham: hi mom
```

### 14.2 Deterministic randomness

Seed every random source (`random.Random(seed)`, NumPy generators, framework seeds) and test that the same seed gives the same result.

```python
import random

def train_test_split(items, ratio, seed):
    rng = random.Random(seed)
    shuffled = items[:]
    rng.shuffle(shuffled)
    cut = int(len(shuffled) * ratio)
    return shuffled[:cut], shuffled[cut:]

a = train_test_split(list(range(10)), 0.8, seed=7)
b = train_test_split(list(range(10)), 0.8, seed=7)
assert a == b and len(a[0]) == 8 and sorted(a[0] + a[1]) == list(range(10))
print(len(a[0]), len(a[1]))
```

```output
8 2
```

### 14.3 Testing metrics and evaluation code

Metric functions are pure, so they are ideal for table-driven tests with known answers, including edge cases such as empty input and division by zero.

```python
def precision_recall(y_true, y_pred):
    tp = sum(t == p == 1 for t, p in zip(y_true, y_pred))
    fp = sum(t == 0 and p == 1 for t, p in zip(y_true, y_pred))
    fn = sum(t == 1 and p == 0 for t, p in zip(y_true, y_pred))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    return precision, recall

CASES = [
    (([1, 1, 0, 0], [1, 0, 1, 0]), (0.5, 0.5)),
    (([1, 1], [1, 1]), (1.0, 1.0)),
    (([0, 0], [0, 0]), (0.0, 0.0)),
    (([], []), (0.0, 0.0)),
]
for args, expected in CASES:
    assert precision_recall(*args) == expected, args
print("metric cases ok")
```

```output
metric cases ok
```

### 14.4 Golden (snapshot) tests for prompts

A prompt template is code. Pin its exact output so accidental edits are caught in review.

```python
def build_prompt(question, context):
    return f"Answer using only the context.\nContext: {context}\nQuestion: {question}\nAnswer:"

GOLDEN = "Answer using only the context.\nContext: Paris is in France.\nQuestion: Where is Paris?\nAnswer:"
assert build_prompt("Where is Paris?", "Paris is in France.") == GOLDEN
print("prompt matches golden text")
```

```output
prompt matches golden text
```

### 14.5 Property test without a library

When `hypothesis` is not available you can still generate many seeded random cases and compare with a reference.

```python
import random

def chunk(tokens, size):
    return [tokens[i:i + size] for i in range(0, len(tokens), size)]

rng = random.Random(0)
for _ in range(300):
    tokens = [rng.randint(0, 9) for _ in range(rng.randint(0, 30))]
    size = rng.randint(1, 8)
    chunks = chunk(tokens, size)
    assert [t for c in chunks for t in c] == tokens
    assert all(0 < len(c) <= size for c in chunks)
print("300 random cases passed")
```

```output
300 random cases passed
```

### 14.6 Regression thresholds

Model quality tests assert that a score does not drop below an agreed floor, with a fixed small evaluation set and seeded runs, so they fail only on real regressions.

```python
def accuracy(model, dataset):
    return sum(model(x) == y for x, y in dataset) / len(dataset)

dataset = [(1, "odd"), (2, "even"), (3, "odd"), (4, "even")]
model = lambda x: "even" if x % 2 == 0 else "odd"
assert accuracy(model, dataset) >= 0.95
print(accuracy(model, dataset))
```

```output
1.0
```

## 15. Capstone project

A small, fully tested module: a token-bucket rate limiter with an injectable clock. The program writes the module and a pytest file (fixtures, parametrization, a raised exception, a mock, `caplog`) into a temporary folder, runs pytest and checks the result.

<!-- requires: pytest -->
```python
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

MODULE = '''
import logging

log = logging.getLogger("limiter")

class TokenBucket:
    def __init__(self, capacity, refill_per_second, clock):
        if capacity <= 0 or refill_per_second <= 0:
            raise ValueError("capacity and refill rate must be positive")
        self.capacity, self.rate, self.clock = capacity, refill_per_second, clock
        self.tokens, self.last = float(capacity), clock()

    def allow(self, cost=1):
        now = self.clock()
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        log.warning("rate limited")
        return False
'''

TESTS = '''
import logging
from unittest.mock import MagicMock
import pytest
from limiter import TokenBucket

class FakeClock:
    def __init__(self):
        self.now = 0.0
    def __call__(self):
        return self.now

@pytest.fixture
def clock():
    return FakeClock()

@pytest.fixture
def bucket(clock):
    return TokenBucket(capacity=3, refill_per_second=1, clock=clock)

def test_allows_until_empty(bucket):
    assert [bucket.allow() for _ in range(4)] == [True, True, True, False]

def test_refills_over_time(bucket, clock):
    for _ in range(3):
        bucket.allow()
    clock.now += 2
    assert [bucket.allow() for _ in range(3)] == [True, True, False]

def test_never_exceeds_capacity(bucket, clock):
    clock.now += 100
    assert bucket.allow(3) is True
    assert bucket.allow() is False

@pytest.mark.parametrize("capacity,rate", [(0, 1), (1, 0), (-1, 1)])
def test_invalid_arguments(capacity, rate):
    with pytest.raises(ValueError):
        TokenBucket(capacity, rate, clock=lambda: 0.0)

def test_logs_when_limited(bucket, caplog):
    with caplog.at_level(logging.WARNING, logger="limiter"):
        for _ in range(4):
            bucket.allow()
    assert "rate limited" in caplog.text

def test_uses_injected_clock():
    clock = MagicMock(side_effect=[0.0, 0.0])
    TokenBucket(1, 1, clock).allow()
    assert clock.call_count == 2
'''

with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "limiter.py").write_text(textwrap.dedent(MODULE), encoding="utf-8")
    (Path(folder) / "test_limiter.py").write_text(textwrap.dedent(TESTS), encoding="utf-8")
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                          cwd=folder, capture_output=True, text=True, encoding="utf-8")
summary = re.sub(r" in [\d.]+s.*", "", proc.stdout.strip().splitlines()[-1])
assert summary == "8 passed", proc.stdout
print(summary)
```

```output
8 passed
```

## 16. Solving this section's programming problems

### 1. Test a Calculator

**Question**
Write `pytest` tests for a calculator module with `add(a, b)` and `divide(a, b)`.

Cover a normal case and check that dividing by zero raises `ZeroDivisionError`.

**Example**
- Input: `add(2, 3)`, `divide(4, 0)`
- Output: first test asserts `5`; second test passes only if `ZeroDivisionError` is raised

**Hints.** (1) Put the calculator in `calculator.py` and tests in `test_calculator.py`. (2) One test checks `add(2, 3) == 5`. (3) For the error use `with pytest.raises(ZeroDivisionError): divide(4, 0)`; the test fails if no exception is raised.

**Edge cases.** Negative numbers, floats (`pytest.approx`), zero as the numerator, division by `0.0`.

**Complexity.** Not applicable.

<details>
<summary>Reference solution</summary>

<!-- requires: pytest -->
```python
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

CALC = """
def add(a, b):
    return a + b

def divide(a, b):
    return a / b
"""
TESTS = """
import pytest
from calculator import add, divide

def test_add():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-1, 1) == 0

def test_divide():
    assert divide(4, 2) == 2

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(4, 0)
"""
with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "calculator.py").write_text(textwrap.dedent(CALC), encoding="utf-8")
    (Path(folder) / "test_calculator.py").write_text(textwrap.dedent(TESTS), encoding="utf-8")
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                          cwd=folder, capture_output=True, text=True, encoding="utf-8")
summary = re.sub(r" in [\d.]+s.*", "", proc.stdout.strip().splitlines()[-1])
assert summary == "4 passed"
print(summary)
```

```output
4 passed
```

</details>


### 2. Parametrized Test

**Question**
Given `is_palindrome(s)`, write a single parametrized test that checks several inputs and expected results.

**Example**
- Input: `@pytest.mark.parametrize("s,exp", [("aba", True), ("ab", False)])`
- Output: `2 passed`

**Hints.** (1) `@pytest.mark.parametrize("s,exp", [...])` takes the argument names as one string and a list of tuples. (2) The test function receives each tuple as arguments. (3) Add empty string and mixed-case cases; use `ids` for readable names.

**Edge cases.** Empty string, single character, punctuation, mixed case.

**Complexity.** Not applicable.

<details>
<summary>Reference solution</summary>

<!-- requires: pytest -->
```python
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

CODE = """
def is_palindrome(s):
    s = "".join(c.lower() for c in s if c.isalnum())
    return s == s[::-1]
"""
TESTS = """
import pytest
from pal import is_palindrome

@pytest.mark.parametrize("s,exp", [("aba", True), ("ab", False), ("", True), ("Aa", True), ("a,b,a", True)])
def test_is_palindrome(s, exp):
    assert is_palindrome(s) is exp
"""
with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "pal.py").write_text(textwrap.dedent(CODE), encoding="utf-8")
    (Path(folder) / "test_pal.py").write_text(textwrap.dedent(TESTS), encoding="utf-8")
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                          cwd=folder, capture_output=True, text=True, encoding="utf-8")
summary = re.sub(r" in [\d.]+s.*", "", proc.stdout.strip().splitlines()[-1])
assert summary == "5 passed"
print(summary)
```

```output
5 passed
```

</details>


### 3. Mock an HTTP Call

**Question**
`get_user(id)` calls `requests.get` and returns the `name` field of the JSON response.

Test it by patching `requests.get` with `unittest.mock.patch` so that no real network request is made.

**Example**
- Input: `get_user(1)` with `requests.get` patched to return `{"name": "Ann"}`
- Output: `"Ann"`

**Hints.** (1) Patch `requests.get` in the namespace where the code under test looks it up: `patch("users.requests.get")`. (2) The patched `get` returns a mock whose `.json()` returns `{"name": "Ann"}`. (3) Assert the result and that `get` was called once with the expected URL.

**Edge cases.** `raise_for_status` raising `HTTPError`, a `side_effect` that raises `ConnectionError`, a missing `name` key.

**Complexity.** Not applicable.

<details>
<summary>Reference solution</summary>

<!-- requires: pytest requests -->
```python
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

CODE = """
import requests

def get_user(user_id):
    response = requests.get(f"https://api.example.invalid/users/{user_id}", timeout=5)
    response.raise_for_status()
    return response.json()["name"]
"""
TESTS = """
from unittest.mock import MagicMock, patch
import pytest
from users import get_user

def test_get_user_returns_name():
    fake = MagicMock()
    fake.json.return_value = {"name": "Ann"}
    with patch("users.requests.get", return_value=fake) as mocked:
        assert get_user(1) == "Ann"
    mocked.assert_called_once()
    assert mocked.call_args.args[0].endswith("/users/1")

def test_get_user_propagates_network_error():
    with patch("users.requests.get", side_effect=ConnectionError("down")):
        with pytest.raises(ConnectionError):
            get_user(1)
"""
with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "users.py").write_text(textwrap.dedent(CODE), encoding="utf-8")
    (Path(folder) / "test_users.py").write_text(textwrap.dedent(TESTS), encoding="utf-8")
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                          cwd=folder, capture_output=True, text=True, encoding="utf-8")
summary = re.sub(r" in [\d.]+s.*", "", proc.stdout.strip().splitlines()[-1])
assert summary == "2 passed"
print(summary)
```

```output
2 passed
```

</details>


### 4. Configure Logging

**Question**
Configure the `logging` module to show messages at `INFO` level and above, using the format `LEVEL:message`.

A `DEBUG` message must not appear.

**Example**
- Input: `logger.info("start")`, `logger.debug("x")`
- Output: `INFO:start`

**Hints.** (1) Create a named logger, set its level to `INFO`, attach a `StreamHandler` with `Formatter("%(levelname)s:%(message)s")`. (2) A `DEBUG` message is below the threshold and is dropped. (3) `logging.basicConfig(level=..., format=...)` does the same for the root logger.

**Edge cases.** Duplicate handlers when the setup code runs twice, messages also appearing through the root logger (`propagate = False`), `force=True` for `basicConfig` when handlers already exist.

**Complexity.** Not applicable.

<details>
<summary>Reference solution</summary>

```python
import io
import logging

stream = io.StringIO()
logger = logging.getLogger("demo")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler(stream)
handler.setFormatter(logging.Formatter("%(levelname)s:%(message)s"))
logger.addHandler(handler)
logger.propagate = False

logger.info("start")
logger.debug("x")
assert stream.getvalue() == "INFO:start\n"
print(stream.getvalue().strip())
```

```output
INFO:start
```

</details>


### Practice tasks from the README

1. **Tests for a calculator:** problem 1.
2. **Tests for a bank account class:** a class with state is tested with a fixture that creates a fresh account for each test.
3. **Mock an HTTP call:** problem 3.
4. **Profile a slow function:** use `cProfile` as in chapter 12 and compare two implementations with `timeit`.

```python
import cProfile
import io
import pstats

class InsufficientFunds(Exception):
    pass

class Account:
    def __init__(self, balance=0):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFunds(f"balance {self.balance}, requested {amount}")
        self.balance -= amount

account = Account(100)
account.withdraw(30)
assert account.balance == 70
try:
    account.withdraw(500)
except InsufficientFunds:
    print("overdraft rejected")

def slow():
    return sum(i * i for i in range(20_000))

profiler = cProfile.Profile()
profiler.runcall(slow)
buffer = io.StringIO()
pstats.Stats(profiler, stream=buffer).sort_stats("cumulative").print_stats(3)
print("profile produced:", "function calls" in buffer.getvalue())
```

```output
overdraft rejected
profile produced: True
```

## 17. Interview Q&A

### Easy

### Easy

#### Why write unit tests?

**Short answer.** Tests catch regressions early, document expected behaviour, make refactoring and upgrades safe, and speed up reviews and releases; a bug is cheaper to fix the sooner it is found.

**Go deeper:** [Chapter 1](#1-why-test-assert-and-unittest-beginner)


#### What is the difference between `unittest` and `pytest`?

**Short answer.** `unittest` is built in, class-based with `self.assertX` methods. `pytest` needs installing but uses plain functions and `assert`, shows detailed failure diffs, and adds fixtures, parametrization and plugins; it can run `unittest` tests too.

**Go deeper:** [Chapter 2](#2-pytest-basics-beginner)


#### How do you use `print` vs `logging` for debugging?

**Short answer.** `print` is fine for a quick look. `logging` has levels, formatting, handlers (console, file, remote), per-module loggers and can be reconfigured without editing code, so use it in real programs.

**Go deeper:** [Chapter 10](#10-logging-intermediate)


#### What does `assert` do?

**Short answer.** `assert condition, message` raises `AssertionError` if the condition is false. It is the basis of tests; it is stripped under `python -O`, so never use it to validate user input.

**Go deeper:** [Chapter 1](#1-why-test-assert-and-unittest-beginner)


### Medium

### Medium

#### What are fixtures in `pytest` and how do they work?

**Short answer.** A fixture is a function marked `@pytest.fixture` that provides setup (and teardown after `yield`); tests receive it by naming it as a parameter. It has scopes (function, class, module, session) and can live in `conftest.py`.

**Go deeper:** [Chapter 3](#3-fixtures-intermediate)


#### How do you parametrize a test?

**Short answer.** Use `@pytest.mark.parametrize("a,b,expected", [...])`; pytest generates one test per case and reports each separately. In `unittest` use `subTest` inside a loop.

**Go deeper:** [Chapter 4](#4-parametrized-tests-intermediate)


#### What is mocking? How do `unittest.mock.patch` and `MagicMock` work?

**Short answer.** A mock replaces a dependency and records calls. `patch("module.name")` swaps the name where it is looked up for the duration of a test; `MagicMock` accepts any attribute or call and can return values (`return_value`) or raise (`side_effect`). Prefer `autospec` to catch typos.

**Go deeper:** [Chapter 5](#5-mocking-intermediate)


#### What are the logging levels and how do you configure a logger?

**Short answer.** DEBUG (10), INFO (20), WARNING (30, the default threshold), ERROR (40), CRITICAL (50). Configure with `logging.basicConfig(level=..., format=...)` or by creating a logger, adding a handler with a formatter and setting levels.

**Go deeper:** [Chapter 10](#10-logging-intermediate)


#### How do you use `pdb` or the VS Code debugger?

**Short answer.** Call `breakpoint()` or run `python -m pdb script.py` and use `n`, `s`, `c`, `p`, `b`, `l`, `w`. In VS Code set breakpoints in the gutter, press F5, step with F10 and F11, watch variables, and use conditional breakpoints or "Debug Test".

**Go deeper:** [Chapter 11](#11-debugging-with-pdb-and-vs-code-intermediate)


### Hard

### Hard

#### How do you test code that uses time, randomness or network calls?

**Short answer.** Make non-determinism injectable: pass the clock, random generator, sleep function and HTTP client as parameters; in tests pass fakes, fixed times and seeds, or patch them. Use temp directories for files and local fakes instead of the real network.

**Go deeper:** [Chapter 6](#6-testing-time-randomness-files-and-network-advanced)


#### What is test coverage and what are its limits?

**Short answer.** Coverage measures which lines or branches ran during tests (`coverage run -m pytest`, `coverage report -m`). It cannot prove correctness: code can run with no meaningful assertion, and missing behaviours and inputs are invisible.

**Go deeper:** [Chapter 8](#8-coverage-intermediate)


#### How do you test async code?

**Short answer.** Run coroutines on an event loop: `unittest.IsolatedAsyncioTestCase`, or `pytest-asyncio`/`anyio` for `async def` tests; fake awaitables with `AsyncMock` and fake clients; avoid real sleeping and network.

**Go deeper:** [Chapter 7](#7-testing-async-code-advanced)


#### What is property-based testing (`hypothesis`)?

**Short answer.** Instead of fixed examples you state properties that must hold for all inputs and `hypothesis` generates many cases and shrinks failures to a minimal counter-example; good for round trips, idempotence and invariants.

**Go deeper:** [Chapter 9](#9-property-based-testing-advanced)


#### How would you profile slow code (`cProfile`, `timeit`)?

**Short answer.** `timeit` for micro-benchmarks, `cProfile` plus `pstats` (or `snakeviz`) to find hot functions, `tracemalloc` for memory, `py-spy` for running processes. Measure before and after every change.

**Go deeper:** [Chapter 12](#12-profiling-and-timing-advanced)


## 18. Cheat sheet, common mistakes and further reading

| Need | Use |
|---|---|
| Run tests | `python -m pytest -q` |
| Select tests | `-k name`, `-m marker`, `--lf`, `-x` |
| Expect an exception | `with pytest.raises(Err):` |
| Many inputs | `@pytest.mark.parametrize` |
| Setup and teardown | `@pytest.fixture` with `yield` |
| Temp files, env, output | `tmp_path`, `monkeypatch`, `capsys`, `caplog` |
| Fake a dependency | `unittest.mock.patch`, `MagicMock`, `AsyncMock` |
| Coverage | `coverage run -m pytest`, `coverage report -m` |
| Debug | `breakpoint()`, `python -m pdb` |
| Profile | `cProfile`, `timeit`, `tracemalloc` |
| Logging | `logging.getLogger(__name__)`, `logger.exception` |

### Common mistakes

1. Tests that depend on each other or on order. Make each independent.
2. Patching the wrong name (patch where it is used, not where it is defined).
3. Real network, clock or randomness in unit tests. Inject or fake them.
4. Tests without assertions (high coverage, no protection).
5. Asserting on floats with `==`. Use `pytest.approx`.
6. Testing implementation details instead of behaviour.
7. Over-mocking until tests only test the mocks.
8. `except Exception` in tests hiding failures. Use `pytest.raises`.
9. Huge shared fixtures with hidden state.
10. Using `print` debugging in committed code. Use `logging`.
11. Logging with f-strings and secrets. Use lazy `%s` arguments and redact.
12. Calling `logging.basicConfig` in libraries.
13. Optimising without profiling.
14. Ignoring flaky tests instead of fixing the cause.

### Further reading

- [unittest](https://docs.python.org/3/library/unittest.html) and [unittest.mock](https://docs.python.org/3/library/unittest.mock.html)
- [logging](https://docs.python.org/3/library/logging.html) and [Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [pdb](https://docs.python.org/3/library/pdb.html)
- [The Python profilers](https://docs.python.org/3/library/profile.html) and [timeit](https://docs.python.org/3/library/timeit.html)
- [pytest documentation](https://docs.pytest.org/)
- [Hypothesis documentation](https://hypothesis.readthedocs.io/)

### Related sections

04-functions, 06-error-handling-and-files, 09-concurrency-and-async, 10-algorithms-and-problem-solving
