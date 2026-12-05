# 08 - Iterators, Generators and Decorators

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

## Easy
1. What is the difference between an iterable and an iterator?
2. What does the `yield` keyword do?
3. What is a decorator?
4. What is a generator expression?

## Medium
1. How do you implement the iterator protocol (`__iter__`, `__next__`)?
2. What are the memory advantages of generators?
3. How do you write a decorator that accepts arguments?
4. Why use `functools.wraps`?
5. What do `send()`, `throw()` and `close()` do on a generator?

## Hard
1. What is `yield from` and how does it delegate?
2. How do you stack multiple decorators and in what order do they apply?
3. How would you write a class-based decorator?
4. How can you implement a timing decorator, a retry decorator and a cache decorator?
5. What is the relationship between generators and coroutines?

## Programming Questions

### 1. Infinite Fibonacci Generator
**Question**
Write a generator function `fib_gen()` that yields the Fibonacci sequence forever, starting with 0 and 1.

It must produce values lazily and must not build a list.

**Example**
- Input: take the first 8 values from `fib_gen()`
- Output: `[0, 1, 1, 2, 3, 5, 8, 13]`

### 2. Chunk an Iterable
**Question**
Write a generator `chunks(items, size)` that yields consecutive lists of up to `size` elements.

The last chunk may be shorter.

**Example**
- Input: `list(chunks([1, 2, 3, 4, 5], 2))`
- Output: `[[1, 2], [3, 4], [5]]`

### 3. Timer Decorator
**Question**
Write a `@timer` decorator that measures how long the wrapped function takes and prints it.

The wrapper must pass through arguments and the return value, and keep the original `__name__` using `functools.wraps`.

**Example**
- Input: `@timer` applied to `slow()`, which sleeps 1 second, then call `slow()`
- Output: prints `slow took 1.00s`

### 4. Retry Decorator
**Question**
Write a decorator `@retry(times)` that calls the function again if it raises an exception, up to `times` attempts in total.

Return the first successful result.

If every attempt fails, re-raise the last exception.

**Example**
- Input: `@retry(times=3)` on a function that fails twice and succeeds on the third call
- Output: returns the successful result on the 3rd call

## Practice tasks
- Infinite Fibonacci generator, chunking an iterable, a `@timer` decorator, a `@retry(times=3)` decorator.
