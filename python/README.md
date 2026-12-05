# Python

Python practice sections. Each folder has a README with interview questions and programming questions grouped by difficulty, and a `tutorial.md` that teaches the whole section from zero to production level (installation on Windows, macOS and Linux, concepts, runnable examples, production practices, an AI-engineering lens, a capstone project, solved problems and answers to every question).

| # | Topic | Questions and problems | Tutorial |
|---|-------|------------------------|----------|
| 01 | Basics | [README](01-basics/README.md) | [Tutorial](01-basics/tutorial.md) |
| 02 | Data Structures | [README](02-data-structures/README.md) | [Tutorial](02-data-structures/tutorial.md) |
| 03 | Strings | [README](03-strings/README.md) | [Tutorial](03-strings/tutorial.md) |
| 04 | Functions | [README](04-functions/README.md) | [Tutorial](04-functions/tutorial.md) |
| 05 | OOP | [README](05-oop/README.md) | [Tutorial](05-oop/tutorial.md) |
| 06 | Error Handling and Files | [README](06-error-handling-and-files/README.md) | [Tutorial](06-error-handling-and-files/tutorial.md) |
| 07 | Modules and Packages | [README](07-modules-and-packages/README.md) | [Tutorial](07-modules-and-packages/tutorial.md) |
| 08 | Iterators, Generators, Decorators | [README](08-iterators-generators-decorators/README.md) | [Tutorial](08-iterators-generators-decorators/tutorial.md) |
| 09 | Concurrency and Async | [README](09-concurrency-and-async/README.md) | [Tutorial](09-concurrency-and-async/tutorial.md) |
| 10 | Algorithms and Problem Solving | [README](10-algorithms-and-problem-solving/README.md) | [Tutorial](10-algorithms-and-problem-solving/tutorial.md) |
| 11 | Testing and Debugging | [README](11-testing-and-debugging/README.md) | [Tutorial](11-testing-and-debugging/tutorial.md) |
| 12 | Standard Library | [README](12-standard-library/README.md) | [Tutorial](12-standard-library/tutorial.md) |
| 13 | Advanced Python Internals | [README](13-advanced-python-internals/README.md) | [Tutorial](13-advanced-python-internals/tutorial.md) |

## Verifying the tutorials

Every Python code block and its printed output in the tutorials is executed by a checker script (standard library only). Tutorials 01-04 are written in much greater depth than 05-13, which are compact guides.

```bash
python python/tools/check_tutorials.py python/05-oop/tutorial.md --python 3.12 --python 3.15
```

Pass `--network` to also run blocks that install packages (tutorial 11 uses `pytest`, `coverage` and `hypothesis`), and `--help` for all options.
