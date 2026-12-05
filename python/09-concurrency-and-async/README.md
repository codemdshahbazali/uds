# 09 - Concurrency and Async

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

## Easy
1. What is the difference between concurrency and parallelism?
2. What is the GIL?
3. What is the difference between a thread and a process?

## Medium
1. When should you use `threading`, `multiprocessing` or `asyncio`?
2. What is a race condition and how do `Lock`s help?
3. What is `concurrent.futures` (`ThreadPoolExecutor`, `ProcessPoolExecutor`)?
4. How do `async` and `await` work?
5. What is the difference between I/O-bound and CPU-bound tasks?

## Hard
1. How does the asyncio event loop schedule tasks?
2. What is the difference between `asyncio.gather`, `create_task` and `TaskGroup`?
3. How can deadlocks occur and how do you avoid them?
4. How do you share data between processes safely?
5. What changes with free-threaded (no-GIL) Python builds?

## Programming Questions

### 1. Concurrent Sleeps With asyncio
**Question**
Write three coroutines that each `await asyncio.sleep(1)` and then return a value.

Run them concurrently using `asyncio.gather` and measure the total runtime.

**Example**
- Input: `await asyncio.gather(task(1), task(2), task(3))`
- Output: results `[1, 2, 3]` in about 1 second total, not 3

### 2. Thread-Safe Counter
**Question**
Start 10 threads that each increment a shared counter 1000 times.

Protect the counter with a `threading.Lock` so no updates are lost.

**Example**
- Input: 10 threads x 1000 increments
- Output: `10000`

### 3. Producer/Consumer
**Question**
A producer thread puts the numbers 1 to 5 on a `queue.Queue`, then signals completion.

A consumer thread reads from the queue and prints each number until it sees the signal.

**Example**
- Input: producer sends `1..5`
- Output: `1 2 3 4 5` printed in order

### 4. Parallel CPU Task
**Question**
Use a `ProcessPoolExecutor` to apply a `square` function to every number in a range in parallel.

The results must come back in the same order as the inputs.

**Example**
- Input: `list(pool.map(square, range(5)))`
- Output: `[0, 1, 4, 9, 16]`

## Practice tasks
- Concurrent URL fetcher with `asyncio`, producer/consumer with `queue.Queue`, parallel CPU task with a process pool.
