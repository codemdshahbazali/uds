# 04 - Functions

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

Arguments, scope, closures and functional features.

## Easy
1. What is the difference between parameters and arguments?
2. What do `*args` and `**kwargs` do?
3. What is a lambda function and when should you use one?
4. What does a function return if there is no `return` statement?

## Medium
1. Why is a mutable default argument (`def f(x=[])`) dangerous?
2. Explain the LEGB scope rule. What do `global` and `nonlocal` do?
3. What is a closure? Give an example.
4. What are keyword-only and positional-only parameters?
5. How do `map`, `filter` and `reduce` work? Compare with comprehensions.

## Hard
1. What is late binding in closures and how do you fix it in a loop?
2. How does recursion depth work in Python? Why is there no tail-call optimization?
3. What is `functools.partial` and `functools.lru_cache`?
4. Are functions first-class objects? What can you do with that?

## Programming Questions

### 1. Memoized Fibonacci
**Question**
Implement `fib(n)` that returns the n-th Fibonacci number, where `fib(0) = 0` and `fib(1) = 1`.

Use memoization so that `fib(50)` returns instantly instead of taking exponential time.

**Example**
- Input: `fib(50)`
- Output: `12586269025`

### 2. Variadic Sum
**Question**
Implement `sum_all(*args)` that accepts any number of numeric arguments and returns their sum.

Calling it with no arguments returns `0`.

**Example**
- Input: `sum_all(1, 2, 3, 4)`
- Output: `10`

### 3. Counter Using Closure
**Question**
Implement `make_counter()` that returns a function.

Each call to the returned function increments a private count, starting at 0, and returns the new value.

Two counters created separately must not share state.

**Example**
- Input: `c = make_counter(); c(); c(); c()`
- Output: `1`, `2`, `3`

### 4. Function Composition
**Question**
Implement `compose(f, g)` that returns a new function equal to `f(g(x))`.

The right-hand function `g` is applied first.

**Example**
- Input: `compose(lambda x: x + 1, lambda x: x * 2)(5)`
- Output: `11`

## Practice tasks
- Memoized Fibonacci, function composition, a counter using closures, a variadic `sum_all`.
