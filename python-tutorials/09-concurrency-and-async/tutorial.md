# 09 - Concurrency and Async: Complete Tutorial

> [!NOTE]
> **Audience.** Beginners who know functions and basic OOP, up to engineers who need production-grade concurrent programs and interview-ready answers.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+].
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 11 in order. Chapter 12 covers production habits, 13 AI-engineering applications, 14 a capstone project, 15 solves the programming problems and 16 answers every README question as a self-test. Every `python` block is complete: copy it into a file and run it. Timing-based examples print comparisons (`True`/`False`) instead of raw seconds so results are stable. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Concurrency, parallelism, I/O-bound and CPU-bound (Beginner)](#1-concurrency-parallelism-io-bound-and-cpu-bound-beginner)
- [2. Threads and the GIL (Beginner)](#2-threads-and-the-gil-beginner)
- [3. Race conditions, locks and deadlocks (Intermediate)](#3-race-conditions-locks-and-deadlocks-intermediate)
- [4. Queues, events and producer/consumer (Intermediate)](#4-queues-events-and-producerconsumer-intermediate)
- [5. concurrent.futures (Intermediate)](#5-concurrentfutures-intermediate)
- [6. multiprocessing and sharing data between processes (Advanced)](#6-multiprocessing-and-sharing-data-between-processes-advanced)
- [7. asyncio basics: async and await (Intermediate)](#7-asyncio-basics-async-and-await-intermediate)
- [8. Tasks, gather, TaskGroup, timeouts and cancellation (Advanced)](#8-tasks-gather-taskgroup-timeouts-and-cancellation-advanced)
- [9. The event loop, queues and blocking code (Advanced)](#9-the-event-loop-queues-and-blocking-code-advanced)
- [10. Free-threaded Python (Advanced)](#10-free-threaded-python-advanced)
- [11. Choosing the right tool (Intermediate)](#11-choosing-the-right-tool-intermediate)
- [12. Production-grade practices (Production)](#12-production-grade-practices-production)
- [13. AI engineer's lens](#13-ai-engineers-lens)
- [14. Capstone project](#14-capstone-project)
- [15. Solving this section's programming problems](#15-solving-this-sections-programming-problems)
- [16. Interview Q&A](#16-interview-qa)
- [17. Cheat sheet, common mistakes and further reading](#17-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

Nothing to install: `threading`, `multiprocessing`, `concurrent.futures`, `queue` and `asyncio` are in the standard library. The installation guide is in [tutorial 01](../01-basics/tutorial.md).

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
> Windows and macOS start new processes with **spawn** (a fresh interpreter imports your file again), so process code must sit under `if __name__ == "__main__":` and use functions defined at module top level. Linux used **fork** for years; [3.14+] the default there is **forkserver**. Write for spawn and it works everywhere.

## 1. Concurrency, parallelism, I/O-bound and CPU-bound (Beginner)

**Concurrency** means several tasks are in progress during the same period, by taking turns: one cook switching between pans. **Parallelism** means several tasks run at the same instant on different CPU cores: several cooks. A task is **I/O-bound** when it mostly waits (network, disk, database), and **CPU-bound** when it spends its time computing (image processing, number crunching).

| | I/O-bound | CPU-bound |
|---|---|---|
| Bottleneck | waiting | the processor |
| Helps | threads, asyncio (concurrency) | processes (parallelism), native libraries |
| Example | calling an LLM API 50 times | tokenising a million documents |

```python
import time
from concurrent.futures import ThreadPoolExecutor

def wait_for_api(n):
    time.sleep(0.2)          # stands in for network latency
    return n

start = time.perf_counter()
sequential = [wait_for_api(i) for i in range(5)]
t_seq = time.perf_counter() - start

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=5) as pool:
    concurrent = list(pool.map(wait_for_api, range(5)))
t_con = time.perf_counter() - start

print(sequential == concurrent, t_seq > 0.9, t_con < 0.6)
```

```output
True True True
```

> [!IMPORTANT]
> Interview (E1, M5): concurrency is dealing with many things at once (interleaving); parallelism is doing many things at once (simultaneous cores). Choose by bottleneck: I/O-bound versus CPU-bound.

## 2. Threads and the GIL (Beginner)

A **thread** is an independent path of execution inside a process; threads share the same memory. A **process** has its own memory and interpreter, so processes are isolated but communication is more expensive. The **GIL** (global interpreter lock) in standard CPython lets only one thread execute Python bytecode at a time, which protects the interpreter's internal data. Consequences: threads do not speed up CPU-bound Python code, but they do overlap waiting, because the GIL is released during blocking I/O and in many C extensions (NumPy, hashing, compression).

```python
import threading
import time

results = []

def worker(name, delay):
    time.sleep(delay)
    results.append(name)

threads = [threading.Thread(target=worker, args=(f"t{i}", 0.05 * (3 - i))) for i in range(3)]
for t in threads:
    t.start()
for t in threads:
    t.join()                 # wait for the thread to finish
print(results, threading.active_count())
```

```output
['t2', 't1', 't0'] 1
```

```python
import threading
import time

def count(n):
    while n:
        n -= 1

N = 3_000_000
start = time.perf_counter()
count(N); count(N)
one_after_another = time.perf_counter() - start

start = time.perf_counter()
ts = [threading.Thread(target=count, args=(N,)) for _ in range(2)]
for t in ts: t.start()
for t in ts: t.join()
threaded = time.perf_counter() - start
print("threads are not faster for CPU-bound code:", threaded > one_after_another * 0.6)
```

```output
threads are not faster for CPU-bound code: True
```

Mark background helpers `daemon=True` so they do not keep the program alive at exit. Use `threading.local()` for per-thread data.

> [!IMPORTANT]
> Interview (E2, E3): the GIL serialises Python bytecode execution in one process; threads share memory, processes do not.

## 3. Race conditions, locks and deadlocks (Intermediate)

### 3.1 Race conditions

A **race condition** is a bug whose outcome depends on timing. `counter += 1` is really three steps (read, add, write); another thread can run between them and one update is lost. Even with the GIL this happens. The demo below forces a thread switch inside the read-modify-write so the loss is reliable.

```python
import threading
import time

counter = 0

def unsafe():
    global counter
    for _ in range(200):
        value = counter
        time.sleep(0)          # lets another thread run now
        counter = value + 1

threads = [threading.Thread(target=unsafe) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print("updates lost:", counter < 800)
```

```output
updates lost: True
```

### 3.2 Locks

A `threading.Lock` lets one thread at a time into a protected section. Use it as a context manager so it is always released. This is README problem 2.

```python
import threading

counter = 0
lock = threading.Lock()

def safe(n):
    global counter
    for _ in range(n):
        with lock:
            counter += 1

threads = [threading.Thread(target=safe, args=(1000,)) for _ in range(10)]
for t in threads: t.start()
for t in threads: t.join()
print(counter)
```

```output
10000
```

`RLock` can be re-acquired by the thread that holds it; `Semaphore(n)` allows n holders; `Event` signals between threads; `Condition` waits for a state change; `Barrier(n)` makes n threads wait for each other.

### 3.3 Deadlocks

A **deadlock** happens when threads wait for each other forever: A holds lock 1 and wants lock 2, B holds lock 2 and wants lock 1. Avoid it by always acquiring locks in the same global order, holding locks briefly, avoiding nested locks, using timeouts, or using queues instead of shared state. The demo uses a barrier and timeouts so it ends.

```python
import threading

lock_a, lock_b = threading.Lock(), threading.Lock()
barrier = threading.Barrier(2)
outcome = []

def worker(first, second):
    with first:
        barrier.wait()                          # both now hold their first lock
        got = second.acquire(timeout=0.2)       # nobody will release: times out
        outcome.append(got)
        if got:
            second.release()

t1 = threading.Thread(target=worker, args=(lock_a, lock_b))
t2 = threading.Thread(target=worker, args=(lock_b, lock_a))
t1.start(); t2.start(); t1.join(); t2.join()
print("deadlocked:", outcome == [False, False])

# fix: same acquisition order everywhere
def ordered():
    for lock in (lock_a, lock_b):
        lock.acquire()
    for lock in (lock_b, lock_a):
        lock.release()

ordered()
print("ordered acquisition ok")
```

```output
deadlocked: False
ordered acquisition ok
```

> [!IMPORTANT]
> Interview (M2, H3): a race condition is a timing-dependent bug on shared state, fixed by locks, atomic operations or by not sharing; deadlock needs circular waiting, prevented by lock ordering, timeouts or avoiding nested locks.

## 4. Queues, events and producer/consumer (Intermediate)

`queue.Queue` is thread-safe: it does its own locking and blocks when empty or full (a `maxsize` gives backpressure). Producers `put`, consumers `get`, and a **sentinel** value (here `None`) says "no more work". This is README problem 3.

```python
import queue
import threading

q = queue.Queue(maxsize=3)
received = []

def producer():
    for n in range(1, 6):
        q.put(n)
    q.put(None)                  # sentinel: done

def consumer():
    while (item := q.get()) is not None:
        received.append(item)
        q.task_done()

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)
p.start(); c.start(); p.join(); c.join()
print(received)
```

```output
[1, 2, 3, 4, 5]
```

An `Event` is a flag threads can wait on; use it to ask workers to stop.

```python
import threading
import time

stop = threading.Event()
ticks = []

def worker():
    while not stop.is_set():
        ticks.append(1)
        stop.wait(0.01)

t = threading.Thread(target=worker)
t.start()
time.sleep(0.1)
stop.set()
t.join()
print("stopped cleanly:", len(ticks) > 0, not t.is_alive())
```

```output
stopped cleanly: True True
```

## 5. concurrent.futures (Intermediate)

`ThreadPoolExecutor` and `ProcessPoolExecutor` run callables on a pool of workers behind one interface. `submit` returns a `Future` (a handle for a result that will exist later); `map` returns results in input order; `as_completed` yields futures as they finish. Exceptions raised in a worker are re-raised by `future.result()`.

```python
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch(n):
    time.sleep(0.05 * (4 - n))
    if n == 3:
        raise ValueError("bad item 3")
    return n * 10

with ThreadPoolExecutor(max_workers=4) as pool:
    futures = {pool.submit(fetch, n): n for n in range(1, 5)}
    for fut in as_completed(futures):
        n = futures[fut]
        try:
            print(n, "->", fut.result())
        except ValueError as exc:
            print(n, "failed:", exc)
```

```output
4 -> 40
3 failed: bad item 3
2 -> 20
1 -> 10
```

Use a process pool for CPU-bound work: processes bypass the GIL. Arguments and results must be **picklable** (convertible to bytes), so use top-level functions. This is README problem 4.

```python
from concurrent.futures import ProcessPoolExecutor

def square(n):
    return n * n

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(square, range(5))))
```

```output
[0, 1, 4, 9, 16]
```

> [!WARNING]
> Starting a process has a cost, and data is copied between processes. A process pool only pays off when each task does enough work. Without the `__main__` guard, spawn-based platforms re-run your script in every worker and fail.

> [!IMPORTANT]
> Interview (M3): `concurrent.futures` offers uniform thread and process pools with `submit`, `map`, `Future` and `as_completed`.

## 6. multiprocessing and sharing data between processes (Advanced)

Processes do not share memory. Safe ways to share: send messages through `multiprocessing.Queue` or `Pipe`; use shared-memory primitives (`Value`, `Array`, `shared_memory.SharedMemory`) with a lock; or use a `Manager` that hosts objects in a server process. Messages are pickled, so prefer small, immutable data. Avoid shared state when you can: have workers return results.

```python
import multiprocessing as mp

def worker(q, n):
    q.put(n * n)

def add_many(counter, n):
    for _ in range(n):
        with counter.get_lock():
            counter.value += 1

if __name__ == "__main__":
    q = mp.Queue()
    procs = [mp.Process(target=worker, args=(q, n)) for n in range(4)]
    for p in procs: p.start()
    results = sorted(q.get() for _ in procs)
    for p in procs: p.join()
    print(results)

    counter = mp.Value("i", 0)
    procs = [mp.Process(target=add_many, args=(counter, 500)) for _ in range(4)]
    for p in procs: p.start()
    for p in procs: p.join()
    print(counter.value)
```

```output
[0, 1, 4, 9]
2000
```

> [!CAUTION]
> Never unpickle data received from an untrusted process or network peer: unpickling can execute code.

> [!IMPORTANT]
> Interview (H4): processes do not share memory; use queues or pipes (message passing), `Value`/`Array` with locks, shared memory blocks or a `Manager`, and prefer returning results.

## 7. asyncio basics: async and await (Intermediate)

**asyncio** runs many tasks on one thread using **cooperative multitasking**: a task runs until it reaches an `await` on something that must wait, then the **event loop** switches to another task. `async def` defines a **coroutine function**; calling it returns a coroutine object that does nothing until awaited or scheduled. `asyncio.run(main())` starts the loop. Everything on the loop must avoid blocking calls (`time.sleep`, blocking HTTP clients); use `await asyncio.sleep` and async libraries.

```python
import asyncio

async def greet(name, delay):
    await asyncio.sleep(delay)
    return f"hello {name}"

async def main():
    coro = greet("ann", 0.01)
    print(type(coro).__name__)
    print(await coro)

asyncio.run(main())
```

```output
coroutine
hello ann
```

Concurrent execution with `asyncio.gather` (README problem 1):

```python
import asyncio
import time

async def task(n):
    await asyncio.sleep(0.3)
    return n

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(task(1), task(2), task(3))
    elapsed = time.perf_counter() - start
    print(results, "concurrent:", elapsed < 0.6)

asyncio.run(main())
```

```output
[1, 2, 3] concurrent: True
```

> [!WARNING]
> A coroutine that is never awaited silently does nothing (Python emits a `RuntimeWarning`). A blocking call such as `time.sleep(1)` inside `async def` freezes every other task.

> [!IMPORTANT]
> Interview (M4): `async def` makes a coroutine; `await` suspends it until the awaited operation finishes, handing control back to the event loop.

## 8. Tasks, gather, TaskGroup, timeouts and cancellation (Advanced)

`asyncio.create_task(coro)` schedules a coroutine to start running soon and returns a `Task`; you can await it later. `gather(*coros)` runs several and collects results in order (with `return_exceptions=True` it returns errors instead of raising). `asyncio.TaskGroup` [3.11+] is **structured concurrency**: tasks started inside the `async with` block are all awaited when it exits, and if one fails the others are cancelled and the errors arrive as an `ExceptionGroup`.

| | `create_task` | `gather` | `TaskGroup` |
|---|---|---|---|
| Starts tasks | immediately | wraps and starts | `tg.create_task` |
| Result handling | await each task | list in order | results via the tasks |
| On error | you must handle it | first error raised (others keep running) unless `return_exceptions=True` | cancels siblings, raises `ExceptionGroup` |

```python
import asyncio

async def work(name, delay, fail=False):
    await asyncio.sleep(delay)
    if fail:
        raise ValueError(f"{name} failed")
    return name

async def main():
    task = asyncio.create_task(work("a", 0.01))
    print(await task)
    print(await asyncio.gather(work("b", 0.01), work("c", 0.02, fail=True), return_exceptions=True))
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(work("d", 0.01))
            tg.create_task(work("e", 0.02, fail=True))
            tg.create_task(work("f", 1.0))      # cancelled when e fails
    except* ValueError as eg:
        print("group error:", [str(e) for e in eg.exceptions])

asyncio.run(main())
```

```output
a
['b', ValueError('c failed')]
group error: ['e failed']
```

Timeouts and cancellation: `asyncio.timeout(seconds)` [3.11+] cancels the block by raising `CancelledError` internally and `TimeoutError` outside. Catch `CancelledError` only to clean up, then re-raise. A `Semaphore` limits concurrency.

```python
import asyncio

async def slow():
    try:
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print("cleaning up")
        raise

async def limited(sem, n, active, peak):
    async with sem:
        active.append(n)
        peak.append(len(active))
        await asyncio.sleep(0.02)
        active.remove(n)
        return n

async def main():
    try:
        async with asyncio.timeout(0.05):
            await slow()
    except TimeoutError:
        print("timed out")

    sem, active, peak = asyncio.Semaphore(3), [], []
    results = await asyncio.gather(*(limited(sem, n, active, peak) for n in range(10)))
    print(results, "max concurrent:", max(peak))

asyncio.run(main())
```

```output
cleaning up
timed out
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9] max concurrent: 3
```

> [!IMPORTANT]
> Interview (H2): `create_task` starts a task you manage; `gather` collects several results; `TaskGroup` guarantees children finish or are cancelled together and reports errors as an `ExceptionGroup`.

## 9. The event loop, queues and blocking code (Advanced)

The event loop keeps a queue of ready callbacks and a selector watching sockets. It runs a ready task until its next `await` that cannot finish immediately, registers what that task waits for, then runs the next ready task; when I/O or a timer completes, the waiting task is made ready again. There is one thread and no preemption: a task that never awaits starves all others. Tasks are scheduled in FIFO order of readiness.

```python
import asyncio

async def worker(name, steps, log):
    for i in range(steps):
        log.append(f"{name}{i}")
        await asyncio.sleep(0)      # yield control to the loop

async def main():
    log = []
    await asyncio.gather(worker("a", 3, log), worker("b", 3, log))
    print(log)

asyncio.run(main())
```

```output
['a0', 'b0', 'a1', 'b1', 'a2', 'b2']
```

Run blocking functions off the loop with `asyncio.to_thread` (I/O) or `loop.run_in_executor` with a process pool (CPU). `asyncio.Queue` is the async producer/consumer tool.

```python
import asyncio
import time

def blocking_io():
    time.sleep(0.1)
    return "blocking result"

async def producer(q):
    for n in range(3):
        await q.put(n)
    await q.put(None)

async def consumer(q, out):
    while (item := await q.get()) is not None:
        out.append(item)

async def main():
    print(await asyncio.to_thread(blocking_io))
    q, out = asyncio.Queue(), []
    await asyncio.gather(producer(q), consumer(q, out))
    print(out)

asyncio.run(main())
```

```output
blocking result
[0, 1, 2]
```

> [!IMPORTANT]
> Interview (H1): a single-threaded loop runs ready tasks until they await something unavailable, then switches; I/O readiness and timers re-queue tasks; nothing preempts a task that does not await.

## 10. Free-threaded Python (Advanced)

In a **free-threaded** build (no GIL; installed as `python3.13t` or `python3.15t`, experimental in 3.13 and supported but optional from 3.14) several threads run Python bytecode truly in parallel, so CPU-bound threaded code can use several cores. The standard build still has the GIL. Consequences: shared-state bugs are exposed more often, so use locks consistently; extension modules must declare support (otherwise the GIL is re-enabled); single-thread speed is somewhat lower; check with `sys._is_gil_enabled()` [3.13+].

```python
import sys
import sysconfig

gil_enabled = getattr(sys, "_is_gil_enabled", lambda: True)()
print("free-threaded build:", bool(sysconfig.get_config_var("Py_GIL_DISABLED")))
print("GIL enabled now:", gil_enabled)
```

```output
free-threaded build: False
GIL enabled now: True
```

> [!NOTE]
> Install a free-threaded interpreter with `uv python install 3.15t` or `py install 3.15t` (Windows Python install manager). On macOS, 3.15 installers include it as the default build option; confirm in the release notes for your version.

> [!IMPORTANT]
> Interview (H5): without the GIL threads run in parallel on several cores; data structures need explicit locking, libraries must be thread-safe, and some single-thread overhead appears. The default build keeps the GIL.

## 11. Choosing the right tool (Intermediate)

| Situation | Use |
|---|---|
| Many waiting network or disk calls, modern async libraries | `asyncio` (thousands of tasks, cheap) |
| Waiting I/O with blocking libraries | `ThreadPoolExecutor` |
| CPU-bound pure Python | `ProcessPoolExecutor` / `multiprocessing` |
| CPU-bound NumPy or native code | threads often suffice (the GIL is released) |
| Simple one-off script | sequential first; measure before adding concurrency |
| Mixing | async main with `to_thread` and process pools for the rest |

> [!IMPORTANT]
> Interview (M1): `asyncio` for lots of I/O with async-capable libraries, `threading` for blocking I/O, `multiprocessing` (or free-threaded Python) for CPU-bound work.

## 12. Production-grade practices (Production)

- **Measure first.** Profile before adding concurrency; many programs are limited by one slow query, not by serial execution.
- **Bound everything.** Limit workers, queue sizes and in-flight requests (`Semaphore`, `Queue(maxsize=...)`) so a burst cannot exhaust memory or the remote service (backpressure).
- **Always set timeouts** on network calls and on `future.result(timeout=...)`, `queue.get(timeout=...)`, `lock.acquire(timeout=...)`.
- **Prefer structured concurrency**: `TaskGroup`, `with ThreadPoolExecutor`, `with ProcessPoolExecutor` so work cannot outlive its scope.
- **Propagate errors**: never let a worker die silently; collect exceptions (`return_exceptions=True`, `ExceptionGroup`, `future.result()`).
- **Graceful shutdown**: use `Event` or cancellation, drain queues, release resources in `finally`.
- **Share as little as possible**; pass messages or immutable data; document which lock protects which data.
- **Idempotency and retries**: retry only idempotent operations with exponential backoff and jitter.
- **Observability**: name threads and tasks, log with thread or task names, track queue depth and latency.
- **Test deterministically**: inject sleeps and clocks, use small timeouts, and avoid asserting on wall-clock durations.

```python
import asyncio
import logging
import sys

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter("%(taskName)s %(message)s"))
log = logging.getLogger("svc")
log.addHandler(handler)
log.setLevel(logging.INFO)
log.propagate = False

async def call_with_timeout(name, delay, timeout):
    try:
        async with asyncio.timeout(timeout):
            await asyncio.sleep(delay)
        return "ok"
    except TimeoutError:
        log.warning("timed out")
        return "timeout"

async def main():
    tasks = [asyncio.create_task(call_with_timeout(n, d, 0.05), name=n) for n, d in (("fast", 0.01), ("slow", 1.0))]
    print(await asyncio.gather(*tasks))

asyncio.run(main())
```

```output
slow timed out
['ok', 'timeout']
```

## 13. AI engineer's lens

### 13.1 Calling an LLM API many times with asyncio and a concurrency limit

Real API calls are I/O-bound. A semaphore respects rate limits while many requests run at once. A fake client replaces the network.

```python
import asyncio
import time

class FakeLLM:
    async def complete(self, prompt):
        await asyncio.sleep(0.1)
        return prompt.upper()

async def run_all(prompts, limit):
    sem, client = asyncio.Semaphore(limit), FakeLLM()
    async def one(p):
        async with sem:
            return await client.complete(p)
    return await asyncio.gather(*(one(p) for p in prompts))

start = time.perf_counter()
out = asyncio.run(run_all([f"q{i}" for i in range(8)], limit=4))
elapsed = time.perf_counter() - start
print(out[:3], "two waves of four:", 0.15 < elapsed < 0.6)
```

```output
['Q0', 'Q1', 'Q2'] two waves of four: True
```

### 13.2 Batch inference with a thread pool

```python
from concurrent.futures import ThreadPoolExecutor

def embed(text):
    return [float(len(text)), float(text.count("a"))]

texts = ["banana", "kiwi", "apple"]
with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(embed, texts)))
```

```output
[[6.0, 3.0], [4.0, 0.0], [5.0, 1.0]]
```

### 13.3 CPU-heavy preprocessing in a process pool

Tokenising or feature extraction in pure Python is CPU-bound, so it needs processes.

```python
from concurrent.futures import ProcessPoolExecutor

def count_tokens(doc):
    return len(doc.split())

if __name__ == "__main__":
    docs = ["a b c", "d e", "f g h i"] * 3
    with ProcessPoolExecutor(max_workers=2) as pool:
        counts = list(pool.map(count_tokens, docs, chunksize=3))
    print(sum(counts), counts[:3])
```

```output
27 [3, 2, 4]
```

### 13.4 Streaming responses with async generators

```python
import asyncio

async def stream_tokens(text):
    for token in text.split():
        await asyncio.sleep(0)
        yield token

async def main():
    parts = []
    async for token in stream_tokens("tokens arrive one by one"):
        parts.append(token)
    print(" | ".join(parts))

asyncio.run(main())
```

```output
tokens | arrive | one | by | one
```

### 13.5 Rate limiting with a token bucket

```python
import asyncio
import time

class RateLimiter:
    def __init__(self, per_second):
        self.interval = 1 / per_second
        self.next_time = 0.0
        self.lock = asyncio.Lock()

    async def wait(self):
        async with self.lock:
            now = time.monotonic()
            delay = max(0.0, self.next_time - now)
            self.next_time = max(now, self.next_time) + self.interval
        if delay:
            await asyncio.sleep(delay)

async def main():
    limiter, stamps = RateLimiter(per_second=20), []
    async def call():
        await limiter.wait()
        stamps.append(time.monotonic())
    await asyncio.gather(*(call() for _ in range(5)))
    stamps.sort()
    print("spaced out:", stamps[-1] - stamps[0] >= 0.15)

asyncio.run(main())
```

```output
spaced out: True
```

### 13.6 Training data prefetching with a background thread

```python
import queue
import threading

def prefetch(source, depth=2):
    q = queue.Queue(maxsize=depth)
    def fill():
        for item in source:
            q.put(item)
        q.put(None)
    threading.Thread(target=fill, daemon=True).start()
    while (item := q.get()) is not None:
        yield item

batches = ([i, i + 1] for i in range(0, 6, 2))
print(list(prefetch(batches)))
```

```output
[[0, 1], [2, 3], [4, 5]]
```

## 14. Capstone project

A concurrent document pipeline: an async stage fetches documents from a fake service with a concurrency limit, retries transient errors, and a process pool computes CPU-bound features; failures are collected and a summary is returned. Tests assert the results.

```python
import asyncio
from concurrent.futures import ProcessPoolExecutor

class TransientError(Exception):
    pass

class FakeStore:
    def __init__(self):
        self.attempts = {}

    async def fetch(self, doc_id):
        await asyncio.sleep(0.01)
        self.attempts[doc_id] = self.attempts.get(doc_id, 0) + 1
        if doc_id == 3 and self.attempts[doc_id] < 2:
            raise TransientError("temporary")
        if doc_id == 5:
            raise KeyError("missing document 5")
        return f"document number {doc_id} " * doc_id

def features(text):
    return len(text.split())

async def fetch_with_retry(store, doc_id, sem, attempts=3):
    async with sem:
        for attempt in range(1, attempts + 1):
            try:
                return await store.fetch(doc_id)
            except TransientError:
                if attempt == attempts:
                    raise
                await asyncio.sleep(0.01 * attempt)

async def pipeline(doc_ids, store, pool):
    sem = asyncio.Semaphore(3)
    results = await asyncio.gather(*(fetch_with_retry(store, i, sem) for i in doc_ids), return_exceptions=True)
    docs = {i: r for i, r in zip(doc_ids, results) if not isinstance(r, Exception)}
    failed = {i: type(r).__name__ for i, r in zip(doc_ids, results) if isinstance(r, Exception)}
    loop = asyncio.get_running_loop()
    counts = await asyncio.gather(*(loop.run_in_executor(pool, features, t) for t in docs.values()))
    return dict(zip(docs, counts)), failed

if __name__ == "__main__":
    store = FakeStore()
    with ProcessPoolExecutor(max_workers=2) as pool:
        counts, failed = asyncio.run(pipeline([1, 2, 3, 4, 5], store, pool))
    assert counts == {1: 3, 2: 6, 3: 9, 4: 12}
    assert failed == {5: "KeyError"}
    assert store.attempts[3] == 2
    print(counts, failed)
```

```output
{1: 3, 2: 6, 3: 9, 4: 12} {5: 'KeyError'}
```

## 15. Solving this section's programming problems

### 1. Concurrent Sleeps With asyncio

**Question**
Write three coroutines that each `await asyncio.sleep(1)` and then return a value.

Run them concurrently using `asyncio.gather` and measure the total runtime.

**Example**
- Input: `await asyncio.gather(task(1), task(2), task(3))`
- Output: results `[1, 2, 3]` in about 1 second total, not 3

**Hints.** (1) Each task is `async def` with `await asyncio.sleep(1)`. (2) Start them together with `asyncio.gather`, not one `await` after another. (3) Time the whole `gather` with `perf_counter`. The solution uses shorter sleeps so it runs quickly; replace `0.2` with `1` to match the task statement.

**Edge cases.** Awaiting sequentially takes the sum of the delays; an exception in one task (use `return_exceptions=True` to inspect each); zero tasks.

**Complexity.** Time is roughly the longest single task, O(1) extra per task.

<details>
<summary>Reference solution</summary>

```python
import asyncio
import time

async def task(n, delay=0.2):
    await asyncio.sleep(delay)
    return n

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(task(1), task(2), task(3))
    elapsed = time.perf_counter() - start
    assert results == [1, 2, 3]
    assert elapsed < 0.5, "should take about one delay, not three"
    return results, round(elapsed, 1)

print(asyncio.run(main()))
```

```output
([1, 2, 3], 0.2)
```

</details>


### 2. Thread-Safe Counter

**Question**
Start 10 threads that each increment a shared counter 1000 times.

Protect the counter with a `threading.Lock` so no updates are lost.

**Example**
- Input: 10 threads x 1000 increments
- Output: `10000`

**Hints.** (1) `counter += 1` is not atomic. (2) Create one `threading.Lock` and wrap the increment in `with lock:`. (3) Join all threads before reading the counter.

**Edge cases.** Forgetting `join`; holding the lock around the whole loop (correct but serialises everything); a lock per thread (protects nothing).

**Complexity.** 10 000 lock acquisitions; the critical section is O(1).

<details>
<summary>Reference solution</summary>

```python
import threading

def run(threads=10, increments=1000):
    counter = 0
    lock = threading.Lock()

    def worker():
        nonlocal counter
        for _ in range(increments):
            with lock:
                counter += 1

    ts = [threading.Thread(target=worker) for _ in range(threads)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return counter

assert run() == 10000
assert run(threads=1, increments=0) == 0
print(run())
```

```output
10000
```

</details>


### 3. Producer/Consumer

**Question**
A producer thread puts the numbers 1 to 5 on a `queue.Queue`, then signals completion.

A consumer thread reads from the queue and prints each number until it sees the signal.

**Example**
- Input: producer sends `1..5`
- Output: `1 2 3 4 5` printed in order

**Hints.** (1) `queue.Queue` is thread-safe; no extra lock needed. (2) The producer puts 1 to 5 and then a sentinel such as `None`. (3) The consumer loops on `get()` until it receives the sentinel.

**Edge cases.** Forgetting the sentinel (the consumer blocks forever), several consumers (put one sentinel per consumer), a bounded queue (the producer blocks when full).

**Complexity.** O(n) items, O(1) per operation.

<details>
<summary>Reference solution</summary>

```python
import queue
import threading

def run():
    q, out = queue.Queue(), []

    def producer():
        for n in range(1, 6):
            q.put(n)
        q.put(None)

    def consumer():
        while (item := q.get()) is not None:
            out.append(item)

    ts = [threading.Thread(target=producer), threading.Thread(target=consumer)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return out

assert run() == [1, 2, 3, 4, 5]
print(" ".join(map(str, run())))
```

```output
1 2 3 4 5
```

</details>


### 4. Parallel CPU Task

**Question**
Use a `ProcessPoolExecutor` to apply a `square` function to every number in a range in parallel.

The results must come back in the same order as the inputs.

**Example**
- Input: `list(pool.map(square, range(5)))`
- Output: `[0, 1, 4, 9, 16]`

**Hints.** (1) CPU-bound work needs processes, so use `ProcessPoolExecutor`. (2) The worker function must be defined at module top level so it can be pickled. (3) `pool.map` returns results in input order. Wrap the launch in `if __name__ == "__main__":`.

**Edge cases.** Empty range; passing a lambda (not picklable); very small tasks (overhead exceeds benefit; use `chunksize`).

**Complexity.** O(n) work divided among workers plus pickling overhead.

<details>
<summary>Reference solution</summary>

```python
from concurrent.futures import ProcessPoolExecutor

def square(n):
    return n * n

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        result = list(pool.map(square, range(5)))
        empty = list(pool.map(square, range(0)))
    assert result == [0, 1, 4, 9, 16] and empty == []
    print(result)
```

```output
[0, 1, 4, 9, 16]
```

</details>


### Practice tasks from the README

1. **Concurrent URL fetcher with asyncio:** like problem 1 with a fake fetch and a semaphore; the real network call would use an async HTTP library.
2. **Producer/consumer with `queue.Queue`:** problem 3.
3. **Parallel CPU task with a process pool:** problem 4.

```python
import asyncio

async def fake_fetch(url):
    await asyncio.sleep(0.05)
    if url.endswith("404"):
        raise ConnectionError(url)
    return f"<html for {url}>"

async def fetch_all(urls, limit=2):
    sem = asyncio.Semaphore(limit)
    async def one(url):
        async with sem:
            try:
                return url, await fake_fetch(url)
            except ConnectionError:
                return url, None
    return dict(await asyncio.gather(*(one(u) for u in urls)))

pages = asyncio.run(fetch_all(["/a", "/b", "/404", "/c"]))
assert pages["/404"] is None and pages["/a"] == "<html for /a>"
print(sorted(pages))
```

```output
['/404', '/a', '/b', '/c']
```

## 16. Interview Q&A

### Easy

### Easy

#### What is the difference between concurrency and parallelism?

**Short answer.** Concurrency is managing several tasks whose lifetimes overlap, by interleaving them; parallelism is running tasks at literally the same time on multiple cores. Concurrency is about structure, parallelism about execution.

**Go deeper:** [Chapter 1](#1-concurrency-parallelism-io-bound-and-cpu-bound-beginner)


#### What is the GIL?

**Short answer.** The Global Interpreter Lock lets only one thread run Python bytecode at a time in a CPython process. It keeps reference counting safe, limits CPU-bound threading, but is released during blocking I/O. Free-threaded builds remove it.

**Go deeper:** [Chapter 2](#2-threads-and-the-gil-beginner)


#### What is the difference between a thread and a process?

**Short answer.** A thread runs inside a process and shares its memory; it is light but needs synchronisation. A process has its own memory and interpreter, is isolated and can use other cores in standard CPython, but communication costs more.

**Go deeper:** [Chapter 2](#2-threads-and-the-gil-beginner)


### Medium

### Medium

#### When should you use `threading`, `multiprocessing` or `asyncio`?

**Short answer.** `asyncio` for large amounts of I/O with async libraries; `threading` (or a thread pool) for blocking I/O; `multiprocessing` or a process pool for CPU-bound pure Python. Free-threaded Python may let threads do CPU work.

**Go deeper:** [Chapter 11](#11-choosing-the-right-tool-intermediate)


#### What is a race condition and how do `Lock`s help?

**Short answer.** A race condition is a bug where the result depends on the timing of threads touching shared data, such as lost updates from `counter += 1`. A `Lock` makes the critical section run one thread at a time; also consider queues or immutable data.

**Go deeper:** [Chapter 3](#3-race-conditions-locks-and-deadlocks-intermediate)


#### What is `concurrent.futures` (`ThreadPoolExecutor`, `ProcessPoolExecutor`)?

**Short answer.** `concurrent.futures` offers `ThreadPoolExecutor` and `ProcessPoolExecutor` with the same API: `submit` returns a `Future`, `map` returns ordered results, `as_completed` yields as tasks finish, and exceptions surface via `result()`.

**Go deeper:** [Chapter 5](#5-concurrentfutures-intermediate)


#### How do `async` and `await` work?

**Short answer.** `async def` defines a coroutine; `await` suspends it until the awaited operation completes while the event loop runs other tasks. `asyncio.run` starts the loop. It is cooperative: tasks must `await` to let others run.

**Go deeper:** [Chapter 7](#7-asyncio-basics-async-and-await-intermediate)


#### What is the difference between I/O-bound and CPU-bound tasks?

**Short answer.** I/O-bound tasks mostly wait (network, disk) and benefit from threads or asyncio; CPU-bound tasks mostly compute and need multiple processes (or native code that releases the GIL).

**Go deeper:** [Chapter 1](#1-concurrency-parallelism-io-bound-and-cpu-bound-beginner)


### Hard

### Hard

#### How does the asyncio event loop schedule tasks?

**Short answer.** A single thread runs ready tasks until they `await` something not ready, then switches. Selectors report I/O readiness and timers wake tasks; scheduling is cooperative and FIFO, with no preemption.

**Go deeper:** [Chapter 9](#9-the-event-loop-queues-and-blocking-code-advanced)


#### What is the difference between `asyncio.gather`, `create_task` and `TaskGroup`?

**Short answer.** `create_task` schedules one coroutine and returns a `Task` to await or cancel; `gather` awaits several and returns ordered results (first error propagates unless `return_exceptions=True`); `TaskGroup` gives structured concurrency: all tasks finish or are cancelled together and errors arrive as an `ExceptionGroup`.

**Go deeper:** [Chapter 8](#8-tasks-gather-taskgroup-timeouts-and-cancellation-advanced)


#### How can deadlocks occur and how do you avoid them?

**Short answer.** Deadlock needs circular waiting, for example thread A holds lock 1 and wants 2 while B holds 2 and wants 1. Avoid it with a consistent lock order, timeouts, fewer or shorter critical sections, or message passing with queues.

**Go deeper:** [Chapter 3](#3-race-conditions-locks-and-deadlocks-intermediate)


#### How do you share data between processes safely?

**Short answer.** Prefer message passing with `multiprocessing.Queue` or `Pipe`; for shared state use `Value` or `Array` with a lock, `shared_memory`, or a `Manager`. Data is pickled, so keep it small and never unpickle untrusted data.

**Go deeper:** [Chapter 6](#6-multiprocessing-and-sharing-data-between-processes-advanced)


#### What changes with free-threaded (no-GIL) Python builds?

**Short answer.** Free-threaded builds run Python threads in parallel without the GIL: CPU-bound threaded code scales across cores, but data races become visible, locks matter more, extensions must be thread-safe, and single-thread speed can be slightly lower.

**Go deeper:** [Chapter 10](#10-free-threaded-python-advanced)


## 17. Cheat sheet, common mistakes and further reading

| Need | Tool |
|---|---|
| Run blocking calls concurrently | `ThreadPoolExecutor.map` |
| CPU parallelism | `ProcessPoolExecutor.map` (+ `__main__` guard) |
| Many async calls | `asyncio.gather` or `TaskGroup` |
| Limit concurrency | `asyncio.Semaphore`, `queue.Queue(maxsize)` |
| Protect shared data | `threading.Lock` (`with lock:`) |
| Hand data between threads | `queue.Queue` |
| Stop a thread | `threading.Event` |
| Timeout | `asyncio.timeout`, `lock.acquire(timeout=)`, `future.result(timeout=)` |
| Blocking call inside async | `await asyncio.to_thread(func)` |

### Common mistakes

1. Using threads for CPU-bound work and expecting a speedup.
2. Forgetting `join` and reading results too early.
3. Unprotected shared counters or lists. Use a lock or a queue.
4. Missing `if __name__ == "__main__":` around process-pool code.
5. Passing lambdas or local functions to processes (not picklable).
6. Blocking calls (`time.sleep`, `requests.get`) inside `async def`.
7. Forgetting to `await` a coroutine.
8. Creating tasks and not keeping a reference (they can be garbage collected). Store them or use `TaskGroup`.
9. Swallowing `CancelledError`. Re-raise after cleanup.
10. Unbounded queues and unlimited concurrency. Add limits and timeouts.
11. Taking locks in inconsistent order.
12. Calling `asyncio.run` inside an already running loop. Inside a running loop, use `await` instead.
13. Assuming thread-safety of arbitrary objects.
14. Asserting on wall-clock timings in tests.

### Further reading

- [threading](https://docs.python.org/3/library/threading.html)
- [multiprocessing](https://docs.python.org/3/library/multiprocessing.html)
- [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)
- [asyncio](https://docs.python.org/3/library/asyncio.html)
- [queue](https://docs.python.org/3/library/queue.html)
- [Free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html)

### Related sections

06-error-handling-and-files, 08-iterators-generators-decorators, 11-testing-and-debugging, 13-advanced-python-internals
