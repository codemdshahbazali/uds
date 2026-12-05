# 05 - Object-Oriented Programming

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

Classes, inheritance, dunder methods and dataclasses.

## Easy
1. What is the difference between a class and an object?
2. What is `self` and what does `__init__` do?
3. What is the difference between instance and class attributes?
4. What are the four pillars of OOP?

## Medium
1. What is the difference between `@staticmethod`, `@classmethod` and instance methods?
2. How does inheritance work, and what is `super()`?
3. What is the Method Resolution Order (MRO)? How does C3 linearization work?
4. How do you implement encapsulation with `_`, `__` and `@property`?
5. What are `__str__` vs `__repr__`?
6. What are dataclasses and when should you use them?

## Hard
1. What are abstract base classes (`abc`) and how do they differ from duck typing?
2. How do you implement operator overloading (`__add__`, `__eq__`, `__lt__`)?
3. What is the diamond problem and how does Python resolve it?
4. Explain `__new__` vs `__init__` and implement a singleton.
5. What is composition and why is it often preferred over inheritance?

## Programming Questions

### 1. Bank Account
**Question**
Design an `Account` class created with an initial balance.

It needs `deposit(amount)` and `withdraw(amount)` methods, and a read-only `balance` property.

Withdrawing more than the balance must raise a custom `InsufficientFundsError` and leave the balance unchanged.

**Example**
- Input: `a = Account(100); a.deposit(50); a.withdraw(30); a.balance`
- Output: `120`; then `a.withdraw(500)` raises `InsufficientFundsError`

### 2. Shape Polymorphism
**Question**
Create a base class `Shape` with an abstract method `area()`.

Implement `Circle(radius)` and `Rectangle(width, height)` as subclasses.

Calling `area()` on a list of mixed shapes must work without checking their types.

**Example**
- Input: `[Circle(1), Rectangle(2, 3)]`, calling `.area()` on each
- Output: `3.14` (rounded to 2 decimals), `6`

### 3. Vector Operator Overloading
**Question**
Implement a `Vector(x, y)` class that supports `+`, `-`, `==` and a readable `repr`.

Adding two vectors adds their components.

**Example**
- Input: `Vector(1, 2) + Vector(3, 4)`
- Output: `Vector(4, 6)`

### 4. Singleton
**Question**
Implement a `Config` class so that every call to `Config()` returns the same single instance.

The `__init__` logic must not reset existing state on later calls.

**Example**
- Input: `Config() is Config()`
- Output: `True`

## Practice tasks
- Bank account class, shape hierarchy with polymorphism, custom `Vector` with operators, a simple inventory system.
