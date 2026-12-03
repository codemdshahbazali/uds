# 13 - Advanced Python Internals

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

## Practice tasks
- Write a descriptor for validated attributes, a registry metaclass, inspect `sys.getrefcount` and `gc` behavior.
