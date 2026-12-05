# 04 - Functions: Complete Tutorial

> [!NOTE]
> **Who this is for.** You can run a Python file and you know variables, numbers, strings, lists, dictionaries, `if` and `for`. You do not need to know anything about functions yet. By the end you will be able to design clean function signatures, explain scope, closures and recursion in an interview, and write the small, testable functions that production AI code is built from.
>
> **What you need.** Python 3.12 or newer and a text editor. Everything uses the Python standard library, so there is nothing to install.
>
> **Python versions.** Every example is tested on Python 3.12 and 3.15. Features that need a newer version are tagged in the text as [3.13+], [3.14+] or [3.15+], and their code comes with a version marker and a fallback that works on 3.12.

## How to use this tutorial

Read the chapters in order the first time, because later chapters build on earlier ones. The title of each concept chapter ends with a level tag: Beginner, Intermediate, Advanced or Production.

Every concept follows the same pattern, so you always know where to look:

1. A plain-English explanation with an analogy.
2. A minimal example you can run, followed by its real output.
3. A realistic example (data, backend or AI flavoured), followed by its output.
4. Pitfalls, with a demonstration when the behaviour is surprising.
5. A production or performance note where one applies.
6. An interview note.

Every Python code block is a complete program: copy it into a file, run it with `python file.py`, and you get the output printed under it. The outputs were captured by running the code, not typed by hand. Where Python versions print something different, both outputs are shown with their version.

The highlighted boxes carry one kind of message each:

| Box | What it contains |
|---|---|
| NOTE | A version or operating-system detail |
| TIP | A production habit worth adopting |
| WARNING | A pitfall, usually with a demonstration |
| IMPORTANT | What an interviewer expects you to say |
| CAUTION | A security risk |

The `README.md` in this folder lists the interview questions and programming problems. This tutorial refers to them by code: E1 to E4 (Easy), M1 to M5 (Medium), H1 to H4 (Hard) and P1 to P4 (programming problems). For example, M1 is the question about mutable default arguments.

