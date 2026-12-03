# 09 - Concurrency and Async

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

## Practice tasks
- Concurrent URL fetcher with `asyncio`, producer/consumer with `queue.Queue`, parallel CPU task with a process pool.
