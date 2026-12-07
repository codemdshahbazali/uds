# 07 - Modules and Packages

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

Imports, project layout and environments.

## Easy
1. What is the difference between a module and a package?
2. What does `if __name__ == "__main__":` do?
3. What is `pip` and what is `requirements.txt`?
4. What is a virtual environment and why use one?

## Medium
1. What is the difference between `import x`, `from x import y` and `from x import *`?
2. What is the role of `__init__.py`?
3. How does Python find modules (`sys.path`, `sys.modules`)?
4. What are relative vs absolute imports?
5. What is `pyproject.toml` and how does it differ from `setup.py`?

## Hard
1. How do you resolve circular imports?
2. What are namespace packages?
3. How does `importlib` allow dynamic imports and reloading?
4. How do you build and publish a package?

## Programming Questions

### 1. Package With Submodules
**Question**
Create a package `mathx/` containing `add.py` and `mul.py`, each defining one function.

Use `__init__.py` so that both functions can be imported directly from `mathx`.

**Example**
- Input: `from mathx import add, mul; print(add(2, 3), mul(2, 3))`
- Output: `5 6`

### 2. Main Guard
**Question**
Write `util.py` containing a function and a demo call that prints `run`.

The demo must execute only when the file is run directly, not when it is imported.

**Example**
- Input: `python util.py`, then `import util` from another file
- Output: `run` is printed for the first, and nothing for the second

### 3. CLI Entry Point
**Question**
Write `greet.py` using `argparse` that accepts a required `--name` option and prints a greeting.

If `--name` is missing, it should print a usage error and exit with a non-zero code.

**Example**
- Input: `python greet.py --name Ann`
- Output: `Hello, Ann!`

### 4. Resolve Circular Import
**Question**
`a.py` imports a function from `b.py`, and `b.py` imports a function from `a.py`, which raises an `ImportError`.

Refactor the code so both modules work, for example by moving the shared code into a third module or by importing inside the function.

**Example**
- Input: `python a.py` after the refactor
- Output: runs with no `ImportError`

## Practice tasks
- Build a small package with submodules, add a CLI entry point, create and use a virtual environment.
