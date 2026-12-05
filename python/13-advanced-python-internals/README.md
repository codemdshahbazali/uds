# 13 - Advanced Python Internals

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

## Medium
1. How does Python manage memory (reference counting, private heap)?
2. What is garbage collection and what are generations?
3. What is the difference between CPython, PyPy and other implementations?
4. What does `__slots__` do and what are its trade-offs?

## Hard
1. How do reference cycles get collected and what are weak references?
2. What are descriptors and how do `property` and methods use them?
3. What is a metaclass and when would you use one?
4. How does attribute lookup work (`__getattr__` vs `__getattribute__`)?
5. What is the bytecode and how do you inspect it with `dis`?
6. What is the role of the GIL in reference counting?
7. How does `__init_subclass__` differ from metaclasses?
8. What are `typing` runtime vs static behaviors, and how do type hints affect execution?

## Programming Questions

### 1. Validated Attribute Descriptor
**Question**
Implement a descriptor class `Positive` that only allows values greater than zero.

Use it as a class attribute so that assigning an invalid value raises `ValueError`.

**Example**
- Input: `class P: age = Positive()`, then `p = P(); p.age = -1` and `p.age = 5`
- Output: the first assignment raises `ValueError`; the second succeeds

### 2. Registry Metaclass
**Question**
Write a metaclass `Registry` that records every class created with it in a dictionary, keyed by class name.

**Example**
- Input: define classes `A` and `B` with `metaclass=Registry`
- Output: `Registry.classes == {'A': A, 'B': B}`

### 3. `__slots__` Restriction
**Question**
Define a class that declares `__slots__ = ('x',)`.

Show that assigning an attribute not listed in `__slots__` fails.

**Example**
- Input: `s = S(); s.x = 1; s.y = 2`
- Output: `s.x = 1` works; `s.y = 2` raises `AttributeError`

### 4. Reference Counting
**Question**
Create a list, bind a second name to the same object, and check its reference count with `sys.getrefcount`.

Explain why the result is higher than the number of variables.

**Example**
- Input: `a = []; b = a; sys.getrefcount(a)`
- Output: `3` (name `a`, name `b`, and the temporary argument of the call)

## Practice tasks
- Write a descriptor for validated attributes, a registry metaclass, inspect `sys.getrefcount` and `gc` behavior.
