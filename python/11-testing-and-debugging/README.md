# 11 - Testing and Debugging

> **Tutorial:** [tutorial.md](tutorial.md) - a complete, beginner-to-production guide to this section with runnable examples, solutions to every programming problem and answers to every question below.

## Easy
1. Why write unit tests?
2. What is the difference between `unittest` and `pytest`?
3. How do you use `print` vs `logging` for debugging?
4. What does `assert` do?

## Medium
1. What are fixtures in `pytest` and how do they work?
2. How do you parametrize a test?
3. What is mocking? How do `unittest.mock.patch` and `MagicMock` work?
4. What are the logging levels and how do you configure a logger?
5. How do you use `pdb` or the VS Code debugger?

## Hard
1. How do you test code that uses time, randomness or network calls?
2. What is test coverage and what are its limits?
3. How do you test async code?
4. What is property-based testing (`hypothesis`)?
5. How would you profile slow code (`cProfile`, `timeit`)?

## Programming Questions

### 1. Test a Calculator
**Question**
Write `pytest` tests for a calculator module with `add(a, b)` and `divide(a, b)`.

Cover a normal case and check that dividing by zero raises `ZeroDivisionError`.

**Example**
- Input: `add(2, 3)`, `divide(4, 0)`
- Output: first test asserts `5`; second test passes only if `ZeroDivisionError` is raised

### 2. Parametrized Test
**Question**
Given `is_palindrome(s)`, write a single parametrized test that checks several inputs and expected results.

**Example**
- Input: `@pytest.mark.parametrize("s,exp", [("aba", True), ("ab", False)])`
- Output: `2 passed`

### 3. Mock an HTTP Call
**Question**
`get_user(id)` calls `requests.get` and returns the `name` field of the JSON response.

Test it by patching `requests.get` with `unittest.mock.patch` so that no real network request is made.

**Example**
- Input: `get_user(1)` with `requests.get` patched to return `{"name": "Ann"}`
- Output: `"Ann"`

### 4. Configure Logging
**Question**
Configure the `logging` module to show messages at `INFO` level and above, using the format `LEVEL:message`.

A `DEBUG` message must not appear.

**Example**
- Input: `logger.info("start")`, `logger.debug("x")`
- Output: `INFO:start`

## Practice tasks
- Write tests for a calculator and a bank account class, mock an HTTP call, profile a slow function.