| Your goal | Where to go |
|---|---|
| Learn functions from zero | Chapters 1 to 7 in order, running every example |
| Prepare for an interview | [Interview Q&A](#15-interview-qa), then the [cheat sheet](#16-cheat-sheet-common-mistakes-and-further-reading), then the [programming problems](#14-solving-this-sections-programming-problems) |
| Write production AI code | Chapters [8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced), [10](#10-type-hints-for-functions-intermediate) and [11](#11-production-grade-practices-production), then the [AI engineer's lens](#12-ai-engineers-lens) |

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [Prerequisite refresher](#prerequisite-refresher)
- [1. Defining and calling functions (Beginner)](#1-defining-and-calling-functions-beginner)
- [2. Arguments: defaults, *args, **kwargs, keyword-only and positional-only (Beginner to Intermediate)](#2-arguments-defaults-args-kwargs-keyword-only-and-positional-only-beginner-to-intermediate)
- [3. The mutable default argument trap (Intermediate)](#3-the-mutable-default-argument-trap-intermediate)
- [4. Scope and the LEGB rule (Intermediate)](#4-scope-and-the-legb-rule-intermediate)
- [5. Closures and late binding (Intermediate to Advanced)](#5-closures-and-late-binding-intermediate-to-advanced)
- [6. Lambda, map, filter, reduce and comprehensions (Beginner to Intermediate)](#6-lambda-map-filter-reduce-and-comprehensions-beginner-to-intermediate)
- [7. Functions as first-class objects (Intermediate)](#7-functions-as-first-class-objects-intermediate)
- [8. functools: partial, lru_cache, cache and cached_property (Intermediate to Advanced)](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)
- [9. Recursion, limits and memoization (Intermediate to Advanced)](#9-recursion-limits-and-memoization-intermediate-to-advanced)
- [10. Type hints for functions (Intermediate)](#10-type-hints-for-functions-intermediate)
- [11. Production-grade practices (Production)](#11-production-grade-practices-production)
- [12. AI engineer's lens](#12-ai-engineers-lens)
- [13. Capstone project](#13-capstone-project)
- [14. Solving this section's programming problems](#14-solving-this-sections-programming-problems)
- [15. Interview Q&A](#15-interview-qa)
- [16. Cheat sheet, common mistakes and further reading](#16-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

This chapter needs nothing beyond a Python interpreter (the program that runs your code) and a place to type. Any editor works; Visual Studio Code is a common choice. A virtual environment is optional here, but creating one is a good habit because it keeps each project's packages separate.

| Task | Windows (PowerShell) | macOS and Linux |
|---|---|---|
| Check the version | `py --version` | `python3 --version` |
| Create an environment | `py -m venv .venv` | `python3 -m venv .venv` |
| Activate it | `.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| Run a file (environment active) | `python demo.py` | `python demo.py` |

Windows (PowerShell):

```powershell
py --version
py -m venv .venv
.venv\Scripts\Activate.ps1
python --version
```

macOS and Linux (bash or zsh):

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python --version
```

Commands in this tutorial are written as `python`. On macOS and Linux, outside an activated virtual environment, the command is `python3`. Inside an activated environment `python` works on every system. Other shells use other activation scripts: `.venv\Scripts\activate.bat` in `cmd.exe` and `source .venv/bin/activate.fish` in fish.

> [!NOTE]
> If PowerShell refuses to run `Activate.ps1`, allow scripts for your user once with `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`. You can also skip activation and start the environment's interpreter by its full path, for example `.venv\Scripts\python.exe demo.py`.

If you use `uv` (a fast Python project and package manager, covered in tutorial 07), the equivalent steps are the same in PowerShell, bash and zsh:

```bash
uv venv
uv run python demo.py
```

Save any example from this tutorial as `demo.py` and run it with the command above. To type code line by line instead, start `python` with no file name. The prompt `>>>` appears: this is the REPL (read-eval-print loop), which reads one line, evaluates it, prints the result and waits for the next line. Leave it with `exit()`.

This script prints `True` when your Python is new enough:

```python
import sys

print(sys.version_info >= (3, 12))
```

```output
True
```

## Prerequisite refresher

Functions build on four ideas from earlier tutorials. If this chapter is familiar, skip to chapter 1.

### Statements and expressions

An **expression** is code that produces a value, such as `2 + 3` or `len("abc")`. A **statement** is a complete instruction, such as an assignment (`total = 5`), an `if` or a `return`. Statements contain expressions. A call such as `print("hi")` is an expression that you usually write on a line of its own.

```python
price = 20
total = price * 3 + 5
print(total)
```

```output
65
```

### Indentation defines blocks

A line that ends with a colon starts a **block**: the lines that belong to it are indented by the same amount (4 spaces is the standard). Function bodies are blocks, so from chapter 1 on, indentation decides what is inside a function. Python rejects indentation that does not make sense:

```python
for number in [1, 2]:
    print("inside the block:", number)
print("outside the block")

try:
    compile("if True:\nprint('hi')\n", "demo", "exec")
except IndentationError as exc:
    print(exc.msg)
```

```output
inside the block: 1
inside the block: 2
outside the block
expected an indented block after 'if' statement on line 1
```

### Calling built-in functions

A **function** is a named piece of code that you can run on demand. Running it is **calling** it: write the name, then parentheses with the **arguments** (the inputs) inside. Python includes many ready-made built-in functions such as `len`, `max`, `sum`, `sorted`, `round` and `print`. In the REPL, an expression prints its value:

```pycon
>>> numbers = [3, 1, 4, 1, 5]
>>> len(numbers), max(numbers), sum(numbers)
(5, 5, 14)
>>> sorted(numbers)
[1, 1, 3, 4, 5]
>>> round(3.14159, 2)
3.14
>>> type(len).__name__
'builtin_function_or_method'
>>> type(len(numbers)).__name__
'int'
```

The parentheses trigger the call. Without them (`len`) you only name the function object; with them (`len(numbers)`) you get the result.

### Return values

A call is an expression, so it has a value: the **return value**. `len(numbers)` returns `5`. `print` is different: it writes text to the screen and returns the special value `None`, which means "no value". Showing a value and returning a value are two different things.

```python
result = print("hello")
print(result)
```

```output
hello
None
```

## 1. Defining and calling functions (Beginner)

A function packages code under a name so that you can run it again and again with different inputs. This chapter follows a simple function through its whole life: defining it, calling it, passing data in, getting data out, documenting it and keeping it clean.

### Defining and calling a function

A **function** is a named block of code. You **define** it once with the `def` keyword and then **call** it whenever you need it. Think of a recipe card: writing the card cooks nothing, and every time you follow the card you get a dish. The same card can be followed with different ingredients.

The first line of a definition is the **header**: `def`, the function name, parentheses that hold the **parameters** (the inputs, explained in the next section) and a colon. The indented lines below form the **body**. The `return` statement sends a value back to the **caller**, the code that called the function.

```text
def greet(name):                  # header: def, name, parameters, colon
    return f"Hello, {name}!"      # body: an indented block
```

Defining a function does not run its body. The body runs each time you call the function:

```python
def greet(name):
    print("running the body")
    return f"Hello, {name}!"

print("defined, not called yet")
message = greet("Ada")
print(message)
print(greet("Grace"))
```

```output
defined, not called yet
running the body
Hello, Ada!
running the body
Hello, Grace!
```

A realistic use is to give a name to text-building logic that you need in many places. This function builds a prompt for a language model from a question and some context:

```python
def build_prompt(question, context):
    return (
        "Answer using only the context below.\n"
        f"Context: {context}\n"
        f"Question: {question}\n"
        "Answer:"
    )

print(build_prompt("What is a function?", "A function is a named block of code."))
```

```output
Answer using only the context below.
Context: A function is a named block of code.
Question: What is a function?
Answer:
```

> [!WARNING]
> A function name on its own does not call the function; you must write the parentheses. Forgetting them is silent: `is_ready` is a function object, and every function object counts as true in an `if`. The condition below is true even though `is_ready()` would return `False`.

```python
def is_ready():
    return False

if is_ready:          # missing parentheses: this tests the function object itself
    print("start")
```

```output
start
```

> [!TIP]
> Keep the top level of a script small: define your functions, then call one `main()` function from an `if __name__ == "__main__":` block. Tutorial 07 explains that idiom.

> [!IMPORTANT]
> Interview note: `def` is an executable statement. It creates a function object when Python reaches it and binds that object to the function's name. That is why functions are first-class objects (H4, chapter 7).

### Parameters versus arguments

A **parameter** is a name listed in the function definition: a labelled slot that waits for a value. An **argument** is the actual value you pass in a call: what you write into the slot. Think of a paper form: "Name: ____" is the parameter and "Ada" is the argument. Some books say *formal parameter* and *actual parameter*. The Python glossary defines both terms: [parameter](https://docs.python.org/3/glossary.html#term-parameter) and [argument](https://docs.python.org/3/glossary.html#term-argument).

```python
def power(base, exponent):    # base and exponent are parameters
    return base ** exponent

x = 3
print(power(2, 10))           # 2 and 10 are arguments
print(power(x, 2))            # the argument is the value of the expression x
```

```output
1024
9
```

At each call, Python binds every parameter name to the matching argument, so inside the function the parameters behave like local variables that already hold their values. This function computes how long to wait before retrying a flaky API (a service that your program calls over the network and that sometimes fails). The delay doubles after every failed attempt, which is called exponential backoff.

```python
def backoff_delay(attempt, base_seconds):
    return base_seconds * 2 ** attempt

for attempt in range(4):
    print(attempt, backoff_delay(attempt, 0.5))
```

```output
0 0.5
1 1.0
2 2.0
3 4.0
```

The loop variable `attempt` and the parameter `attempt` are two different variables that share a name: the first lives in your script, the second exists only inside the function while it runs.

> [!WARNING]
> Python passes arguments by assignment (the official documentation also calls it call by object reference): the parameter name is bound to the very same object the caller passed. Rebinding the parameter inside the function never affects the caller's variable, but changing a **mutable** object (one that can be changed in place, such as a list, a dictionary or a set) does.

```python
def rebind(numbers):
    numbers = [0]          # rebinding the local name: the caller is not affected
    return numbers

def mutate(numbers):
    numbers.append(99)     # changing the shared list: the caller sees the change

data = [1, 2, 3]
rebind(data)
print(data)
mutate(data)
print(data)
```

```output
[1, 2, 3]
[1, 2, 3, 99]
```

> [!TIP]
> Name parameters for their role (`prompt`, `max_tokens`), not for their type (`str1`, `num`). Callers see the names in keyword calls, error messages and editor tooltips.

> [!IMPORTANT]
> Interview note (E1): parameters are the names in the definition; arguments are the values in the call. Add that Python passes object references, so mutating a mutable argument is visible to the caller.

### Positional and keyword arguments

At the **call site** (the place where you write the call) you can pass an argument in two ways. A **positional argument** is matched to a parameter by its position: the first argument goes to the first parameter, and so on. A **keyword argument** is written `name=value` and is matched by parameter name, so the order no longer matters. Positional arguments are like ordering "number 3" from a menu; keyword arguments are like saying exactly what you want: "size=large".

```python
def describe_pet(animal, name, age):
    return f"{name} is a {age}-year-old {animal}"

print(describe_pet("dog", "Rex", 3))                    # by position
print(describe_pet(animal="cat", name="Tom", age=5))    # by keyword
print(describe_pet(age=2, name="Bo", animal="parrot"))  # keyword order is free
print(describe_pet("hamster", age=1, name="Nibbles"))   # mixed: positional first
```

```output
Rex is a 3-year-old dog
Tom is a 5-year-old cat
Bo is a 2-year-old parrot
Nibbles is a 1-year-old hamster
```

Keywords shine when a function has several parameters of the same type. A call to a language-model API shows why. Here `temperature` controls how random the reply is, and `max_tokens` limits its length in tokens, the small pieces of text that a model reads and writes:

```python
def complete(prompt, temperature, max_tokens):
    return f"prompt={prompt!r} temperature={temperature} max_tokens={max_tokens}"

print(complete("Hi", 0.2, 50))                          # which number is which?
print(complete("Hi", temperature=0.2, max_tokens=50))   # self-explanatory
print(complete("Hi", 50, 0.2))                          # swapped: no error, wrong values
```

```output
prompt='Hi' temperature=0.2 max_tokens=50
prompt='Hi' temperature=0.2 max_tokens=50
prompt='Hi' temperature=50 max_tokens=0.2
```

> [!WARNING]
> Two rules apply to every call: positional arguments must come before keyword arguments, and no parameter may receive a value twice. Python also cannot detect swapped positional arguments of the same type, as the last line above shows. The next block breaks both rules on purpose.

```python
def describe_pet(animal, name, age):
    return f"{name} is a {age}-year-old {animal}"

try:
    describe_pet("dog", "Rex", name="Max")
except TypeError as exc:
    print(exc)

try:
    compile('describe_pet(age=3, "dog", "Rex")', "demo", "eval")
except SyntaxError as exc:
    print(exc.msg)
```

```output
describe_pet() got multiple values for argument 'name'
positional argument follows keyword argument
```

> [!TIP]
> When a function has three or more parameters, call it with keywords. Chapter 2 shows how to force callers to do so with keyword-only parameters.

> [!IMPORTANT]
> Interview note: positional arguments come first, then keyword arguments, and keywords can be in any order. The markers `/` and `*` that restrict how arguments may be passed are the subject of M4 in chapter 2.

### Return values

The `return` statement ends the function immediately and hands a value back; the call expression then evaluates to that value. Think of a vending machine: you insert a coin and receive a snack (the return value). The lights and the beep along the way are side effects, which is what `print` produces.

If a function finishes without running a `return` statement, or runs a bare `return`, it returns `None`. That answers a classic interview question (E4). To return several values, separate them with commas: Python packs them into one **tuple** (an immutable sequence), which the caller can unpack into separate names.

```python
def add(a, b):
    return a + b

def add_and_print(a, b):
    print(a + b)           # shows the sum, but there is no return statement

x = add(2, 3)
y = add_and_print(2, 3)
print("x is", x)
print("y is", y)
```

```output
5
x is 5
y is None
```

Returning several related results is common. This function splits rows into a training set and a test set:

```python
def split_dataset(rows, train_fraction):
    cut = int(len(rows) * train_fraction)
    return rows[:cut], rows[cut:]

rows = list(range(10))
result = split_dataset(rows, 0.8)
print(type(result).__name__)

train, test = split_dataset(rows, 0.8)
print(train)
print(test)
```

```output
tuple
[0, 1, 2, 3, 4, 5, 6, 7]
[8, 9]
```

> [!WARNING]
> A path through a function that never reaches a `return` silently returns `None`, and a method that changes an object in place usually returns `None` too. Both surprise beginners.

```python
def sign(n):
    if n > 0:
        return "positive"
    if n < 0:
        return "negative"
    # n == 0 reaches the end of the function without a return

print(sign(5), sign(-5), sign(0))

numbers = [3, 1, 2]
result = numbers.sort()       # sorts the list in place and returns None
print(result, numbers)
print(sorted([3, 1, 2]))      # sorted() returns a new list instead
```

```output
positive negative None
None [1, 2, 3]
[1, 2, 3]
```

> [!TIP]
> When a function returns more than two or three values, return a named structure instead of a bare tuple: a dictionary, a `NamedTuple` or a dataclass (tutorial 05). Callers then write `result.train` instead of remembering that position 0 is the training set.

> [!IMPORTANT]
> Interview note (E4): with no `return` statement a function returns `None`. Several return values are packed into one tuple.

### Docstrings and `help()`

A **docstring** (documentation string) is a string literal written as the first statement of a function body. Python stores it in the function's `__doc__` attribute. The built-in `help()` function, editors and documentation generators read it. Think of it as the instruction leaflet packed with a gadget: it explains what the gadget does without making you read its insides. By convention (PEP 257; a PEP, short for Python Enhancement Proposal, is a numbered design document) a docstring uses triple double quotes, starts with a one-line summary in the imperative mood ("Return ...", not "Returns ..."), and, if there is more to say, continues after a blank line.

```python
def average(values):
    """Return the arithmetic mean of a non-empty list of numbers."""
    return sum(values) / len(values)

print(average.__doc__)
help(average)
```

```output
Return the arithmetic mean of a non-empty list of numbers.
Help on function average in module __main__:

average(values)
    Return the arithmetic mean of a non-empty list of numbers.
```

For functions with several parameters, describe them in a fixed layout. Three layouts are common; pick one per project and stay with it. Google style:

```text
Args:
    values: Numbers to scale.
    factor: Multiplier applied to every value.

Returns:
    A new list with every value multiplied by factor.
```

NumPy style:

```text
Parameters
----------
values : list of float
    Numbers to scale.
factor : float
    Multiplier applied to every value.

Returns
-------
list of float
    A new list with every value multiplied by factor.
```

reStructuredText (Sphinx) style:

```text
:param values: Numbers to scale.
:param factor: Multiplier applied to every value.
:returns: A new list with every value multiplied by factor.
```

A realistic docstring in Google style, read back with `inspect.getdoc()`:

```python
import inspect

def normalize(vector):
    """Scale a vector to unit length.

    Args:
        vector: List of floats with at least one non-zero entry.

    Returns:
        A new list of floats whose Euclidean length is 1.

    Raises:
        ValueError: If every entry of the vector is zero.
    """
    total = 0.0
    for x in vector:
        total += x * x
    length = total ** 0.5
    if length == 0:
        raise ValueError("cannot normalize the zero vector")
    scaled = []
    for x in vector:
        scaled.append(x / length)
    return scaled

print(inspect.getdoc(normalize))
print(normalize([3.0, 4.0]))
```

```output
Scale a vector to unit length.

Args:
    vector: List of floats with at least one non-zero entry.

Returns:
    A new list of floats whose Euclidean length is 1.

Raises:
    ValueError: If every entry of the vector is zero.
[0.6, 0.8]
```

> [!WARNING]
> Reading `__doc__` directly can give different text on different Python versions. [3.13+] The compiler strips the common leading indentation from multi-line docstrings; Python 3.12 keeps it. `help()` and `inspect.getdoc()` clean the text the same way on every version, so use them when you display or parse docstrings. Also remember that `python -OO` removes docstrings (`__doc__` becomes `None`), so never build program logic on them.

```python
def f():
    """First line.

    Second line, indented in the source.
    """

print(repr(f.__doc__))
```

<!-- py: <3.13 -->
```output
'First line.\n\n    Second line, indented in the source.\n    '
```

<!-- py: 3.13+ -->
```output
'First line.\n\nSecond line, indented in the source.\n'
```

> [!TIP]
> Write a docstring for every public function: say what it does and why, not how; document units, ranges, the exceptions it raises and what it returns in edge cases. Type hints (chapter 10) already state the types, so do not repeat them in the docstring.

> [!IMPORTANT]
> Interview note: a docstring is the first string literal in the body, stored in `__doc__` and shown by `help()`. Type annotations live in a separate attribute, `__annotations__` (chapter 10).

### Functions are objects created at runtime

`def` is not a declaration that exists before the program runs. It is a statement that Python executes. When execution reaches it, Python creates a **function object** and binds it to the function's name, exactly as `x = 5` creates an integer and binds it to `x`. Think of writing a recipe card in the middle of cooking: you cannot follow a card you have not written yet.

Three consequences follow. You cannot call a function before its `def` has run. You can put a `def` inside an `if`. And one function object can have several names.

```python
try:
    shout("hi")
except NameError as exc:
    print("before def:", exc)

def shout(text):
    return text.upper() + "!"

print("after def:", shout("hi"))

speak = shout                 # a second name for the same function object
print(speak("hey"))
print(speak is shout)
print(type(shout).__name__)
```

```output
before def: name 'shout' is not defined
after def: HI!
HEY!
True
function
```

Names inside a function body are looked up when the function runs, not when it is defined. A function may therefore call another function that is defined later in the file, as long as both exist by the time of the first call:

```python
def total_with_tax(price):
    return price + tax(price)     # tax is defined below, but only needed at call time

def tax(price):
    return price * 0.2

print(total_with_tax(50))
```

```output
60.0
```

Conditional definition is a real pattern: choose an implementation once, based on a setting. (`pass` is a statement that does nothing; it fills a body that must not be empty.)

```python
DEBUG = True

if DEBUG:
    def log(message):
        print("[debug]", message)
else:
    def log(message):
        pass                      # logging disabled: do nothing

log("starting")
```

```output
[debug] starting
```

> [!WARNING]
> Because `def` simply binds a name, defining two functions with the same name silently replaces the first one. Nothing fails at runtime. A **linter**, a tool that reads your code and reports likely mistakes without running it, does report it.

```python
def total(items):
    return sum(items)

def total(items):             # accidentally reuses the name and replaces the first
    return len(items)

print(total([10, 20, 30]))
```

```output
3
```

> [!TIP]
> A typo inside a function body, such as an undefined name, only fails when that line runs. Linters (Ruff, Pyflakes) and tests catch such mistakes before your users do; chapter 11 covers both.

> [!IMPORTANT]
> Interview note (H4): yes, functions are first-class objects. `def` runs at runtime and creates the object, which you can assign, pass, return and store. Chapter 7 explores what that allows.

### Early return and guard clauses

An **early return** leaves the function as soon as the answer is known. A **guard clause** is an early return (or a `raise`) at the top of a function that deals with invalid or special cases first. Think of a security check at a building entrance: problems are turned away at the door, so everyone inside can move freely. Guard clauses keep the main logic at the left margin instead of burying it inside nested `if` and `else` blocks.

```python
def classify_nested(score):
    if score is not None:
        if score >= 0:
            if score >= 0.5:
                return "positive"
            else:
                return "negative"
        else:
            return "invalid"
    else:
        return "missing"

def classify_guarded(score):
    if score is None:
        return "missing"
    if score < 0:
        return "invalid"
    if score >= 0.5:
        return "positive"
    return "negative"

for score in [None, -1, 0.9, 0.2]:
    print(score, classify_nested(score), classify_guarded(score))
```

```output
None missing missing
-1 invalid invalid
0.9 positive positive
0.2 negative negative
```

Both versions behave identically, but the second reads top to bottom as a list of rules. Realistic code is full of such checks. This function digs the answer text out of a model response whose shape you cannot trust:

```python
def extract_answer(response):
    """Return the answer text of a model response, or None if there is none."""
    if not isinstance(response, dict):
        return None
    choices = response.get("choices")
    if not choices:
        return None
    message = choices[0].get("message", {})
    content = message.get("content", "").strip()
    return content or None          # an empty string becomes None

print(extract_answer({"choices": [{"message": {"content": "  42  "}}]}))
print(extract_answer({"choices": []}))
print(extract_answer("not a dict"))
print(extract_answer({"choices": [{"message": {"content": "   "}}]}))
```

```output
42
None
None
None
```

> [!WARNING]
> Give each return value one clear meaning. Mixing "no result" with values that can be false makes the caller's `if` wrong: the index `0` is a valid result, yet it is false.

```python
def find_index(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index
    return None

index = find_index(["a", "b", "c"], "a")
if index:                      # bug: the valid index 0 is false
    print("found")
else:
    print("not found")

if index is not None:          # correct: compare with None explicitly
    print("found at", index)
```

```output
not found
found at 0
```

> [!TIP]
> In library code, a guard clause that detects invalid input should usually raise an exception (`raise ValueError(...)`, tutorial 06) instead of returning a special value that a caller can forget to check. Chapter 11 returns to this choice.

> [!IMPORTANT]
> Interview note: asked "how do you reduce nesting?", answer with guard clauses and early returns, and add that you test `is None` rather than truthiness when `0` or an empty collection is a valid value.

### Naming and size guidance

A good function name tells the reader what the function does without opening it. PEP 8, the Python style guide, asks for `lowercase_with_underscores` names for functions and methods. Start the name with a verb for actions (`load_config`), use `is_`, `has_` or `can_` for functions that answer yes or no (`is_valid_email`), and avoid vague words such as `process`, `handle` and `do_stuff`.

| Kind of name | Convention | Example |
|---|---|---|
| Function or method | `lowercase_with_underscores`, starts with a verb | `count_tokens` |
| Yes/no function | `is_`, `has_` or `can_` prefix | `is_empty` |
| Constant | `UPPER_CASE_WITH_UNDERSCORES` at module level | `MAX_RETRIES` |
| Internal helper | leading underscore | `_strip_markup` |
| Class | `UpperCamelCase` | `PromptTemplate` |

Size follows the same idea: one function does one job. Think of a kitchen where chopping, boiling and plating are separate named steps instead of one giant instruction. Useful heuristics, not laws: the function fits on one screen, takes about four parameters or fewer, and nests blocks at most two levels deep. If you need the word "and" to describe what a function does, or you want to write a comment that labels a section inside it, split it.

```python
def p(d):                      # unclear: what is p? what is d?
    return sum(d) / len(d)

def mean_score(scores):        # says what it computes and what it needs
    return sum(scores) / len(scores)

print(p([1, 2, 3]), mean_score([1, 2, 3]))
```

```output
2.0 2.0
```

Small named steps can also be tested one by one. This text pipeline counts the words of a document:

```python
def clean_text(text):
    return " ".join(text.split()).lower()

def tokenize(text):
    return text.split(" ")

def count_tokens(tokens):
    counts = {}
    for token in tokens:
        counts[token] = counts.get(token, 0) + 1
    return counts

def summarize_document(text):
    return count_tokens(tokenize(clean_text(text)))

assert clean_text("  A   B ") == "a b"        # each step can be tested alone
assert tokenize("a b") == ["a", "b"]
print(summarize_document("The cat  and the   Hat"))
```

```output
{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
```

> [!WARNING]
> Do not name a parameter or variable after a built-in such as `list`, `dict`, `id`, `input`, `type` or `sum`. Inside that function the built-in is hidden, and the next call to it fails in a confusing way.

```python
def total(sum, items):         # the parameter named sum hides the built-in sum
    return sum(items)          # this calls the parameter, not the built-in

try:
    total(10, [1, 2, 3])
except TypeError as exc:
    print(exc)
```

```output
'int' object is not callable
```

> [!TIP]
> Let tools enforce naming: linters such as Ruff report names that break PEP 8 and parameters that shadow built-ins. Code review enforces the harder rule, one function with one job.

> [!IMPORTANT]
> Interview note: "one function, one job" and "the name says what it does" are the short answers to "how do you decide how big a function should be?".

### Side effects and pure functions

A **side effect** is anything a function does besides returning a value: printing, writing a file, calling a network service, changing an argument, changing a global variable. A **pure function** returns the same result for the same arguments and has no side effects. A calculator is pure: `7 * 6` is always `42` and nothing else changes. A vending machine is not pure, because it also changes its internal stock.

Pure functions are easy to test (call them and compare the result), easy to cache and safe to run in parallel. Side effects are unavoidable, because programs must read files and call APIs, so the usual advice is to keep the core logic pure and push side effects to the edges of the program.

```python
def add_tag_in_place(tags, tag):
    tags.append(tag)              # side effect: changes the caller's list
    return tags

def with_tag(tags, tag):
    return tags + [tag]           # pure: builds a new list, leaves the input alone

original = ["python"]
extended = with_tag(original, "functions")
print(original, extended)
add_tag_in_place(original, "oops")
print(original)
```

```output
['python'] ['python', 'functions']
['python', 'oops']
```

Data cleaning is a typical place for this rule. This function returns a cleaned copy of a training record and leaves the original untouched:

```python
def normalize_record(record):
    cleaned = dict(record)                           # copy, so the input stays untouched
    cleaned["text"] = record["text"].strip().lower()
    cleaned["label"] = record["label"].upper()
    return cleaned

raw = {"id": 1, "text": "  Great Product ", "label": "pos"}
clean = normalize_record(raw)
print(raw)
print(clean)
```

```output
{'id': 1, 'text': '  Great Product ', 'label': 'pos'}
{'id': 1, 'text': 'great product', 'label': 'POS'}
```

> [!WARNING]
> `dict(record)` makes a **shallow copy**: the new dictionary is separate, but the values inside it, such as a nested list, are the same objects as in the original. Mutating them still leaks back to the caller. `copy.deepcopy` copies the nested objects too.

```python
import copy

def add_tag_shallow(record, tag):
    updated = dict(record)
    updated["tags"].append(tag)         # the inner list is shared with the original
    return updated

def add_tag_safe(record, tag):
    updated = copy.deepcopy(record)     # copies nested objects as well
    updated["tags"].append(tag)
    return updated

raw = {"id": 1, "tags": ["a"]}
add_tag_shallow(raw, "b")
print(raw)

raw = {"id": 1, "tags": ["a"]}
add_tag_safe(raw, "b")
print(raw)
```

```output
{'id': 1, 'tags': ['a', 'b']}
{'id': 1, 'tags': ['a']}
```

> [!TIP]
> Pass the current time, a random generator or a client object into a function as an argument instead of reading the clock or a global inside it. The function stays pure and becomes easy to test; this is called dependency injection (chapter 11).

> [!IMPORTANT]
> Interview note: define a pure function (same input, same output, no side effects) and name the benefits: testability, caching (chapter 8) and thread safety. Because Python passes object references, a function that mutates its arguments has a side effect the caller can see.

### Order of evaluation in a call

When Python executes `f(a(), b(), key=c())`, it first evaluates the expression in front of the parentheses to find the function, then evaluates the arguments from left to right in the order they are written, then binds them to the parameters, and only then runs the body. Think of a waiter who takes your whole order from left to right before the kitchen starts cooking.

```python
def trace(label):
    print("evaluating", label)
    return label

def combine(first, second, third="-"):
    print("body runs with", first, second, third)

def pick(name):
    print("looking up the function", name)
    return combine

combine(trace("a"), trace("b"), third=trace("c"))
combine(second=trace("x"), first=trace("y"))
pick("combine")(trace("p"), trace("q"))
```

```output
evaluating a
evaluating b
evaluating c
body runs with a b c
evaluating x
evaluating y
body runs with y x -
looking up the function combine
evaluating p
evaluating q
body runs with p q -
```

The order follows the call as written (in the second call `x` comes before `y`), not the order of the parameters. In the third call the function itself is looked up first, then its arguments are evaluated. Every argument is evaluated before the call, even if the function never uses it. That matters when an argument is expensive to build:

```python
ENABLED = False

def build_report(rows):
    print("building the report")
    return f"{len(rows)} rows"

def debug(message):
    if ENABLED:
        print(message)

debug(build_report([1, 2, 3]))          # the report is built although nothing is printed
print("---")
if ENABLED:                             # guard the call to skip the expensive work
    debug(build_report([1, 2, 3]))
```

```output
building the report
---
```

> [!WARNING]
> Evaluation order is reliable, but code that depends on it is hard to read. In the expression below the result changes sign if you swap the two calls. Assign each value to a named variable first.

```python
counter = iter(range(10))               # an iterator: next() takes its next number
print(next(counter) - next(counter))    # 0 - 1, evaluated left to right
```

```output
-1
```

> [!TIP]
> To avoid building an argument that may go unused, test a flag at the call site (as above) or pass a function that builds the value only when it is needed (chapter 7).

> [!IMPORTANT]
> Interview note: arguments are evaluated left to right, before the call, whether or not the function uses them. Default values are evaluated once, at definition time (M1, chapter 3).

## 2. Arguments: defaults, *args, **kwargs, keyword-only and positional-only (Beginner to Intermediate)

Chapter 1 used the simplest kind of parameter. This chapter covers every other way data flows into a function: default values, extra positional arguments (`*args`), extra keyword arguments (`**kwargs`), unpacking at the call site, and the markers `/` and `*` that decide how callers may pass each argument.

### Default values

A **default value** makes a parameter optional: if the caller leaves the argument out, Python uses the default. Think of a coffee order where "regular milk" is assumed unless you say otherwise. Among ordinary parameters, those with a default must come after those without one. The official tutorial covers the basics under [default argument values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values).

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ada"))
print(greet("Ada", "Good morning"))
print(greet("Ada", greeting="Hi"))
```

```output
Hello, Ada!
Good morning, Ada!
Hi, Ada!
```

Model-calling code is full of defaults: most callers want the standard settings and override one or two.

```python
def generate(prompt, temperature=0.7, max_tokens=256):
    return f"generate({prompt!r}, temperature={temperature}, max_tokens={max_tokens})"

print(generate("Hello"))
print(generate("Hello", max_tokens=16))
print(generate("Hello", 0.0))
```

```output
generate('Hello', temperature=0.7, max_tokens=256)
generate('Hello', temperature=0.7, max_tokens=16)
generate('Hello', temperature=0.0, max_tokens=256)
```

> [!WARNING]
> An ordinary parameter without a default cannot follow one that has a default, because a call with fewer arguments would be ambiguous. The error appears when the function is defined, so this demo compiles the source text instead of running it. A second, subtler trap: the default is evaluated only once, when `def` runs. That is the subject of [chapter 3](#3-the-mutable-default-argument-trap-intermediate).

```python
source = "def f(a=1, b):\n    pass\n"
try:
    compile(source, "demo", "exec")
except SyntaxError as exc:
    print(exc.msg)
```

```output
parameter without a default follows parameter with a default
```

> [!TIP]
> Use immutable defaults (`None`, numbers, strings, tuples, booleans). When many functions share a default, define it once as a module-level constant such as `DEFAULT_TEMPERATURE = 0.7`, so that you can change it in one place.

> [!IMPORTANT]
> Interview note: defaults are evaluated once, at definition time, and stored on the function. That is why a mutable default is dangerous (M1, chapter 3).

### Variable positional arguments: `*args`

Sometimes you cannot know how many arguments callers will pass: think of `print("a", "b", "c")` or `max(1, 5, 3)`. Put a star in front of a parameter name and Python collects all the extra positional arguments into a **tuple**. The usual name is `args`, but only the star matters. A tuple cannot be changed in place; call `list(args)` if you need a list. A function that accepts any number of arguments is called **variadic**. Think of the bag at a checkout: whatever extra items the customer hands over go into the bag.

```python
def show(*args):
    print(args)
    print(type(args).__name__)

show()
show(1, 2, 3)
show("a", [1, 2])
```

```output
()
tuple
(1, 2, 3)
tuple
('a', [1, 2])
tuple
```

The next function builds a prompt from any number of sections and skips the empty ones. The parameter after `*sections` can only be given by keyword, a rule explained under [keyword-only parameters](#keyword-only-parameters) below.

```python
def build_prompt(*sections, sep="\n\n"):
    parts = []
    for section in sections:
        if section.strip():
            parts.append(section.strip())
    return sep.join(parts)

print(build_prompt("You are a helpful assistant.", "", "  Answer briefly.  "))
print("---")
print(build_prompt("Rules:", "Be kind.", sep="\n"))
```

```output
You are a helpful assistant.

Answer briefly.
---
Rules:
Be kind.
```

> [!WARNING]
> Passing a list to a `*args` function gives one argument (the list itself), not one argument per item. Unpack the list with a star at the call site, as the next sections show.

```python
def count_args(*args):
    return len(args)

numbers = [1, 2, 3]
print(count_args(numbers))      # one argument: the list
print(count_args(*numbers))     # three arguments: the items
```

```output
1
3
```

> [!TIP]
> Use `*args` when a function really takes "any number of similar things" or when it forwards arguments to another function. Otherwise name your parameters: a bare `*args` hides the expected arguments from readers, editors and type checkers. Describe it in the docstring and add a type hint such as `*args: float` (chapter 10).

> [!IMPORTANT]
> Interview note (E2): `*args` collects the extra positional arguments into a tuple. The names `args` and `kwargs` are conventions; the stars are the syntax.

### Variable keyword arguments: `**kwargs`

Two stars collect the extra *keyword* arguments into a **dictionary** that maps each name to its value, in the order in which the caller wrote them. Think of a custom-order form with free-text fields: whatever the customer writes in arrives as name-value pairs.

```python
def show(**kwargs):
    print(kwargs)
    print(type(kwargs).__name__)

show()
show(a=1, b=2)
show(z=26, a=1)
```

```output
{}
dict
{'a': 1, 'b': 2}
dict
{'z': 26, 'a': 1}
dict
```

A typical use is a function with a few fixed settings that lets callers add or override options. This one builds the **payload** (the data sent with the request) for a model call:

```python
def make_request(prompt, **options):
    payload = {"model": "demo-small", "temperature": 0.7, "prompt": prompt}
    payload.update(options)
    return payload

print(make_request("Hi"))
print(make_request("Hi", temperature=0.0, max_tokens=50))
```

```output
{'model': 'demo-small', 'temperature': 0.7, 'prompt': 'Hi'}
{'model': 'demo-small', 'temperature': 0.0, 'prompt': 'Hi', 'max_tokens': 50}
```

> [!WARNING]
> `**kwargs` accepts any name, so a typo is not an error: it silently becomes a new option that nothing reads. Named keyword-only parameters catch the typo immediately. [3.13+] The error message then also suggests the closest valid name, so the two Python versions print different text.

```python
def make_request(prompt, **options):
    payload = {"prompt": prompt, "temperature": 0.7}
    payload.update(options)
    return payload

def make_request_strict(prompt, *, temperature=0.7, max_tokens=256):
    return {"prompt": prompt, "temperature": temperature, "max_tokens": max_tokens}

print(make_request("Hi", temprature=0.0))       # typo: silently accepted
try:
    make_request_strict("Hi", temprature=0.0)   # typo: rejected
except TypeError as exc:
    print(exc)
```

<!-- py: <3.13 -->
```output
{'prompt': 'Hi', 'temperature': 0.7, 'temprature': 0.0}
make_request_strict() got an unexpected keyword argument 'temprature'
```

<!-- py: 3.13+ -->
```output
{'prompt': 'Hi', 'temperature': 0.7, 'temprature': 0.0}
make_request_strict() got an unexpected keyword argument 'temprature'. Did you mean 'temperature'?
```

> [!TIP]
> When you must accept open-ended options, validate them: compare `options.keys()` with a set of allowed names and raise an error for the rest (chapter 11).

> [!IMPORTANT]
> Interview note (E2): `**kwargs` collects the extra keyword arguments into a dict. In a definition the order is ordinary parameters, then `*args`, then keyword-only parameters, then `**kwargs`.

### Unpacking into calls: `*` and `**`

The stars work in both directions. In a `def` they **pack** extra arguments into a tuple or a dict. In a call they **unpack**: `*` spreads an **iterable** (anything you can loop over with `for`, such as a list, a tuple, a string or a `range`) into separate positional arguments, and `**` spreads a dictionary into keyword arguments. Think of emptying a box of items onto a table instead of putting items into the box.

```python
def volume(length, width, height):
    return length * width * height

dimensions = [2, 3, 4]
print(volume(*dimensions))                           # same as volume(2, 3, 4)

named = {"length": 2, "width": 3, "height": 4}
print(volume(**named))                               # same as volume(length=2, width=3, height=4)

print(volume(2, *[3, 4]))                            # mixed with an ordinary argument
print(volume(*[2], **{"width": 3, "height": 4}))     # both kinds together
print([*[1, 2], *(3, 4)], {**{"a": 1}, **{"b": 2}})  # the stars also work in list and dict displays
```

```output
24
24
24
24
[1, 2, 3, 4] {'a': 1, 'b': 2}
```

Configuration code relies on dictionary unpacking: take the defaults, apply the overrides (later keys win), then call.

```python
DEFAULTS = {"model": "demo-small", "temperature": 0.7, "max_tokens": 256}

def call_model(prompt, model, temperature, max_tokens):
    return f"{model} | t={temperature} | max={max_tokens} | {prompt}"

overrides = {"temperature": 0.0}
config = {**DEFAULTS, **overrides}
print(config)
print(call_model("Hello", **config))
```

```output
{'model': 'demo-small', 'temperature': 0.0, 'max_tokens': 256}
demo-small | t=0.0 | max=256 | Hello
```

> [!WARNING]
> Python refuses to fill the same parameter twice, even when one of the values arrives through `**`. The keys of an unpacked dictionary must also be strings. The first message below starts with `__main__.` because the script is the main module.

```python
def call_model(prompt, model, temperature):
    return f"{model} | t={temperature} | {prompt}"

config = {"model": "demo-small", "temperature": 0.7}

try:
    call_model("Hello", **config, temperature=0.0)
except TypeError as exc:
    print(exc)

try:
    call_model("Hello", **{1: "x"})
except TypeError as exc:
    print(exc)

print(call_model("Hello", **{**config, "temperature": 0.0}))   # merge first, then unpack
```

```output
__main__.call_model() got multiple values for keyword argument 'temperature'
keywords must be strings
demo-small | t=0.0 | Hello
```

> [!TIP]
> Unpacking a dictionary into a call suits configuration boundaries, such as building a client from a settings file. Validate the keys first so that a bad file produces a clear error (chapter 11).

> [!IMPORTANT]
> Interview note: in a `def`, `*` and `**` pack arguments; in a call, they unpack them. `func(*args, **kwargs)` is how a wrapper forwards everything it received.

### Forwarding arguments in wrappers

A **wrapper** is a function that adds behaviour around another function: logging, timing, default settings, retries. A wrapper rarely knows the signature of the function it wraps, so it accepts everything with `*args, **kwargs` and passes everything on with `*args, **kwargs`. The Python Programming FAQ describes the technique under [passing optional or keyword parameters from one function to another](https://docs.python.org/3/faq/programming.html#how-can-i-pass-optional-or-keyword-parameters-from-one-function-to-another). Think of a receptionist who forwards every call without needing to understand it.

```python
def traced(func, *args, **kwargs):
    print("calling", func.__name__, "with", args, kwargs)
    result = func(*args, **kwargs)
    print("result:", result)
    return result

def power(base, exponent=2):
    return base ** exponent

traced(power, 3)
traced(power, 2, exponent=10)
```

```output
calling power with (3,) {}
result: 9
calling power with (2,) {'exponent': 10}
result: 1024
```

In practice a wrapper often changes one detail and forwards the rest. This one adds a default timeout to a fake HTTP call:

```python
def fake_get(url, params=None, timeout=None):
    return f"GET {url} params={params} timeout={timeout}"

def get_with_timeout(url, *args, **kwargs):
    kwargs.setdefault("timeout", 5)       # add a default unless the caller gave one
    return fake_get(url, *args, **kwargs)

print(get_with_timeout("/health"))
print(get_with_timeout("/search", {"q": "functions"}, timeout=1))
```

```output
GET /health params=None timeout=5
GET /search params={'q': 'functions'} timeout=1
```

> [!WARNING]
> A wrapper that takes `(*args, **kwargs)` hides the real name and signature of the function it wraps: `help()` and other tools show only `(*args, **kwargs)`. `functools.wraps` copies the name, the docstring and the signature information onto the wrapper. The line `@functools.wraps(func)` is a decorator, whose syntax tutorial 08 explains; for now read it as "make the wrapper look like `func`". Forgetting `return` in a wrapper is another classic bug: the result of the wrapped function is lost. The demo uses `inspect.signature`, which prints the parameter list of a function; a later section of this chapter explains it.

```python
import functools
import inspect

def power(base, exponent=2):
    """Raise base to exponent."""
    return base ** exponent

def logged(func):
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper

def logged_with_wraps(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper

plain = logged(power)
better = logged_with_wraps(power)
print(plain(3), better(3))
print(inspect.signature(plain), plain.__name__)
print(inspect.signature(better), better.__name__)
```

```output
calling power
calling power
9 9
(*args, **kwargs) wrapper
(base, exponent=2) power
```

> [!TIP]
> Chapter 8 previews `functools.wraps` and tutorial 08 builds full decorators on this pattern. Wrap with `*args, **kwargs` only when you cannot know the signature; when you do know it, spell it out so that tools can read it.

> [!IMPORTANT]
> Interview note: `def wrapper(*args, **kwargs): return func(*args, **kwargs)` is the skeleton of every decorator, and `functools.wraps` preserves the wrapped function's metadata.

### Keyword-only parameters

Parameters placed after `*args`, or after a bare `*`, are **keyword-only**: callers must name them. Think of a form where optional checkboxes must be ticked by label, never by position. Keyword-only parameters were added in Python 3.0 (PEP 3102).

Why use them? Call sites become self-explanatory (`export_rows(rows, header=False)` instead of `export_rows(rows, False)`), and you can later add new options or reorder existing ones without breaking callers, because nobody can depend on their position. They are the standard cure for the **boolean trap**: a call such as `f(data, True, False)` that nobody can read.

```python
def connect(host, port, *, timeout=5, secure=True):
    return f"{host}:{port} timeout={timeout} secure={secure}"

print(connect("example.org", 443, timeout=2))

try:
    connect("example.org", 443, 2)
except TypeError as exc:
    print(exc)
```

```output
example.org:443 timeout=2 secure=True
connect() takes 2 positional arguments but 3 were given
```

A data-export function with two options shows the benefit:

```python
def export_rows(rows, *, header=True, limit=None):
    lines = ["id,text"] if header else []
    for row_id, text in rows[:limit]:               # rows[:None] is the whole list
        lines.append(f"{row_id},{text}")
    return "\n".join(lines)

rows = [(1, "good"), (2, "bad"), (3, "fine")]
print(export_rows(rows, header=False, limit=2))

try:
    export_rows(rows, False, 2)                     # the boolean trap is rejected
except TypeError as exc:
    print(exc)
```

```output
1,good
2,bad
export_rows() takes 1 positional argument but 3 were given
```

> [!WARNING]
> A keyword-only parameter without a default is required, and the caller must always spell it out. The standard library uses keyword-only parameters for options everywhere, for example `sorted(iterable, *, key=None, reverse=False)`.

```python
import inspect

def retry(task, *, attempts):
    return f"would run {task!r} up to {attempts} times"

try:
    retry("sync")
except TypeError as exc:
    print(exc)

print(retry("sync", attempts=3))
print(inspect.signature(sorted))
```

```output
retry() missing 1 required keyword-only argument: 'attempts'
would run 'sync' up to 3 times
(iterable, /, *, key=None, reverse=False)
```

> [!TIP]
> Make boolean flags and rarely used options keyword-only in every public function. It costs nothing and prevents unreadable calls. The official tutorial gives the same advice: use keyword-only parameters when names have meaning and you want to stop callers from relying on argument position ([special parameters](https://docs.python.org/3/tutorial/controlflow.html#special-parameters)).

> [!IMPORTANT]
> Interview note (M4): keyword-only parameters (after `*`) must be passed by name; positional-only parameters (before `/`) must be passed by position. Give the reasons: readable call sites, no boolean traps and room for the API to evolve.

### Positional-only parameters

Parameters placed before a `/` in the definition are **positional-only**: callers cannot pass them by name, so the parameter names are not part of the public interface. Python 3.8 added this syntax (PEP 570). Many built-in functions have always behaved this way, which is why `help()` and `inspect.signature` show a `/` for them. Think of a combination lock: only the order of the digits matters, never their names.

```python
import inspect

def double(number, /):
    return number * 2

print(double(21))
print(inspect.signature(double))
print(inspect.signature(len))

try:
    double(number=21)
except TypeError as exc:
    print(exc)
```

```output
42
(number, /)
(obj, /)
double() got some positional-only arguments passed as keyword arguments: 'number'
```

There are three reasons to use `/`. The name carries no meaning (`len(obj)`). You want the freedom to rename the parameter later without breaking callers. Or you want the name to stay free for `**kwargs`: because of the `/`, a keyword argument may reuse the name of a positional-only parameter. The built-in `str.format` relies on the third reason, and so does this function:

```python
def render(template, /, **values):
    return template.format(**values)

print(render("{name} owns {template} templates", name="Ada", template=3))
print("{self} and {cls}".format(self="a", cls="b"))
```

```output
Ada owns 3 templates
a and b
```

> [!WARNING]
> Positional-only is a one-way door. Removing a `/` later never breaks anyone, but adding one breaks every caller that used the keyword. Decide before you publish: use `/` when the name has no meaning or may change.

```python
def scale_v1(value, factor):
    return value * factor

def scale_v2(value, factor, /):      # a later release: the names are no longer part of the API
    return value * factor

print(scale_v1(2, factor=3))
try:
    scale_v2(2, factor=3)
except TypeError as exc:
    print(exc)
```

```output
6
scale_v2() got some positional-only arguments passed as keyword arguments: 'factor'
```

Choosing between the three kinds of parameter:

| Kind | Written as | Choose it when | Example |
|---|---|---|---|
| Positional-only | before `/` | the name carries no meaning, may change, or must stay free for `**kwargs` | `len(obj, /)` |
| Positional-or-keyword | an ordinary parameter | most required inputs | `greet(name, greeting="Hello")` |
| Keyword-only | after `*` | options and flags, anything easy to confuse | `sorted(items, *, key=None)` |

> [!TIP]
> A good default for a public function: required inputs as ordinary (or positional-only) parameters, optional settings as keyword-only parameters.

> [!IMPORTANT]
> Interview note (M4): positional-only parameters come before `/` (Python 3.8, PEP 570) and keyword-only parameters come after `*` (Python 3.0, PEP 3102). Be ready to write `def f(a, /, b, *, c)` and say how each argument may be passed.

### Parameter order: all five kinds together

A function can mix every kind of parameter. In a definition the kinds must appear in this order:

| Part of the definition | Kind | How callers pass it |
|---|---|---|
| names before `/` | positional-only | by position only |
| ordinary names | positional-or-keyword | by position or by name |
| `*args` | variadic positional | extra positional arguments, collected in a tuple |
| names after `*` or `*args` | keyword-only | by name only |
| `**kwargs` | variadic keyword | extra named arguments, collected in a dict |

Python fills the parameters from left to right: positional arguments go to the positional-only and ordinary parameters, leftover positional arguments go to `*args`, keyword arguments are matched by name, and leftover keywords go to `**kwargs`.

```python
def demo(a, b, /, c, d=4, *args, e, f=6, **kwargs):
    return {"a": a, "b": b, "c": c, "d": d, "args": args, "e": e, "f": f, "kwargs": kwargs}

print(demo(1, 2, 3, e=5))
print(demo(1, 2, c=3, e=5, extra="x"))
print(demo(1, 2, 3, 40, 50, 60, e=5, f=7, g=8))
```

```output
{'a': 1, 'b': 2, 'c': 3, 'd': 4, 'args': (), 'e': 5, 'f': 6, 'kwargs': {}}
{'a': 1, 'b': 2, 'c': 3, 'd': 4, 'args': (), 'e': 5, 'f': 6, 'kwargs': {'extra': 'x'}}
{'a': 1, 'b': 2, 'c': 3, 'd': 40, 'args': (50, 60), 'e': 5, 'f': 7, 'kwargs': {'g': 8}}
```

The standard library follows the same shape: one or two required inputs first, then keyword-only options, then `**kwargs` for everything else.

```python
import inspect
import json
import subprocess

print(inspect.signature(json.dumps))
print(inspect.signature(subprocess.run))
```

```output
(obj, *, skipkeys=False, ensure_ascii=True, check_circular=True, allow_nan=True, cls=None, indent=None, separators=None, default=None, sort_keys=False, **kw)
(*popenargs, input=None, capture_output=False, timeout=None, check=False, **kwargs)
```

> [!WARNING]
> Several orderings are syntax errors, found when Python reads the file. Because a syntax error stops the whole file from loading, this demo compiles each snippet separately. Keyword-only parameters may have defaults in any order, but ordinary parameters with a default must come after those without.

```python
sources = [
    "def f(a=1, b): pass",
    "def f(*args, /): pass",
    "def f(a, /, b, /): pass",
    "f(a=1, 2)",
    "f(a=1, a=2)",
    "def f(*, a=1, b): pass",
]
for source in sources:
    try:
        compile(source, "demo", "exec")
        print("valid:  ", source)
    except SyntaxError as exc:
        print("invalid:", source, "->", exc.msg)
```

```output
invalid: def f(a=1, b): pass -> parameter without a default follows parameter with a default
invalid: def f(*args, /): pass -> / must be ahead of *
invalid: def f(a, /, b, /): pass -> / may appear only once
invalid: f(a=1, 2) -> positional argument follows keyword argument
invalid: f(a=1, a=2) -> keyword argument repeated: a
valid:   def f(*, a=1, b): pass
```

> [!NOTE]
> Error wording changes between Python versions. For example, Python 3.15 says "parameter" in several messages where Python 3.12 says "argument" (such as for a misplaced `**kwargs` or a bare `*` without names after it). Match on the rule, not on the exact text.

> [!TIP]
> If a signature needs all five kinds, the function probably does too much. Most real signatures use two or three kinds: ordinary parameters plus keyword-only options.

> [!IMPORTANT]
> Interview note: expect to be asked to read a signature such as `def f(a, /, b, *args, c, **kw)` and say how each argument can be passed.

### Reading error messages from wrong calls

Calling a function with the wrong arguments raises a `TypeError` whose message names the function and the problem. Learn the six messages in the table below: together they cover almost every mistake. The block after the table triggers four of them.

| Message (shortened) | What went wrong | Fix |
|---|---|---|
| `missing 1 required positional argument: 'height'` | a required parameter received no argument | pass it |
| `takes 2 positional arguments but 3 were given` | too many positional arguments | remove one, or add a parameter |
| `got multiple values for argument 'width'` | one parameter was filled twice (by position and by name) | pass it once |
| `got an unexpected keyword argument 'depth'` | no parameter has that name | fix the spelling |
| `missing 1 required keyword-only argument: 'attempts'` | a required keyword-only parameter is missing | pass `attempts=...` |
| `got some positional-only arguments passed as keyword arguments: 'number'` | a positional-only parameter was passed by name | pass it by position |

```python
def area(width, height):
    return width * height

wrong_calls = [
    ((1,), {}),
    ((1, 2, 3), {}),
    ((1,), {"width": 2}),
    ((1, 2), {"depth": 3}),
]
for args, kwargs in wrong_calls:
    try:
        area(*args, **kwargs)
    except TypeError as exc:
        print(exc)
```

```output
area() missing 1 required positional argument: 'height'
area() takes 2 positional arguments but 3 were given
area() got multiple values for argument 'width'
area() got an unexpected keyword argument 'depth'
```

AI agents hit these errors constantly, because a language model may invent argument names or forget required ones. A common technique is to pass the error text back to the model so that it can correct its call:

```python
def get_weather(city, unit="C"):
    return f"22 degrees {unit} in {city}"

def call_tool(func, arguments):
    try:
        return func(**arguments)
    except TypeError as exc:
        return f"error: {exc}"

print(call_tool(get_weather, {"city": "Paris"}))
print(call_tool(get_weather, {}))
print(call_tool(get_weather, {"city": "Paris", "lang": "fr"}))
```

```output
22 degrees C in Paris
error: get_weather() missing 1 required positional argument: 'city'
error: get_weather() got an unexpected keyword argument 'lang'
```

> [!WARNING]
> A forgotten `self` in a method produces a confusing message. A function defined inside a class is a method, and Python passes the instance as the first argument automatically (tutorial 05). If the definition has no parameter for it, the count is off by one:

```python
class Greeter:
    def hello():                 # forgot the self parameter
        return "hi"

try:
    Greeter().hello()
except TypeError as exc:
    print(exc)
```

```output
Greeter.hello() takes 0 positional arguments but 1 was given
```

> [!TIP]
> Catching `TypeError` around a call also hides a `TypeError` raised inside the function body. The next section shows how to check a call against a signature before running it.

> [!IMPORTANT]
> Interview note: be able to name the cause from the message alone, for example "takes 0 positional arguments but 1 was given" on a method means a missing `self`.

### Inspecting a signature with `inspect.signature`

The `inspect.signature()` function returns a `Signature` object that describes a callable: its parameters, their kinds, defaults and annotations. Think of reading the label on a power adapter before plugging it in. `str(signature)` gives the familiar text, `signature.parameters` maps parameter names to `Parameter` objects, and `signature.bind(...)` checks whether a call would be valid without running the function.

```python
import inspect

def area(width, height):
    return width * height

signature = inspect.signature(area)
print(signature)

bound = signature.bind(3, height=4)
print(bound.arguments)

try:
    signature.bind(3)
except TypeError as exc:
    print(exc)
```

```output
(width, height)
{'width': 3, 'height': 4}
missing a required argument: 'height'
```

Frameworks read signatures to decide how to call your code: pytest fixtures, web frameworks and the tool registries of AI agents that chapters 12 and 13 build. Here each parameter of a tool function is turned into a one-line description:

```python
import inspect

def search(query, top_k=5, *, language="en"):
    """Search the knowledge base."""

for name, parameter in inspect.signature(search).parameters.items():
    if parameter.default is parameter.empty:
        requirement = "required"
    else:
        requirement = f"default={parameter.default!r}"
    print(f"{name:9} {parameter.kind.name:22} {requirement}")
```

```output
query     POSITIONAL_OR_KEYWORD  required
top_k     POSITIONAL_OR_KEYWORD  default=5
language  KEYWORD_ONLY           default='en'
```

> [!WARNING]
> A wrapper that forwards `*args, **kwargs` reports that generic signature unless it uses `functools.wraps` (see [forwarding arguments in wrappers](#forwarding-arguments-in-wrappers)). Some built-ins implemented in C have no signature at all, and `inspect.signature` raises `ValueError` for them.

> [!TIP]
> `signature.bind` lets you reject a bad call with a clear message before anything runs. That is safer than catching `TypeError` around the call, where an error raised inside the function would be mistaken for a bad call.

> [!IMPORTANT]
> Interview note: `inspect.signature` plus `Parameter.kind` (`POSITIONAL_ONLY`, `POSITIONAL_OR_KEYWORD`, `VAR_POSITIONAL`, `KEYWORD_ONLY`, `VAR_KEYWORD`) is how frameworks read parameter kinds at runtime.

### A variadic function in practice: `sum_all`

README programming problem 2 asks for `sum_all(*args)`: it accepts any number of numbers, returns their sum, and returns `0` when called with no arguments. It is the smallest useful variadic function. The complete write-up, with hints, edge cases and tests, is in [chapter 14](#14-solving-this-sections-programming-problems); this section shows the design thinking.

```python
def sum_all(*args):
    total = 0
    for value in args:
        total += value
    return total

print(sum_all(1, 2, 3, 4))
print(sum_all())
print(sum_all(1.5, 2.5))
print(sum_all(*[10, 20, 30]))
```

```output
10
0
4.0
60
```

A design question comes up often: should a function take `*args` or one list parameter? Python's own built-ins show both styles. `sum(iterable)` takes one iterable, while `max(a, b, c)` and `max(iterable)` both work.

| Style | Call | Good when |
|---|---|---|
| `sum_all(*args)` | `sum_all(1, 2, 3)` | callers write the values out |
| `sum_all(values)` | `sum_all([1, 2, 3])` | the data already is a list, the rows of a file or a generator |

A realistic variadic function merges any number of settings dictionaries, later ones winning:

```python
def merge_configs(*configs):
    merged = {}
    for config in configs:
        merged.update(config)
    return merged

defaults = {"model": "demo-small", "temperature": 0.7}
user = {"temperature": 0.2}
cli = {"max_tokens": 64}
print(merge_configs(defaults, user, cli))
print(merge_configs())
```

```output
{'model': 'demo-small', 'temperature': 0.2, 'max_tokens': 64}
{}
```

> [!WARNING]
> Two things go wrong with `sum_all`. A list passed without a star counts as one argument, which fails inside the loop with a `TypeError`. And floating-point sums carry rounding error, which `math.fsum` reduces.

```python
import math

def sum_all(*args):
    total = 0
    for value in args:
        total += value
    return total

numbers = [1, 2, 3]
try:
    sum_all(numbers)                 # one argument: the list itself
except TypeError as exc:
    print(exc)
print(sum_all(*numbers))
print(sum_all(0.1, 0.2, 0.3), math.fsum([0.1, 0.2, 0.3]))
```

```output
unsupported operand type(s) for +=: 'int' and 'list'
6
0.6000000000000001 0.6
```

> [!TIP]
> In real code, use the built-in `sum` (and `math.fsum` for floats). Write your own variadic function when it adds domain logic, such as merging configurations.

> [!IMPORTANT]
> Interview note (E2, P2): `sum_all(*args)` receives its arguments as a tuple, so `sum_all()` has an empty tuple and returns `0` without any special case.

## 3. The mutable default argument trap (Intermediate)

This is one of the most frequently asked function questions in Python interviews (M1), and a real source of production bugs. The idea is short: Python builds a default value once, when the function is defined, not every time the function is called.

### Defaults are evaluated once, at definition time

When Python reaches a `def` statement it evaluates every default expression immediately and stores the resulting objects on the function. Every call that omits the argument receives that same stored object. For immutable objects (numbers, strings, tuples, `None`) this is harmless, because nobody can change them. For a **mutable** default (a list, a dictionary, a set or most class instances), every in-place change is remembered by the next call. Think of a shared whiteboard in a meeting room: everyone who "uses the default notepad" writes on the same board, and the previous user's notes are still there. The Python Programming FAQ has an entry on [why default values are shared between objects](https://docs.python.org/3/faq/programming.html#why-are-default-values-shared-between-objects).

The first block makes the evaluation visible. The default expression prints a message, and the message appears once, at definition time, not at call time:

```python
def make_default():
    print("default expression evaluated")
    return []

def collect(item, bucket=make_default()):
    bucket.append(item)
    return bucket

print("function defined")
print(collect(1))
print(collect(2))
print(collect(3, []))     # an explicit list: independent of the default
print(collect(4))
```

```output
default expression evaluated
function defined
[1]
[1, 2]
[3]
[1, 2, 4]
```

The same bug in a chat backend leaks data between users. Both sessions below receive the same history list:

```python
def add_message(text, history=[]):
    history.append({"role": "user", "content": text})
    return history

alice = add_message("My secret project is called Falcon.")
bob = add_message("What is the weather today?")

print(alice is bob)
for message in bob:
    print(message["content"])
```

```output
True
My secret project is called Falcon.
What is the weather today?
```

> [!CAUTION]
> In a web service this bug shows one user's messages to another user. State hidden in a default argument is a security problem as well as a correctness problem.

> [!WARNING]
> The trap is not limited to lists. Every default is computed once: a dictionary, a set, an object, or a call such as `time.monotonic()`. In the next block the "current time" is frozen at definition time, so both stamps are identical although time passed between the calls.

```python
import time

def stamp(label, created=time.monotonic()):
    return label, created

first = stamp("first")
time.sleep(0.05)
second = stamp("second")
print(first[1] == second[1])
```

```output
True
```

> [!TIP]
> Linters catch this mistake before it ships: Ruff reports it as rule B006 (`mutable-argument-default`) and Pylint as `dangerous-default-value` (W0102). Enable the rule in your CI (continuous integration) pipeline, the automated checks that run on every change (chapter 11).

> [!IMPORTANT]
> Interview note (M1): "Why is a mutable default argument dangerous?" Defaults are evaluated once, at definition time, and stored on the function, so every call shares one mutable object. Immutable defaults are safe; the fix is a `None` default plus creating the object inside the function.

### The `None` sentinel fix

The standard remedy is to use `None` as the default, meaning "the caller gave nothing", and to create the real default inside the function body. A **sentinel** is a special marker value that means "no value was supplied". Each call that receives `None` builds its own fresh object. Think of handing every visitor a new blank notepad instead of pointing them all at the shared whiteboard. The Programming FAQ recommends exactly this idiom.

```python
def collect(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(collect(1))
print(collect(2))
print(collect(3, ["x"]))
```

```output
[1]
[2]
['x', 3]
```

The chat backend again, now with isolated sessions:

```python
def add_message(text, history=None):
    if history is None:
        history = []
    history.append({"role": "user", "content": text})
    return history

alice = add_message("My secret project is called Falcon.")
bob = add_message("What is the weather today?")

print(alice is bob)
print(len(alice), len(bob))
```

```output
False
1 1
```

Which fix fits which situation:

| Situation | Use |
|---|---|
| optional list, dictionary or set parameter | default `None`, create the object inside the function |
| value that must be computed at call time, such as the current time | default `None`, compute it inside the function |
| a constant that never changes | the value itself: a number, string, tuple, `None` or boolean |
| `None` is a legitimate value from the caller | a private sentinel (later in this chapter) |
| dataclass field | `field(default_factory=...)` (next section) |

> [!WARNING]
> Test `is None`, not truthiness. The test `if not bucket:` is also true for an empty list that the caller passed on purpose, so the function silently ignores the caller's list and fills a new one:

```python
def collect_wrong(item, bucket=None):
    if not bucket:             # bug: an empty list passed by the caller is replaced
        bucket = []
    bucket.append(item)
    return bucket

mine = []
collect_wrong("x", mine)
print(mine)                    # the caller's list was never used
```

```output
[]
```

> [!TIP]
> An immutable default such as a tuple (`tags=()`) is another safe choice: nobody can change it, and you build a new list from it when you need one.

> [!IMPORTANT]
> Interview note (M1): the fix interviewers expect is `def f(x, items=None):` followed by `if items is None: items = []`. Be ready to explain why `is None` is better than a truthiness test.

### Dataclass fields and `default_factory`

A **dataclass** (tutorial 05) is a class whose `__init__` method is generated from annotated fields; each field becomes a parameter of that method. The same trap exists there, so `dataclasses` refuses mutable defaults with a `ValueError` when the class is created, and offers `field(default_factory=...)` instead. A **factory** is a function that makes a new value on demand, and `default_factory` calls it for every new instance. Think of a stamping machine that produces a new blank notepad for each customer.

```python
from dataclasses import dataclass, field

try:
    @dataclass
    class Broken:
        messages: list = []
except ValueError as exc:
    print(exc)

@dataclass
class Conversation:
    title: str
    messages: list = field(default_factory=list)

first = Conversation("first")
second = Conversation("second")
first.messages.append("hello")
print(first.messages, second.messages)
```

```output
mutable default <class 'list'> for field messages is not allowed: use default_factory
['hello'] []
```

An evaluation report is a realistic example: every report starts with its own empty containers. (The `record` function inside the class is a method; tutorial 05 covers classes.)

```python
from dataclasses import dataclass, field

@dataclass
class EvalReport:
    name: str
    scores: dict = field(default_factory=dict)
    failures: list = field(default_factory=list)

    def record(self, case, passed):
        self.scores[case] = 1.0 if passed else 0.0
        if not passed:
            self.failures.append(case)

report_a = EvalReport("run-a")
report_b = EvalReport("run-b")
report_a.record("case-1", True)
report_a.record("case-2", False)
print(report_a)
print(report_b)
```

```output
EvalReport(name='run-a', scores={'case-1': 1.0, 'case-2': 0.0}, failures=['case-2'])
EvalReport(name='run-b', scores={}, failures=[])
```

> [!WARNING]
> Two limits to know. `default_factory` needs a callable, not a value: write `default_factory=list`, not `default_factory=[]`. And the dataclass check only rejects defaults that are unhashable, a technical stand-in for "mutable": lists, dictionaries and sets are unhashable, so they are rejected, but an instance of an ordinary class is hashable, passes the check and is then shared by every instance.

```python
from dataclasses import dataclass, field

@dataclass
class WrongFactory:
    items: list = field(default_factory=[])

try:
    WrongFactory()
except TypeError as exc:
    print(exc)

class Box:
    def __init__(self):
        self.items = []

@dataclass
class Holder:
    box: Box = Box()           # accepted, but shared by every Holder

print(Holder().box is Holder().box)
```

```output
'list' object is not callable
True
```

> [!TIP]
> Use `default_factory=list`, `dict` or `set` for containers, and your own class or function for anything richer, for example `field(default_factory=Box)`.

> [!IMPORTANT]
> Interview note: "How do you avoid the mutable default problem in a dataclass?" Use `field(default_factory=list)` (or `dict`, `set`). The check that raises `ValueError` is only a hashability heuristic.

### When a shared default is intentional: a cache

Sometimes you want state that survives between calls: a cache of results that were already computed. A mutable default can hold it without a global variable. The Python Programming FAQ shows this pattern under the name **memoizing** (remembering the results of earlier calls). Mark the parameter with a leading underscore, make it keyword-only so that callers cannot pass it by accident, and add a comment so that readers know the sharing is deliberate.

```python
def fake_embed(text, *, _cache={}):       # intentional: the shared dict is a cache
    if text not in _cache:
        print("computing", text)
        _cache[text] = [float(len(text)), float(text.count("a"))]
    return _cache[text]

print(fake_embed("banana"))
print(fake_embed("banana"))
print(fake_embed("kiwi"))
```

```output
computing banana
[6.0, 3.0]
[6.0, 3.0]
computing kiwi
[4.0, 0.0]
```

A "seen" filter that remembers across calls is another realistic use, for instance to drop duplicate rows while reading a dataset:

```python
def is_new(item, *, _seen=set()):
    if item in _seen:
        return False
    _seen.add(item)
    return True

unique = []
for row in ["a", "b", "a", "c", "b"]:
    if is_new(row):
        unique.append(row)
print(unique)
print(is_new("a"))                      # the state is still there for the next caller
is_new.__kwdefaults__["_seen"].clear()  # the only way to reset it from outside
print(is_new("a"))
```

```output
['a', 'b', 'c']
False
True
```

> [!WARNING]
> Hidden state has costs. It is shared by every caller in the process, including threads, without any locking. Tests cannot start from a clean state without reaching into the function's defaults, as the last lines above do. And a cache that never evicts old entries can grow without bound.

> [!TIP]
> Prefer `functools.cache` or `functools.lru_cache(maxsize=...)` (chapter 8). They are explicit, offer `cache_clear()` and can bound memory.

> [!IMPORTANT]
> Interview note: "Is a mutable default ever useful?" Yes, as a deliberate memoization cache (the official FAQ shows it), but `functools.lru_cache` or an explicit object is usually clearer.

### Telling "no argument" apart from `None`: sentinels

Defaulting to `None` fails when `None` is itself a meaningful value. Example: a timeout parameter where `None` means "wait forever", while "not given" should mean "use the standard 30 seconds". With a `None` default the two cases look identical. The solution is a unique sentinel object that no caller can pass by accident, tested with `is`. Think of a hotel key card that opens exactly one door: only the real card matches.

```python
_MISSING = object()          # a unique marker; nothing else is identical to it

def get_timeout(timeout=_MISSING):
    if timeout is _MISSING:
        return "default: 30 seconds"
    if timeout is None:
        return "no timeout (wait forever)"
    return f"{timeout} seconds"

print(get_timeout())
print(get_timeout(None))
print(get_timeout(5))
```

```output
default: 30 seconds
no timeout (wait forever)
5 seconds
```

The Programming FAQ uses the same technique to implement a method that behaves like `dict.pop`; see [when can I rely on identity tests with the is operator](https://docs.python.org/3/faq/programming.html#when-can-i-rely-on-identity-tests-with-the-is-operator). Here it is applied to a settings reader, where a stored `None` is a real value and a missing key with no fallback is an error:

```python
_MISSING = object()

def get_setting(config, key, default=_MISSING):
    if key in config:
        return config[key]
    if default is _MISSING:
        raise KeyError(f"missing setting: {key}")
    return default

config = {"cache_ttl": None, "model": "demo-small"}
print(get_setting(config, "cache_ttl"))        # present, and its value is None
print(get_setting(config, "retries", 3))       # missing, so the fallback is used
try:
    get_setting(config, "retries")             # missing, and no fallback
except KeyError as exc:
    print(exc)
```

```output
None
3
'missing setting: retries'
```

> [!WARNING]
> A bare `object()` works but has two weaknesses. Its `repr` is unhelpful in tracebacks and in `help()` output, and copying a structure that contains it produces a different object, so later `is` tests fail.

```python
import copy

MISSING = object()
print(repr(MISSING).startswith("<object object at"))   # not readable
print(copy.deepcopy(MISSING) is MISSING)               # the copy is a different object
```

```output
True
False
```

[3.15+] Python 3.15 adds a built-in called `sentinel` (PEP 661; see the [documentation](https://docs.python.org/3.15/builtins/functions.html#sentinel)). It creates a unique object whose `repr` is the name you give it, that compares equal only to itself, and that keeps its identity under `copy`, `deepcopy` and pickling. On Python 3.12 to 3.14, keep using the `object()` pattern above.

<!-- py: 3.15+ -->
```python
import copy
import inspect

MISSING = sentinel("MISSING")

def get_timeout(timeout=MISSING):
    if timeout is MISSING:
        return "default: 30 seconds"
    if timeout is None:
        return "no timeout (wait forever)"
    return f"{timeout} seconds"

print(MISSING)
print(inspect.signature(get_timeout))
print(copy.deepcopy(MISSING) is MISSING)
print(get_timeout(), "|", get_timeout(None), "|", get_timeout(5))
```

```output
MISSING
(timeout=MISSING)
True
default: 30 seconds | no timeout (wait forever) | 5 seconds
```

> [!TIP]
> Keep sentinels private to a module (a leading underscore) unless callers must pass them, and always compare with `is`, never `==`.

> [!IMPORTANT]
> Interview note: when `None` is a valid input, use a unique sentinel and test it with `is`. This is how you build an API that behaves like `dict.pop(key, default)`, where "no default" and `default=None` mean different things.

### Inspecting defaults with `__defaults__`

Every default value lives on the function object. `__defaults__` is a tuple holding the defaults of the positional parameters (they belong to the last positional parameters), and `__kwdefaults__` is a dictionary holding the defaults of the keyword-only parameters. This is the evidence that defaults are created once: you can look at them. `inspect.signature` shows the same information in a friendlier form.

```python
def f(a, b=2, c=[], *, d=4, e=None):
    pass

print(f.__defaults__)
print(f.__kwdefaults__)

def append_item(item, items=[]):
    items.append(item)
    return items

append_item(1)
append_item(2)
print(append_item.__defaults__)      # the default list has grown
```

```output
(2, [])
{'d': 4, 'e': None}
([1, 2],)
```

A small checker for mutable defaults shows how tools use this information. It reads the defaults of a live function:

```python
import inspect

def find_mutable_defaults(func):
    found = []
    for name, parameter in inspect.signature(func).parameters.items():
        if isinstance(parameter.default, (list, dict, set)):
            found.append(name)
    return found

def good(x, items=None):
    pass

def bad(x, items=[], seen=set(), *, options={}):
    pass

print(find_mutable_defaults(good))
print(find_mutable_defaults(bad))
```

```output
[]
['items', 'seen', 'options']
```

Real linters such as Ruff and Pylint read the source code instead of live function objects, which lets them flag the problem before the program runs.

> [!WARNING]
> `__defaults__` is writable, but replacing defaults at runtime changes behaviour for every caller and confuses everyone who reads the code. Use it to inspect and debug, or in tests, never as a feature.

> [!TIP]
> Make the check automatic. A lint rule in CI (chapter 11) is cheaper than a production incident.

> [!IMPORTANT]
> Interview note: be ready to say where defaults live (the function object's `__defaults__`) and to prove with it that a default list is shared between calls.

## 4. Scope and the LEGB rule (Intermediate)

When Python meets a name such as `total` inside a function, it has to decide which `total` you mean: one created in this function, one in a surrounding function, one at the top of the file, or a built-in. The rules that decide this are called **scoping rules**. This chapter explains them, the two statements that bend them (`global` and `nonlocal`), and the bugs that appear when you do not know them.

Two words appear throughout. To **bind** a name means to make it refer to an object (`x = 5` binds `x`). To **rebind** it means to make an existing name refer to a different object.

### Scope, namespaces and the LEGB rule

A **namespace** is a table that maps names to objects; you can picture it as a dictionary. Every function call gets its own namespace for its local variables, every module (a `.py` file) has one for its top-level names, and Python keeps one more for the built-in names such as `len` and `print`. A **scope** is the part of a program in which a name is looked up in a given namespace.

When your code uses a name, Python searches four scopes from the inside out and stops at the first match. Their first letters spell **LEGB**:

| Letter | Scope | Names that live there | In the example below |
| --- | --- | --- | --- |
| L | Local | Parameters and names assigned inside the current function | `suffix` |
| E | Enclosing | Local names of every function that wraps the current one, nearest first | `prefix` |
| G | Global | Names assigned at the top level of the module (the file) | `greeting` |
| B | Built-in | Names Python provides everywhere, stored in the `builtins` module | `len` |

Analogy: you are looking for a word. You check your own notes first (Local), then your team's shared notes (Enclosing), then the company wiki (Global), and last the dictionary every employee owns (Built-in). The first place that knows the word wins.

```python
import builtins

greeting = "hello from global"             # G: top level of the module

def outer():
    prefix = "hello from enclosing"        # E: local to outer, visible to inner

    def inner():
        suffix = "hello from local"        # L: local to inner
        print(suffix)
        print(prefix)
        print(greeting)
        print(len(greeting))               # B: defined in no scope above, so found in builtins

    inner()

outer()
print(len is builtins.len)
```

```output
hello from local
hello from enclosing
hello from global
17
True
```

Python decides where to search by looking at where a function is **written**, not at where it is called. This is called **lexical scoping** (or static scoping), and it surprises many beginners:

```python
TEMPERATURE = 0.7

def build_request(prompt):
    return {"prompt": prompt, "temperature": TEMPERATURE}

def run_greedy_experiment():
    TEMPERATURE = 0.0                      # a NEW local variable; build_request never sees it
    return build_request("2 + 2 =")

print(run_greedy_experiment())
```

```output
{'prompt': '2 + 2 =', 'temperature': 0.7}
```

> [!WARNING]
> Assigning to a name inside a function creates a new local variable. It never changes a variable of the same name in an outer scope, and a function never sees the local variables of its caller. The experiment above still sends temperature 0.7 even though `run_greedy_experiment` "set" it to 0.0.

> [!TIP]
> Write module-level constants in UPPER_CASE (the convention of PEP 8, Python's official style guide) so readers recognise them as shared, module-wide values. When a value may differ per call, make it a parameter instead: `build_request(prompt, temperature=0.7)`.

> [!IMPORTANT]
> Interview note (M2): name the four scopes in order (Local, Enclosing, Global, Built-in), say that the search follows where the code is written (lexical scoping), and add that assignment creates a local name unless `global` or `nonlocal` says otherwise. Official reading: [Python Scopes and Namespaces](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces).

### What creates a scope (and what does not)

Many languages give every `{ ... }` block its own scope. Python does not. Only a few constructs create a scope:

| Construct | Creates its own scope? | Consequence |
| --- | --- | --- |
| Module (a `.py` file) | Yes (the global scope) | Top-level names live here |
| `def` and `lambda` | Yes, one per call | Parameters and assigned names are local |
| `class` body | Yes, but methods skip it | Methods cannot see class variables as bare names |
| Comprehensions and generator expressions | Yes | The loop variable does not leak out |
| `if`, `for`, `while`, `with`, `try` | No | Names assigned inside stay visible afterwards |

Analogy: rooms have walls (functions, classes, comprehensions); rearranging the furniture inside a room (an `if` or a `for`) does not create a new room.

```python
for i in range(3):
    last_square = i * i

if last_square > 3:
    verdict = "big"

print(i, last_square, verdict)             # all three names outlived the blocks that created them

squares = [n * n for n in range(3)]
try:
    print(n)
except NameError as exc:
    print("NameError:", exc)               # a comprehension has its own scope: n did not leak
```

```output
2 4 big
NameError: name 'n' is not defined
```

A class body is also a scope, but a function written inside it does not look there. The class body runs once, top to bottom, when the `class` statement executes; afterwards its names become attributes of the class, reached through `self` or the class name:

```python
class Config:
    timeout = 30
    retries = 3
    budget = timeout * retries             # the class body can use names defined earlier in the body

    def describe(self):
        return f"{self.timeout}s x {self.retries}"     # attribute lookup through self

    def broken(self):
        return timeout                     # a bare name: Local, Enclosing, Global, Built-in - never the class body

print(Config.budget, Config().describe())
try:
    Config().broken()
except NameError as exc:
    print("NameError:", exc)

try:
    class Table:
        sizes = [1, 2, 3]
        factor = 10
        first = [s for s in sizes]                 # fine: the first iterable is evaluated in the class scope
        scaled = [s * factor for s in sizes]       # NameError: factor is looked up inside the comprehension
except NameError as exc:
    print("NameError:", exc)
```

```output
90 30s x 3
NameError: name 'timeout' is not defined
NameError: name 'factor' is not defined
```

> [!WARNING]
> Because `if` and `for` blocks have no scope of their own, a name assigned only inside a branch may still be unbound later, and `except ... as name` deletes `name` when the block ends. Both traps are shown below.

```python
def best_label(scores):
    for label, score in scores.items():
        if score > 0.5:
            best = label                   # assigned only when the condition is true
    return best

print(best_label({"cat": 0.9, "dog": 0.2}))
try:
    best_label({"cat": 0.1, "dog": 0.2})
except UnboundLocalError as exc:
    print("UnboundLocalError:", exc)

try:
    int("abc")
except ValueError as err:
    saved = err                            # copy it if you need it after the block
try:
    print(err)
except NameError as exc:
    print("NameError:", exc)
print(type(saved).__name__)
```

```output
cat
UnboundLocalError: cannot access local variable 'best' where it is not associated with a value
NameError: name 'err' is not defined
ValueError
```

> [!TIP]
> Assign a safe default (`best = None`) before a loop or an `if`, so every path leaves the name bound. To read a class constant inside a method use `self.NAME` (subclasses can override it) or `ClassName.NAME` (fixed).

> [!IMPORTANT]
> Interview note (M2): "Does Python have block scope?" No, it has function scope. Loop variables leak out of `for` loops, comprehension variables do not, and methods skip the class body when they look up a bare name.

### Assignment makes a name local: `UnboundLocalError`

Python decides which names are local **before** it runs a function. It scans the whole body, and every name that is assigned anywhere in it (`=`, `+=`, a `for` target, `import`, `def`, `with ... as`) is local in the entire function. If you read such a name before its assignment has run, there is no value yet. Python raises `UnboundLocalError` (a subclass of `NameError`) instead of quietly looking in an outer scope.

Analogy: the moment the function body mentions an assignment to `counter`, Python reserves a parking space named `counter` in this function's garage for the whole call. Looking in it before you park something there finds an empty space, not the car parked in the street outside.

```python
counter = 0

def increment():
    counter = counter + 1                  # the assignment makes counter local, so the right side has no value yet
    return counter

try:
    increment()
except UnboundLocalError as exc:
    print(type(exc).__name__, "-", exc)

print("local names:", increment.__code__.co_varnames)
print("names looked up elsewhere:", increment.__code__.co_names)
```

```output
UnboundLocalError - cannot access local variable 'counter' where it is not associated with a value
local names: ('counter',)
names looked up elsewhere: ()
```

The same bug appears in everyday code that keeps a running total in a module-level variable:

```python
total_tokens = 0

def record_usage(prompt_tokens, completion_tokens):
    total_tokens += prompt_tokens + completion_tokens   # += is an assignment, so total_tokens is local
    return total_tokens

try:
    record_usage(120, 30)
except UnboundLocalError as exc:
    print("bug:", exc)

def add_usage(total, prompt_tokens, completion_tokens):
    return total + prompt_tokens + completion_tokens    # pass the state in, return the new state

total_tokens = add_usage(total_tokens, 120, 30)
total_tokens = add_usage(total_tokens, 80, 20)
print("total:", total_tokens)
```

```output
bug: cannot access local variable 'total_tokens' where it is not associated with a value
total: 250
```

You have three ways to fix this bug: pass the value in and return the new one (shown above and usually best), declare the name `global` (next section), or keep the state inside an object or a closure ([chapter 5](#5-closures-and-late-binding-intermediate-to-advanced)).

> [!NOTE]
> Python 3.10 and older word this error as `local variable 'counter' referenced before assignment`. From Python 3.11 it reads `cannot access local variable 'counter' where it is not associated with a value`. It is the same error.

> [!WARNING]
> The error is raised on the line that reads the name, not on the line whose assignment caused it. Reading a global needs no declaration: a function that only reads `MAX_TOKENS` works as is. Only assigning changes the rules.

> [!IMPORTANT]
> Interview note (M2): "Why does `x = x + 1` fail inside a function when a global `x` exists?" Because assignment makes `x` local for the whole function, and the compiler decides that before the function runs. The official explanation is in the [FAQ entry on UnboundLocalError](https://docs.python.org/3/faq/programming.html#why-am-i-getting-an-unboundlocalerror-when-the-variable-has-a-value).

### The `global` statement: rebinding versus mutating

The statement `global name` tells Python that inside this function `name` means the module-level variable, so assigning to it *rebinds* the global name instead of creating a local. It must appear before the name is used in the function.

Analogy: a sticky note on the function's door that says "when I say `counter`, I mean the shared one in the office, not a private copy".

```python
call_count = 0

def tracked_add(a, b):
    global call_count                      # assignments below rebind the module-level name
    call_count += 1
    return a + b

tracked_add(1, 2)
tracked_add(3, 4)
print(call_count)
```

```output
2
```

A lazily created shared resource is the most accepted use of `global`: build it on first use, then reuse it.

```python
_model = None                              # filled on first use; the underscore marks it as private to this module

def load_model():
    print("loading weights ...")
    return {"name": "fake-model", "version": 1}

def get_model():
    global _model
    if _model is None:
        _model = load_model()
    return _model

first = get_model()
second = get_model()
print(first is second)
```

```output
loading weights ...
True
```

`global` and `nonlocal` are needed only to **rebind** a name. Calling a method that **mutates** an object (changes it in place, such as `list.append` or `dict.clear`) does not assign to the name, so Python needs no declaration. Think of a name as a label on a box: mutating changes what is inside the box, rebinding moves the label to another box.

> [!WARNING]
> `items += more` looks like a mutation but is also an assignment, so inside a function it makes `items` local. Even worse, `HANDLERS = {}` inside a function silently creates a throw-away local dictionary: no error, no effect. The block below shows all three cases. Also remember that `global` must come before the first use of the name in the function, or Python raises a `SyntaxError`.

```python
items = ["a"]
HANDLERS = {"greet": print}

def add_item(value):
    items.append(value)                    # mutation: no assignment to the name items

def extend_items(more):
    items += more                          # += also assigns, so items becomes local here

def reset_wrong():
    HANDLERS = {}                          # creates a LOCAL dict and throws it away

add_item("b")
print(items)
try:
    extend_items(["c"])
except UnboundLocalError as exc:
    print("UnboundLocalError:", exc)

reset_wrong()
print(sorted(HANDLERS))                    # still ['greet']: the reset silently did nothing
```

```output
['a', 'b']
UnboundLocalError: cannot access local variable 'items' where it is not associated with a value
['greet']
```

> [!TIP]
> Use `HANDLERS.clear()` to empty a shared dictionary without a `global` statement. A lazily loaded `_model` behind a `get_model()` function is fine; for the same behaviour without the statement, decorate a zero-argument function with `functools.cache` ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)).

> [!IMPORTANT]
> Interview note (M2): `global` makes assignments in the function target the module-level name. It is not needed to read a global or to mutate the object it refers to, which is why `lst.append(1)` works but `lst += [1]` fails. Reference: [the global statement](https://docs.python.org/3/reference/simple_stmts.html#the-global-statement).

### The `nonlocal` statement

A function defined inside another function can read the outer function's variables (the Enclosing scope). To **rebind** one of them, declare `nonlocal name`. Python then binds `name` in the nearest enclosing *function* that already has it.

Analogy: nested rooms. `nonlocal` means "the variable in the room that contains me", while `global` means "the variable in the building's lobby".

A helper that keeps a running budget while filtering is a realistic use: it fits as many prompts as possible into a limit of words. The inner function `fits` rebinds `used`, a variable that belongs to `fit_to_budget`.

```python
def fit_to_budget(prompts, budget):
    used = 0

    def fits(prompt):
        nonlocal used
        cost = len(prompt.split())
        if used + cost > budget:
            return False
        used += cost
        return True

    return [prompt for prompt in prompts if fits(prompt)]

prompts = ["summarize this report", "translate to French", "list five risks", "ok"]
print(fit_to_budget(prompts, budget=8))
```

```output
['summarize this report', 'translate to French', 'ok']
```

> [!WARNING]
> `global` and `nonlocal` target different scopes. Inside a nested function, `global x` reaches the module-level `x` and ignores the enclosing function's `x`. Python also checks `nonlocal` when it compiles the code: the name must already exist in an enclosing function.

```python
x = "module"

def outer():
    x = "enclosing"

    def with_global():
        global x
        x = "changed by global"

    def with_nonlocal():
        nonlocal x
        x = "changed by nonlocal"

    with_global()
    print("after with_global:", x)
    with_nonlocal()
    print("after with_nonlocal:", x)

outer()
print("module level:", x)

cases = {
    "no enclosing variable": "def f():\n    nonlocal v\n",
    "module level": "nonlocal v\n",
    "only a global exists": "v = 1\ndef f():\n    nonlocal v\n    v = 2\n",
}
for label, source in cases.items():
    try:
        compile(source, "<demo>", "exec")
    except SyntaxError as exc:
        print(f"{label}: {exc.msg}")
```

```output
after with_global: enclosing
after with_nonlocal: changed by nonlocal
module level: changed by global
no enclosing variable: no binding for nonlocal 'v' found
module level: nonlocal declaration not allowed at module level
only a global exists: no binding for nonlocal 'v' found
```

> [!IMPORTANT]
> Interview note (M2): `nonlocal` rebinds a variable of the nearest enclosing function, `global` rebinds a module-level name, and neither is needed to read or mutate. Reference: [the nonlocal statement](https://docs.python.org/3/reference/simple_stmts.html#the-nonlocal-statement).

### Shadowing built-ins

Built-in names such as `list`, `dict`, `sum`, `max`, `id`, `type` and `input` are found last in the LEGB search. If you bind the same name in an earlier scope, your name **shadows** (hides) the built-in there. Python does not warn you.

Analogy: renaming a colleague to "CEO" in your phone. Calling "the CEO" now rings the wrong person.

```python
scores = [3, 1, 2]
sum = sum(scores)                          # the name sum now refers to the int 6, hiding the built-in
print(sum)

try:
    sum([10, 20])
except TypeError as exc:
    print("TypeError:", exc)

del sum                                    # removing our global name makes the built-in visible again
print(sum([10, 20]))
```

```output
6
TypeError: 'int' object is not callable
30
```

Shadowing inside functions is just as common, and it combines with the previous rules:

```python
def load_record(id, type="text"):          # parameters named id and type hide the built-ins in this function
    return {"id": id, "kind": type}

print(load_record(7))

def best_score(values):
    max = max(values)                      # max is assigned here, so it is local everywhere in this function
    return max

try:
    best_score([0.2, 0.9])
except UnboundLocalError as exc:
    print("UnboundLocalError:", exc)
```

```output
{'id': 7, 'kind': 'text'}
UnboundLocalError: cannot access local variable 'max' where it is not associated with a value
```

> [!WARNING]
> The classic symptoms are `'int' object is not callable` or `'list' object is not callable`: somewhere a variable took the name of a built-in and a later call used it as a function. Typical victims are `list`, `dict`, `str`, `set`, `sum`, `min`, `max`, `id`, `type`, `input`, `filter`, `map`, `format` and `next`. Notebooks (interactive documents such as Jupyter) are especially prone: a cell that shadows a built-in stays active until you delete the name or restart the kernel, the process that runs your cells.

> [!TIP]
> Choose descriptive names (`total`, `max_score`, `record_id`, `kind`). Linters (tools that read your code and report likely mistakes) flag the problem: ruff's `A001` (variables) and `A002` (arguments) come from the flake8-builtins rule set. PEP 8 recommends a single trailing underscore (`type_`) only for names that clash with keywords such as `class`.

> [!IMPORTANT]
> Interview note (M2): "What is the B in LEGB?" The `builtins` namespace. You can shadow it silently, and `del name` restores the built-in because the global name is gone.

### `globals()` and `locals()`

Python exposes namespaces as dictionaries. `globals()` returns the namespace of the module in which the function was written. `locals()` returns the local namespace: at module level it is the same dictionary as `globals()`, and inside a function it is a **snapshot** (a copy taken at that moment) of the local variables.

Analogy: `globals()` is the real address book of the office, `locals()` in a function is a photocopy of the notes on your desk.

```python
x = 1

def show(a, b=2):
    c = a + b
    return sorted(locals())                # parameters and local variables

print(show(1))
print("x" in globals(), globals()["x"])

globals()["created_later"] = 99            # writing to globals() really creates a variable
print(created_later)
print(locals() is globals())               # at module level they are the same dictionary
```

```output
['a', 'b', 'c']
True 1
99
True
```

Looking up a function by name through `globals()` works, but it is a trap worth knowing about:

```python
def handle_start(payload):
    return f"starting {payload}"

def handle_stop(payload):
    return f"stopping {payload}"

def dispatch(event, payload):
    handler = globals().get(f"handle_{event}")
    if handler is None:
        return f"no handler for {event!r}"
    return handler(payload)

print(dispatch("start", "job-1"))
print(dispatch("pause", "job-1"))
```

```output
starting job-1
no handler for 'pause'
```

> [!CAUTION]
> Choosing code by a name that comes from outside your program (`globals()[name]`, `getattr(module, name)`, `eval`) lets the outside decide what runs. Use an explicit dictionary of allowed functions instead ([chapter 7](#7-functions-as-first-class-objects-intermediate)).

> [!WARNING]
> Writing into the dictionary returned by `locals()` inside a function never changes the real local variables, as the next block proves.

```python
def try_to_create_variable():
    locals()["secret"] = 42                # changes only a copy of the local namespace
    try:
        return secret
    except NameError as exc:
        return f"NameError: {exc}"

print(try_to_create_variable())
```

```output
NameError: name 'secret' is not defined
```

> [!NOTE]
> [3.13+] Each call to `locals()` inside a function returns a fresh snapshot dictionary. On Python 3.12 and older, repeated calls in the same function return the same dictionary object and refresh it on every call, as the block below shows. In every version, assigning into it does not change the variables. See the [`locals()` entry](https://docs.python.org/3/builtins/functions.html#locals) for the exact rules.

```python
def snapshot_demo():
    x = 1
    first = locals()
    x = 2
    second = locals()                      # on 3.12 this call also refreshes first
    return first is second, first["x"], second["x"]

print(snapshot_demo())
```

<!-- py: <3.13 -->
```output
(True, 2, 2)
```

<!-- py: 3.13+ -->
```output
(False, 1, 2)
```

> [!TIP]
> Use `locals()` for quick debugging prints. To describe a function's arguments reliably, use `inspect.signature` ([chapter 7](#7-functions-as-first-class-objects-intermediate)) instead of capturing `locals()`, which also contains every other variable defined so far.

> [!IMPORTANT]
> Interview note (M2): "What do `globals()` and `locals()` return, and what happens if you assign into `locals()` in a function?" A dictionary of the module's names, and a copy of the local variables; the assignment has no effect.

### Module-level state and why to avoid it

**Module-level state** is any variable at the top of a module that functions read and rebind or mutate while the program runs: counters, caches, "current user", message histories. It exists once per process, lives until the process ends, and is shared by everything that imports the module.

Analogy: a shared whiteboard in the hallway. It is convenient, but everyone can write on it and nobody knows who changed what.

```python
history = []                               # module-level state: one list for the whole program

def ask(question):
    history.append(question)
    return f"{len(history)} message(s) in context"

print(ask("What is a closure?"))
print(ask("Explain scope"))
print(ask("Hello"))                        # meant to be a new conversation, but the old messages are still there
```

```output
1 message(s) in context
2 message(s) in context
3 message(s) in context
```

The fix is to make the state an explicit object that each caller owns:

```python
class Conversation:
    def __init__(self):
        self.messages = []

    def ask(self, question):
        self.messages.append(question)
        return f"{len(self.messages)} message(s) in context"

first = Conversation()
second = Conversation()
print(first.ask("What is a closure?"))
print(first.ask("Explain scope"))
print(second.ask("Hello"))                 # independent state: starts again at 1
```

```output
1 message(s) in context
2 message(s) in context
1 message(s) in context
```

Not every module-level name is a problem. The question is whether a function's result depends on something that changes behind its back:

| At module level | Usually fine? | Why |
| --- | --- | --- |
| Constants (`MAX_RETRIES = 3`) | Yes | Never change |
| Functions, classes, imports | Yes | Defined once |
| `logger = logging.getLogger(__name__)` | Yes | A stateless handle |
| Compiled patterns (`re.compile(...)`) | Yes | Read-only |
| A lazily built model or client behind `get_model()` | Acceptable | One shared resource, but document it |
| Lists, dictionaries or counters that functions modify | Avoid | Hidden inputs and outputs |

> [!WARNING]
> Module globals exist once per process. Each worker of `multiprocessing`, and each worker process of a web server, gets its own copy, so a "global counter" is neither shared nor synchronised between them. Even inside one process, `counter += 1` on a global is a read followed by a write, so two threads can overwrite each other (tutorial 09 shows how to protect it).

> [!TIP]
> Make dependencies explicit: pass the object a function needs as a parameter, or create it once in `main()` and hand it down. Passing in what a function needs, instead of letting it reach for globals, is called dependency injection ([chapter 11](#11-production-grade-practices-production)). Tests then build a fresh object per test instead of resetting globals.

> [!IMPORTANT]
> Interview note: "Why is global state considered harmful?" Functions become impure (hidden inputs), tests depend on execution order, threads race on it, and every process has its own copy.

## 5. Closures and late binding (Intermediate to Advanced)

A function defined inside another function can use the outer function's variables, even after the outer function has returned. That combination is called a **closure**. Closures power callbacks (functions you hand to other code so that it calls them later), factory functions (functions that build and return other functions) and decorators (tutorial 08), and they cause one famous bug: late binding in loops. This chapter explains how closures work, how to give them private state, how they compare with classes, and how to avoid the loop trap. It relies on `nonlocal` from [chapter 4](#4-scope-and-the-legb-rule-intermediate).

### Nested functions and closures

A **nested function** is a function defined inside another function. When the nested function uses a variable that belongs to the enclosing function, that variable is called a **free variable**. The nested function together with the free variables it needs is a **closure**. Python keeps each free variable in a small container called a **cell** and attaches the cells to the function.

Analogy: a closure is a function carrying a backpack. When the function is created it packs the outer variables it needs, and wherever the function travels afterwards, even far away from the code that made it, the backpack comes along.

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor                  # factor is a free variable of multiply
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5), triple(5))

print(double.__code__.co_freevars)         # names of the free variables
print(double.__closure__[0].cell_contents, triple.__closure__[0].cell_contents)
print(type(double.__closure__[0]).__name__)
```

```output
10 15
('factor',)
2 3
cell
```

Every call to `make_multiplier` creates a new `factor` and a new `multiply`, so `double` and `triple` never interfere. A common real use is binding configuration once and handing out a function that needs only one argument:

```python
def make_prompt_builder(system_prompt, max_chars=60):
    def build(user_text):
        text = user_text.strip()[:max_chars]
        return f"{system_prompt}\nUser: {text}"
    return build

support_bot = make_prompt_builder("You are a polite support agent.")
sql_bot = make_prompt_builder("You write SQL only.", max_chars=24)

print(support_bot("  Where is my order?  "))
print(sql_bot("List the ten most recent orders placed in Germany"))
```

```output
You are a polite support agent.
User: Where is my order?
You write SQL only.
User: List the ten most recent
```

> [!WARNING]
> A nested function is a closure only if it really uses a variable of an enclosing function. One that uses only its own locals and globals has `__closure__` equal to `None`. And a closure keeps its captured variables alive for as long as the function exists (see "Closure lifetime and memory" below).

> [!TIP]
> Reach for a closure when you need one small function with fixed configuration to pass to code that expects a function with fewer arguments: callbacks, `sorted(key=...)`, `map`. The glossary calls the captured names [closure variables](https://docs.python.org/3/glossary.html#term-closure-variable).

> [!IMPORTANT]
> Interview note (M3): "A closure is a function bundled with the variables from the scope where it was defined; those variables survive after the outer function returns." Give `make_multiplier(3)` as the example and mention `__closure__`.

### Closures with private state: `nonlocal` and `make_counter`

A closure can hold state that no other code can touch, without any global variable. Reading a captured variable needs nothing special. *Rebinding* it needs `nonlocal` ([chapter 4](#4-scope-and-the-legb-rule-intermediate)). Each call to the factory creates fresh variables, so each closure it returns has independent state.

Analogy: every call to the factory builds a separate vending machine with its own coin box. Using one machine never changes the coins in another.

```python
def make_counter():
    count = 0                              # private: no other code can reach this variable

    def counter():
        nonlocal count                     # rebind the variable of make_counter
        count += 1
        return count

    return counter

a = make_counter()
b = make_counter()
print(a(), a(), a())
print(b())                                 # b has its own count
```

```output
1 2 3
1
```

The same pattern tracks a running statistic, for example the average loss during a training loop:

```python
def make_running_mean():
    total = 0.0
    count = 0

    def update(value):
        nonlocal total, count
        total += value
        count += 1
        return total / count

    return update

loss_mean = make_running_mean()
for loss in [0.9, 0.7, 0.5, 0.3]:
    print(f"loss={loss:.1f} running mean={loss_mean(loss):.3f}")
```

```output
loss=0.9 running mean=0.900
loss=0.7 running mean=0.800
loss=0.5 running mean=0.700
loss=0.3 running mean=0.600
```

> [!WARNING]
> Forgetting `nonlocal` gives `UnboundLocalError`, because `count += 1` makes `count` local to the inner function. Old code sometimes avoids the problem with a one-element list (`count = [0]`) because mutating the list never rebinds the name. It works, but prefer `nonlocal`.

```python
def broken_counter():
    count = 0

    def counter():
        count += 1                         # no nonlocal: count is local here and has no value yet
        return count

    return counter

try:
    broken_counter()()
except UnboundLocalError as exc:
    print("UnboundLocalError:", exc)
```

```output
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

> [!IMPORTANT]
> Interview note (M3, and README problem 3): a counter closure is a private variable plus `nonlocal`. Two counters made by separate calls are independent because every call creates new cells.

### Closures versus classes

A closure and a class both bundle code with data. A closure is *one function plus hidden variables*. A class is *several methods plus visible attributes*. Analogy: a closure is a single-purpose gadget with a sealed compartment; a class is a toolbox with labelled drawers that you can open and inspect. The same counter written as a class with a `__call__` method (which makes instances callable, see [chapter 7](#7-functions-as-first-class-objects-intermediate)) behaves identically, but its state is easy to read. When you need `reset()` or `peek()`, or want to inspect or save the state, a class is the better tool.

| Aspect | Closure | Class |
| --- | --- | --- |
| Best when | One small behaviour with a little hidden state | Several operations on shared state |
| Reading the state | Awkward (`__closure__`) | `obj.count` |
| Extra operations such as `reset` | Need more inner functions | Add methods |
| Saving with `pickle`, sending to another process | Fails for functions defined inside functions | Works when the class is defined at module level |
| Documentation and type hints | Harder | Natural |

The pickling row matters in production: Python's multiprocessing sends work to other processes by pickling it (turning it into bytes), and a function defined inside another function cannot be pickled.

```python
import pickle

def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter

class Counter:
    def __init__(self):
        self.count = 0

    def __call__(self):
        self.count += 1
        return self.count

try:
    pickle.dumps(make_counter())
except (AttributeError, pickle.PicklingError) as exc:
    print("closure cannot be pickled:", "local object" in str(exc))

restored = pickle.loads(pickle.dumps(Counter()))
print("class instance round-trips:", restored(), restored())
print("and its state is visible:", restored.count)
```

```output
closure cannot be pickled: True
class instance round-trips: 1 2
and its state is visible: 2
```

> [!CAUTION]
> Never call `pickle.loads` on data from an untrusted source: unpickling can run arbitrary code. The demo above only reloads an object it created itself.

> [!WARNING]
> Lambdas and closures fail the same way, so they cannot be sent to `multiprocessing` workers or stored in a pickle. The exception type depends on the Python version (for example `AttributeError` on 3.12 and `PicklingError` on 3.15), which is why the demo catches both.

> [!TIP]
> When you give a function to `multiprocessing` or `ProcessPoolExecutor`, use a module-level function, an instance of a module-level class, or `functools.partial`. Do not use a closure or a lambda.

> [!IMPORTANT]
> Interview note (M3 follow-up): "Closure or class?" Closure for one small behaviour with private state. Class when you need several methods, inspectable state, or objects that must be pickled.

### Late binding: the loop trap

Closures capture **variables**, not **values**. A closure looks the variable up when the function *runs*, not when it was created. This is called **late binding**. In a loop, all the functions you create share the same loop variable, so after the loop they all see its last value.

Analogy: a closure holds a shared whiteboard, not a photograph. When someone rewrites the whiteboard, everyone who reads it sees the new text.

```python
def build_callbacks():
    callbacks = []
    for i in range(3):
        callbacks.append(lambda: i)        # every lambda captures the variable i, not its current value
    return callbacks

callbacks = build_callbacks()
print([callback() for callback in callbacks])
print(callbacks[0].__closure__[0] is callbacks[1].__closure__[0])   # one shared cell
```

```output
[2, 2, 2]
True
```

The bug often hides in code that registers one handler per configuration value:

```python
THRESHOLDS = [0.3, 0.5, 0.8]

def build_classifiers():
    classifiers = {}
    for threshold in THRESHOLDS:
        classifiers[threshold] = lambda score: score >= threshold
    return classifiers

classifiers = build_classifiers()
print({t: classify(0.6) for t, classify in classifiers.items()})
```

```output
{0.3: False, 0.5: False, 0.8: False}
```

A score of 0.6 should pass the 0.3 and 0.5 thresholds, but every classifier compares with 0.8, the last value of `threshold`.

> [!WARNING]
> `for` loops, comprehensions and `def` statements inside loops all behave this way: there is one loop variable per scope, not one per iteration. Late binding is not a Python bug. It is the same mechanism that lets the counter in the previous section see its own updates, as the next block shows.

```python
def outer():
    def inner():
        return later                       # looked up when inner RUNS, not when it is defined
    try:
        inner()
    except NameError as exc:
        print(type(exc).__name__, "-", exc)
    later = "now defined"
    return inner()

print(outer())

squares = [lambda: n for n in range(3)]    # a comprehension does not help
print([square() for square in squares])
```

```output
NameError - cannot access free variable 'later' where it is not associated with a value in enclosing scope
now defined
[2, 2, 2]
```

> [!TIP]
> Whenever you create functions in a loop, test them: call each one and assert that the results differ. The fixes are in the next section. The official FAQ describes the same trap in [Why do lambdas defined in a loop with different values all return the same result?](https://docs.python.org/3/faq/programming.html#why-do-lambdas-defined-in-a-loop-with-different-values-all-return-the-same-result)

> [!IMPORTANT]
> Interview note (H1): late binding means a closure looks up its free variables when it is called, so functions created in a loop all see the loop variable's final value. Fix it by binding the value at creation time (default argument, `functools.partial`, or a factory function).

### Three fixes for late binding

All three fixes freeze the *current value* when the function is created. Analogy: instead of pointing at the whiteboard, you take a photograph of what it says right now. The fixes are:

1. **Default argument capture**: `lambda i=i: i`. A default value is evaluated once, at definition time ([chapter 3](#3-the-mutable-default-argument-trap-intermediate)), so each function gets its own copy.
2. **`functools.partial`**: `partial(func, i)` creates a new callable with the argument already filled in ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)).
3. **Factory function**: a helper such as `make(i)` whose parameter is a brand-new local variable on every call, so each closure it returns has its own cell.

```python
from functools import partial

def show(i):
    return i

def make_factory(i):
    return lambda: i                       # i is a parameter: a new variable on every call

by_default, by_partial, by_factory = [], [], []
for i in range(3):
    by_default.append(lambda i=i: i)
    by_partial.append(partial(show, i))
    by_factory.append(make_factory(i))

print([f() for f in by_default])
print([f() for f in by_partial])
print([f() for f in by_factory])
```

```output
[0, 1, 2]
[0, 1, 2]
[0, 1, 2]
```

Applied to the classifiers from the previous section:

```python
from functools import partial

def at_least(threshold, score):
    return score >= threshold

classifiers = {t: partial(at_least, t) for t in [0.3, 0.5, 0.8]}
print({t: classify(0.6) for t, classify in classifiers.items()})
```

```output
{0.3: True, 0.5: True, 0.8: False}
```

| Fix | Shape | Strength | Weakness |
| --- | --- | --- | --- |
| Default argument | `lambda x, t=t: ...` | One line, no import | Adds a parameter that a caller can override by accident |
| `functools.partial` | `partial(func, t)` | Explicit, picklable, inspectable (`.func`, `.args`) | Needs a named function whose first parameters take the frozen values |
| Factory function | `make(t)` returns a closure | Clearest for any body | One extra function |

> [!WARNING]
> The default-argument trick leaves a visible parameter. A caller who passes one more positional argument silently overrides the frozen value. Make it keyword-only with a bare `*` ([chapter 2](#2-arguments-defaults-args-kwargs-keyword-only-and-positional-only-beginner-to-intermediate)) so the mistake becomes an error.

```python
multipliers = [lambda x, n=n: x * n for n in range(3)]
print(multipliers[2](10), multipliers[2](10, 99))   # the second call overrides n by accident

safe = [lambda x, *, n=n: x * n for n in range(3)]
print(safe[2](10))
try:
    safe[2](10, 99)
except TypeError as exc:
    print("TypeError:", exc)
```

```output
20 990
20
TypeError: <lambda>() takes 1 positional argument but 2 were given
```

> [!TIP]
> In production code prefer a factory function or `partial`: both read well in code review and neither exposes a parameter that callers can misuse.

> [!IMPORTANT]
> Interview note (H1): "How do you fix late binding in a loop?" Name all three fixes, show `lambda i=i: i`, and explain that defaults are evaluated when the function is defined.

### Closure lifetime and memory

A closure keeps *the variables it uses* alive for as long as the function object lives. That includes the objects those variables refer to. It does not keep the whole outer function alive, only the cells that the inner function actually uses.

Analogy: the contents of the backpack weigh on whoever carries it, but items left at home cost nothing.

```python
import gc
import weakref

class Dataset:
    def __init__(self, rows):
        self.rows = rows

def make_row_counter(dataset):
    def count():
        return len(dataset.rows)           # captures the whole dataset
    return count

data = Dataset(list(range(1000)))
alive = weakref.ref(data)                  # a weak reference does not keep data alive
count_rows = make_row_counter(data)
del data
gc.collect()
print("closure keeps the dataset alive:", alive() is not None)
del count_rows
gc.collect()
print("released after the closure is gone:", alive() is None)
```

```output
closure keeps the dataset alive: True
released after the closure is gone: True
```

The fix is to capture only what you need. Here the closure keeps one integer instead of a whole dataset, and a second closure shows that variables it does not use are not captured at all:

```python
import gc
import weakref

class Dataset:
    def __init__(self, rows):
        self.rows = rows

def make_size_reporter(dataset):
    size = len(dataset.rows)               # copy the one number the closure needs
    def report():
        return size
    return report

def make_unrelated_closure():
    big = Dataset(list(range(1000)))
    small = Dataset([1])
    refs = (weakref.ref(big), weakref.ref(small))
    def use_small():
        return small                       # only small is captured; big is not
    return use_small, refs

data = Dataset(list(range(1000)))
alive = weakref.ref(data)
report = make_size_reporter(data)
del data
gc.collect()
print("dataset released:", alive() is None, "| size still known:", report())

closure, (big_ref, small_ref) = make_unrelated_closure()
gc.collect()
print("big released:", big_ref() is None, "| small kept:", small_ref() is not None)
print(closure.__code__.co_freevars)
```

```output
dataset released: True | size still known: 1000
big released: True | small kept: True
('small',)
```

> [!WARNING]
> Callbacks that capture large objects and are stored in a long-lived place (an event registry, a global list, a cache) keep those objects alive until the callback is removed. In a service that runs for days this looks like a memory leak.

> [!TIP]
> Capture ids or small values instead of whole objects. Give every registry a way to unregister callbacks, and use `weakref` references when a callback must not keep its target alive.

> [!IMPORTANT]
> Interview note (M3): closures hold references to variables, so objects stay alive as long as the closure does. Say that only variables the inner function uses are captured.

## 6. Lambda, map, filter, reduce and comprehensions (Beginner to Intermediate)

Much data and AI code boils down to two jobs: "do something to every item" and "keep only the items that match". Python offers small anonymous functions (`lambda`), the helpers `map`, `filter` and `functools.reduce`, and a usually more readable alternative, the comprehension. This chapter explains each tool, when to prefer which, and how `sorted`, `min` and `max` use key functions.

### Lambda expressions: syntax, limits and good uses

A **lambda expression** creates a small anonymous function in one line: `lambda parameters: expression`. *Anonymous* means the function has no name of its own; its `__name__` is `<lambda>`. The value of the expression is the return value, so there is no `return` keyword. Because a lambda is an *expression* and not a statement, it can sit where a `def` cannot, for example directly inside a function call.

Analogy: a lambda is a sticky note with a one-line instruction ("take the score") for a quick favour. A `def` function is a procedure in the company handbook: it has a name that others can find, reuse and test.

```python
print((lambda a, b: a + b)(2, 3))                              # define and call at once
print((lambda a, b=10: a + b)(1))                              # defaults work as in def
print((lambda *args, **kwargs: (args, kwargs))(1, 2, k=3))     # so do *args and **kwargs
print((lambda x: "even" if x % 2 == 0 else "odd")(7))          # a conditional expression is allowed
print((lambda: 0).__name__)

for source in ["lambda: return 1", "lambda x: x = 1", "lambda x: x + 1"]:
    try:
        compile(source, "<demo>", "eval")
        print("valid:  ", source)
    except SyntaxError:
        print("invalid:", source)
```

```output
5
11
((1, 2), {'k': 3})
odd
<lambda>
invalid: lambda: return 1
invalid: lambda x: x = 1
valid:   lambda x: x + 1
```

The body must be exactly one expression. Statements such as `return`, assignment, `pass`, `raise`, `import`, loops and `try` are not allowed, and neither are annotations. When you need more, write a `def`. The three places where lambdas shine are sort keys, small callbacks and factories for default values:

```python
from collections import defaultdict

records = [
    {"user": "ada", "tokens": 120},
    {"user": "bob", "tokens": 80},
    {"user": "ada", "tokens": 60},
]

heaviest = max(records, key=lambda r: r["tokens"])             # a key function
print("heaviest request:", heaviest["user"], heaviest["tokens"])

usage = defaultdict(lambda: {"requests": 0, "tokens": 0})      # builds a new dict for each missing key
for r in records:
    usage[r["user"]]["requests"] += 1
    usage[r["user"]]["tokens"] += r["tokens"]
print(dict(sorted(usage.items())))

hooks = {"on_start": lambda: "model loaded", "on_end": lambda: "model released"}   # callbacks
print(hooks["on_start"](), "/", hooks["on_end"]())
```

```output
heaviest request: ada 120
{'ada': {'requests': 2, 'tokens': 180}, 'bob': {'requests': 1, 'tokens': 80}}
model loaded / model released
```

| Use a lambda for | Use `def` instead when |
| --- | --- |
| A short key function such as `key=lambda r: r["score"]` | The body needs more than one simple expression |
| A one-off callback or default factory | The function is reused, or needs a name, a docstring or a test |
| | You are about to write `name = lambda ...` (PEP 8 says to use `def` for that) |
| | You want a readable name in tracebacks and logs |

> [!WARNING]
> A lambda shows up as `<lambda>` in tracebacks, which makes failures harder to locate. PEP 8 (and the linter rule E731) therefore says never to bind a lambda directly to a name: `f = lambda x: 2 * x` should be a `def`. The block below shows the difference.

```python
import traceback

def frame_names(exc):
    return [frame.name for frame in traceback.extract_tb(exc.__traceback__)]

try:
    (lambda x: 1 / x)(0)
except ZeroDivisionError as exc:
    print("lambda:", frame_names(exc))

def inverse(x):
    return 1 / x

try:
    inverse(0)
except ZeroDivisionError as exc:
    print("def:   ", frame_names(exc))
```

```output
lambda: ['<module>', '<lambda>']
def:    ['<module>', 'inverse']
```

> [!TIP]
> If a lambda only fetches an item or an attribute, `operator.itemgetter` or `operator.attrgetter` (last section of this chapter) is clearer and faster. A lambda written inside a loop is subject to late binding ([chapter 5](#5-closures-and-late-binding-intermediate-to-advanced)).

> [!IMPORTANT]
> Interview note (E3): "What is a lambda and when should you use one?" A small anonymous function limited to a single expression, used for short throwaway functions such as sort keys and callbacks. Use `def` for anything named, reused or longer than one expression. Reference: [Lambda expressions](https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions).

### `map` and `filter` are lazy

`map(function, iterable)` calls `function` on every item of an **iterable** (anything you can loop over with `for`: a list, a string, a `range`, a file). `filter(function, iterable)` keeps the items for which `function` returns a true value; passing `None` instead of a function keeps the truthy items, the ones that count as true in an `if`. In Python 3 both return **iterators**: lazy objects that produce one result at a time, only when asked, and that can be consumed just once. (An *iterator* is an object you step through with `next()`; a `for` loop does that for you. Tutorial 08 covers the protocol in depth.)

Analogy: a conveyor belt that moves only when you pull on it, and that is empty once all the items have passed.

```python
words = ["  Alpha ", "beta", "  ", "Gamma"]

cleaned = map(str.strip, words)            # nothing has run yet
print(type(cleaned).__name__)
nonempty = filter(None, cleaned)           # None means: keep the truthy items
print(list(nonempty))
print(list(nonempty))                      # the iterator is exhausted, so the second pass is empty

def noisy_square(x):
    print("computing", x)
    return x * x

lazy = map(noisy_square, [1, 2, 3])
print("nothing computed yet")
print(next(lazy))                          # computes only the first item
print(list(map(pow, [2, 3, 4], [3, 2])))   # two iterables: stops at the shorter one
```

```output
map
['Alpha', 'beta', 'Gamma']
[]
nothing computed yet
computing 1
1
[8, 9]
```

Chained lazily, `map` and `filter` form a small streaming pipeline that never builds an intermediate list:

```python
STOPWORDS = {"the", "a", "of"}

lines = ["The size of a model", "A map of THE data"]

tokens = (token for line in lines for token in line.split())
lowered = map(str.lower, tokens)
content = filter(lambda token: token not in STOPWORDS, lowered)

print(list(content))                       # only now does any work happen
```

```output
['size', 'model', 'map', 'data']
```

> [!WARNING]
> An iterator can be consumed once: a second loop sees nothing, as `nonempty` showed above. Errors and side effects also happen late, when the result is consumed, not where `map` was called, so `map(print, items)` prints nothing until someone iterates over it. Convert with `list(...)` when you need to reuse or index the results.

> [!NOTE]
> With several iterables, `map` silently stops at the shortest one. [3.14+] `map(..., strict=True)` raises `ValueError` instead. On older versions combine `zip(strict=True)` (Python 3.10+) with `itertools.starmap`.

<!-- py: 3.14+ -->
```python
try:
    list(map(pow, [2, 3, 4], [3, 2], strict=True))
except ValueError as exc:
    print("ValueError:", exc)
```

```output
ValueError: map() argument 2 is shorter than argument 1
```

The 3.12-compatible version:

```python
from itertools import starmap

try:
    list(starmap(pow, zip([2, 3, 4], [3, 2], strict=True)))
except ValueError as exc:
    print("ValueError:", exc)
```

```output
ValueError: zip() argument 2 is shorter than argument 1
```

> [!TIP]
> `map(existing_function, items)` reads well (`map(int, parts)`, `map(str.strip, lines)`). When you would need a lambda, a comprehension is usually clearer (see below). Consumers such as `sum(map(...))`, `max(map(...))` and `"".join(map(...))` work lazily without building a list.

> [!IMPORTANT]
> Interview note (M5): in Python 3 `map` and `filter` return lazy, single-use iterators, not lists. Official reference: [`map`](https://docs.python.org/3/builtins/functions.html#map) and [`filter`](https://docs.python.org/3/builtins/functions.html#filter).

### `functools.reduce`

`reduce(function, iterable, initial)` folds a sequence into a single value. It calls `function(accumulator, item)` for each item from left to right and feeds the result back in as the next accumulator. With an initial value, `reduce(f, [a, b, c], init)` computes `f(f(f(init, a), b), c)`.

Analogy: a snowball rolling downhill. It starts as the initial value, and every item it passes sticks to it.

```python
from functools import reduce

steps = []

def add_and_log(total, item):
    steps.append((total, item))
    return total + item

print(reduce(add_and_log, [1, 2, 3, 4]))
print(steps)                                          # the accumulator before each step, and the item

print(reduce(lambda acc, item: acc * item, [1, 2, 3, 4], 1))    # initial value 1 for a product
print(reduce(lambda acc, item: acc + item, [], 0))              # the initial value is the answer for an empty input
try:
    reduce(lambda a, b: a + b, [])
except TypeError as exc:
    print("TypeError:", exc)
```

```output
10
[(1, 2), (3, 3), (6, 4)]
24
0
TypeError: reduce() of empty iterable with no initial value
```

A realistic use is merging layers of configuration, where later layers override earlier ones:

```python
from functools import reduce

defaults = {"lr": 0.1, "epochs": 3, "seed": 0}
file_config = {"epochs": 10}
cli_config = {"lr": 0.01}

layers = [defaults, file_config, cli_config]
merged = reduce(lambda acc, layer: {**acc, **layer}, layers, {})
print(merged)
```

```output
{'lr': 0.01, 'epochs': 10, 'seed': 0}
```

> [!WARNING]
> Without an initial value, `reduce` raises `TypeError` on an empty input, so supply one whenever the input might be empty. A `reduce` with a multi-line lambda quickly becomes unreadable, and `reduce(lambda a, b: a + b, list_of_lists)` is slow because every `+` copies the growing list.

> [!TIP]
> Prefer the specialised tools: `sum`, `math.prod`, `any`, `all`, `max`, `min`, `"".join(...)` and `itertools.chain`. `itertools.accumulate` returns every intermediate result (running totals) instead of only the last. Python 3 moved `reduce` out of the built-ins into `functools`, because an explicit loop is often more readable.

> [!IMPORTANT]
> Interview note (M5): `reduce` folds an iterable into one value with a two-argument function; give an initial value; it lives in `functools`. Reference: [`functools.reduce`](https://docs.python.org/3/library/functools.html#functools.reduce).

### Comprehensions versus `map` and `filter`

A **comprehension** is expression syntax that builds a list, set or dictionary from an iterable, with an optional filter. A **generator expression** has the same syntax in parentheses but produces its items lazily. Comprehensions do the same jobs as `map` and `filter`, read left to right like English, and need no `lambda`.

Analogy: a recipe sentence: "the square of n, for each n in the numbers, where n is even".

```python
numbers = range(10)

with_functions = list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, numbers)))
with_comprehension = [n * n for n in numbers if n % 2 == 0]
print(with_functions == with_comprehension, with_comprehension)

print({n: n * n for n in range(4)})                   # dict comprehension
print(sorted({n % 3 for n in range(10)}))             # set comprehension
print(sum(n * n for n in range(10) if n % 2 == 0))    # generator expression: no list is built
```

```output
True [0, 4, 16, 36, 64]
{0: 0, 1: 1, 2: 4, 3: 9}
[0, 1, 2]
120
```

Comprehensions also let you keep a computed value without calling the function twice, using an assignment expression (`:=`):

```python
import sys

raw = ["3", "x", "5", "", "8"]

def parse(text):
    return int(text) if text.isdigit() else None

parsed = [value for text in raw if (value := parse(text)) is not None]
print(parsed)

squares_list = [n * n for n in range(100_000)]
squares_gen = (n * n for n in range(100_000))
print("generator is far smaller:", sys.getsizeof(squares_list) > 100 * sys.getsizeof(squares_gen))
```

```output
[3, 5, 8]
generator is far smaller: True
```

| Situation | Prefer |
| --- | --- |
| Transform and filter with inline logic | A list comprehension |
| Apply an existing named function to every item | `map(func, items)` |
| You would need a `lambda` | A comprehension |
| One pass over a very large input | A generator expression |
| Several nested loops or conditions | A plain `for` loop |

> [!WARNING]
> The position of `if` changes the meaning. At the end it *filters* items out; before `else` it *chooses a value* and keeps every item. Deeply nested comprehensions are hard to read: past two levels, switch to a loop or a helper function.

```python
xs = [-2, 3, -1, 5]
print([x for x in xs if x > 0])            # filter: drops items
print([x if x > 0 else 0 for x in xs])     # conditional expression: keeps every item
```

```output
[3, 5]
[0, 3, 0, 5]
```

> [!TIP]
> A comprehension is typically faster than `map` with a `lambda`, because it avoids one Python-level call per item. In a quick test on Python 3.12 and 3.15 it took roughly 60% of the time. `map` with a C-implemented function such as `str.upper` is about as fast or slightly faster. Choose for readability first and measure with `timeit` before optimising.

> [!IMPORTANT]
> Interview note (M5): both transform and filter. Comprehensions are the preferred Python style because they avoid lambdas; `map` and `filter` are lazy iterators, list comprehensions are eager. See the [official tutorial on list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions).

### Key functions: `sorted`, `min` and `max`

`sorted(iterable, key=func)` calls `func` once per item and sorts by the results; `min` and `max` accept the same `key`. Python's sort is **stable**: items whose keys are equal keep their original relative order, even with `reverse=True`. For several criteria, return a tuple; negate a number to sort that part in descending order. (Tutorial 01 introduced `sorted` and `list.sort`.)

Analogy: a librarian shelves books by a label computed from each book, such as the author's last name, not by the book itself.

```python
records = [
    {"name": "bob", "score": 0.85},
    {"name": "cy", "score": 0.91},
    {"name": "ada", "score": 0.91},
    {"name": "di", "score": 0.85},
]

by_score = sorted(records, key=lambda r: r["score"], reverse=True)
print([r["name"] for r in by_score])                  # ties keep their original order

ranked = sorted(records, key=lambda r: (-r["score"], r["name"]))    # tie-break by name
print([r["name"] for r in ranked])

best = max(records, key=lambda r: r["score"])
print(best["name"])                                   # with equal maxima, the first one wins
```

```output
['cy', 'ada', 'bob', 'di']
['ada', 'cy', 'bob', 'di']
cy
```

Two everyday patterns: case-insensitive sorting, and putting missing values last.

```python
words = ["banana", "Cherry", "apple"]
print(sorted(words))                                  # uppercase letters sort before lowercase
print(sorted(words, key=str.lower))

scores = [0.9, None, 0.4, None, 0.7]
print(sorted(scores, key=lambda s: (s is None, s)))   # False sorts before True, so None goes last

try:
    sorted(scores)
except TypeError as exc:
    print("TypeError:", exc)
```

```output
['Cherry', 'apple', 'banana']
['apple', 'banana', 'Cherry']
[0.4, 0.7, 0.9, None, None]
TypeError: '<' not supported between instances of 'NoneType' and 'float'
```

> [!WARNING]
> Keys must be comparable with `<`. A `None` among numbers, or comparing two dictionaries, raises `TypeError`, as the last lines above show. The tuple key `(s is None, s)` avoids it: tuples are compared element by element and the comparison stops at the first position that differs, so `False` versus `True` settles every number-versus-`None` pair and a number is never compared with `None`.

> [!TIP]
> `key` runs once per item, so it is the efficient way to sort by a computed value (the "decorate, sort, undecorate" pattern is built in). For the top k items of a large collection, `heapq.nlargest(k, items, key=...)` avoids sorting everything. See the [Sorting Techniques guide](https://docs.python.org/3/howto/sorting.html#key-functions).

> [!IMPORTANT]
> Interview note (M5 follow-up): `sorted` returns a new list and `list.sort` sorts in place; both are stable and accept `key` and `reverse`. Python 3 has no `cmp` argument; `functools.cmp_to_key` adapts an old comparison function.

### `operator` and `itertools`: replacing small lambdas

The `operator` module provides function versions of Python's operators and lookups: `itemgetter` (`x[k]`), `attrgetter` (`x.name`), `methodcaller` (`x.method()`), and `add`, `mul` and friends. They are implemented in C, so they are fast, and their names say what they do. The `itertools` module provides lazy building blocks such as `accumulate`, `starmap` and `chain.from_iterable`.

Analogy: ready-made stamps. Instead of writing the same one-line note by hand every time (a lambda), you press the stamp.

```python
from itertools import accumulate, chain, starmap
from operator import attrgetter, itemgetter, methodcaller, mul

rows = [("spam", 3), ("ham", 1), ("eggs", 5)]
print(sorted(rows, key=itemgetter(1)))                # same as key=lambda row: row[1]
print(itemgetter(1, 0)(("a", "b", "c")))              # several positions: returns a tuple

class Doc:
    def __init__(self, doc_id, score):
        self.doc_id, self.score = doc_id, score

docs = [Doc("a", 0.2), Doc("b", 0.9)]
print([d.doc_id for d in sorted(docs, key=attrgetter("score"), reverse=True)])
print(list(map(methodcaller("upper"), ["x", "y"])))

print(list(accumulate([1, 2, 3, 4])))                 # running totals
print(list(accumulate([1, 2, 3, 4], mul)))            # running products
print(list(starmap(pow, [(2, 3), (3, 2)])))           # unpack each tuple into arguments
print(list(chain.from_iterable([[1, 2], [3], []])))   # flatten one level
```

```output
[('ham', 1), ('spam', 3), ('eggs', 5)]
('b', 'a')
['b', 'a']
['X', 'Y']
[1, 3, 6, 10]
[1, 2, 6, 24]
[8, 9]
[1, 2, 3]
```

`itertools.groupby` combined with `itemgetter` summarises records by key, with one rule that trips beginners:

```python
from itertools import groupby
from operator import itemgetter

events = [("spam", 3), ("ham", 1), ("spam", 2), ("ham", 4), ("eggs", 5)]

unsorted = [(key, [v for _, v in group]) for key, group in groupby(events, key=itemgetter(0))]
print(unsorted)                            # groupby merges only NEIGHBOURS that share a key

ordered = sorted(events, key=itemgetter(0))
totals = {key: sum(v for _, v in group) for key, group in groupby(ordered, key=itemgetter(0))}
print(totals)
```

```output
[('spam', [3]), ('ham', [1]), ('spam', [2]), ('ham', [4]), ('eggs', [5])]
{'eggs': 5, 'ham': 5, 'spam': 5}
```

> [!WARNING]
> `groupby` only groups *adjacent* items, so sort by the same key first, as the second half of the example does. Each group is a lazy iterator that becomes invalid once you advance to the next group, so consume it immediately.

> [!TIP]
> Use `itemgetter` and `attrgetter` whenever they say exactly what the key is; keep a lambda for logic that no stamp covers. The sorting guide lists more patterns in [Operator Module Functions and Partial Function Evaluation](https://docs.python.org/3/howto/sorting.html#operator-module-functions-and-partial-function-evaluation).

> [!IMPORTANT]
> Interview note (E3, M5): "How would you avoid this lambda?" `operator.itemgetter(1)` instead of `lambda r: r[1]`, `attrgetter("score")` instead of `lambda d: d.score`, and `str.lower` instead of `lambda s: s.lower()`.

## 7. Functions as first-class objects (Intermediate)

In Python a function is an object, like a number or a string. [Chapter 1](#functions-are-objects-created-at-runtime) showed that `def` creates a function object when it runs. This chapter shows what that allows: passing functions around, storing them in dictionaries, reading their attributes, building objects that can be called like functions, and combining small functions into bigger ones.

### Assigning, passing and returning functions

An object is **first-class** when you can treat it like any other value: store it in a variable, pass it as an argument, return it from a function, and keep it in a list or dictionary. In Python this is true for every function, lambda and method. A function that takes a function as an argument or returns one is called a **higher-order function**.

Analogy: a recipe card is an object in its own right. You can photocopy it, hand it to a colleague, or file it in a binder, not only cook from it.

```python
def shout(text):
    return text.upper() + "!"

loud = shout                               # a second name for the same function object
print(loud is shout, loud("hi"))

def apply_twice(func, value):              # takes a function
    return func(func(value))

print(apply_twice(shout, "a"))

def make_adder(n):                         # returns a function
    return lambda x: x + n

print(make_adder(5)(10))

steps = [str.strip, str.lower, shout]      # functions stored in a list
text = "  Hello "
for step in steps:
    text = step(text)
print(text)
```

```output
True HI!
A!!
15
HELLO!
```

An evaluation harness is a realistic higher-order function: the metric is a parameter, so one function serves every metric.

```python
def accuracy(predictions, labels):
    hits = sum(p == y for p, y in zip(predictions, labels))
    return hits / len(labels)

def mean_absolute_error(predictions, labels):
    return sum(abs(p - y) for p, y in zip(predictions, labels)) / len(labels)

def evaluate(model, inputs, labels, metric):
    predictions = [model(x) for x in inputs]
    return metric(predictions, labels)

def threshold_model(x):
    return 1 if x >= 0.5 else 0

inputs = [0.1, 0.4, 0.6, 0.9]
labels = [0, 1, 1, 1]
for metric in (accuracy, mean_absolute_error):
    print(metric.__name__, evaluate(threshold_model, inputs, labels, metric))
```

```output
accuracy 0.75
mean_absolute_error 0.25
```

> [!WARNING]
> The most common mistake is one pair of parentheses too many. `shout` is the function; `shout()` *calls* it and passes the result on, so `apply_twice(shout(), "a")` fails with `TypeError: shout() missing 1 required positional argument: 'text'`. Assigning a function to another name copies nothing: both names refer to one function object, and `del loud` removes only a name.

> [!TIP]
> Passing a function instead of a flag or a string makes code open to extension without edits: `evaluate(model, inputs, labels, metric=f1)` works as soon as an `f1` function exists. Choosing behaviour by passing in a function like this is known as the strategy pattern.

> [!IMPORTANT]
> Interview note (H4): "Are functions first-class objects? What can you do with that?" Yes: assign them to names, pass them to and return them from functions, store them in lists and dictionaries, give them attributes, and create them at run time. `sorted(key=...)`, callbacks and decorators all rely on it.

### Dispatch tables: dictionaries of functions

A **dispatch table** is a dictionary that maps a key (a command name, an event type) to the function that handles it. It replaces a long `if / elif` chain: you look the handler up instead of testing every case.

Analogy: a phone directory. You look up the name and dial, instead of reading a list of instructions line by line.

```python
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

OPERATIONS = {"add": add, "sub": sub, "mul": lambda a, b: a * b}

def calculate(op, a, b):
    try:
        func = OPERATIONS[op]
    except KeyError:
        raise ValueError(f"unknown operation: {op!r}") from None
    return func(a, b)

print(calculate("add", 2, 3), calculate("mul", 4, 5))
try:
    calculate("pow", 2, 3)
except ValueError as exc:
    print("ValueError:", exc)
```

```output
5 20
ValueError: unknown operation: 'pow'
```

The same idea routes chat commands. Every handler takes the same arguments, so adding a command means adding one function and one dictionary entry:

```python
def cmd_help(state, args):
    return "commands: " + ", ".join(sorted(COMMANDS))

def cmd_reset(state, args):
    state["messages"].clear()
    return "conversation cleared"

def cmd_model(state, args):
    state["model"] = args[0]
    return f"model set to {args[0]}"

COMMANDS = {"help": cmd_help, "reset": cmd_reset, "model": cmd_model}

def handle(state, line):
    name, *args = line.split()
    handler = COMMANDS.get(name)
    if handler is None:
        return f"unknown command: {name}"
    return handler(state, args)

state = {"model": "small", "messages": ["hi", "hello"]}
for line in ["help", "model large", "reset", "dance"]:
    print(handle(state, line))
print(state)
```

```output
commands: help, model, reset
model set to large
conversation cleared
unknown command: dance
{'model': 'large', 'messages': []}
```

> [!CAUTION]
> Never use `getattr`, `globals()` or `eval` to turn a name from outside your program (a request, a chat message, a model's tool call) into code to run. That lets the outside choose any function or method, including private ones. The harmless demo below only prints a message, but it reaches a method the author never meant to expose. A dictionary of allowed functions exposes exactly what you list.

```python
class Handlers:
    def hello(self):
        return "hello"

    def _reset_database(self):
        return "database reset (simulated)"

handlers = Handlers()
user_input = "_reset_database"             # imagine this arrived from a request

print(getattr(handlers, user_input)())     # unsafe: reaches a private method
allowed = {"hello": handlers.hello}
print(allowed.get(user_input))             # safe: only the listed names exist
```

```output
database reset (simulated)
None
```

> [!WARNING]
> Every handler in a table must accept the same arguments, a missing key raises `KeyError` unless you use `.get` or catch it, and a lambda in the table appears as `<lambda>` in tracebacks. Typos in keys are silent until the key is used.

> [!TIP]
> Test that the table is healthy (`all(callable(f) for f in COMMANDS.values())`) and use `COMMANDS.get(name, default_handler)` for a fallback. Decorators (tutorial 08) can fill the table automatically at definition time. The official FAQ recommends this pattern in [How do I use strings to call functions/methods?](https://docs.python.org/3/faq/programming.html#how-do-i-use-strings-to-call-functions-methods)

> [!IMPORTANT]
> Interview note (H4): "How would you replace a long if/elif chain?" With a dictionary that maps keys to functions. Mention the default handler and why you do not dispatch on untrusted names with `getattr`.

### Function attributes: `__name__`, `__doc__`, `__defaults__`, `__code__` and your own

Every function object carries attributes that describe it. Tools such as debuggers, loggers, documentation generators and pickle read them. You can also attach your own.

Analogy: a labelled tool. It has a nameplate (`__name__`), an instruction card (`__doc__`), factory settings (`__defaults__`) and a blueprint of how it works inside (`__code__`).

```python
def greet(name: str, punctuation: str = "!") -> str:
    """Return a greeting."""
    message = f"Hello, {name}{punctuation}"
    return message

print(greet.__name__, greet.__qualname__, greet.__module__)
print(repr(greet.__doc__))
print(greet.__defaults__, list(greet.__annotations__))
code = greet.__code__
print(code.co_name, code.co_argcount, code.co_varnames)
print(type(greet).__name__, type(len).__name__)

class K:
    def method(self):
        pass

print(K.method.__qualname__, K().method.__name__)
```

```output
greet greet __main__
'Return a greeting.'
('!',) ['name', 'punctuation', 'return']
greet 2 ('name', 'punctuation', 'message')
function builtin_function_or_method
K.method method
```

| Attribute | Meaning |
| --- | --- |
| `__name__` | The name given in `def` (`<lambda>` for lambdas) |
| `__qualname__` | The dotted path, including enclosing functions and classes (`outer.<locals>.inner`, `K.method`) |
| `__module__` | The module where the function was defined (`__main__` for a script) |
| `__doc__` | The docstring, or `None` |
| `__defaults__`, `__kwdefaults__` | Defaults of positional and keyword-only parameters ([chapter 3](#inspecting-defaults-with-__defaults__)) |
| `__annotations__` | The type annotations ([chapter 10](#10-type-hints-for-functions-intermediate)) |
| `__code__` | The compiled code object: `co_varnames` (local names), `co_argcount`, `co_freevars` |
| `__closure__` | The cells of captured variables ([chapter 5](#5-closures-and-late-binding-intermediate-to-advanced)) |
| `__dict__` | Your own attributes |

Because a function is an ordinary object, you can store extra information on it. A tool registry can mark which functions it may expose, without any naming convention:

```python
def summarize(text):
    """Return the first sentence."""
    return text.split(".")[0] + "."

def shout(text):
    return text.upper()

summarize.is_tool = True                   # your own attributes live in summarize.__dict__
summarize.tags = ["text", "nlp"]

namespace = {"summarize": summarize, "shout": shout}
tools = {name: fn for name, fn in namespace.items() if getattr(fn, "is_tool", False)}
print(sorted(tools))
print(tools["summarize"].tags, tools["summarize"].__doc__)

def wrap(func):                            # a wrapper is a NEW function object
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

wrapped = wrap(summarize)
print(wrapped.__name__, hasattr(wrapped, "is_tool"))
```

```output
['summarize']
['text', 'nlp'] Return the first sentence.
wrapper False
```

> [!WARNING]
> Attributes and metadata are easy to lose, as the last line of the output shows. A wrapper function that a decorator creates is a different object, so it has its own `__name__`, `__doc__` and attributes. Unless the wrapper copies them (that is what `functools.wraps` does, see [chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)), the tagged function disappears from the tool list. Attributes are also shared state: two threads that update a counter stored on a function (such as `fetch.calls += 1`) can overwrite each other.

> [!TIP]
> Use `__qualname__` and `__module__` in log messages: together they identify a function unambiguously. Prefer a registry (a dictionary or a decorator that fills one) over scanning for attributes when you control the code.

> [!IMPORTANT]
> Interview note (H4): functions have attributes (`__name__`, `__doc__`, `__defaults__`, `__code__`, `__closure__`) and accept new ones, because they are objects. Official reference: [User-defined functions](https://docs.python.org/3/reference/datamodel.html#user-defined-functions).

### Callable objects: `__call__` and `callable()`

Something is **callable** if you can put parentheses after it. Functions, lambdas, built-ins, bound methods, classes and `functools.partial` objects are callable. So is any instance whose class defines a `__call__` method. The built-in `callable(obj)` tells you whether a call is possible.

Analogy: a vending machine with memory. A plain function is a button that always does the same thing; a callable object is a machine whose behaviour depends on what is inside it.

```python
from functools import partial

class Scaler:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, x):                 # makes instances callable
        return x * self.factor

double = Scaler(2)
print(double(21), list(map(double, [1, 2, 3])))

things = {"function": len, "lambda": lambda: 0, "class": int,
          "partial": partial(int, base=2), "instance": double, "number": 42, "string": "abc"}
print({name: callable(obj) for name, obj in things.items()})
```

```output
42 [2, 4, 6]
{'function': True, 'lambda': True, 'class': True, 'partial': True, 'instance': True, 'number': False, 'string': False}
```

A callable object is the natural shape for anything that holds parameters yet must plug into code that expects a function. A feature scaler works with `map`, `sorted(key=...)` and callbacks:

```python
class Standardizer:
    """Rescale numbers to zero mean and unit variance."""

    def __init__(self, values):
        self.mean = sum(values) / len(values)
        variance = sum((v - self.mean) ** 2 for v in values) / len(values)
        self.std = variance ** 0.5

    def __call__(self, value):
        return (value - self.mean) / self.std

standardize = Standardizer([2.0, 4.0, 6.0, 8.0])
print(round(standardize(5.0), 3))
print([round(v, 2) for v in map(standardize, [2.0, 8.0])])
```

```output
0.0
[-1.34, 1.34]
```

> [!WARNING]
> `callable(x)` only says that a call is possible; the call can still fail. Methods are first-class too: `obj.method` is a **bound method** that remembers its instance, so storing it (in a callback list, in a cache) keeps `obj` alive. The block below shows what a bound method holds.

```python
class Greeter:
    def __init__(self, greeting):
        self.greeting = greeting

    def greet(self, name):
        return f"{self.greeting}, {name}"

greeter = Greeter("Hi")
bound = greeter.greet                      # a bound method: the function plus the instance
print(bound("Ada"))
print(bound.__self__ is greeter, bound.__func__ is Greeter.greet)
print(Greeter.greet(greeter, "Bob"))       # the same call written out: self is just the first argument
```

```output
Hi, Ada
True True
Hi, Bob
```

> [!TIP]
> Use a callable class when a function needs configuration or learned parameters (a scaler, a tokenizer, a model) but still has to plug into `map`, `sorted(key=...)` or a callback slot. The model-as-callable pattern (`model(x)`) is common in machine-learning libraries.

> [!IMPORTANT]
> Interview note (H4): "What does `callable()` do, and how do you make an instance callable?" It reports whether an object can be called; define `__call__` on the class. Reference: [`callable`](https://docs.python.org/3/builtins/functions.html#callable).

### Function composition

**Composition** builds a new function from two others: `compose(f, g)(x)` equals `f(g(x))`, so `g` runs first, as in mathematical notation. Analogy: an assembly line where the output of one station feeds the next.

A two-function `compose` is a closure ([chapter 5](#5-closures-and-late-binding-intermediate-to-advanced)). `functools.reduce` generalises it to any number of functions:

```python
from functools import reduce

def compose(f, g):
    def composed(x):
        return f(g(x))                     # g runs first
    return composed

def identity(x):
    return x

def compose_all(*funcs):
    return reduce(compose, funcs, identity)    # compose_all(f, g, h)(x) == f(g(h(x)))

def inc(x):
    return x + 1

def double(x):
    return x * 2

def square(x):
    return x * x

print(compose(lambda x: x + 1, lambda x: x * 2)(5))        # (5 * 2) + 1
print(compose_all(inc, double, square)(3))                 # inc(double(square(3)))
print(compose_all()(3))                                    # no functions: the identity
print(compose_all(*reversed([inc, double, square]))(3))    # reversed arguments: left-to-right order
```

```output
11
19
3
64
```

Many people find left-to-right order more natural for data cleaning, so libraries often offer a `pipe`. Here it turns a title into a URL slug:

```python
from functools import reduce

def pipe(*funcs):
    """pipe(f, g, h)(x) == h(g(f(x))): the functions run left to right."""
    def run(value):
        return reduce(lambda acc, func: func(acc), funcs, value)
    return run

def collapse_spaces(text):
    return " ".join(text.split())

def to_slug(text):
    return text.replace(" ", "-")

make_slug = pipe(str.strip, str.lower, collapse_spaces, to_slug)
print(make_slug("  Hello   Big WORLD "))
```

```output
hello-big-world
```

> [!WARNING]
> Order is the classic mistake: `compose(f, g)` runs `g` first, `pipe(f, g)` runs `f` first. Name them clearly and document the order. Every function except the first must accept exactly what the previous one returns, and in a traceback the composed function shows up as `composed` or `run`, so keep each step small and test it on its own.

> [!TIP]
> To adapt a function that needs extra arguments, fix them first with `functools.partial` or a lambda so that every step takes one value. [Chapter 12](#12-ai-engineers-lens) builds a full feature pipeline this way.

> [!IMPORTANT]
> Interview note (H4, README problem 4): `compose(f, g)(x) == f(g(x))`. Show the two-function closure first, then the `reduce` generalisation with the identity function as the starting value.

### Currying and partial application: a preview

**Partial application** fixes some arguments of a function now and supplies the rest later. **Currying** rewrites a function of several arguments as a chain of one-argument functions: `f(a, b, c)` becomes `f(a)(b)(c)`. Python does not curry automatically. You can curry by hand with nested functions, and `functools.partial` does partial application for you.

Analogy: pre-filling a form. Partial application writes some fields in advance; you hand over the form for the rest to be completed later.

```python
from functools import partial

def add(a, b, c):
    return a + b + c

def curried_add(a):
    def with_b(b):
        def with_c(c):
            return a + b + c
        return with_c
    return with_b

print(curried_add(1)(2)(3))

add_ten = partial(add, 10)                 # fix the first argument now
print(add_ten(1, 2))
```

```output
6
13
```

Partial application is the clean way to fix the hyperparameters (settings you choose before running a model, such as the temperature) of a model call:

```python
from functools import partial

def generate(prompt, temperature=1.0, max_tokens=50):
    return f"[T={temperature}, max={max_tokens}] {prompt}"

greedy = partial(generate, temperature=0.0)
short = partial(generate, max_tokens=10)
print(greedy("Say hi"))
print(short("Say hi", temperature=0.5))    # a call can still override a fixed keyword
print(greedy.func.__name__, greedy.keywords)
```

```output
[T=0.0, max=50] Say hi
[T=0.5, max=10] Say hi
generate {'temperature': 0.0}
```

> [!WARNING]
> `partial(f, 10)` fixes the first positional parameter. To fix a later one, pass it by keyword (`partial(pow, exp=2)` squares). Fixing a parameter in the middle by position is only possible with the `Placeholder` feature that Python 3.14 added to `partial` ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced) shows a 3.12-compatible alternative).

> [!IMPORTANT]
> Interview note (H3, H4): partial application fixes arguments in advance; currying turns `f(a, b)` into `f(a)(b)`. `functools.partial` is the standard-library tool for the former.

### Introspecting functions with `inspect`

The `inspect` module reads the structure of functions at run time: their parameters, defaults, docstring and source code. Frameworks rely on it to generate command-line interfaces, validate calls and describe functions to language models ([chapter 12](#12-ai-engineers-lens)). [Chapter 2](#inspecting-a-signature-with-inspectsignature) showed how to print a signature; here you read it as data.

Analogy: reading the control panel of a machine to learn which dials it has, without turning any of them.

```python
import inspect

def train(model, data, /, lr=0.1, *, epochs=3, **options):
    """Fit a model."""
    return model

signature = inspect.signature(train)
print(signature)
for name, param in signature.parameters.items():
    has_default = param.default is not inspect.Parameter.empty
    print(f"{name:8} {param.kind.name:22} default={param.default if has_default else '-'}")
```

```output
(model, data, /, lr=0.1, *, epochs=3, **options)
model    POSITIONAL_ONLY        default=-
data     POSITIONAL_ONLY        default=-
lr       POSITIONAL_OR_KEYWORD  default=0.1
epochs   KEYWORD_ONLY           default=3
options  VAR_KEYWORD            default=-
```

`Signature.bind` checks a call against a signature without making it. That is how a dispatcher can reject a bad request with a clear message before running any code:

```python
import inspect

def call_with_validation(func, *args, **kwargs):
    signature = inspect.signature(func)
    try:
        bound = signature.bind(*args, **kwargs)
    except TypeError as exc:
        return f"rejected: {exc}"
    bound.apply_defaults()                 # fill in the defaults the caller left out
    return f"accepted: {dict(bound.arguments)}"

def score(text, *, threshold=0.5):
    return len(text) * threshold

print(call_with_validation(score, "hello"))
print(call_with_validation(score, "hello", threshold=0.9))
print(call_with_validation(score))
print(call_with_validation(score, "hello", 0.9))
```

```output
accepted: {'text': 'hello', 'threshold': 0.5}
accepted: {'text': 'hello', 'threshold': 0.9}
rejected: missing a required argument: 'text'
rejected: too many positional arguments
```

| Function | What it gives you |
| --- | --- |
| `inspect.signature(f)` | A `Signature` with `.parameters` and `.return_annotation` |
| `inspect.getdoc(f)` | The cleaned-up docstring |
| `inspect.getsource(f)` | The source text (needs a source file) |
| `inspect.isfunction`, `ismethod`, `isbuiltin`, `isclass` | Which kind of object you have |
| `inspect.iscoroutinefunction`, `isgeneratorfunction` | Whether the function is `async def` or a generator |

> [!WARNING]
> Introspection has limits. `inspect.getsource` works only when Python can find the source file, so it raises `TypeError` for built-ins such as `len` and `OSError` for code created with `exec`. Some built-ins have no usable signature. The calls are also slow compared with a normal call, so do them once at start-up, not on every request.

> [!TIP]
> Keep introspection at the edges of the system (registries, command-line parsers, tool descriptions) and cache the result. The core logic should never depend on how a function is declared.

> [!IMPORTANT]
> Interview note (H4): functions can be inspected at run time with `inspect.signature`, `inspect.getsource` and `__code__`. Reference: [`inspect.signature`](https://docs.python.org/3/library/inspect.html#inspect.signature).

## 8. functools: partial, lru_cache, cache and cached_property (Intermediate to Advanced)

A *higher-order function* is a function that takes other functions as arguments or returns a function (you met the idea in [chapter 7](#7-functions-as-first-class-objects-intermediate)). The standard-library module `functools` collects the most useful ones. This chapter covers the tools you will use every week and points to the rest.

| Tool | What it gives you | Reach for it when |
| --- | --- | --- |
| `partial` | a new function with some arguments already filled in | a callback must accept fewer arguments than your function has |
| `lru_cache`, `cache` | a memo table that remembers results | a pure function is slow and is called again with the same arguments |
| `cached_property` | an attribute computed once per object | a derived value is expensive and the object does not change |
| `singledispatch` | one function name, one implementation per argument type | you have a long `if isinstance(...)` chain |
| `wraps` | copies a function's name and docstring onto its wrapper | you write decorators |
| `reduce`, `cmp_to_key`, `total_ordering` | folding, old-style comparison functions, ordering from one method | see the last section of this chapter |

### `partial`: pre-filling arguments

A *partial object* is a function with some of its arguments already filled in. Think of a pre-addressed envelope: the address is written once, and every time you send a letter you only supply the letter. The technique is called *partial application*.

`functools.partial(func, /, *args, **keywords)` returns a callable. When you call it, Python calls `func` with the stored positional arguments first and your new ones after them, and it merges the keyword arguments (your new keywords win):

```python
import inspect
from functools import partial


def power(base, exponent):
    return base ** exponent


square = partial(power, exponent=2)   # exponent is fixed, base is still open
print(square(5))
print(square(5, exponent=3))          # a keyword argument can be overridden at call time
print(square.func is power, square.args, square.keywords)
print(inspect.signature(square))      # the pre-filled keyword became keyword-only with a default
```

```output
25
125
True () {'exponent': 2}
(base, *, exponent=2)
```

Three read-only attributes describe what is stored: `func` (the wrapped function), `args` (positional arguments filled from the left) and `keywords`. Pre-filling a keyword argument also changes the signature: the parameter becomes keyword-only with the stored value as its default (see [keyword-only parameters](#keyword-only-parameters)).

Many APIs call your function with a fixed number of arguments: `map`, `sorted(key=...)`, `threading.Thread(target=...)`, `ThreadPoolExecutor.map`, event callbacks. `partial` adapts a function that needs extra settings to that shape without writing a wrapper function:

```python
from functools import partial


def call_model(prompt, *, temperature=1.0, max_tokens=256, stop=None):
    """Pretend LLM client: describes the request it would send."""
    return f"{prompt!r} temperature={temperature} max_tokens={max_tokens} stop={stop}"


precise = partial(call_model, temperature=0.0)    # deterministic answers
short_precise = partial(precise, max_tokens=16)   # a partial of a partial

for line in map(short_precise, ["Summarize A", "Summarize B"]):   # map() needs a one-argument callable
    print(line)
print(short_precise.func is call_model, short_precise.keywords)
```

```output
'Summarize A' temperature=0.0 max_tokens=16 stop=None
'Summarize B' temperature=0.0 max_tokens=16 stop=None
True {'temperature': 0.0, 'max_tokens': 16}
```

A partial of a partial is flattened into one partial object that stores the merged settings, so stacking them costs nothing extra.

A partial object has no `__name__`, so logging code and decorators that read `func.__name__` fail on it. `functools.update_wrapper` copies the metadata over:

```python
from functools import partial, update_wrapper


def power(base, exponent):
    """Raise base to the given exponent."""
    return base ** exponent


square = partial(power, exponent=2)
print(hasattr(square, "__name__"))
update_wrapper(square, power)          # copies __name__, __doc__ and more, and sets __wrapped__
print(square.__name__, "-", square.__doc__)
```

```output
False
power - Raise base to the given exponent.
```

> [!WARNING]
> The stored arguments are evaluated when the partial is created, not when it is called, and you can only pre-fill positional arguments from the left (the next sections show how to work around that). A partial object also has no `__name__` or useful `__doc__` unless you copy them with `update_wrapper`.

> [!TIP]
> Prefer `partial` to a `lambda` when you only fix arguments: the intent is obvious, the result can be inspected through `.func`, `.args` and `.keywords`, and a partial of an importable top-level function can be pickled (a lambda cannot), which matters for `multiprocessing` (tutorial 09). The loop-variable trap that `partial` also solves is explained in [chapter 5](#5-closures-and-late-binding-intermediate-to-advanced).

#### Partial objects inside classes

Until Python 3.12 a partial stored as a class attribute was never bound to the instance, unlike a normal function. Python 3.13 added a `FutureWarning` for this case and **[3.14+]** `partial` became a method descriptor: it now receives the instance as its first extra argument, like a method. Wrap the partial in `staticmethod` to keep the old behaviour on every version:

```python
from functools import partial


def greet(greeting, who):
    return f"{greeting}, {who}"


class Bot:
    hello = partial(greet, "Hello")                       # behaviour depends on the Python version
    hello_static = staticmethod(partial(greet, "Hello"))  # the same on every version


bot = Bot()
print(bot.hello_static("Ada"))
try:
    print(bot.hello("Ada"))
except TypeError as exc:
    print("TypeError:", exc)
```

<!-- py: <3.14 -->
```output
Hello, Ada
Hello, Ada
```

<!-- py: 3.14+ -->
```output
Hello, Ada
TypeError: greet() takes 2 positional arguments but 3 were given
```

#### Filling a later argument: `Placeholder` [3.14+]

`partial` can only fill arguments from the left. **[3.14+]** `functools.Placeholder` marks positions you want to leave open, so you can fill a later argument and supply the earlier ones at call time. Every placeholder must be filled when you call, a placeholder cannot be the last stored argument and it cannot be a keyword value:

<!-- py: 3.14+ -->
```python
from functools import Placeholder, partial


def power(base, exponent):
    return base ** exponent


cube = partial(power, Placeholder, 3)        # base is open, exponent is fixed to 3
print(cube(2), cube(4))
for build in (lambda: partial(power, 2, Placeholder), lambda: cube()):
    try:
        build()
    except TypeError as exc:
        print("TypeError:", exc)
```

```output
8 64
TypeError: trailing Placeholders are not allowed
TypeError: missing positional arguments in 'partial' call; expected at least 1, got 0
```

The wording of those messages can differ between versions. On Python 3.12 and 3.13 use a keyword argument when the parameter can be passed by keyword, and a small `lambda` (or a nested `def`) when it cannot, for example for positional-only parameters of built-in methods:

```python
from functools import partial


def power(base, exponent):
    return base ** exponent


cube = partial(power, exponent=3)              # works because exponent can be passed by keyword
print(cube(2), cube(4))

try:
    partial(str.replace, old="-", new="")("a-b-c")   # str.replace takes positional-only parameters
except TypeError:
    print("TypeError: positional-only parameters cannot be pre-filled by keyword")
print((lambda text: text.replace("-", ""))("a-b-c"))  # a lambda works for any function
```

```output
8 64
TypeError: positional-only parameters cannot be pre-filled by keyword
abc
```

> [!IMPORTANT]
> Interview (H3): `partial(f, *a, **k)` returns a new callable that calls `f` with the stored arguments plus the new ones; keyword arguments can be overridden at call time. It is partial application (fix some arguments now), not currying (turning `f(a, b, c)` into `f(a)(b)(c)`). Python has no built-in `curry`.

### `lru_cache` and `cache`: remembering results

*Memoization* means remembering the result of a call so that the same call later returns the stored answer instead of recomputing it. Picture a notebook next to a calculator: before calculating, you look the question up in the notebook. `functools.lru_cache` adds such a notebook to a function. *LRU* stands for *least recently used*: when the notebook is full, the entry you have not looked at for the longest time is erased first.

```python
from functools import lru_cache


@lru_cache(maxsize=2)
def square(n):
    print("computing", n)
    return n * n


for n in (1, 2, 1, 3, 2):
    square(n)
print(square.cache_info())
```

```output
computing 1
computing 2
computing 3
computing 2
CacheInfo(hits=1, misses=4, maxsize=2, currsize=2)
```

Call by call: `1` miss, `2` miss, `1` hit (now `1` is the most recently used), `3` miss (the table is full, so `2`, the least recently used, is erased), `2` miss again because it was erased. A *hit* means the stored answer was returned; a *miss* means the function body ran.

| Name | Meaning |
| --- | --- |
| `maxsize` | maximum number of stored results (default 128); `None` means unbounded |
| `typed` | `True` stores `f(3)` and `f(3.0)` separately |
| `f.cache_info()` | named tuple `CacheInfo(hits, misses, maxsize, currsize)` |
| `f.cache_clear()` | empties the cache |
| `f.cache_parameters()` | a dict with the `maxsize` and `typed` values |
| `f.__wrapped__` | the original function, to bypass or re-wrap the cache |

`functools.cache` is `lru_cache(maxsize=None)`: it never evicts, so it is a little smaller and faster, but it grows without bound. Both decorators work without parentheses (`@lru_cache` means `maxsize=128`).

A realistic use is a slow, pure helper that is called with the same inputs again and again. Here the same system prompt is counted for every request:

```python
import re
from functools import lru_cache

calls = 0
SYSTEM_PROMPT = "You are a helpful assistant. Answer briefly."


@lru_cache(maxsize=1024)
def count_tokens(text):
    """Pretend tokenizer: counts words and punctuation marks."""
    global calls
    calls += 1
    return len(re.findall(r"\w+|[^\w\s]", text))


total = 0
for user_text in ["What is 2+2?", "Name a color.", "What is 2+2?"]:
    total += count_tokens(SYSTEM_PROMPT) + count_tokens(user_text)
print(total, "tokens;", calls, "real tokenizer calls")
print(count_tokens.cache_info())
```

```output
43 tokens; 3 real tokenizer calls
CacheInfo(hits=3, misses=3, maxsize=1024, currsize=3)
```

The cache key is built from the arguments, so they must be *hashable*: `hash()` must accept them, which means they have a fixed fingerprint that never changes while the object lives. Numbers, strings, tuples of hashable items and frozen dataclasses qualify; lists, dicts and sets do not. Different ways of writing the same call also count as different keys, and the cached result is shared by every caller:

```python
from functools import cache


@cache
def total(numbers):
    return sum(numbers)


try:
    total([1, 2, 3])
except TypeError as exc:
    print("TypeError:", exc)
print(total((1, 2, 3)))


@cache
def scaled(x, factor=1):
    return x * factor


scaled(2, factor=3)
scaled(2, 3)
scaled(factor=3, x=2)
print(scaled.cache_info())


@cache
def stop_words():
    return ["the", "a"]


stop_words().append("oops")        # changes the cached list itself
print(stop_words())
```

```output
TypeError: unhashable type: 'list'
6
CacheInfo(hits=0, misses=3, maxsize=None, currsize=3)
['the', 'a', 'oops']
```

> [!WARNING]
> Arguments must be hashable (a list raises `TypeError`). `f(2, factor=3)`, `f(2, 3)` and `f(factor=3, x=2)` are three cache entries, not one. The returned object is the stored object: if it is mutable, one caller can corrupt the answer for everyone. Do not cache functions with side effects, impure functions such as `time.time()` or `random.random()`, generators or `async` functions.

> [!TIP]
> Return immutable values (numbers, strings, tuples, frozen dataclasses) from cached functions. Watch `cache_info()` to see the hit rate, size `maxsize` from your memory budget, and use unbounded `@cache` only when the set of distinct arguments is naturally small. For open-ended inputs such as user prompts use `lru_cache(maxsize=N)`.

> [!IMPORTANT]
> Interview (H3): `lru_cache` is a decorator that memoizes a function with a dictionary keyed by the arguments plus recency bookkeeping that evicts the least recently used entry. Know its limits: hashable arguments only, pure functions only, and memory growth. It is implemented in C in CPython.

### Memoized Fibonacci

The classic demonstration (README problem 1). The Fibonacci numbers are defined by `fib(0) = 0`, `fib(1) = 1` and `fib(n) = fib(n - 1) + fib(n - 2)`. A direct translation recomputes the same values again and again: the call tree doubles at almost every level, so the number of calls grows exponentially (about 1.6 times per step). Memoization stores each `fib(k)` the first time, so every value is computed once:

```python
from functools import cache

naive_calls = 0


def fib_naive(n):
    global naive_calls
    naive_calls += 1
    return n if n < 2 else fib_naive(n - 1) + fib_naive(n - 2)


def fib_dict(n, memo=None):
    memo = {} if memo is None else memo        # the None sentinel from chapter 3
    if n not in memo:
        memo[n] = n if n < 2 else fib_dict(n - 1, memo) + fib_dict(n - 2, memo)
    return memo[n]


@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib_naive(25), naive_calls)
print(fib_dict(50), fib(50))
print(fib.cache_info())
```

```output
75025 242785
12586269025 12586269025
CacheInfo(hits=48, misses=51, maxsize=None, currsize=51)
```

`fib_naive(25)` made 242,785 calls for one answer, while `fib(50)` needed 51 real computations (one per value from 0 to 50) and 48 cache hits. The hand-written `fib_dict` shows what the decorator does for you. Without the cache, `n = 50` would need more than 40 billion calls.

A cache that is too small can silently bring the exponential cost back, because an entry is erased before the recursion needs it again:

```python
from functools import lru_cache

for size in (2, 3, None):
    calls = 0

    @lru_cache(maxsize=size)
    def fib(n):
        global calls
        calls += 1
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    fib(25)
    print(f"maxsize={size}: the function body ran {calls} times")
```

```output
maxsize=2: the function body ran 8310 times
maxsize=3: the function body ran 26 times
maxsize=None: the function body ran 26 times
```

> [!WARNING]
> Memoization removes repeated work, not recursion depth: `fib(2000)` still nests 2000 calls deep and raises `RecursionError` at the default limit. [Chapter 9](#9-recursion-limits-and-memoization-intermediate-to-advanced) shows the limit and the ways around it. Also use an unbounded cache (or a generous `maxsize`) for recursive algorithms: as the demo shows, `maxsize=2` loses the speed-up.

> [!IMPORTANT]
> Interview: memoized recursion is *top-down dynamic programming*: solve a problem by combining the answers to smaller overlapping problems, and store each answer so that it is computed only once. Naive Fibonacci takes exponential time; memoized takes `O(n)` time and `O(n)` space (cache plus call stack). The README answer for `fib(50)` is `12586269025`. A bottom-up loop needs only `O(1)` extra space ([chapter 9](#9-recursion-limits-and-memoization-intermediate-to-advanced)).

### Caching pitfalls: methods, invalidation and threads

Caches are easy to add and easy to get wrong. Three problems cause most production surprises.

#### Caching methods keeps instances alive

When you cache a method, `self` becomes part of the cache key, and the cache holds a strong reference to every key. An instance that was used once cannot be reclaimed by the garbage collector (the part of Python that frees unreachable objects) until the cache evicts it or is cleared. A *weak reference* observes an object without keeping it alive, which makes the leak visible:

```python
import gc
import weakref
from functools import lru_cache


class Model:
    def __init__(self, name):
        self.name = name

    @lru_cache(maxsize=None)
    def embed(self, text):
        return len(text) + len(self.name)


model = Model("tiny")
model.embed("hello")
probe = weakref.ref(model)         # does not keep the object alive
del model
gc.collect()
print("still alive after del:", probe() is not None)
Model.embed.cache_clear()
gc.collect()
print("still alive after cache_clear:", probe() is not None)
```

```output
still alive after del: True
still alive after cache_clear: False
```

Give each instance its own cache, so that the cache and the instance die together (see also the [FAQ entry on caching method calls](https://docs.python.org/3/faq/programming.html#faq-cache-method-calls)):

```python
import gc
import weakref
from functools import lru_cache


class Model:
    def __init__(self, name):
        self.name = name
        self.embed = lru_cache(maxsize=None)(self._embed)   # the cache belongs to this instance

    def _embed(self, text):
        return len(text) + len(self.name)


model = Model("tiny")
model.embed("hello")
probe = weakref.ref(model)
del model
gc.collect()
print("still alive after del:", probe() is not None)
```

```output
still alive after del: False
```

For a value that takes no arguments, `cached_property` (next section) is simpler still.

#### Invalidation: `cache_clear()` and time buckets

A cache never notices that the world changed. `lru_cache` has no expiry time and cannot drop a single key; you can only clear everything with `cache_clear()`. A common trick is to put a *time bucket* into the key, so that entries expire by themselves when the bucket changes. The clock below is a plain dictionary so the example is deterministic:

```python
from functools import lru_cache

clock = {"now": 0}             # fake clock, in seconds
settings = {"model": "v1"}     # pretend remote setting
fetches = 0


@lru_cache(maxsize=32)
def _lookup(key, bucket):
    global fetches
    fetches += 1
    return settings[key]


def lookup(key, ttl=60):
    return _lookup(key, clock["now"] // ttl)   # a new bucket every ttl seconds


print(lookup("model"))
settings["model"] = "v2"       # the setting changes ...
print(lookup("model"))         # ... but the cache still answers v1
clock["now"] = 61              # one TTL later the bucket is new, so the entry is fresh
print(lookup("model"), fetches)
```

```output
v1
v1
v2 2
```

For per-key expiry or eviction hooks, use a purpose-built cache library or an external cache; `functools` deliberately stays small.

#### Threads: a cache is not a lock

`lru_cache` is safe to call from several threads: its internal table stays consistent. It does not hold a lock while your function runs, so when several threads miss on the same key at the same moment, each one runs the function. If the function must run once (it is expensive or it has side effects), add your own lock:

```python
import threading
import time
from functools import lru_cache

calls = 0


@lru_cache(maxsize=None)
def slow_square(n):
    global calls
    calls += 1
    time.sleep(0.2)                # stands for a slow computation
    return n * n


lock = threading.Lock()


def locked_square(n):
    with lock:                     # one thread computes, the others then hit the cache
        return slow_square(n)


def run(fn):
    global calls
    calls = 0
    slow_square.cache_clear()
    barrier = threading.Barrier(4)     # release all four threads at the same moment

    def worker():
        barrier.wait()
        fn(7)

    threads = [threading.Thread(target=worker) for _ in range(4)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return calls


print("plain cache ran the body more than once:", run(slow_square) > 1)
print("with a lock the body ran:", run(locked_square), "time")
```

```output
plain cache ran the body more than once: True
with a lock the body ran: 1 time
```

> [!WARNING]
> Three rules: do not cache methods with `@lru_cache` on a class that creates many instances (use a per-instance cache or `cached_property`), remember that a cache serves stale answers until you clear it or change the key, and never rely on a cache for call-once behaviour under threads.

> [!TIP]
> In production, expose `cache_info()` through your metrics or logs so a falling hit rate is noticed, and call `cache_clear()` from tests so that cached results do not leak between test cases.

> [!IMPORTANT]
> Interview: "Is `lru_cache` thread-safe?" The cache structure stays coherent, but the wrapped function can run more than once for the same arguments because no lock is held during the call. "Why can caching a method leak memory?" Because `self` is part of the key, so the cache keeps every instance alive.

### `cached_property`: compute once per instance

`functools.cached_property` turns a method into an attribute that is computed the first time it is read and then stored on the instance. Think of a label on a jar: reading the contents is expensive, so you write the answer on the label once and read the label afterwards.

It is a *descriptor* (an object that customizes attribute access, covered in tutorial 13): on the first read it calls your method and stores the result in the instance `__dict__` under the same name. Later reads find that instance attribute first, so the method never runs again:

```python
from functools import cached_property


class Dataset:
    def __init__(self, values):
        self.values = tuple(values)
        self.computed = 0

    @cached_property
    def mean(self):
        self.computed += 1
        return sum(self.values) / len(self.values)


data = Dataset([1, 2, 3, 6])
print(data.mean, data.mean, "computed", data.computed, "time(s)")
print("stored on the instance:", "mean" in data.__dict__)
del data.mean                      # deleting the attribute clears the cache
print(data.mean, "computed", data.computed, "time(s)")
```

```output
3.0 3.0 computed 1 time(s)
stored on the instance: True
3.0 computed 2 time(s)
```

A typical use is expensive data that is not always needed. The vocabulary below is built only if somebody asks for it, and only once:

```python
from functools import cached_property


class Corpus:
    def __init__(self, docs):
        self.docs = tuple(docs)

    @cached_property
    def vocabulary(self):
        print("building vocabulary ...")
        return tuple(sorted({word for doc in self.docs for word in doc.lower().split()}))

    @cached_property
    def token_count(self):
        return sum(len(doc.split()) for doc in self.docs)


corpus = Corpus(["The cat sat", "the dog sat down"])
print(corpus.token_count)          # cheap: the vocabulary is never built for this
print(len(corpus.vocabulary), len(corpus.vocabulary))
print(corpus.vocabulary[:3])
```

```output
7
building vocabulary ...
5 5
('cat', 'dog', 'down')
```

`cached_property` needs a writable instance `__dict__`. Classes that define `__slots__` without a `__dict__` slot cannot use it (this includes dataclasses created with `slots=True`), while a frozen dataclass works because the descriptor writes to the instance dictionary directly:

```python
from dataclasses import dataclass
from functools import cached_property


class Slotted:
    __slots__ = ("n",)

    def __init__(self, n):
        self.n = n

    @cached_property
    def double(self):
        return self.n * 2


@dataclass(frozen=True)
class Frozen:
    n: int

    @cached_property
    def double(self):
        return self.n * 2


try:
    _ = Slotted(2).double
except TypeError as exc:
    print("TypeError:", exc)
print(Frozen(2).double)
```

```output
TypeError: No '__dict__' attribute on 'Slotted' instance to cache 'double' property.
4
```

> [!WARNING]
> The cached value goes stale if the inputs change, so use `cached_property` on objects that are effectively immutable. Unlike a plain `property`, it allows writes (`data.mean = 99` replaces the cached value) and it deletes cleanly with `del`. Since Python 3.12 there is no lock around the first computation, so under threads the getter can run more than once; keep it idempotent or add your own lock.

> [!TIP]
> Prefer `cached_property` to stacking `@property` on `@lru_cache`: the value is stored on the instance, so it is freed with the instance instead of living in a shared cache.

> [!IMPORTANT]
> Interview: a `property` recomputes on every access and rejects writes unless you define a setter. A `cached_property` computes once, stores the result in the instance `__dict__`, and can be reset with `del`.

### `singledispatch`: choosing an implementation by type

A *generic function* has one name and several implementations; Python picks one from the type of the **first argument**. That is called *single dispatch*. It replaces an `if isinstance(...)` / `elif isinstance(...)` chain, and it stays open for extension: another module can register a new type without editing your function. Think of a mail room: letters, boxes and tubes each go to their own handler, and everything else goes to the default one.

```python
from functools import singledispatch


@singledispatch
def describe(value):
    return f"object: {value!r}"          # the default implementation


@describe.register
def _(value: int):                       # the type comes from the annotation
    return f"integer: {value}"


@describe.register
def _(value: list):
    return f"list of {len(value)} items"


@describe.register(dict)                 # or pass the type explicitly
def _(value):
    return f"dict with keys {sorted(value)}"


print(describe(3))
print(describe([1, 2]))
print(describe({"b": 1, "a": 2}))
print(describe(2.5))
print(describe(True))                    # bool is a subclass of int
```

```output
integer: 3
list of 2 items
dict with keys ['a', 'b']
object: 2.5
integer: True
```

When no implementation matches the exact type, Python walks the class hierarchy (the method resolution order), which is why `True` is handled by the `int` implementation. A realistic use is converting different message blocks of a chat API into the payload a provider expects:

```python
from dataclasses import dataclass
from functools import singledispatch


@dataclass
class Text:
    text: str


@dataclass
class ToolCall:
    name: str
    arguments: dict


@singledispatch
def to_payload(block):
    raise TypeError(f"unsupported block: {type(block).__name__}")


@to_payload.register
def _(block: Text):
    return {"type": "text", "text": block.text}


@to_payload.register
def _(block: ToolCall):
    return {"type": "tool_use", "name": block.name, "input": block.arguments}


print([to_payload(b) for b in [Text("hi"), ToolCall("search", {"q": "cats"})]])
try:
    to_payload(42)
except TypeError as exc:
    print("TypeError:", exc)
```

```output
[{'type': 'text', 'text': 'hi'}, {'type': 'tool_use', 'name': 'search', 'input': {'q': 'cats'}}]
TypeError: unsupported block: int
```

> [!WARNING]
> Dispatch looks only at the first argument and only at its runtime class: a `list` of numbers and a `list` of strings take the same path. To register `list` while still describing its items for a type checker, pass the class to `register(list)` and put `list[int]` in the function annotation; the annotation `list[int]` alone is not accepted as a dispatch type. For methods, use `functools.singledispatchmethod`.

> [!TIP]
> Reach for `singledispatch` when the set of types is open (plugins, user extensions). For a small closed set, a plain `if isinstance(...)` chain or `match` is easier to read. The registered functions are ordinary functions, so you can unit-test each one directly.

> [!IMPORTANT]
> Interview: Python has no overloading by signature. `singledispatch` is the library answer (runtime dispatch on the first argument); `typing.overload` only describes signatures to type checkers ([chapter 10](#10-type-hints-for-functions-intermediate)).

### `wraps`: keeping a wrapper's identity

A *decorator* is a function that takes a function and returns a replacement, usually a wrapper that adds behaviour around the original (tutorial 08 builds them in detail). The replacement is a different function object, so it has the wrong name, docstring and signature. `functools.wraps` copies the original's identity onto the wrapper and records the original in `__wrapped__`:

```python
import functools
import inspect


def plain(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


def wrapped(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@plain
def a(x: int) -> int:
    """Docstring A."""
    return x


@wrapped
def b(x: int) -> int:
    """Docstring B."""
    return x


print(a.__name__, a.__doc__, inspect.signature(a))
print(b.__name__, b.__doc__, inspect.signature(b))
print(b.__wrapped__.__name__)
```

```output
wrapper None (*args, **kwargs)
b Docstring B. (x: int) -> int
b
```

`wraps(func)` is shorthand for `partial(update_wrapper, wrapped=func)`, the two tools from the start of this chapter. `lru_cache` follows the same convention: the `__wrapped__` attribute in its table of helpers is the original function.

> [!WARNING]
> Without `wraps`, every decorated function is called `wrapper`: tracebacks, `help()`, logs and tools that register functions by name all show the wrong thing, and two decorated functions can collide.

> [!IMPORTANT]
> Interview: why use `functools.wraps`? It copies `__module__`, `__name__`, `__qualname__`, `__doc__`, `__annotations__` and updates `__dict__`, and it sets `__wrapped__`, so introspection tools can see the original function.

### `reduce`, `cmp_to_key` and `total_ordering` at a glance

| Tool | What it does | More |
| --- | --- | --- |
| `reduce(f, items, initial)` | folds a sequence into one value by applying `f(accumulated, item)` from left to right | [chapter 6](#6-lambda-map-filter-reduce-and-comprehensions-beginner-to-intermediate) |
| `cmp_to_key(cmp)` | turns an old-style comparison function (returns negative, zero or positive) into a `key=` function | `sorted`, `min`, `max` |
| `total_ordering` | class decorator: define `__eq__` and one of `<`, `<=`, `>`, `>=` and it fills in the other three | slower than writing all six |
| `partialmethod`, `singledispatchmethod` | the `partial` and `singledispatch` ideas for methods | `functools` documentation |

```python
from functools import cmp_to_key, reduce, total_ordering

print(reduce(lambda acc, x: acc * x, [1, 2, 3, 4], 1))
print(reduce(lambda acc, x: acc + x, [], 0))       # the initial value is the answer for empty input


def by_length_then_alpha(a, b):                    # old style: negative, zero or positive
    return (len(a) - len(b)) or (-1 if a < b else 1 if a > b else 0)


print(sorted(["pear", "fig", "apple", "kiwi"], key=cmp_to_key(by_length_then_alpha)))


@total_ordering
class Version:
    def __init__(self, major, minor):
        self.key = (major, minor)

    def __eq__(self, other):
        return self.key == other.key

    def __lt__(self, other):
        return self.key < other.key


print(Version(1, 2) <= Version(1, 10), Version(2, 0) > Version(1, 99))
```

```output
24
0
['fig', 'kiwi', 'pear', 'apple']
True True
```

> [!WARNING]
> **[3.14+]** `reduce` accepts `initial` as a keyword argument; on Python 3.12 and 3.13 pass it positionally, as above. `total_ordering` adds a small cost to every derived comparison, so write all six methods yourself for hot paths such as sort keys on millions of objects.

> [!IMPORTANT]
> Interview: `reduce` with an initial value never fails on empty input; without one it raises `TypeError`. `cmp_to_key` is a migration tool from Python 2 style comparisons; prefer a `key=` function in new code.

## 9. Recursion, limits and memoization (Intermediate to Advanced)

A function is *recursive* when it calls itself, directly or through other functions. Recursion fits problems that contain smaller copies of themselves: folders inside folders, JSON inside JSON, trees, "split in half and solve each half". This chapter explains how Python runs a recursive call, why it stops you at about 1,000 levels, why Python does not optimize tail calls, and how to work around the limit when your data is deep.

### How a recursive call works: the call stack

Every recursive function needs two parts: a *base case*, an input small enough to answer directly, and a *recursive case* that calls the function on a smaller input and combines the result. Without a base case the function calls itself forever; without a smaller input it never reaches the base case.

When a function is called, Python creates a *frame*: a record that holds the call's arguments, its local variables and the place to continue when the call returns. Frames are stacked, newest on top, and a finished call hands its result to the frame below it. This pile is the *call stack*. Picture sticky notes on a desk: each new call puts a note on top, and you must finish and throw away the top note before you can continue the one below. Each call has its own note, so each call has its own local variables.

The trace below makes the stack visible. The indentation grows while the calls go down and shrinks while the results come back:

```python
def factorial(n, depth=0):
    indent = "  " * depth
    print(f"{indent}factorial({n}) called")
    if n <= 1:                                   # base case
        print(f"{indent}-> returns 1")
        return 1
    result = n * factorial(n - 1, depth + 1)     # recursive case: a smaller problem
    print(f"{indent}-> returns {result}")
    return result


factorial(4)
```

```output
factorial(4) called
  factorial(3) called
    factorial(2) called
      factorial(1) called
      -> returns 1
    -> returns 2
  -> returns 6
-> returns 24
```

A realistic use is data whose depth you do not know in advance. Experiment trackers want flat keys such as `model.params.lr`, but configuration files are nested. A dictionary inside a dictionary is a smaller copy of the same problem:

```python
def flatten(config, prefix=""):
    flat = {}
    for key, value in config.items():
        path = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            flat.update(flatten(value, path))    # recursive case: a smaller dictionary
        else:
            flat[path] = value                   # base case: a plain value
    return flat


config = {"model": {"name": "tiny", "params": {"lr": 0.1, "layers": 2}}, "seed": 0}
print(flatten(config))
```

```output
{'model.name': 'tiny', 'model.params.lr': 0.1, 'model.params.layers': 2, 'seed': 0}
```

#### Mutual recursion

Two or more functions can call each other in a cycle. Parsers do this all the time because grammar rules refer to each other: an expression is made of terms, a term is made of atoms, and an atom can be a whole parenthesized expression again:

```python
import re


def tokenize(text):
    return re.findall(r"\d+|[()+*]", text)


def parse_expr(tokens):                  # expr := term ('+' term)*
    value = parse_term(tokens)
    while tokens and tokens[0] == "+":
        tokens.pop(0)
        value += parse_term(tokens)
    return value


def parse_term(tokens):                  # term := atom ('*' atom)*
    value = parse_atom(tokens)
    while tokens and tokens[0] == "*":
        tokens.pop(0)
        value *= parse_atom(tokens)
    return value


def parse_atom(tokens):                  # atom := NUMBER | '(' expr ')'
    token = tokens.pop(0)
    if token == "(":
        value = parse_expr(tokens)       # back to the start of the cycle
        tokens.pop(0)                    # consume the closing ")"
        return value
    return int(token)


print(parse_expr(tokenize("1 + 2 * (3 + 4)")))
print(parse_expr(tokenize("2 * (3 + 4) * 5")))
```

```output
15
70
```

> [!WARNING]
> Two things make a recursion go wrong: a missing base case, and a recursive call that does not move toward it (for example `factorial(n)` instead of `factorial(n - 1)`). Both end in a `RecursionError`, which the next section shows.

> [!TIP]
> Write and test the base case first, then add the recursive case, and make sure each call gets a strictly smaller input. To debug, print the arguments with indentation as in the trace above, or look at the call stack in your debugger.

> [!IMPORTANT]
> Interview (H2): every call gets its own frame with its own local variables, so the recursion depth is the number of calls that are waiting for an answer. Always name the base case and say what shrinks on each call.

### The recursion limit and `RecursionError`

Python refuses to nest calls without limit. `sys.getrecursionlimit()` returns the maximum depth of the Python call stack, 1000 by default in CPython. When a call would go deeper, Python raises `RecursionError`, a subclass of `RuntimeError`. The limit is a safety rule for the pile of sticky notes: it catches infinite recursion early, before it uses up all memory. This is what a function without a base case looks like in practice:

<!-- exit: 1 -->
```python
import sys

print("limit:", sys.getrecursionlimit())


def countdown(n):
    return countdown(n - 1)        # no base case: it can never stop


countdown(5)
```

```output
limit: 1000
Traceback (most recent call last):
...
  [Previous line repeated ... more times]
RecursionError: maximum recursion depth exceeded
```

Python collapses the identical frames into one line (`[Previous line repeated ... more times]`) so the traceback stays readable. In a program you can catch the error and measure how deep it got. The module-level code and the failing call also count, so you stop a little below the limit:

```python
import sys

deepest = 0


def dive(depth=0):
    global deepest
    deepest = depth
    dive(depth + 1)


try:
    dive()
except RecursionError as exc:
    print(type(exc).__name__, "-", exc)
print("stopped just below the limit:", 900 < deepest < sys.getrecursionlimit())
```

```output
RecursionError - maximum recursion depth exceeded
stopped just below the limit: True
```

`sys.setrecursionlimit(n)` raises or lowers the limit. Use it sparingly, and restore the old value so one function does not change the whole program:

```python
import sys


def sum_to(n):
    return 0 if n == 0 else n + sum_to(n - 1)


try:
    sum_to(3000)
except RecursionError:
    print("limit 1000: RecursionError")

old_limit = sys.getrecursionlimit()
sys.setrecursionlimit(5000)
try:
    print("limit 5000:", sum_to(3000))
finally:
    sys.setrecursionlimit(old_limit)         # always restore a global setting
```

```output
limit 1000: RecursionError
limit 5000: 4501500
```

> [!WARNING]
> Raising the limit hides the problem instead of fixing it: every pending call keeps a frame in memory, and the [documentation](https://docs.python.org/3/library/sys.html#sys.setrecursionlimit) warns that a too-high limit can crash the interpreter. The safe maximum depends on the version and the platform. In a test on Windows, Python 3.10 crashed with a stack overflow at depth 3,000 after the limit was raised, while 3.11, 3.12 and 3.15 completed 100,000 levels. Never depend on such numbers; restructure the code instead (the sections below).

Recursive library code protects itself with the same limit. The `json` parser is recursive, so a deeply nested document is rejected with `RecursionError`:

```python
import json

hostile = "[" * 100_000 + "]" * 100_000     # arrays nested 100,000 levels deep
try:
    json.loads(hostile)
except RecursionError as exc:
    print("rejected:", type(exc).__name__)
```

```output
rejected: RecursionError
```

> [!CAUTION]
> Input from outside your program can be deliberately deep. If a service parses untrusted JSON-like data or runs a recursive algorithm on it, catch `RecursionError` (or check the depth yourself) at the boundary and answer with a client error, instead of letting one request crash a worker.

> [!IMPORTANT]
> Interview (H2): CPython's default limit is 1000 frames (`sys.getrecursionlimit()`); exceeding it raises `RecursionError`; `sys.setrecursionlimit()` changes it, but a high value costs memory and can crash the interpreter. The limit is a CPython implementation detail, not a language rule.

### Why CPython has no tail-call optimization

A *tail call* is a call that is the very last thing a function does: `return f(...)` with nothing left to do afterwards. Some languages reuse the current frame for such a call (*tail-call optimization*, TCO), so a function written in tail-recursive style runs in constant stack space. CPython does not do this. A tail-recursive function still builds one frame per call and still hits the limit:

```python
def total(n, acc=0):
    if n == 0:
        return acc
    return total(n - 1, acc + n)     # a tail call: nothing is left to do after it returns


print(total(500))
try:
    total(5000)
except RecursionError:
    print("a tail call still uses a new frame")
```

```output
125250
a tail call still uses a new frame
```

The same happens with real data. Chat systems often store a conversation as linked messages, each pointing to its parent. Finding the first message by recursion fails for very long threads, while the loop does not care:

```python
from dataclasses import dataclass


@dataclass
class Message:
    text: str
    parent: "Message | None" = None


def root_recursive(message):
    return message if message.parent is None else root_recursive(message.parent)


def root_loop(message):
    while message.parent is not None:
        message = message.parent
    return message


thread = Message("first")
for i in range(5000):
    thread = Message(f"reply {i}", parent=thread)

try:
    root_recursive(thread)
except RecursionError:
    print("recursive version: RecursionError")
print("loop version:", root_loop(thread).text)
```

```output
recursive version: RecursionError
loop version: first
```

Python's creator, Guido van Rossum, explained the decision in a 2009 blog post. In short: (1) when a tail call reuses a frame, the traceback loses the frames of the eliminated calls, so a recursion you did not even notice becomes confusing and hard to debug, and Python's default is to be maximally helpful for debugging; (2) if one implementation optimized tail calls, programs would start to depend on it and break on implementations that do not; (3) loops, lists and iterators, not recursion, are Python's basic building blocks, so rewriting a tail-recursive function as a loop is the expected solution.

> [!NOTE]
> **[3.14+]** CPython can be built with an optional *interpreter* made of small C functions that tail-call each other. It speeds up the dispatch of bytecode instructions. The documentation is explicit that this is not tail-call optimization of Python functions, which CPython does not implement, and that it does not change the visible behaviour of programs (see [What's new in Python 3.14](https://docs.python.org/3/whatsnew/3.14.html#a-new-type-of-interpreter)). Your recursive functions still use one frame per call.

> [!TIP]
> When an interviewer shows you a tail-recursive solution, say that CPython will not eliminate the calls, then show the loop version. The loop is also faster, because it avoids the cost of a function call per step.

> [!IMPORTANT]
> Interview (H2): "Why is there no tail-call optimization in Python?" Because it would remove frames from tracebacks (harder debugging), because code would start to depend on a feature other implementations lack, and because the language prefers loops and iterators. Mention the fix: rewrite as a loop or use an explicit stack.

### Turning recursion into iteration

Any recursion can be rewritten as a loop. A tail-recursive function becomes a `while` loop whose variables are the former arguments. General recursion needs your own *stack*, a list that holds the work the call stack used to hold: instead of leaving sticky notes on Python's pile, you keep your own to-do list, which is limited only by memory.

```python
def total_loop(n):
    acc = 0
    while n > 0:          # the arguments of the recursive version became loop variables
        acc += n
        n -= 1
    return acc


print(total_loop(5000))
```

```output
12502500
```

Deeply nested data is the real-world case. The recursive depth measurement below fails at the default limit, while the version with an explicit stack of `(node, depth)` pairs handles any depth:

```python
def depth_recursive(value):
    if not isinstance(value, list):
        return 0
    return 1 + max((depth_recursive(item) for item in value), default=0)


def depth_iterative(value):
    deepest, stack = 0, [(value, 0)]       # work still to do: (node, its depth)
    while stack:
        node, depth = stack.pop()
        deepest = max(deepest, depth)
        if isinstance(node, list):
            stack.extend((child, depth + 1) for child in node)
    return deepest


nested = []
for _ in range(5000):
    nested = [nested]                       # build [[[...[]...]]], 5000 levels deep

try:
    depth_recursive(nested)
except RecursionError:
    print("recursive version: RecursionError")
print("iterative version:", depth_iterative(nested))
```

```output
recursive version: RecursionError
iterative version: 5000
```

#### Trampolines

A *trampoline* keeps the recursive style but runs it in a loop. Instead of calling itself, the function returns a small object that means "call me again with these arguments", and a loop (the trampoline) performs those calls one at a time, so the stack never grows beyond one call:

```python
class Bounce:
    def __init__(self, fn, *args):
        self.fn, self.args = fn, args


def trampoline(fn, *args):
    result = fn(*args)
    while isinstance(result, Bounce):      # keep bouncing until a real value comes back
        result = result.fn(*result.args)
    return result


def sum_to(n, acc=0):
    if n == 0:
        return acc
    return Bounce(sum_to, n - 1, acc + n)  # instead of calling sum_to directly


print(trampoline(sum_to, 100_000))
```

```output
5000050000
```

> [!WARNING]
> An explicit stack is last in, first out, so a depth-first walk visits children in reverse order unless you push them reversed. For breadth-first order use `collections.deque` as a queue instead. A trampoline also needs a dedicated `Bounce` type: using `callable(result)` as the test breaks the moment a legitimate result is itself a function.

> [!TIP]
> Prefer a plain loop whenever the recursion is only a loop in disguise. Use an explicit stack for trees and graphs of unknown depth (user-supplied JSON-like data, file trees, linked chains). Reach for a trampoline only when you must keep a recursive style; it is slower than a loop.

> [!IMPORTANT]
> Interview (H2 follow-up): "How do you avoid a `RecursionError`?" In order of preference: a loop; an explicit stack; memoize and build the answer bottom-up; a trampoline; and, as a last resort, a carefully raised recursion limit.

### Memoization and recursion together

Memoization ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)) removes repeated work, but it does not remove depth: the stack is as deep as the longest chain of calls, not as the number of distinct subproblems. A recursion with overlapping subproblems and a cache is *top-down dynamic programming*. The loop that fills in answers from the smallest subproblem upward is *bottom-up* dynamic programming, and it has no depth problem:

```python
from functools import cache


@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


try:
    fib(2000)
except RecursionError:
    print("fib(2000): RecursionError, entries cached:", fib.cache_info().currsize)

for n in range(0, 2001, 400):      # warm up from below: each call needs only 400 new levels
    fib(n)
print("fib(2000) works now, last digits:", fib(2000) % 10**6)


def fib_bottom_up(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


print("bottom-up agrees:", fib_bottom_up(2000) % 10**6)
```

```output
fib(2000): RecursionError, entries cached: 0
fib(2000) works now, last digits: 817125
bottom-up agrees: 817125
```

A classic real-world case is *edit distance* (Levenshtein distance): the minimum number of single-character edits that turn one string into another. Spell checkers, fuzzy matching of model or command names, and word-error-rate metrics for speech models all use it. The recursion has overlapping subproblems (`d(i, j)` is needed by three other cells), so a cache makes it fast:

```python
from functools import cache


def edit_distance(a, b):
    @cache
    def d(i, j):                          # distance between a[:i] and b[:j]
        if i == 0:
            return j                      # insert j characters
        if j == 0:
            return i                      # delete i characters
        cost = 0 if a[i - 1] == b[j - 1] else 1
        return min(d(i - 1, j) + 1,           # delete
                   d(i, j - 1) + 1,           # insert
                   d(i - 1, j - 1) + cost)    # substitute, or keep when equal

    return d(len(a), len(b))


print(edit_distance("kitten", "sitting"), edit_distance("", "abc"), edit_distance("flaw", "lawn"))
```

```output
3 3 2
```

> [!WARNING]
> The recursion depth here is `len(a) + len(b)`, so strings longer than about 500 characters hit the recursion limit even though the cache keeps the time small. For long inputs fill a table bottom-up (two rows are enough). Also keep the cache unbounded (or large) for dynamic programming: as [chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced) showed, a tiny `maxsize` can bring the exponential cost back.

> [!TIP]
> Choose top-down when only some subproblems are needed and the depth is small; choose bottom-up when every subproblem is needed or the input can be large. Bottom-up also avoids a function call per step, so it is faster.

> [!IMPORTANT]
> Interview: "Memoize it" does not fix a `RecursionError`. State the depth separately from the time complexity, and offer the bottom-up version when the input can be large.

### Divide and conquer: binary search and merge sort

A *divide-and-conquer* algorithm splits the input into smaller parts, solves each part recursively and combines the answers. When every step halves the input, the recursion is only about `log2(n)` levels deep, so the limit is never a problem: a million items need about 20 levels. Think of looking up a word in a paper dictionary: open it in the middle, decide which half holds the word, and repeat on that half. Here is binary search on a sorted vocabulary of token ids:

```python
def binary_search(items, target, lo=0, hi=None):
    """Return the index of target in the sorted list items, or -1."""
    hi = len(items) if hi is None else hi
    if lo >= hi:
        return -1                                             # base case: empty range
    mid = (lo + hi) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search(items, target, mid + 1, hi)     # search the right half
    return binary_search(items, target, lo, mid)             # search the left half


token_ids = list(range(0, 2_000_000, 2))                     # sorted, one million items
print(binary_search(token_ids, 1_000_000), binary_search(token_ids, 7), binary_search([], 1))
```

```output
500000 -1 -1
```

Merge sort shows the "combine" step: sort each half recursively, then merge two sorted halves in one pass. The function also reports how deep the recursion went:

```python
import random


def merge_sort(items, depth=1):
    """Return (sorted list, deepest recursion level reached)."""
    if len(items) <= 1:
        return list(items), depth
    mid = len(items) // 2
    left, depth_left = merge_sort(items[:mid], depth + 1)
    right, depth_right = merge_sort(items[mid:], depth + 1)
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):                  # merge two sorted halves
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:], max(depth_left, depth_right)


random.seed(0)
data = [random.randrange(1000) for _ in range(1000)]
result, levels = merge_sort(data)
print(result == sorted(data), "levels:", levels)
```

```output
True levels: 11
```

One thousand items need only 11 levels. The `<=` in the merge keeps equal items in their original order, which makes the sort *stable*.

> [!WARNING]
> Pass indexes (`lo`, `hi`), not slices, in binary search: slicing the list copies it and turns `O(log n)` into `O(n)`. The range is half-open (`hi` is excluded), and the middle is `(lo + hi) // 2`. Python integers do not overflow, so the classic overflow bug of `(lo + hi) / 2` in fixed-size integer languages does not exist here.

> [!TIP]
> In production use `bisect` for binary search and `sorted()` or `list.sort()` (Timsort, stable, `O(n log n)`). Hand-written versions are for learning and interviews.

> [!IMPORTANT]
> Interview: binary search is `O(log n)` time with `O(log n)` recursion depth (`O(1)` space when written as a loop). Merge sort is `O(n log n)` time with `O(n)` extra space, and its recursion depth is `O(log n)`.

### Fibonacci four ways: complexity compared

The same function, four algorithms. The Fibonacci numbers are a good yardstick because the differences are large and easy to count. The fast one uses *fast doubling*: `F(2k) = F(k) * (2 * F(k + 1) - F(k))` and `F(2k + 1) = F(k)**2 + F(k + 1)**2`, so each step halves `n`.

| Approach | Time | Extra space | Recursion depth | Notes |
| --- | --- | --- | --- | --- |
| naive recursion | exponential (about 1.6 times more calls per step) | `O(n)` stack | `n` | only for tiny `n` |
| memoized recursion | `O(n)` | `O(n)` cache | `n` | hits the recursion limit near `n = 1000` |
| bottom-up loop | `O(n)` | `O(1)` | none | simplest, usually the best choice |
| fast doubling | `O(log n)` | `O(log n)` stack | `log2(n)` | for very large `n` |

The table counts each addition or multiplication as one step. The numbers themselves grow (`F(n)` has about `0.69 * n` bits), so for huge `n` the real cost is higher.

```python
from functools import cache

counts = {"calls": 0}


def fib_naive(n):
    counts["calls"] += 1
    return n if n < 2 else fib_naive(n - 1) + fib_naive(n - 2)


@cache
def fib_memo(n):
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)


def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_pair(n):
    """Return (F(n), F(n + 1)) by fast doubling."""
    if n == 0:
        return 0, 1
    a, b = fib_pair(n // 2)
    c = a * (2 * b - a)              # F(2k)
    d = a * a + b * b                # F(2k + 1)
    return (d, c + d) if n % 2 else (c, d)


def fib_fast(n):
    return fib_pair(n)[0]


for n in (10, 15, 20, 25):
    counts["calls"] = 0
    fib_naive(n)
    fib_memo.cache_clear()
    fib_memo(n)
    info = fib_memo.cache_info()
    print(f"n={n:2}: naive {counts['calls']:7} calls, memoized {info.hits + info.misses:3} calls")

assert all(fib_naive(k) == fib_memo(k) == fib_loop(k) == fib_fast(k) for k in range(20))
print(fib_loop(50), fib_fast(50), fib_fast(10**6).bit_length())
```

```output
n=10: naive     177 calls, memoized  19 calls
n=15: naive    1973 calls, memoized  29 calls
n=20: naive   21891 calls, memoized  39 calls
n=25: naive  242785 calls, memoized  49 calls
12586269025 12586269025 694241
```

Five more levels of `n` multiply the naive call count by about eleven, while the memoized count grows by ten. The last line computes `F(1,000,000)` by fast doubling (about 20 recursion levels) and reports its size in bits instead of printing about 200,000 digits.

> [!WARNING]
> Printing or converting a huge integer to decimal text is limited: `str(fib_fast(10**6))` raises `ValueError` because Python refuses to convert integers of more than 4,300 digits by default (a protection against denial-of-service attacks; tutorial 01 explains `sys.set_int_max_str_digits`). Report `bit_length()`, or the last digits with `% 10**k`, instead.

> [!TIP]
> Use the simplest algorithm that meets your constraints: the bottom-up loop is right for almost every real `n`. Fast doubling matters only when `n` is huge; memoized recursion is the right tool when the recurrence is not a simple loop.

> [!IMPORTANT]
> Interview (README problem 1): `fib(50) == 12586269025` instantly with memoization or a loop. Be ready to compare the four approaches by time, space and recursion depth, exactly as in the table.

## 10. Type hints for functions (Intermediate)

A *type hint* (also called a *type annotation*) states the type you expect for a parameter or a return value: `x: int` and `-> str`. Python does **not** check hints when it runs your code. They are written for three audiences: people reading the code, editors that offer autocomplete and warnings, and *static type checkers* such as mypy and Pyright, which read your program without running it and report type mismatches. Some libraries (dataclasses, validation libraries, tool-calling frameworks) also read annotations at runtime.

### Annotating parameters and return values

Think of the labels on the drawers of a toolbox. A label does not stop you from putting a hammer in the wrong drawer, but everybody who opens the toolbox, people and tools alike, knows what belongs where.

After a parameter name comes `: type`, and a default value follows the annotation (`times: int = 2`). The return type follows `->`, and a function that returns nothing is annotated `-> None`. Built-in containers accept item types in square brackets (since Python 3.9):

| Annotation | Meaning |
| --- | --- |
| `list[str]` | a list of strings |
| `dict[str, float]` | a dict with `str` keys and `float` values |
| `tuple[int, str]` | exactly two items: an `int` and then a `str` |
| `tuple[int, ...]` | any number of `int` items |
| `*args: int` | every extra positional argument is an `int` (inside the function, `args` is a `tuple[int, ...]`) |
| `**kwargs: str` | every keyword value is a `str` (inside the function, `kwargs` is a `dict[str, str]`) |

```python
import inspect


def repeat(word: str, times: int = 2) -> str:
    return word * times


def log(*args: int, **kwargs: str) -> None:
    print(args, kwargs)


print(repeat("ab"))
print(repeat.__annotations__)
print(inspect.signature(repeat))
print(log.__annotations__)
```

```output
abab
{'word': <class 'str'>, 'times': <class 'int'>, 'return': <class 'str'>}
(word: str, times: int = 2) -> str
{'args': <class 'int'>, 'kwargs': <class 'str'>, 'return': None}
```

Hints become most useful on the functions other people call: public APIs and the boundaries between your modules. Here is a realistic signature for a model client. Reading it tells you every option, its type and its default without opening the function body:

```python
import inspect
from collections.abc import Sequence


def chat(
    prompt: str,
    *,
    model: str = "tiny-1",
    temperature: float = 0.2,
    stop: Sequence[str] = (),
    max_tokens: int | None = None,
) -> dict[str, str]:
    """Pretend chat API call."""
    return {"model": model, "text": f"echo: {prompt}"}


for name, parameter in inspect.signature(chat).parameters.items():
    print(f"{name:12} {parameter.annotation}")
print(chat("hi"))
```

```output
prompt       <class 'str'>
model        <class 'str'>
temperature  <class 'float'>
stop         collections.abc.Sequence[str]
max_tokens   int | None
{'model': 'tiny-1', 'text': 'echo: hi'}
```

> [!WARNING]
> A hint is a promise to readers and tools, not a check: `list[int]` does not verify the items, and nothing stops a caller from passing a `str` where you wrote `int` (the section on runtime versus static shows this). A hint also does not replace validating data that comes from outside your program.

> [!TIP]
> Accept the most general type that works and return a specific one. A parameter typed `Sequence[str]` or `Iterable[str]` accepts a list, a tuple or a generator; a return type of `list[str]` tells callers exactly what they get. Import the abstract types (`Iterable`, `Sequence`, `Mapping`, `Callable`) from `collections.abc`; the capitalized aliases in `typing` (`List`, `Dict`) are the older spelling. `Literal["c", "f"]` restricts a parameter to specific values, and `Unpack` with a `TypedDict` types `**kwargs` precisely (tutorial 12 covers `typing` further).

> [!IMPORTANT]
> Interview: type hints are optional, can be added gradually, and are not enforced at runtime. Say which tool enforces them: a static checker such as mypy or Pyright, or a library that validates on purpose.

### Optional values and unions: `X | None`

A *union* type says "one of these types": `int | str` accepts an integer or a string. The most common union is a value that may be missing: `X | None`. The older spelling is `Optional[X]`, which means exactly the same thing. The `X | Y` syntax needs Python 3.10 or newer.

```python
from typing import Optional


def describe(value: int | str | None) -> str:
    if value is None:
        return "nothing"
    return f"{type(value).__name__}: {value}"


print(describe(3), describe("hi"), describe(None))
print(isinstance(3, int | str))               # a union also works with isinstance (Python 3.10+)
print(Optional[int] == (int | None))          # Optional[X] is the older spelling of X | None
```

```output
int: 3 str: hi nothing
True
True
```

A type checker follows your `if` statements. After `if spec is None: raise ...`, it knows that `spec` can no longer be `None` (this is called *narrowing*), and it reports code that uses a possibly missing value without checking:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class ModelSpec:
    name: str
    context_window: int


REGISTRY = {"tiny": ModelSpec("tiny", 2048), "base": ModelSpec("base", 8192)}


def find_model(name: str) -> ModelSpec | None:
    return REGISTRY.get(name)


def context_for(name: str) -> int:
    spec = find_model(name)
    if spec is None:                          # after this check, spec is a ModelSpec
        raise KeyError(f"unknown model {name!r}")
    return spec.context_window


print(context_for("base"))
try:
    context_for("huge")
except KeyError as exc:
    print("KeyError:", exc)
```

```output
8192
KeyError: "unknown model 'huge'"
```

> [!WARNING]
> `Optional` does not mean "optional parameter". A parameter is optional when it has a default value: `def f(x: int = 3)` can be omitted, while `def f(x: int | None)` must be passed but may be `None`. Test for a missing value with `is None`, never with truthiness, because `0`, `0.0` and `""` are valid values that are falsy:

```python
def pick_temperature(value: float | None) -> float:
    return value or 0.7                       # bug: 0.0 is falsy, so it is replaced


def pick_temperature_fixed(value: float | None) -> float:
    return 0.7 if value is None else value


print(pick_temperature(0.0), pick_temperature_fixed(0.0))
```

```output
0.7 0.0
```

> [!TIP]
> Returning `None` to signal "not found" is fine for lookups (like `dict.get`); for failures that callers must not ignore, raise an exception instead ([chapter 11](#11-production-grade-practices-production) compares the options).

> [!IMPORTANT]
> Interview: `Optional[X]` is `Union[X, None]` is `X | None`. It describes the value, not whether the argument may be omitted.

### Callable types and callbacks

A function that takes another function needs a type for it. `Callable[[int, str], bool]` means "a callable that takes an `int` and a `str` and returns a `bool`": the argument types go in a list, the return type comes last.

| Annotation | Meaning |
| --- | --- |
| `Callable[[int], int]` | takes one `int`, returns an `int` |
| `Callable[[], None]` | takes nothing, returns nothing |
| `Callable[..., Any]` | any arguments, any result (almost no checking) |

`Any` means "anything, do not check this value". It is different from `object`, which also means "anything" but only allows what every object can do. Use `collections.abc.Callable`; the `typing.Callable` alias is the older spelling.

```python
from collections.abc import Callable


def apply_twice(fn: Callable[[int], int], x: int) -> int:
    return fn(fn(x))


print(apply_twice(lambda n: n * 3, 2))
```

```output
18
```

Callbacks are everywhere in AI code: progress hooks, streaming handlers, metrics. Here the fake model reports every piece of its answer to a callback:

```python
from collections.abc import Callable


def stream_reply(prompt: str, on_token: Callable[[str], None]) -> str:
    """Pretend streaming LLM: calls on_token for every piece of the answer."""
    reply = f"echo: {prompt}"
    for word in reply.split():
        on_token(word + " ")
    return reply


pieces: list[str] = []
final = stream_reply("hello world", pieces.append)    # list.append fits Callable[[str], None]
print(pieces, final == "".join(pieces).strip())
```

```output
['echo: ', 'hello ', 'world '] True
```

> [!WARNING]
> `Callable` cannot describe keyword-only parameters, default values or overloaded signatures, and `Callable[..., Any]` switches argument checking off. When a callback takes keyword arguments, describe it with a `Protocol` that defines `__call__` (next sections).

> [!TIP]
> Prefer an exact `Callable[[str], None]` over `Callable[..., Any]`: the checker then catches a callback with the wrong number of parameters before it fails in production.

> [!IMPORTANT]
> Interview: "How do you annotate a function parameter?" `Callable[[ArgTypes], ReturnType]`; mention `Callable[..., Any]` as the escape hatch and `Protocol` with `__call__` for complex signatures.

### Generics: `TypeVar` and `def f[T]`

Sometimes the output type depends on the input type: `first([3, 4])` returns an `int` and `first("xy")` returns a `str`. Annotating the result as `Any` would throw that relationship away. A *type variable* is a placeholder for "whatever type the caller uses": think of a labelled box where whatever kind of item goes in, the same kind comes out. A function that uses one is a *generic function*.

Python 3.12 added a dedicated syntax (PEP 695): the type variable is declared in square brackets right after the function name.

```python
from collections.abc import Sequence


def first[T](items: Sequence[T]) -> T:       # T is a placeholder for the item type
    return items[0]


print(first([3, 4]), first("xy"), first.__type_params__)
```

```output
3 x (T,)
```

Before Python 3.12 you declared the variable at module level with `TypeVar`. On Python 3.11 and older the new syntax is a `SyntaxError`, so libraries that support old versions still use this form, which also works on 3.12 and later:

```python
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def first(items: Sequence[T]) -> T:
    return items[0]


print(first([3, 4]))
```

```output
3
```

A type variable can be restricted. `[T: (int, float)]` allows exactly those types and keeps them consistent (all three arguments below have the same type), while `[T: Sized]` is a *bound*: any type that is a subtype of `Sized`. A realistic generic helper splits a list of items into batches, for example to call an embedding API; the checker infers `list[str]` for the batches below:

```python
from collections.abc import Iterator, Sequence


def clamp[T: (int, float)](x: T, lo: T, hi: T) -> T:
    return max(lo, min(x, hi))


def batches[T](items: Sequence[T], size: int) -> Iterator[list[T]]:
    """Split items into lists of at most size elements."""
    for start in range(0, len(items), size):
        yield list(items[start:start + size])


print(clamp(5, 0, 3), clamp(0.5, 0.0, 1.0))
for batch in batches(["a", "b", "c", "d", "e"], 2):
    print(batch)
```

```output
3 0.5
['a', 'b']
['c', 'd']
['e']
```

#### Typing a decorator with `ParamSpec` (preview)

A decorator should return a function with the same parameters as the original. A *parameter specification* (`ParamSpec`, written `**P` in the new syntax) captures the whole parameter list of a function, and `R` captures its return type, so the checker knows that the decorated function still takes `(a: int, b: int = 0)`. Tutorial 08 builds decorators in depth; this is the typed skeleton:

```python
import functools
from collections.abc import Callable


def logged[**P, R](func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


@logged
def add(a: int, b: int = 0) -> int:
    return a + b


print(add(2, b=3))
```

```output
calling add
5
```

> [!WARNING]
> A type variable that appears only once links nothing; use a concrete type or `object` instead. Generics exist for type checkers: at runtime `T` has no effect, and the only trace is `__type_params__`.

> [!TIP]
> Reach for generics in reusable helpers (batching, caching, retry, registries). In application code, plain concrete types are easier to read.

> [!IMPORTANT]
> Interview: a `TypeVar` ties input and output types together without naming a specific type. Since Python 3.12 you write `def f[T](x: T) -> T`; on older versions you declare `T = TypeVar("T")`.

### Overloads with `@overload`

Sometimes one function accepts several argument types and the result type depends on which you passed. `@overload` lists each allowed combination for the type checker; a final definition without `@overload` is the real implementation. The embedding function below returns one vector for one text and a list of vectors for a list of texts:

```python
import typing
from typing import overload


@overload
def embed(text: str) -> list[float]: ...
@overload
def embed(text: list[str]) -> list[list[float]]: ...
def embed(text):                              # the real implementation: not decorated
    if isinstance(text, str):
        return [float(len(text))]
    return [embed(item) for item in text]


print(embed("abc"), embed(["a", "bb"]))
print(len(typing.get_overloads(embed)))
```

```output
[3.0] [[1.0], [2.0]]
2
```

The overload stubs are only descriptions: at runtime nothing dispatches, and the stubs are not what you call. You branch inside the implementation yourself, as `isinstance` does above. If you write overloads and forget the implementation, calling the function fails:

```python
from typing import overload


@overload
def scale(x: int) -> int: ...
@overload
def scale(x: str) -> str: ...
# the real implementation is missing


try:
    scale(2)
except NotImplementedError as exc:
    print("NotImplementedError:", str(exc).split(".")[0])
```

```output
NotImplementedError: You should not call an overloaded function
```

> [!WARNING]
> `@overload` changes nothing at runtime. Do not confuse it with `functools.singledispatch` ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)), which really selects an implementation by the type of the first argument.

> [!TIP]
> Prefer simpler tools when they are enough: a union return type, a `TypeVar`, or two separate functions with clear names (`embed_one`, `embed_many`) are often easier for callers than overloads.

> [!IMPORTANT]
> Interview: "Does Python support method overloading?" Not by signature at runtime. `typing.overload` is for type checkers; `singledispatch` is the runtime tool; default and variadic arguments cover most other cases.

### Protocols: describing what an argument can do

A `Protocol` describes the methods an argument must have instead of the class it must belong to. This is *structural typing*: if it has the right shape, it fits, with no inheritance required. A power socket does not care about the brand of the plug, only its shape. Protocols are how you annotate "anything that can complete a prompt" and then swap a real client for a fake one in tests:

```python
from typing import Protocol


class LLMClient(Protocol):
    def complete(self, prompt: str) -> str: ...


class FakeLLM:                                # does not inherit from LLMClient
    def complete(self, prompt: str) -> str:
        return f"echo: {prompt}"


def summarize(text: str, client: LLMClient) -> str:
    return client.complete(f"Summarize: {text}")


print(summarize("long text", FakeLLM()))
```

```output
echo: Summarize: long text
```

A protocol is checked by the type checker, not by Python. With the `@runtime_checkable` decorator, `isinstance` works too, but it only checks that the methods exist, not their signatures. Without the decorator, `isinstance` raises an error:

```python
from typing import Protocol, runtime_checkable


@runtime_checkable
class HasClose(Protocol):
    def close(self) -> None: ...


class Plain(Protocol):
    def close(self) -> None: ...


class File:
    def close(self) -> None:
        pass


print(isinstance(File(), HasClose), isinstance(object(), HasClose))
try:
    isinstance(File(), Plain)
except TypeError as exc:
    print("TypeError:", exc)
```

```output
True False
TypeError: Instance and class checks can only be used with @runtime_checkable protocols
```

> [!WARNING]
> `isinstance` with a runtime-checkable protocol verifies only that attributes exist. A class whose `close` takes the wrong arguments still passes. Rely on the static checker for the full check.

> [!TIP]
> Define protocols where your code meets something replaceable: an LLM client, an embedder, a clock, a storage backend. Keep them small (one or two methods) so fakes in tests stay trivial ([chapter 11](#11-production-grade-practices-production) uses this).

> [!IMPORTANT]
> Interview: a `Protocol` is structural ("duck typing for type checkers"); an abstract base class is nominal (subclasses must inherit from it). Tutorial 05 compares them in depth.

### Annotations are not enforced: runtime versus static

A road sign tells you the speed limit, but only a barrier stops you. Type hints are signs: Python reads them and stores them in `__annotations__`, then ignores them when the function runs. Static checkers and some libraries are the traffic police.

```python
import inspect
import typing


def double(x: int) -> int:
    return x * 2


print(double("ab"))                      # no error: Python does not check hints at runtime
print(double.__annotations__)
print(typing.get_type_hints(double))
print(inspect.signature(double))
```

```output
abab
{'x': <class 'int'>, 'return': <class 'int'>}
{'x': <class 'int'>, 'return': <class 'int'>}
(x: int) -> int
```

Because annotations are ordinary data, libraries can act on them. Validation libraries, web frameworks and tool-calling code do this. The decorator below is a tiny version of the idea: it reads the hints once, then checks the arguments of every call. It only understands plain classes, not `list[int]` or unions, which is why real libraries are much longer:

```python
import functools
import inspect
import typing


def enforce(func):
    hints = typing.get_type_hints(func)
    signature = inspect.signature(func)

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        bound = signature.bind(*args, **kwargs)
        for name, value in bound.arguments.items():
            expected = hints.get(name)
            if isinstance(expected, type) and not isinstance(value, expected):
                raise TypeError(f"{name} must be {expected.__name__}, got {type(value).__name__}")
        return func(*args, **kwargs)

    return wrapper


@enforce
def double(x: int) -> int:
    return x * 2


print(double(4))
try:
    double("ab")
except TypeError as exc:
    print("TypeError:", exc)
```

```output
8
TypeError: x must be int, got str
```

#### Forward references

An annotation is normally evaluated when the `def` statement runs, so it cannot name a class that is defined further down the file. Python 3.14 changed this: **[3.14+]** annotations are evaluated lazily ([PEP 649 and PEP 749](https://docs.python.org/3/whatsnew/3.14.html#pep-649-pep-749-deferred-evaluation-of-annotations)), so a forward reference needs no quotes any more.

```python
try:
    def make_node() -> Node:             # Node is defined further down
        return Node()
    print("function defined")
except NameError as exc:
    print("NameError:", exc)


class Node:
    pass
```

<!-- py: <3.14 -->
```output
NameError: name 'Node' is not defined
```

<!-- py: 3.14+ -->
```output
function defined
```

On older versions, put the name in quotes (`-> "Node"`) or start the file with `from __future__ import annotations`, which stores every annotation as a string and evaluates nothing. `typing.get_type_hints` turns the strings back into real objects once the names exist. The future import still works on 3.14 and later: it is deprecated, but its removal will not happen before Python 3.13 reaches end of life in 2029.

```python
from __future__ import annotations

import typing


def make_node() -> Node:                 # stored as the string "Node", not evaluated
    return Node()


class Node:
    pass


print(make_node.__annotations__)
print(typing.get_type_hints(make_node))
```

```output
{'return': 'Node'}
{'return': <class '__main__.Node'>}
```

**[3.14+]** The `annotationlib` module reads annotations without failing on names that do not exist yet:

<!-- py: 3.14+ -->
```python
from annotationlib import Format, get_annotations


def make_node() -> Node:                 # Node does not exist yet
    ...


print(get_annotations(make_node, format=Format.STRING))
```

```output
{'return': 'Node'}
```

> [!WARNING]
> Hints can change behaviour because libraries read them: a dataclass turns annotated class attributes into fields, and a validation library may reject a call that plain Python would accept. A wrong or sloppy hint is therefore not harmless documentation.

> [!TIP]
> Validate data where it enters your program (user input, files, model output) and let the type checker verify the code inside. Checking types in every function with `isinstance` makes code slow and noisy ([chapter 11](#11-production-grade-practices-production)).

> [!IMPORTANT]
> Interview: "Are type hints enforced?" No. CPython stores them and ignores them at runtime. Static checkers read them before the program runs, and libraries can read them at runtime and enforce them on purpose.

### Checking types with mypy and Pyright

A *static type checker* reads your code without running it and reports places where the types do not fit, like a spell checker for types. *mypy* is the long-established checker; *Pyright* is another widely used one, and the Pylance extension in VS Code is built on it, so you see the same kind of errors as you type. Install and run mypy like any other package (on macOS and Linux outside a virtual environment type `python3` instead of `python`, as in [chapter 0](#0-setup-for-this-section)):

```powershell
python -m pip install mypy
python -m mypy demo.py
```

```bash
python -m pip install mypy
python -m mypy demo.py
```

The file below contains two real bugs. The first function forgets that `text` can be `None`, so it would crash with an `AttributeError` for that input. The call to `double` passes a string where an integer is expected: Python happily returns `'abab'`, a wrong kind of answer, without any error. The checker finds both without running anything:

<!-- file: demo.py -->
```python
def double(x: int) -> int:
    return x * 2


def first_word(text: str | None) -> str:
    return text.split()[0]


print(double("ab"))
print(first_word("hello world"))
```

<!-- requires: mypy -->
<!-- run: mypy demo.py -->
<!-- exit: 1 -->
```output
demo.py:6: error: Item "None" of "str | None" has no attribute "split"  [union-attr]
demo.py:9: error: Argument 1 to "double" has incompatible type "str"; expected "int"  [arg-type]
Found 2 errors in 1 file (checked 1 source file)
```

The bracketed code at the end of each message (`[union-attr]`) names the rule. The exact wording depends on your mypy version. A few habits make checkers pay off:

- Start with public functions and module boundaries, then widen. Checkers support gradual adoption: unannotated code is checked loosely.
- Use `--strict` for new code, or set it in `pyproject.toml` under `[tool.mypy]`.
- Write `# type: ignore[arg-type]` with the rule code and a reason, never a bare ignore.
- Use `reveal_type(x)` while debugging: the checker prints the type it inferred (it is for checkers only; do not leave it in code you run).

> [!WARNING]
> A checker only sees types, not runtime values. `json.loads` returns `Any`, so everything derived from it is unchecked until you validate it, and every `Any` or `# type: ignore` is a place where the checker stops helping.

> [!TIP]
> Run the checker in continuous integration and in your editor so a type error fails the build instead of a user's request (tutorial 11 shows the setup).

> [!IMPORTANT]
> Interview: "If hints are not enforced, why write them?" They document the code, power editor autocomplete, let a static checker find a whole class of bugs before the program runs, and are read by libraries such as validation and serialization tools.

## 11. Production-grade practices (Production)

The earlier chapters taught how functions work. This chapter is opinionated: it lists habits that keep functions easy to read, test and change once the code runs in production. Each rule is small; together they remove most surprises. *Testability* is the payoff: pure functions and injected dependencies are tested with plain data and fakes, as the examples show.

| Rule | In one sentence | Section |
| --- | --- | --- |
| Small and pure | one job per function, input and output only at the edges | [Small functions](#small-functions-one-job-a-pure-core-and-a-thin-shell) |
| Clear signatures | options are keyword-only, no boolean traps | [Signature design](#signature-design-keyword-only-options-and-no-boolean-traps) |
| Honest docstrings | say what, units and what is raised; do not repeat the types | [Docstrings](#docstrings-that-earn-their-keep) |
| Validate at the boundary | check untrusted data once, with exceptions | [Validate input](#validate-input-at-the-boundary) |
| One error style | raise for failures, return values for normal outcomes | [Raise or return](#raise-or-return-choosing-an-error-handling-style) |
| Idempotent | a retry must not repeat the effect | [Idempotent functions](#idempotent-functions) |
| No hidden inputs | pass the clock, the client and the settings in | [Global state](#avoid-global-state-pass-dependencies-in) |
| Log, do not print | levels, logger names, one configuration point | [Logging](#logging-inside-functions) |
| Measure first | `timeit` before micro-optimizing | [Performance](#performance-call-overhead-and-measuring-with-timeit) |
| Deprecate before removing | warn for a release, then remove | [Deprecation](#deprecating-a-parameter-or-a-function) |

### Small functions, one job: a pure core and a thin shell

A function should do one thing, and its name should say what. The most useful way to split work is by *kind*. *Pure* functions compute an answer from their arguments and touch nothing else (see [side effects and pure functions](#side-effects-and-pure-functions)). A thin *shell* does the input and output (files, network, printing) and calls the pure functions. Think of a kitchen: the recipes are pure, and the cook who fetches the ingredients and serves the table is the shell. Pure functions are easy to test, cache and reuse, and the shell is too small to hide many bugs. "Small enough" is about responsibility, not line count (see [naming and size guidance](#naming-and-size-guidance)).

```python
total = 0


def add_impure(x):
    global total
    total += x                 # hidden state: the result depends on earlier calls
    return total


def add_pure(total, x):
    return total + x           # same inputs, same output, nothing else changes


print(add_impure(5), add_impure(5))
print(add_pure(0, 5), add_pure(0, 5))
```

```output
5 10
5 5
```

A realistic split is evaluating model predictions stored as JSON lines. Parsing and the metric are pure; only `evaluate_file` touches the disk:

```python
import json
import tempfile
from pathlib import Path


def parse_predictions(lines):
    """Pure: turn JSON lines into (label, prediction) pairs; blank lines are skipped."""
    rows = [json.loads(line) for line in lines if line.strip()]
    return [(row["label"], row["prediction"]) for row in rows]


def accuracy(pairs):
    """Pure: the fraction of pairs where label and prediction agree (0.0 if there are none)."""
    return sum(label == guess for label, guess in pairs) / len(pairs) if pairs else 0.0


def evaluate_file(path):
    """Thin shell: all file access lives here, the logic lives in the pure functions."""
    with open(path, encoding="utf-8") as handle:
        return accuracy(parse_predictions(handle))


sample = ['{"label": "cat", "prediction": "cat"}', "", '{"label": "dog", "prediction": "cat"}']
assert parse_predictions(sample) == [("cat", "cat"), ("dog", "cat")]     # tests need no files
assert accuracy(parse_predictions(sample)) == 0.5
assert accuracy([]) == 0.0
print("tests passed")

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "predictions.jsonl"
    path.write_text("\n".join(sample), encoding="utf-8")
    print(evaluate_file(path))
```

```output
tests passed
0.5
```

> [!WARNING]
> A function is only pure if it also leaves its arguments alone: sorting or appending to a list that the caller passed in is a side effect. Do not over-split either: dozens of one-line helpers make a program harder to follow than one clear 15-line function.

> [!TIP]
> Pure functions are the easiest to cache ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)), to run in parallel and to test. Keep the shell so thin that a short manual run covers it.

> [!IMPORTANT]
> Interview: "How do you make code testable?" Separate pure logic from input and output, give each function one job, and pass dependencies in (see the section on global state).

### Signature design: keyword-only options and no boolean traps

Call sites are read far more often than definitions are written. A *boolean trap* is a call such as `export(rows, True, False)` whose meaning cannot be read without opening the definition. Make options keyword-only (see [keyword-only parameters](#keyword-only-parameters)) so that every call names what it sets:

```python
def export(rows, *, header=True, sort_rows=False, limit=None):
    """Return CSV-like lines for rows (tuples)."""
    rows = sorted(rows) if sort_rows else list(rows)
    lines = ["id,name"] if header else []
    lines += [",".join(map(str, row)) for row in rows[:limit]]
    return lines


rows = [(2, "bo"), (1, "al")]
print(export(rows, sort_rows=True, header=False))
try:
    export(rows, True, False)                  # which flag is which? Python refuses the call
except TypeError as exc:
    print("TypeError:", exc)
```

```output
['1,al', '2,bo']
TypeError: export() takes 1 positional argument but 3 were given
```

When a function has many options, group them in one small immutable object. Modes are a closed set of values, so `Literal` (or an enum) is better than a free string or a boolean:

```python
from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class GenerationConfig:
    temperature: float = 0.2
    max_tokens: int = 256
    mode: Literal["chat", "completion"] = "chat"


def generate(prompt, config=None):
    if config is None:                         # None sentinel: no shared default object
        config = GenerationConfig()
    return f"[{config.mode}] t={config.temperature} max={config.max_tokens}: {prompt}"


print(generate("hi"))
print(generate("hi", GenerationConfig(temperature=0.0, mode="completion")))
```

```output
[chat] t=0.2 max=256: hi
[completion] t=0.0 max=256: hi
```

A few more habits keep signatures stable and readable:

- Put required inputs first, then optional ones as keyword-only parameters with defaults.
- Use immutable defaults (`None`, numbers, strings, tuples, frozen dataclasses), as in [chapter 3](#3-the-mutable-default-argument-trap-intermediate).
- Group related options once there are more than about five parameters.
- Return one kind of thing: not a list for one flag value and a string for another.
- Make a parameter positional-only with `/` when its name should not become part of the public API (see [positional-only parameters](#positional-only-parameters)).

> [!WARNING]
> Changing a public signature breaks callers. Add new options as keyword-only parameters with defaults, never reorder positional parameters, and rename through a deprecation period (last section of this chapter).

> [!TIP]
> Prefer `Literal` types or enums for modes: a type checker then rejects `mode="chta"` before it reaches production.

> [!IMPORTANT]
> Interview (M4): keyword-only (`*`) and positional-only (`/`) parameters exist to make calls readable and to let an API evolve (you can rename a positional-only parameter or add a keyword-only one without breaking callers).

### Docstrings that earn their keep

A docstring is the manual page of a function, written for the person who calls it. The standard (PEP 257) asks for a one-line summary in the imperative mood ("Return ...", not "Returns ..."), a blank line, then details. Describe what the types cannot say: units, valid ranges, what is returned for edge cases, what is raised and when, side effects, and whether the function is idempotent or thread-safe. Do not repeat the type hints and do not narrate the code. [Chapter 1](#docstrings-and-help) shows the Google, NumPy and reST styles and `help()`; pick one style per project and stay with it:

```python
import inspect


def truncate_tokens(tokens, limit, *, keep="head"):
    """Return at most `limit` tokens.

    Args:
        tokens: Sequence of tokens; it is not modified.
        limit: Maximum number of tokens to keep; must be >= 0.
        keep: "head" keeps the first tokens, "tail" keeps the last ones.

    Returns:
        A new list with at most `limit` items.

    Raises:
        ValueError: If `limit` is negative or `keep` is not "head" or "tail".
    """
    if limit < 0:
        raise ValueError("limit must be >= 0")
    if keep == "head":
        return list(tokens[:limit])
    if keep == "tail":
        return list(tokens[max(len(tokens) - limit, 0):])
    raise ValueError(f"keep must be 'head' or 'tail', not {keep!r}")


print(inspect.getdoc(truncate_tokens).splitlines()[0])
print(truncate_tokens(["a", "b", "c"], 2), truncate_tokens(["a", "b", "c"], 2, keep="tail"))
```

```output
Return at most `limit` tokens.
['a', 'b'] ['b', 'c']
```

Examples in a docstring that start with `>>>` can be run as tests with `python -m doctest`, which keeps them honest (tutorial 11 covers testing).

> [!WARNING]
> A docstring that no longer matches the code is worse than none. Interpreters started with `-OO` strip docstrings, so never put logic in them or read them at runtime for behaviour.

> [!TIP]
> A one-line docstring is enough for a small private helper. Spend the words on public functions, on surprises (side effects, units, ordering) and on the reason a function exists. Explain *why* in comments, and *how to use it* in the docstring.

> [!IMPORTANT]
> Interview: a docstring documents how to use a function (it is stored in `__doc__` and shown by `help()`); a comment explains why the code is written the way it is.

### Validate input at the boundary

A *boundary* is the place where data from outside enters your program: an HTTP request, command-line arguments, a file, an environment variable, the text a model returns. Check that data once, there, turn it into a trusted shape, and let the code inside assume it. Think of airport security: you screen people at the gate, not at every door in the building. Validate with explicit exceptions, not with `assert`: assertions are for impossible states and they disappear when Python runs with `-O`:

```python
import subprocess
import sys

code = "assert False, 'bad input'\nprint('the assert was skipped')"
normal = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
optimized = subprocess.run([sys.executable, "-O", "-c", code], capture_output=True, text=True)
print("without -O the assert fails:", "AssertionError" in normal.stderr)
print("with -O:", optimized.stdout.strip())
```

```output
without -O the assert fails: True
with -O: the assert was skipped
```

A realistic boundary function turns an untrusted dictionary (for example parsed JSON) into a frozen dataclass and raises `ValueError` with a precise message. Everything after it works with a trusted object:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class ChatRequest:
    prompt: str
    temperature: float
    max_tokens: int


def parse_request(payload):
    """Validate an untrusted dict once and return a trusted ChatRequest."""
    prompt = payload.get("prompt")
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("prompt must be a non-empty string")
    temperature = payload.get("temperature", 0.2)
    if isinstance(temperature, bool) or not isinstance(temperature, (int, float)) or not 0 <= temperature <= 2:
        raise ValueError("temperature must be a number between 0 and 2")
    max_tokens = payload.get("max_tokens", 256)
    if isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or max_tokens < 1:
        raise ValueError("max_tokens must be a positive integer")
    return ChatRequest(prompt.strip(), float(temperature), max_tokens)


def answer(request):                       # no checks here: the request is already trusted
    return f"({request.temperature}) {request.prompt.upper()}"


print(answer(parse_request({"prompt": " hello "})))
for bad in ({"prompt": ""}, {"prompt": "hi", "temperature": 9}, {"prompt": "hi", "max_tokens": "10"}):
    try:
        parse_request(bad)
    except ValueError as exc:
        print("ValueError:", exc)
```

```output
(0.2) HELLO
ValueError: prompt must be a non-empty string
ValueError: temperature must be a number between 0 and 2
ValueError: max_tokens must be a positive integer
```

The `isinstance(..., bool)` checks matter: `True` is an `int` in Python, so without them `max_tokens=True` would pass as `1`.

> [!CAUTION]
> Everything that crosses a boundary is untrusted, including the JSON or the tool-call arguments that a language model produces. Validate model output exactly like user input before you act on it (run a tool, build a query, write a file).

> [!WARNING]
> Do not use `assert` to validate input: `python -O` removes it. Do not scatter the same checks through every inner function either; duplicated checks drift apart and give inconsistent messages.

> [!TIP]
> For large schemas use a validation library; for a few fields, explicit checks like the above are fine. Return a typed object (here a dataclass) so that the rest of the code is checked by the type checker. When users submit forms, collect all problems instead of stopping at the first.

> [!IMPORTANT]
> Interview: "Where should validation happen?" At the boundary, once, with exceptions rather than `assert`; inner functions then rely on the contract.

### Raise or return? Choosing an error-handling style

When a function cannot produce its normal result, it has choices. The table lists them; pick one style per function and document it:

| Style | Use it when | Example |
| --- | --- | --- |
| raise an exception | the caller cannot sensibly continue: bad input, broken contract, failed operation | `int("x")`, `d["missing"]` |
| return `None` or a default | absence is normal and frequent | `dict.get`, `re.match` |
| return a result object | you process many items and a failure is data, not an emergency | the `Parsed` class below |
| mixed returns or error codes (`-1`, `"error: ..."`) | avoid in Python: callers forget to check them | |

Python style prefers *EAFP* ("easier to ask forgiveness than permission": try the operation and handle the exception) over *LBYL* ("look before you leap": check first), which also avoids races between the check and the use.

```python
from dataclasses import dataclass


def get_user(users, name):
    """Raises KeyError: a missing user is an error the caller must handle."""
    return users[name]


def find_user(users, name):
    """Returns None: a missing user is a normal outcome."""
    return users.get(name)


@dataclass(frozen=True)
class Parsed:
    value: int | None = None
    error: str | None = None


def parse_score(text):
    """Returns a Parsed result: bad rows are expected when processing many rows."""
    try:
        return Parsed(value=int(text))
    except ValueError:
        return Parsed(error=f"not a number: {text!r}")


users = {"ada": 1}
print(find_user(users, "bob"))
try:
    get_user(users, "bob")
except KeyError as exc:
    print("KeyError:", exc)

results = [parse_score(text) for text in ["7", "x", "9"]]
print([r.value for r in results if r.error is None], [r.error for r in results if r.error])
```

```output
None
KeyError: 'bob'
[7, 9] ["not a number: 'x'"]
```

> [!WARNING]
> `except Exception: pass` hides bugs; catch the narrowest exception you can handle and let the rest propagate. Returning `None` is ambiguous when `None` can also be a valid result: use a sentinel for "not found" (see [chapter 3](#3-the-mutable-default-argument-trap-intermediate)) or raise.

> [!TIP]
> Document what a function raises in its docstring (a `Raises:` section), and raise specific built-in exceptions (`ValueError`, `KeyError`, `TypeError`) or your own subclass, not bare `Exception` (tutorial 06 covers exception design).

> [!IMPORTANT]
> Interview: "Exception or return value?" Raise when the caller cannot continue or must not ignore the problem; return a value when the outcome is normal. Mention EAFP.

### Idempotent functions

A function is *idempotent* when calling it twice with the same input has the same effect as calling it once. Networks fail and callers retry, so an operation that charges a card or inserts a row twice on retry is a bug. Think of an elevator button: pressing it five times does not call five elevators. Prefer "set" to "add" and "upsert" (insert or update) to "insert":

```python
def set_flag(state, value):
    state["flag"] = value                      # idempotent: repeating it changes nothing
    return state


def add_credit(state, amount):
    state["credit"] = state.get("credit", 0) + amount    # not idempotent: every call adds
    return state


a, b = {}, {}
for _ in range(2):                             # a retry runs the same call twice
    set_flag(a, True)
    add_credit(b, 10)
print(a, b)
```

```output
{'flag': True} {'credit': 20}
```

Some actions cannot be naturally idempotent (starting a paid batch job). Make them idempotent with an *idempotency key*: the caller sends a unique key with the request, and the service stores the result under that key and returns it for any repeat:

```python
class FakeBatchAPI:
    """Pretend service that bills for every job it actually runs."""

    def __init__(self):
        self.results = {}                      # idempotency key -> stored result
        self.charges = 0

    def submit(self, key, prompt):
        if key in self.results:                # a retry: return the stored result, bill nothing
            return self.results[key]
        self.charges += 1
        self.results[key] = f"result for {prompt!r}"
        return self.results[key]


api = FakeBatchAPI()
first = api.submit("job-42", "summarize")
retry = api.submit("job-42", "summarize")      # the client never saw the first reply and retried
print(first == retry, "charges:", api.charges)
```

```output
True charges: 1
```

> [!WARNING]
> Check-then-store is only safe if it is atomic. With several threads or processes, two requests with the same key can both pass the check; use a lock or a unique constraint in the database. Idempotency also needs the stored key to outlive the retries (and to expire eventually).

> [!TIP]
> Derive the key from the content (a hash of the request) or from a job id you control, and tell callers in the docstring that retries are safe. Retry wrappers ([chapter 12](#12-ai-engineers-lens)) are only safe around idempotent calls.

> [!IMPORTANT]
> Interview: idempotent means "same effect when repeated". `PUT`, `set` and `upsert` are idempotent; `POST`, `append` and `+= 1` are not, unless you add an idempotency key.

### Avoid global state: pass dependencies in

Hidden inputs make a function unpredictable and hard to test: module-level variables, the current time, random numbers, environment variables, a shared network client. Make them parameters instead. This is *dependency injection*, and in Python it often just means passing a function: `now=time.time`, `sleep=time.sleep`, `llm=client.complete`. Production code uses the real default; tests pass a fake. Think of a lamp with a plug: it works with whatever power source you connect.

```python
import time


def is_expired(created_at, ttl, now=time.time):
    return now() - created_at > ttl


assert is_expired(100, 60, now=lambda: 200)           # a fake clock: no waiting, no flakiness
assert not is_expired(100, 60, now=lambda: 150)
print("tests pass without waiting for real time")
print(isinstance(is_expired(time.time(), 60), bool))  # the default still uses the real clock
```

```output
tests pass without waiting for real time
True
```

A realistic case is a retry wrapper around a flaky API. Both the client and the `sleep` function are injected, so the test runs instantly and checks the exact delays:

```python
import time


class FlakyAPI:
    """Fake client: fails twice, then answers."""

    def __init__(self):
        self.calls = 0

    def complete(self, prompt):
        self.calls += 1
        if self.calls < 3:
            raise ConnectionError("temporary failure")
        return f"echo: {prompt}"


def call_with_retry(fn, *args, attempts=3, base_delay=1.0, sleep=time.sleep):
    """Call fn(*args), retrying on ConnectionError with doubling delays."""
    for attempt in range(1, attempts + 1):
        try:
            return fn(*args)
        except ConnectionError:
            if attempt == attempts:
                raise
            sleep(base_delay * 2 ** (attempt - 1))


slept = []                                     # the fake sleep records the delays and never waits
api = FlakyAPI()
print(call_with_retry(api.complete, "hi", sleep=slept.append))
print("calls:", api.calls, "delays:", slept)
assert api.calls == 3 and slept == [1.0, 2.0]

try:
    call_with_retry(FlakyAPI().complete, "hi", attempts=2, sleep=slept.append)
except ConnectionError:
    print("gave up after 2 attempts")
```

```output
echo: hi
calls: 3 delays: [1.0, 2.0]
gave up after 2 attempts
```

> [!WARNING]
> Pass the function, not its result: `def f(created_at=time.time())` evaluates the call once, when the function is defined (see [chapter 3](#3-the-mutable-default-argument-trap-intermediate)), so every later call sees the same frozen time. Mutable module-level state and `global` statements are the other common culprits: they make results depend on call order and break tests that run in a different order.

> [!TIP]
> Wire dependencies together once, in `main`, and pass them down: functions receive callables, classes receive collaborators in `__init__`. Annotate them with a small `Protocol` ([chapter 10](#10-type-hints-for-functions-intermediate)) so that real clients and fakes both fit.

> [!IMPORTANT]
> Interview: "What is dependency injection in Python?" Passing what a function needs (a clock, a client, a settings object, a function) as an argument instead of reaching for a global. It is what makes a unit test fast and deterministic.

### Logging inside functions

Use the `logging` module, not `print`, in code that other code calls. Messages get a level (`debug`, `info`, `warning`, `error`), a name that says where they came from, and a destination that the *application* chooses once at startup. A function only emits messages; it does not decide where they go. Create one logger per module with `logging.getLogger(__name__)` and pass the values as arguments (`logger.info("parsed %d rows", n)`) so the text is built only if the level is enabled. `logger.exception` inside an `except` block records the traceback too:

```python
import logging
import sys

logger = logging.getLogger(__name__)             # one logger per module


def parse(lines):
    rows = [line.split(",") for line in lines if line.strip()]
    logger.info("parsed %d rows", len(rows))     # built only if INFO is enabled
    logger.debug("first row: %s", rows[:1])      # hidden at INFO level
    return rows


def ratio(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        logger.exception("ratio(%r, %r) failed", a, b)   # message plus traceback
        return None


# The application configures logging once, at startup (a library never does this):
logging.basicConfig(level=logging.INFO, stream=sys.stdout, format="%(levelname)s %(name)s: %(message)s")
parse(["a,b", "", "c,d"])
ratio(1, 0)
```

```output
INFO __main__: parsed 2 rows
ERROR __main__: ratio(1, 0) failed
Traceback (most recent call last):
...
ZeroDivisionError: division by zero
```

> [!CAUTION]
> Never log secrets (API keys, tokens, passwords) or raw personal data, and be careful with full prompts and model outputs: logs are copied to many systems and kept for a long time.

> [!WARNING]
> `print` cannot be silenced, filtered or redirected per module. `logger.info(f"...")` builds the string even when INFO is off, so pass arguments instead of an f-string in hot paths. Logging an exception and then re-raising it often reports it twice: log at the place that handles it.

> [!TIP]
> Log at boundaries (a job starts, a retry happens, a request fails) and include identifiers such as a job id; avoid logging inside tight loops. Tutorial 11 covers handlers, formatters and `dictConfig`.

> [!IMPORTANT]
> Interview: "`print` versus `logging`?" Logging has levels, names, handlers and formatting, is configured in one place, and costs almost nothing when disabled. Libraries must not configure it.

### Performance: call overhead and measuring with `timeit`

Calling a function costs time: Python builds a frame and passes the arguments. In a hot loop that runs millions of times, calling a tiny function per item is measurably slower than writing the expression inline. But guessing is unreliable, and clarity usually matters more. The rule is: measure first, fix the biggest cost, and prefer a better algorithm or data structure over micro-tweaks. `timeit` runs a function many times. Other programs on the machine only ever make a run slower, never faster, so the smallest time of several repeats is the best estimate. Time the two candidates in alternation so that any background noise hits both alike:

```python
import timeit


def add(a, b):
    return a + b


def with_calls(n=20_000):
    total = 0
    for i in range(n):
        total = add(total, i)
    return total


def inlined(n=20_000):
    total = 0
    for i in range(n):
        total = total + i
    return total


def compare(slow, fast, repeats=7, number=20):
    """Return best_time(slow) / best_time(fast), timing the two in alternation."""
    best_slow = best_fast = float("inf")
    for _ in range(repeats):
        best_slow = min(best_slow, timeit.timeit(slow, number=number))
        best_fast = min(best_fast, timeit.timeit(fast, number=number))
    return best_slow / best_fast


assert with_calls() == inlined()
print("a function call per item is slower:", compare(with_calls, inlined) > 1.2)
```

```output
a function call per item is slower: True
```

A classic trick is to cache attribute lookups in local variables before a loop. Measure it before you adopt it. Always compare equivalent code and check that the results are identical:

```python
import math
import timeit


def attribute_lookup(xs):
    out = []
    for x in xs:
        out.append(math.sqrt(x))
    return out


def local_names(xs):
    out = []
    append, sqrt = out.append, math.sqrt         # look the names up once, outside the loop
    for x in xs:
        append(sqrt(x))
    return out


xs = list(range(20_000))
assert attribute_lookup(xs) == local_names(xs)


def compare(slow, fast, repeats=7, number=20):
    """Return best_time(slow) / best_time(fast), timing the two in alternation."""
    best_slow = best_fast = float("inf")
    for _ in range(repeats):
        best_slow = min(best_slow, timeit.timeit(slow, number=number))
        best_fast = min(best_fast, timeit.timeit(fast, number=number))
    return best_slow / best_fast


ratio = compare(lambda: attribute_lookup(xs), lambda: local_names(xs))
print("local names gain less than 50 percent:", ratio < 1.5)
```

```output
local names gain less than 50 percent: True
```

In the runs used for this tutorial the gain from local names was only a few percent on Python 3.12 and 3.15, far less than older advice suggests, while the function-call version was roughly twice as slow. Results differ between machines and Python versions, so measure on the one you deploy.

> [!WARNING]
> Do not trade readability for speed before profiling shows where the time goes. Timing a single run with `time.time()` is noisy; use `timeit` (or `python -m timeit` for one-liners) and compare several repeats.

> [!TIP]
> The big wins are usually elsewhere: a better algorithm, avoiding repeated work with a cache ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)), using built-ins that run in C (`sum`, `sorted`, `str.join`), and batching I/O. To find the slow part of a whole program use a profiler (tutorial 11).

> [!IMPORTANT]
> Interview: "Is a function call expensive in Python?" It has a real cost (a frame and argument passing), which matters only in hot loops; measure with `timeit` instead of guessing.

### Deprecating a parameter or a function

You cannot just remove or rename something public: callers break. A *deprecation* is a warning period. Keep the old name working, emit a `DeprecationWarning` that points at the caller's line, say what to use instead and when the old one goes away, and remove it in a later release. Think of a "road closed ahead" sign. `stacklevel=2` makes the warning blame the caller instead of your function:

```python
import warnings


def normalize(text, *, lowercase=True, lower=None):
    """Normalize text. `lower` is the old name of `lowercase` and will be removed in 2.0."""
    if lower is not None:
        warnings.warn(
            "'lower' is deprecated; use 'lowercase'",
            DeprecationWarning,
            stacklevel=2,                      # blame the caller's line, not this one
        )
        lowercase = lower
    return text.lower() if lowercase else text


with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")            # record every warning (the defaults hide many)
    print(normalize("Hello", lower=False))
print(caught[0].category.__name__, "-", caught[0].message, "-", caught[0].filename == __file__)
```

```output
Hello
DeprecationWarning - 'lower' is deprecated; use 'lowercase' - True
```

To deprecate a whole function, **[3.13+]** `warnings.deprecated` is a decorator that emits the warning on every call and records the message in `__deprecated__`:

<!-- py: 3.13+ -->
```python
import warnings
from warnings import deprecated


@deprecated("use new_api() instead")
def old_api():
    return 1


with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    old_api()
print(caught[0].category.__name__, "-", caught[0].message)
print(old_api.__deprecated__)
```

```output
DeprecationWarning - use new_api() instead
use new_api() instead
```

On Python 3.12 write the small decorator yourself. It also shows why `functools.wraps` matters:

```python
import functools
import warnings


def deprecated(message):
    """Minimal stand-in for warnings.deprecated (Python 3.13+)."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            warnings.warn(f"{func.__name__} is deprecated: {message}", DeprecationWarning, stacklevel=2)
            return func(*args, **kwargs)
        return wrapper
    return decorator


@deprecated("use new_api() instead")
def old_api():
    return 1


with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    old_api()
print(caught[0].category.__name__, "-", caught[0].message)
```

```output
DeprecationWarning - old_api is deprecated: use new_api() instead
```

> [!WARNING]
> By default Python shows a `DeprecationWarning` only when it is attributed to code in `__main__`, so without `stacklevel=2` your users never see it. Test runners such as pytest display them, and `python -W error::DeprecationWarning` turns them into errors, which is how you find them in a build. Use `FutureWarning` for warnings aimed at end users of an application.

> [!TIP]
> Announce the removal version in the message and the changelog, keep the deprecated path covered by a test that expects the warning, and remove it when you said you would.

> [!IMPORTANT]
> Interview: "How do you rename a parameter without breaking callers?" Accept both names for a release, warn when the old one is used (`stacklevel=2`), then remove it. A `None` default or a sentinel tells you the old name was not passed.

## 12. AI engineer's lens

This chapter applies the earlier chapters to five small jobs that AI engineers do all the time. Every example is a complete program that uses only the standard library and a fake model, so it runs offline and prints the same output every time.

### Describing functions to a model: a tool description

A **tool-calling** (function-calling) API does not run your code. You send the model a description of each function (name, purpose and parameters as a JSON Schema). It answers with text such as `{"name": ..., "arguments": {...}}`, and your program decides whether to run it. Everything the description needs is already in the function: its name, its docstring and its [signature](#inspecting-a-signature-with-inspectsignature) with [type hints](#10-type-hints-for-functions-intermediate).

```python
import inspect
import json
from typing import get_type_hints

JSON_TYPES = {int: "integer", float: "number", str: "string", bool: "boolean"}


def describe(fn):
    """Build the description a model API asks for from the function itself."""
    hints = get_type_hints(fn)
    params = inspect.signature(fn).parameters
    return {
        "name": fn.__name__,
        "description": inspect.getdoc(fn),
        "parameters": {
            "type": "object",
            "properties": {name: {"type": JSON_TYPES[hints[name]]} for name in params},
            "required": [name for name, p in params.items() if p.default is p.empty],
        },
    }


def convert_temperature(value: float, unit: str = "C") -> float:
    """Convert a temperature between Celsius (C) and Fahrenheit (F)."""
    return value * 9 / 5 + 32 if unit == "C" else (value - 32) * 5 / 9


print(json.dumps(describe(convert_temperature)))
reply = '{"name": "convert_temperature", "arguments": {"value": 100, "unit": "C"}}'
call = json.loads(reply)                      # the model's tool call arrives as text
print(convert_temperature(**call["arguments"]))
```

```output
{"name": "convert_temperature", "description": "Convert a temperature between Celsius (C) and Fahrenheit (F).", "parameters": {"type": "object", "properties": {"value": {"type": "number"}, "unit": {"type": "string"}}, "required": ["value"]}}
212.0
```

`required` holds the parameters without defaults, and `**call["arguments"]` [unpacks](#unpacking-into-calls--and-) the JSON object into keyword arguments. [Chapter 13](#13-capstone-project) grows this into a registry that also validates the arguments.

### Feature pipelines: compose steps, bind options with `partial`

Preparing text for a model is a chain of small steps. `pipe` is the left-to-right cousin of the [`compose` from chapter 7](#function-composition), and `partial` fixes the extra argument of `truncate` so that every step takes one value and returns one value.

```python
import re
from functools import partial, reduce


def pipe(*steps):
    """pipe(f, g, h)(x) == h(g(f(x))): the steps run left to right."""
    return lambda value: reduce(lambda acc, step: step(acc), steps, value)


def normalize(text):
    return " ".join(text.lower().split())


def tokenize(text):
    return re.findall(r"[a-z0-9']+", text)


def truncate(tokens, max_tokens):
    return tokens[:max_tokens]


prepare = pipe(normalize, tokenize, partial(truncate, max_tokens=6))   # partial: one value in, one out

print(prepare("  Functions ARE objects:   pass them, return them, store them!  "))
assert tokenize("a b") == ["a", "b"]                        # every stage is testable on its own
assert truncate(["a", "b", "c"], 2) == ["a", "b"]
```

```output
['functions', 'are', 'objects', 'pass', 'them', 'return']
```

### Caching expensive calls: a fake embedding with `lru_cache`

An **embedding** is a list of floats that represents a piece of text. Real ones come from a paid API call, so identical text should be embedded once. `lru_cache` ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)) stores one result per distinct argument. Cache only pure functions and return immutable values (a tuple here), or one caller can change what every later caller receives. A production cache also puts the model name in its key, because another model returns different vectors.

```python
import hashlib
import math
from functools import lru_cache


@lru_cache(maxsize=1024)
def embed(text):
    """Fake embedding: four floats in [-1, 1) taken from a SHA-256 hash (deterministic, no network)."""
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    return tuple(round((byte - 128) / 128, 3) for byte in digest[:4])      # a tuple: safe to share


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


queries = ["reset my password", "refund policy", "reset my password", "reset my password"]
vectors = [embed(query) for query in queries]
print(vectors[0])
print(round(cosine(vectors[0], vectors[1]), 3), round(cosine(vectors[0], vectors[2]), 3))
info = embed.cache_info()
print(f"{len(queries)} requests -> {info.misses} real embedding calls, {info.hits} cache hits")
```

```output
(0.281, 0.062, -0.945, -0.406)
0.385 1.0
4 requests -> 2 real embedding calls, 2 cache hits
```

### Hooks in a training loop

A **hook** (callback) is a function you hand to a loop so that the loop can call you at fixed moments. A [closure](#closures-with-private-state-nonlocal-and-make_counter) gives a hook memory without a class: `make_early_stopping` keeps `best` and `waited` between calls.

```python
def make_early_stopping(patience):
    best, waited = float("inf"), 0

    def hook(step, loss):
        nonlocal best, waited
        if loss < best:
            best, waited = loss, 0
        else:
            waited += 1
        return waited >= patience                      # True asks the loop to stop

    return hook


def train(losses, hooks):
    """Replay a fake loss curve and call every hook after each step."""
    for step, loss in enumerate(losses, start=1):
        stop = False
        for hook in hooks:
            stop = bool(hook(step, loss)) or stop      # every hook runs, even after one asks to stop
        if stop:
            return step
    return len(losses)


history = []
curve = [1.0, 0.7, 0.55, 0.5, 0.52, 0.53, 0.54, 0.4]
hooks = [lambda step, loss: history.append(loss), make_early_stopping(patience=3)]
print("stopped after step", train(curve, hooks), "| recorded", len(history), "losses")
```

```output
stopped after step 7 | recorded 7 losses
```

The loop stops at step 7 and never sees the better loss at step 8. That is the price of patience, and the reason `patience` is a parameter.

### Retrying flaky calls with a higher-order function

A **higher-order function** takes or returns functions. `retrying` takes a function and returns a more reliable one that retries only the exceptions you list, waiting twice as long after each failure (**exponential backoff**). `functools.wraps` copies the original name and docstring, and `sleep` is injected so the demo records the delays instead of waiting.

```python
import functools
import time


def retrying(fn, *, retry_on=(TimeoutError,), attempts=3, base_delay=0.5, sleep=time.sleep):
    """Return a version of fn that retries the exceptions listed in retry_on."""

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        for attempt in range(1, attempts + 1):
            try:
                return fn(*args, **kwargs)
            except retry_on:
                if attempt == attempts:
                    raise
                sleep(base_delay * 2 ** (attempt - 1))     # 0.5, 1.0, 2.0, ...

    return wrapper


def make_flaky_model(failures):
    """Fake API: times out `failures` times, then answers."""
    left = failures

    def complete(prompt):
        """Answer a prompt."""
        nonlocal left
        if left > 0:
            left -= 1
            raise TimeoutError("model timed out")
        return f"answer to {prompt!r}"

    return complete


waits = []                                              # the fake sleep records delays and never waits
safe = retrying(make_flaky_model(2), sleep=waits.append)
print(safe("hi"), waits)
print(safe.__name__, "|", safe.__doc__)
try:
    retrying(make_flaky_model(5), attempts=2, sleep=waits.append)("hi")
except TimeoutError:
    print("gave up after 2 attempts")
assert waits == [0.5, 1.0, 0.5]                         # two delays for the first call, one for the second
```

```output
answer to 'hi' [0.5, 1.0]
complete | Answer a prompt.
gave up after 2 attempts
```

> [!WARNING]
> Retry only operations that are safe to repeat; see [idempotent functions](#idempotent-functions). Retrying a call that charges a card or sends an email can do it twice.

> [!IMPORTANT]
> Interview note (H4, M3): registries, pipelines, hooks and retry wrappers all rest on two facts: functions are objects you can pass and return, and closures remember the variables around them.

## 13. Capstone project

You will build the core of every agent: a **tool-calling dispatcher**. A model replies with JSON text such as `{"name": "add", "arguments": {"a": 2, "b": 3}}`. The program must find the matching Python function, check the arguments, call it and return a short text result (an **observation**) for the model to read. It must never crash on bad input, because a model will send bad input. You build it in three steps (register, validate, dispatch) and then see the complete program with its tests.

> [!CAUTION]
> Model output is untrusted input. Only functions you registered can run (an allow-list), arguments are validated before the call, and there is no `eval`, no `getattr` on text from the model and no shell tool. Real agents also need permissions and human approval for tools with side effects.

### Step 1: register functions and build their schemas

`make_registry` returns a private dictionary and a `register` decorator that closes over it, so there is no global state. At registration the decorator reads the signature and the type hints, builds the schema and rejects a tool the model could not call safely (a parameter without a supported hint).

```python
import inspect
import json
from typing import get_type_hints

JSON_TYPES = {int: "integer", float: "number", str: "string", bool: "boolean"}


def make_registry():
    """Return (tools, register): a private dict and the decorator that fills it."""
    tools = {}

    def register(fn):
        hints, params = get_type_hints(fn), inspect.signature(fn).parameters
        if any(hints.get(n) not in JSON_TYPES for n in params):    # fail now, not in the middle of a chat
            raise TypeError(f"{fn.__name__}: every parameter needs a str, int, float or bool hint")
        tools[fn.__name__] = {"fn": fn, "schema": {
            "name": fn.__name__,
            "description": inspect.getdoc(fn),
            "parameters": {
                "type": "object",
                "properties": {n: {"type": JSON_TYPES[hints[n]]} for n in params},
                "required": [n for n, p in params.items() if p.default is p.empty],
            },
        }}
        return fn

    return tools, register


tools, register = make_registry()


@register
def add(a: int, b: int = 1) -> int:
    """Add two integers."""
    return a + b


print(json.dumps(tools["add"]["schema"]["parameters"]))
try:
    register(lambda x: x)
except TypeError as exc:
    print("TypeError:", exc)
```

```output
{"type": "object", "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}}, "required": ["a"]}
TypeError: <lambda>: every parameter needs a str, int, float or bool hint
```

### Step 2: validate the arguments

`validate` compares the arguments with the schema and returns a list of problems instead of raising: an empty list means "go ahead", and the messages are written for the model to read and retry. `matches` handles a classic trap: `bool` is a subclass of `int`, so `True` would otherwise pass as an integer.

```python
def matches(value, json_type):
    expected = {"integer": int, "number": (int, float), "string": str, "boolean": bool}[json_type]
    return isinstance(value, expected) and (json_type == "boolean" or not isinstance(value, bool))


def validate(entry, arguments):
    """Return a list of problems; an empty list means the arguments are acceptable."""
    params = entry["schema"]["parameters"]
    props = params["properties"]
    problems = [f"unexpected argument {n!r}" for n in arguments if n not in props]
    problems += [f"missing argument {n!r}" for n in params["required"] if n not in arguments]
    problems += [f"{n!r} must be {props[n]['type']}, got {type(v).__name__}"
                 for n, v in arguments.items() if n in props and not matches(v, props[n]["type"])]
    return problems


entry = {"schema": {"parameters": {            # what step 1 builds for add(a: int, b: int = 1)
    "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}},
    "required": ["a"],
}}}
for arguments in [{"a": 1}, {}, {"a": "1"}, {"a": True}, {"a": 1, "c": 3}]:
    print(arguments, "->", validate(entry, arguments))
```

```output
{'a': 1} -> []
{} -> ["missing argument 'a'"]
{'a': '1'} -> ["'a' must be integer, got str"]
{'a': True} -> ["'a' must be integer, got bool"]
{'a': 1, 'c': 3} -> ["unexpected argument 'c'"]
```

### Step 3: parse, dispatch and format

`dispatch` is the boundary between untrusted text and your code, so it never raises: every failure becomes `{"ok": False, "error": ...}`. It receives `validate` as a parameter, which lets tests replace it. Here a stand-in accepts everything, so you can see that a tool failure (`1 / 0`) is reported instead of raised. `format_observation` shortens long results to protect the model's context window.

```python
import json


def parse_call(raw):
    """Turn JSON text into (name, arguments), or raise ValueError with a clear message."""
    try:
        call = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON: {exc.msg}") from None
    if not isinstance(call, dict) or not isinstance(call.get("name"), str):
        raise ValueError("a call must be an object with a string 'name'")
    arguments = call.get("arguments", {})
    if not isinstance(arguments, dict):
        raise ValueError("'arguments' must be an object")
    return call["name"], arguments


def dispatch(raw, tools, validate):
    """Run one tool call. Never raises: every failure comes back as data the model can read."""
    try:
        name, arguments = parse_call(raw)
        if name not in tools:
            raise ValueError(f"unknown tool {name!r}; available: {sorted(tools)}")
        problems = validate(tools[name], arguments)
        if problems:
            raise ValueError("; ".join(problems))
    except ValueError as exc:
        return {"ok": False, "error": str(exc)}
    try:
        return {"ok": True, "result": tools[name]["fn"](**arguments)}
    except Exception as exc:                       # a tool can fail in any way: report it, do not crash
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


def format_observation(result, limit=80):
    """The text that goes back to the model, shortened to protect its context window."""
    text = json.dumps(result["result"], default=str) if result["ok"] else "error: " + result["error"]
    return text if len(text) <= limit else text[: limit - 3] + "..."


def add(a, b=1):
    return a + b


def divide(a, b):
    return a / b


def accept_everything(entry, arguments):           # stand-in until step 2's validate is plugged in
    return []


tools = {"add": {"fn": add}, "divide": {"fn": divide}}
for raw in [
    '{"name": "add", "arguments": {"a": 2, "b": 3}}',
    '{"name": "divide", "arguments": {"a": 1, "b": 0}}',
    '{"name": "run_shell", "arguments": {"cmd": "ls"}}',
    "not json at all",
]:
    print(format_observation(dispatch(raw, tools, accept_everything)))
```

```output
5
error: ZeroDivisionError: division by zero
error: unknown tool 'run_shell'; available: ['add', 'divide']
error: invalid JSON: Expecting value
```

### The complete program

The three steps joined, plus `build_tools` and `test_everything`. Save it as `dispatcher.py` and run `python dispatcher.py`: the tests run first, then the demo prints what the model would read.

```python
"""Mini tool-calling dispatcher: register, describe, validate, call, format."""
import inspect
import json
from typing import get_type_hints

JSON_TYPES = {int: "integer", float: "number", str: "string", bool: "boolean"}


def make_registry():
    """Return (tools, register): a private dict and the decorator that fills it."""
    tools = {}

    def register(fn):
        hints, params = get_type_hints(fn), inspect.signature(fn).parameters
        if any(hints.get(n) not in JSON_TYPES for n in params):    # fail now, not in the middle of a chat
            raise TypeError(f"{fn.__name__}: every parameter needs a str, int, float or bool hint")
        tools[fn.__name__] = {"fn": fn, "schema": {
            "name": fn.__name__,
            "description": inspect.getdoc(fn),
            "parameters": {
                "type": "object",
                "properties": {n: {"type": JSON_TYPES[hints[n]]} for n in params},
                "required": [n for n, p in params.items() if p.default is p.empty],
            },
        }}
        return fn

    return tools, register


def matches(value, json_type):
    expected = {"integer": int, "number": (int, float), "string": str, "boolean": bool}[json_type]
    return isinstance(value, expected) and (json_type == "boolean" or not isinstance(value, bool))


def validate(entry, arguments):
    """Return a list of problems; an empty list means the arguments are acceptable."""
    params = entry["schema"]["parameters"]
    props = params["properties"]
    problems = [f"unexpected argument {n!r}" for n in arguments if n not in props]
    problems += [f"missing argument {n!r}" for n in params["required"] if n not in arguments]
    problems += [f"{n!r} must be {props[n]['type']}, got {type(v).__name__}"
                 for n, v in arguments.items() if n in props and not matches(v, props[n]["type"])]
    return problems


def parse_call(raw):
    """Turn JSON text into (name, arguments), or raise ValueError with a clear message."""
    try:
        call = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON: {exc.msg}") from None
    if not isinstance(call, dict) or not isinstance(call.get("name"), str):
        raise ValueError("a call must be an object with a string 'name'")
    arguments = call.get("arguments", {})
    if not isinstance(arguments, dict):
        raise ValueError("'arguments' must be an object")
    return call["name"], arguments


def dispatch(raw, tools, validate=validate):
    """Run one tool call. Never raises: every failure comes back as data the model can read."""
    try:
        name, arguments = parse_call(raw)
        if name not in tools:
            raise ValueError(f"unknown tool {name!r}; available: {sorted(tools)}")
        problems = validate(tools[name], arguments)
        if problems:
            raise ValueError("; ".join(problems))
    except ValueError as exc:
        return {"ok": False, "error": str(exc)}
    try:
        return {"ok": True, "result": tools[name]["fn"](**arguments)}
    except Exception as exc:                       # a tool can fail in any way: report it, do not crash
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


def format_observation(result, limit=80):
    """The text that goes back to the model, shortened to protect its context window."""
    text = json.dumps(result["result"], default=str) if result["ok"] else "error: " + result["error"]
    return text if len(text) <= limit else text[: limit - 3] + "..."


def build_tools():
    tools, register = make_registry()

    @register
    def add(a: int, b: int = 1) -> int:
        """Add two integers."""
        return a + b

    @register
    def divide(a: float, b: float) -> float:
        """Divide a by b."""
        return a / b

    return tools


def test_everything():
    tools = build_tools()

    def call(name, **arguments):
        return dispatch(json.dumps({"name": name, "arguments": arguments}), tools)

    assert tools["add"]["schema"]["parameters"]["required"] == ["a"]
    assert call("add", a=2, b=3) == {"ok": True, "result": 5}
    assert call("add", a=2) == {"ok": True, "result": 3}                # b has a default
    assert call("divide", a=1, b=2) == {"ok": True, "result": 0.5}      # an int is a valid number
    assert call("add", a="2", b=3)["error"] == "'a' must be integer, got str"
    assert call("add", a=True, b=1)["error"] == "'a' must be integer, got bool"
    assert call("add", a=1, b=2, c=3)["error"] == "unexpected argument 'c'"
    assert call("add")["error"] == "missing argument 'a'"
    assert call("divide", a=1, b=0)["error"].startswith("ZeroDivisionError")
    assert call("nope")["error"].startswith("unknown tool 'nope'")
    assert dispatch("{bad", tools)["error"].startswith("invalid JSON")
    assert dispatch('{"name": "add", "arguments": {"a": 1}}', tools, validate=lambda *_: ["stub"])["error"] == "stub"
    assert format_observation({"ok": True, "result": list(range(100))}).endswith("...")
    print("all tests passed")


if __name__ == "__main__":
    test_everything()
    tools = build_tools()
    for raw in [
        '{"name": "add", "arguments": {"a": 2, "b": 3}}',
        '{"name": "add", "arguments": {"a": "2", "b": 3}}',
        '{"name": "divide", "arguments": {"a": 1, "b": 0}}',
        '{"name": "run_shell", "arguments": {"cmd": "ls"}}',
    ]:
        print(format_observation(dispatch(raw, tools)))
```

```output
all tests passed
5
error: 'a' must be integer, got str
error: ZeroDivisionError: division by zero
error: unknown tool 'run_shell'; available: ['add', 'divide']
```

## 14. Solving this section's programming problems

Read the hints one at a time and write your own version before you open the reference solution. Every solution ends with asserts, so you can paste it into a file and run it.

### 1. Memoized Fibonacci

Write `fib(n)` with `fib(0) = 0` and `fib(1) = 1` that stays fast through memoization: `fib(50)` must return `12586269025` instantly.

#### Hints

1. Plain recursion solves the same smaller problems again and again (see [Fibonacci four ways](#fibonacci-four-ways-complexity-compared)). Remembering each answer removes the repetition.
2. You need a dictionary from `n` to `fib(n)` that survives between calls: a closure variable, a decorator or `functools.cache`.
3. Outline: look `n` up in the memo; if it is missing, compute `fib(n - 1) + fib(n - 2)`, store it and return it.

#### Edge cases to test

`n = 0` and `n = 1` (the base cases), a negative `n` (reject it, or the recursion never reaches a base case) and a huge `n` such as 10,000, where recursion hits the recursion limit but a loop does not.

#### Complexity

Memoized: O(n) time and O(n) space, because each value from 0 to n is computed once. The loop: O(n) time and O(1) extra space. Naive recursion: exponential time.

<details>
<summary>Reference solution</summary>

```python
from functools import cache


def make_fib():
    """Hand-made memoization: the dict lives in a closure and survives between calls."""
    memo = {0: 0, 1: 1}

    def fib(n):
        if n < 0:
            raise ValueError("n must be >= 0")
        if n not in memo:
            memo[n] = fib(n - 1) + fib(n - 2)
        return memo[n]

    return fib


@cache
def fib_cached(n):
    return n if n < 2 else fib_cached(n - 1) + fib_cached(n - 2)


def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


fib = make_fib()
print(fib(50), fib_cached(50), fib_loop(50))
assert [fib(n) for n in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
assert fib(50) == fib_cached(50) == fib_loop(50) == 12586269025
assert all(fib(n) == fib_loop(n) for n in range(300))
assert len(str(fib_loop(10_000))) == 2090           # too deep for recursion, fine for the loop
try:
    fib(-1)
except ValueError:
    pass
else:
    raise AssertionError("a negative n must be rejected")
```

```output
12586269025 12586269025 12586269025
```

</details>

### 2. Variadic Sum

Write `sum_all(*args)` that returns the sum of any number of numeric arguments, and `0` when it is called with none.

#### Hints

1. `*args` in the signature collects all extra positional arguments into a tuple.
2. A tuple can be looped over or handed to `sum`. The empty tuple needs no special case, because `sum(())` is `0`.
3. Outline: `return sum(args)`. To pass an existing list of numbers, call `sum_all(*numbers)`.

#### Edge cases to test

No arguments, floats (`sum_all(1.5, 2.5)`), `bool` values (they count as 1 and 0) and a list passed without the star, which raises `TypeError`.

#### Complexity

O(k) time and O(k) space for k arguments (the tuple).

<details>
<summary>Reference solution</summary>

```python
def sum_all(*args):
    """Return the sum of all arguments; 0 when there are none."""
    return sum(args)


print(sum_all(1, 2, 3, 4), sum_all(), sum_all(1.5, 2.5))

assert sum_all(1, 2, 3, 4) == 10
assert sum_all() == 0
assert sum_all(1.5, 2.5) == 4.0
assert sum_all(*[10, 20, 30]) == 60                 # a list needs the star
assert sum_all(True, True) == 2                     # bool is a subclass of int
try:
    sum_all([1, 2])                                 # the list itself becomes one argument
except TypeError:
    pass
else:
    raise AssertionError("a list without the star must fail")
```

```output
10 0 4.0
```

</details>

### 3. Counter Using Closure

Write `make_counter()` that returns a function. Each call of that function increments a private count that starts at 0 and returns the new value. Two counters must not share state.

#### Hints

1. A [closure](#closures-with-private-state-nonlocal-and-make_counter) lets an inner function remember the variables of the function that created it, even after that function has returned.
2. The inner function has to rebind the count (`value += 1`), so it needs `nonlocal`. Every `make_counter()` call creates a fresh scope, which is why two counters are independent.
3. Outline: set `value = 0`; define `counter()` that declares `nonlocal value`, adds one and returns it; return `counter` without calling it.

#### Edge cases to test

The first call returns 1, not 0. Two counters stay independent. The count cannot be reached from outside, except by inspecting `__closure__`.

#### Complexity

O(1) time per call and O(1) memory per counter.

<details>
<summary>Reference solution</summary>

```python
def make_counter():
    value = 0                                   # private: only counter() can reach it

    def counter():
        nonlocal value
        value += 1
        return value

    return counter


c = make_counter()
print(c(), c(), c())
d = make_counter()
print(d(), c())                                 # d is independent of c
print(c.__code__.co_freevars, c.__closure__[0].cell_contents)

assert [c(), c()] == [5, 6]
assert [d(), d()] == [2, 3]
```

```output
1 2 3
1 4
('value',) 4
```

</details>

### 4. Function Composition

Write `compose(f, g)` that returns a new function equal to `f(g(x))`; the right-hand function `g` is applied first. Example: `compose(lambda x: x + 1, lambda x: x * 2)(5)` is `11`.

#### Hints

1. Functions are objects, so a function can build and return another function (see [first-class functions](#7-functions-as-first-class-objects-intermediate)).
2. The returned function must remember `f` and `g` (a closure) and call `g` first.
3. Outline: define an inner `composed(*args, **kwargs)` that returns `f(g(*args, **kwargs))`. For many functions, fold them with `functools.reduce`, starting from an identity function.

#### Edge cases to test

Order matters (`compose(double, inc)(5)` is 12, `compose(inc, double)(5)` is 11). `g` may take several arguments. Composing zero functions gives the identity.

#### Complexity

Building is O(1) per `compose`. Calling a chain of n functions costs n calls and n nested frames, so about 1,000 composed functions hit the recursion limit (a `pipe` that loops over its steps avoids that).

<details>
<summary>Reference solution</summary>

```python
from functools import reduce


def compose(f, g):
    """Return h with h(x) == f(g(x)): g runs first."""
    def composed(*args, **kwargs):
        return f(g(*args, **kwargs))
    return composed


def compose_all(*funcs):
    """compose_all(f, g, h)(x) == f(g(h(x))); with no functions it is the identity."""
    return reduce(compose, funcs, lambda x: x)


print(compose(lambda x: x + 1, lambda x: x * 2)(5))

assert compose(lambda x: x + 1, lambda x: x * 2)(5) == 11
assert compose(lambda x: x * 2, lambda x: x + 1)(5) == 12     # order matters
assert compose_all(str, abs, int)("-42") == "42"              # int runs first, then abs, then str
assert compose_all()(3) == 3                                  # no functions: the identity
assert compose(str, max)(3, 9, 4) == "9"                      # g may take several arguments
```

```output
11
```

</details>

### Practice tasks from the README

The README lists four practice tasks: memoized Fibonacci, function composition, a counter using closures and a variadic `sum_all`. Each skeleton below changes the problem a little, and it prints nothing when its asserts pass.

#### Memoized Fibonacci: a reusable decorator

Outline: turn the memo dictionary into a decorator `memoize(fn)` for any function with hashable positional arguments, and count the calls to prove that `fib(50)` computes each value once.

```python
def memoize(fn):
    cache = {}

    def wrapper(*args):
        if args not in cache:
            cache[args] = fn(*args)
        return cache[args]

    return wrapper


calls = []


@memoize
def fib(n):
    calls.append(n)
    return n if n < 2 else fib(n - 1) + fib(n - 2)


assert fib(50) == 12586269025
assert len(calls) == 51                        # each value from 0 to 50 was computed once
fib(50)
assert len(calls) == 51                        # a repeated call computes nothing
```

#### Function composition: `pipe` and the composition laws

Outline: write `pipe(*funcs)` (left to right) and check two laws on sample inputs: `pipe(f, g)` equals `compose(g, f)`, and composition is associative.

```python
from functools import reduce


def compose(f, g):
    return lambda x: f(g(x))


def pipe(*funcs):
    return lambda x: reduce(lambda acc, f: f(acc), funcs, x)


for text in ["  big model ", "", "x"]:
    assert pipe(str.strip, str.title)(text) == compose(str.title, str.strip)(text)   # pipe is compose, reversed
    assert compose(len, compose(str.title, str.strip))(text) == compose(compose(len, str.title), str.strip)(text)
    assert pipe()(text) == text                                                      # no functions: the identity
```

#### A counter using closures: `start`, `step` and `reset`

Outline: extend the counter with `start` and `step` parameters and a `reset()` function. A function is an object, so the counter can carry `reset` as an attribute.

```python
def make_counter(start=0, step=1):
    count = start

    def counter():
        nonlocal count
        count += step
        return count

    def reset():
        nonlocal count
        count = start

    counter.reset = reset                      # a function is an object: it can carry attributes
    return counter


c = make_counter(step=5)
assert [c(), c(), c()] == [5, 10, 15]
c.reset()
assert c() == 5
assert make_counter(start=100)() == 101        # a new counter has its own state
```

#### A variadic `sum_all`: keyword-only options

Outline: write `total(*values, ignore_none=False)` with a keyword-only option, plus `mean(*values)` that raises `ValueError` when it gets no values.

```python
def total(*values, ignore_none=False):
    return sum(v for v in values if not (ignore_none and v is None))


def mean(*values):
    if not values:
        raise ValueError("mean() needs at least one value")
    return sum(values) / len(values)


assert total() == 0 and total(1, 2, 3) == 6
assert total(1, None, 2, ignore_none=True) == 3
assert mean(2, 4) == 3.0
try:
    mean()
except ValueError as exc:
    print("ValueError:", exc)
```

```output
ValueError: mean() needs at least one value
```

## 15. Interview Q&A

Each question below is copied from the section README. Answer in this order: the **Short answer**, then a detail from **Go deeper** if the interviewer keeps asking. Prepare the **Follow-up**, because it is usually the next question.

### Easy

#### What is the difference between parameters and arguments?

**Short answer.** A **parameter** is a name in the function definition (`width` in `def area(width, height)`). An **argument** is the value you pass in a call (`3` in `area(3, 4)`). Each call binds its arguments to the parameters. People mix the words in daily talk, but in an interview use them precisely.

**Go deeper.** [1. Defining and calling functions (Beginner)](#1-defining-and-calling-functions-beginner)

- **Follow-up.** *How are arguments matched to parameters?* Positional arguments are assigned in order, keyword arguments by name, and defaults fill the gaps. A missing, extra or duplicated value raises `TypeError`.

#### What do `*args` and `**kwargs` do?

**Short answer.** In a `def`, `*args` collects extra positional arguments into a tuple and `**kwargs` collects extra keyword arguments into a dict, so a function can accept any number of them. In a call, `*` and `**` do the reverse: they unpack an iterable or a mapping into separate arguments. The names are only a convention; the stars matter.

**Go deeper.** [2. Arguments: defaults, *args, **kwargs, keyword-only and positional-only (Beginner to Intermediate)](#2-arguments-defaults-args-kwargs-keyword-only-and-positional-only-beginner-to-intermediate)

- **Follow-up.** *In which order do the parameter kinds appear?* Positional-only, `/`, positional-or-keyword, `*args` (or a bare `*`), keyword-only, `**kwargs`, as in `def f(a, /, b, *args, c, **kwargs)`.

#### What is a lambda function and when should you use one?

**Short answer.** `lambda x: x * 2` creates an anonymous function whose body is a single expression: no statements and no annotations. Use it for small throwaway functions, usually as an argument, such as `sorted(items, key=lambda item: item.price)`. If the logic needs a name, a docstring or more than one expression, write a `def`.

**Go deeper.** [6. Lambda, map, filter, reduce and comprehensions (Beginner to Intermediate)](#6-lambda-map-filter-reduce-and-comprehensions-beginner-to-intermediate)

- **Follow-up.** *Why do style guides discourage `f = lambda x: x`?* The function is named `<lambda>` in tracebacks, while a `def` gives it a real name. PEP 8 recommends `def` in that case.

#### What does a function return if there is no `return` statement?

**Short answer.** `None`. A function that reaches its end without `return`, or that executes a bare `return`, returns `None`. That is why `result = my_list.sort()` leaves `result` as `None`: `sort` changes the list in place and returns nothing useful.

**Go deeper.** [1. Defining and calling functions (Beginner)](#1-defining-and-calling-functions-beginner)

- **Follow-up.** *What does `return 1, 2` return?* One tuple, `(1, 2)`. The comma builds the tuple, not the parentheses.

### Medium

#### Why is a mutable default argument (`def f(x=[])`) dangerous?

**Short answer.** Default values are evaluated once, when the `def` statement runs, and stored on the function object. Every call that omits the argument shares that one list, so changes leak from one call to the next. Use `None` as the default and create the list inside: `if x is None: x = []`.

**Go deeper.** [3. The mutable default argument trap (Intermediate)](#3-the-mutable-default-argument-trap-intermediate)

- **Follow-up.** *Does `def f(n=0)` have the same problem?* No. You cannot change an `int`, `str` or `tuple` in place, so the shared default never changes. In a dataclass, use `field(default_factory=list)`.

#### Explain the LEGB scope rule. What do `global` and `nonlocal` do?

**Short answer.** Python looks a name up in the **L**ocal scope, then in **E**nclosing function scopes, then in the **G**lobal (module) scope, then in the **B**uilt-ins. An assignment inside a function makes the name local to it. `global x` makes assignments target the module-level `x`, and `nonlocal x` targets the nearest enclosing function's `x`.

**Go deeper.** [4. Scope and the LEGB rule (Intermediate)](#4-scope-and-the-legb-rule-intermediate)

- **Follow-up.** *Why does `count += 1` raise `UnboundLocalError` inside a function?* The assignment makes `count` local for the whole function body, so the read happens before any value was assigned.

#### What is a closure? Give an example.

**Short answer.** A closure is a function that remembers variables of the enclosing function in which it was defined, even after that function has returned. The remembered variables are called free variables and live in cells (`fn.__closure__`). Closures give you private state without a class.

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor                 # factor is a free variable of multiply
    return multiply


double, triple = make_multiplier(2), make_multiplier(3)
print(double(5), triple(5))               # each closure remembers its own factor
print(double.__code__.co_freevars, double.__closure__[0].cell_contents)
```

```output
10 15
('factor',) 2
```

**Go deeper.** [5. Closures and late binding (Intermediate to Advanced)](#5-closures-and-late-binding-intermediate-to-advanced)

- **Follow-up.** *Closure or class?* A closure fits one function with a little state. Use a class when you need several methods, inheritance or state that is easy to inspect.

#### What are keyword-only and positional-only parameters?

**Short answer.** Parameters before a `/` are positional-only: callers cannot pass them by name. Parameters after a bare `*` (or after `*args`) are keyword-only: callers must pass them by name. Positional-only lets you rename a parameter without breaking callers, and keyword-only prevents unreadable calls such as `connect(True, False)`.

**Go deeper.** [2. Arguments: defaults, *args, **kwargs, keyword-only and positional-only (Beginner to Intermediate)](#2-arguments-defaults-args-kwargs-keyword-only-and-positional-only-beginner-to-intermediate)

- **Follow-up.** *Can one signature use both?* Yes. In `def f(a, /, b, *, c)`, `a` is positional-only, `b` accepts either style and `c` is keyword-only.

#### How do `map`, `filter` and `reduce` work? Compare with comprehensions.

**Short answer.** `map(f, xs)` yields `f(x)` for each item and `filter(pred, xs)` yields the items for which `pred(x)` is truthy; both return lazy iterators. `functools.reduce(f, xs, initial)` folds the items into one value by applying a two-argument function again and again. A comprehension such as `[f(x) for x in xs if pred(x)]` does the work of `map` and `filter` together and is usually clearer, so keep `map` and `filter` for when you already have a named function.

**Go deeper.** [6. Lambda, map, filter, reduce and comprehensions (Beginner to Intermediate)](#6-lambda-map-filter-reduce-and-comprehensions-beginner-to-intermediate)

- **Follow-up.** *What does `reduce` do with an empty iterable?* Without an `initial` value it raises `TypeError`. With one, it returns that value.

### Hard

#### What is late binding in closures and how do you fix it in a loop?

**Short answer.** A closure captures a **variable**, not its value, and looks the value up when the inner function **runs**. Functions created in a loop therefore all see the loop variable's final value. Fix it by binding the current value when the function is created: a default argument (`lambda i=i: i`), `functools.partial` or a factory function.

```python
from functools import partial


def show(i):
    return i


def make(i):
    return lambda: i


variants = {
    "broken": [lambda: i for i in range(3)],
    "default argument": [lambda i=i: i for i in range(3)],
    "partial": [partial(show, i) for i in range(3)],
    "factory function": [make(i) for i in range(3)],
}
for name, funcs in variants.items():
    print(f"{name:16}", [f() for f in funcs])
```

```output
broken           [2, 2, 2]
default argument [0, 1, 2]
partial          [0, 1, 2]
factory function [0, 1, 2]
```

**Go deeper.** [5. Closures and late binding (Intermediate to Advanced)](#5-closures-and-late-binding-intermediate-to-advanced)

- **Follow-up.** *What is the catch of the default-argument fix?* The extra parameter becomes part of the signature, so a caller can override it by accident. `partial` and a factory function avoid that.

#### How does recursion depth work in Python? Why is there no tail-call optimization?

**Short answer.** Every call adds a frame to the call stack, and CPython stops at a limit (`sys.getrecursionlimit()`, 1000 by default) by raising `RecursionError`. `sys.setrecursionlimit` only moves the limit, and a limit that is too high can crash the interpreter. CPython does not eliminate tail calls because that would drop frames from tracebacks and make debugging harder, and idiomatic Python prefers loops: turn deep recursion into iteration or use an explicit stack.

**Go deeper.** [9. Recursion, limits and memoization (Intermediate to Advanced)](#9-recursion-limits-and-memoization-intermediate-to-advanced)

- **Follow-up.** *Does the tail-calling interpreter of Python [3.14+] change that?* No. It is an internal speed-up of the bytecode loop, and a recursive Python function still adds one frame per call.

#### What is `functools.partial` and `functools.lru_cache`?

**Short answer.** `partial(func, *args, **kwargs)` returns a new callable with some arguments already filled in, for example `parse_binary = partial(int, base=2)`. `lru_cache` is a decorator that remembers results by their hashable arguments and drops the least recently used entry when `maxsize` (128 by default) is exceeded; `functools.cache` is the unbounded version. Use caches only for pure functions.

**Go deeper.** [8. functools: partial, lru_cache, cache and cached_property (Intermediate to Advanced)](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)

- **Follow-up.** *Why can't you cache a function that takes a list?* Cache keys must be hashable and lists are not, so the call raises `TypeError`. Caching a method also keeps `self` alive for as long as the cache lives.

#### Are functions first-class objects? What can you do with that?

**Short answer.** Yes. A function is an object, so you can assign it to a name, pass it to another function, return it, store it in a list or dict and give it attributes. That enables callbacks, decorators, dispatch tables (`{"add": add}[name](1, 2)`), factories and higher-order functions such as `sorted(key=...)`, `map` and `compose`.

**Go deeper.** [7. Functions as first-class objects (Intermediate)](#7-functions-as-first-class-objects-intermediate)

- **Follow-up.** *What makes any object callable?* A `__call__` method. The built-in `callable(obj)` tells you whether you can call it.

## 16. Cheat sheet, common mistakes and further reading

One page to read the night before an interview: the tables repeat what the chapters explain, and every mistake points to the chapter with the fix.

### Parameter kinds

| Kind | Written as | The caller passes it | Collected into |
|---|---|---|---|
| Positional-only | names before `/` | by position only | one value per name |
| Positional-or-keyword | plain names | by position or by name | one value per name |
| Variadic positional | `*args` | any extra positional arguments | a `tuple` |
| Keyword-only | names after `*` or `*args` | by name only | one value per name |
| Variadic keyword | `**kwargs` | any extra named arguments | a `dict` |

The full order is `def f(a, /, b, *args, c, **kwargs)`. In a call, positional arguments come first, then keyword arguments.

### Scope and name binding

| Rule | Meaning |
|---|---|
| Lookup order | Local, Enclosing function, Global (module), Built-in |
| Assignment in a function | binds a local name unless the name is declared `global` or `nonlocal` |
| Reading an outer name | works without any declaration |
| `global name` | rebinding targets the module-level name |
| `nonlocal name` | rebinding targets the nearest enclosing function's name, which must exist |
| Free variables of a closure | looked up when the inner function runs (late binding) |
| Comprehension variables | local to the comprehension, not visible afterwards |

### Function tools at a glance

| Tool | What it gives you | Watch out |
|---|---|---|
| `map(f, xs)`, `filter(p, xs)` | lazy iterators | consumed once; a comprehension is often clearer |
| `functools.reduce(f, xs, init)` | one folded value | pass `init` when the input may be empty |
| `functools.partial(f, ...)` | `f` with arguments pre-filled | no automatic `__name__`; bound values in `.args` and `.keywords` |
| `functools.lru_cache(maxsize=128)` | memoization with least-recently-used eviction | hashable arguments, pure functions only |
| `functools.cache` | unbounded memoization | memory grows without limit |
| `functools.wraps(fn)` | copies name and docstring onto a wrapper | without it `help()` describes the wrapper |
| `inspect.signature(fn)` | parameters, defaults and annotations | the basis for validation and tool schemas |
| `sys.setrecursionlimit(n)` | moves the recursion limit | does not make deep recursion safe |

### Common mistakes

1. **Mutable default argument** (`def f(items=[])`): all calls share one list. Fix: default to `None` and create the list inside ([chapter 3](#3-the-mutable-default-argument-trap-intermediate)).
2. **Printing instead of returning**: `print(total)` shows the value, but the caller receives `None`. Fix: `return` the value and print at the edge of the program ([chapter 1](#1-defining-and-calling-functions-beginner)).
3. **Using the result of an in-place method**: `x = items.sort()` makes `x` `None`. Fix: call `items.sort()` alone, or use `sorted(items)`.
4. **Assigning to an outer name without a declaration**: the assignment creates a local name, and `count += 1` raises `UnboundLocalError`. Fix: return the new value, or declare `global` or `nonlocal` on purpose ([chapter 4](#4-scope-and-the-legb-rule-intermediate)).
5. **Late binding in a loop**: `[lambda: i for i in range(3)]` builds three functions that all return 2. Fix: `lambda i=i: i`, `partial` or a factory function ([chapter 5](#5-closures-and-late-binding-intermediate-to-advanced)).
6. **Calling a function when you meant to pass it**: `Thread(target=work())` runs `work` now and passes its result. Fix: pass `work` without parentheses.
7. **Shadowing a built-in** (`list = [1, 2]`, `sum = 0`, `id`, `input`): later calls like `list(...)` fail. Fix: choose another name such as `items` or `total` ([chapter 4](#4-scope-and-the-legb-rule-intermediate)).
8. **Forgetting the star when unpacking**: `sum_all(numbers)` passes one list. Fix: `sum_all(*numbers)`, and `**options` for a dict ([chapter 2](#2-arguments-defaults-args-kwargs-keyword-only-and-positional-only-beginner-to-intermediate)).
9. **Boolean traps in signatures**: `render(True, False)` says nothing. Fix: keyword-only flags, as in `def render(*, bold=False, italic=False)` ([chapter 11](#11-production-grade-practices-production)).
10. **Caching impure functions or unhashable arguments**: stale results, or `TypeError`. Fix: cache pure functions of hashable values and pass tuples instead of lists ([chapter 8](#8-functools-partial-lru_cache-cache-and-cached_property-intermediate-to-advanced)).
11. **Recursion without a base case, or too deep**: `RecursionError`. Fix: add the base case, use a loop or an explicit stack, and do not simply raise the limit ([chapter 9](#9-recursion-limits-and-memoization-intermediate-to-advanced)).
12. **Decorators without `functools.wraps`**: the wrapper hides the original name, docstring and signature. Fix: decorate the wrapper with `@functools.wraps(fn)` ([chapter 12](#12-ai-engineers-lens) shows it in a retry wrapper).
13. **Expecting type hints to be enforced**: `def f(x: int)` still accepts a string at runtime. Fix: validate at the boundary and run a type checker such as mypy or pyright ([chapter 10](#10-type-hints-for-functions-intermediate)).
14. **Consuming a `map` or `filter` iterator twice**: the second pass sees nothing. Fix: build a list once, or use a comprehension ([chapter 6](#6-lambda-map-filter-reduce-and-comprehensions-beginner-to-intermediate)).

### Further reading

- [Tutorial: Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Tutorial: More on Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions): default values, keyword arguments, `/` and `*`, `*args`, unpacking, lambda, docstrings and annotations
- [Language reference: Resolution of names](https://docs.python.org/3/reference/executionmodel.html#resolution-of-names): the LEGB rule, `global` and `nonlocal`
- [Language reference: Interaction with dynamic features](https://docs.python.org/3/reference/executionmodel.html#interaction-with-dynamic-features): free variables are resolved at runtime, the root of late binding
- [functools.partial](https://docs.python.org/3/library/functools.html#functools.partial)
- [functools.lru_cache](https://docs.python.org/3/library/functools.html#functools.lru_cache)
- [functools.reduce](https://docs.python.org/3/library/functools.html#functools.reduce)
- [functools.wraps](https://docs.python.org/3/library/functools.html#functools.wraps)

### Related sections

- `02-data-structures`: dictionaries as dispatch tables and comprehensions in depth.
- `05-oop`: methods are functions bound to objects, and `__call__` makes objects callable.
- `06-error-handling-and-files`: exceptions that travel up the call stack.
- `08-iterators-generators-decorators`: decorators in depth and generator functions.
- `10-algorithms-and-problem-solving`: recursion and memoization applied to real problems.
- `11-testing-and-debugging`: testing the functions you write.
- `13-advanced-python-internals`: how function objects, frames and closures work inside CPython.
