# 08 - Iterators, Generators and Decorators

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

## Practice tasks
- Infinite Fibonacci generator, chunking an iterable, a `@timer` decorator, a `@retry(times=3)` decorator.
