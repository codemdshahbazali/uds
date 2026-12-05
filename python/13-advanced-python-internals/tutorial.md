# 13 - Advanced Python Internals: Complete Tutorial

> [!NOTE]
> **Audience.** Engineers who are comfortable with classes and functions and want to understand how Python really works: memory, garbage collection, descriptors, metaclasses, attribute lookup and bytecode, with interview-ready answers.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+]. Internals are implementation details of CPython and can change between versions; where output differs, the tutorial says so.
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 11 in order. Chapter 12 covers production habits, 13 AI-engineering applications, 14 a capstone project, 15 solves the programming problems and 16 answers every README question as a self-test. Every `python` block is complete: copy it into a file and run it. The block after it shows its output, and `...` stands for elided text. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Objects, names and identity (Intermediate)](#1-objects-names-and-identity-intermediate)
- [2. Memory management: reference counting and the private heap (Intermediate)](#2-memory-management-reference-counting-and-the-private-heap-intermediate)
- [3. Garbage collection, generations and weak references (Advanced)](#3-garbage-collection-generations-and-weak-references-advanced)
- [4. Python implementations (Intermediate)](#4-python-implementations-intermediate)
- [5. `__slots__` (Intermediate)](#5-__slots__-intermediate)
- [6. Descriptors (Advanced)](#6-descriptors-advanced)
- [7. Attribute lookup: `__getattr__` and `__getattribute__` (Advanced)](#7-attribute-lookup-__getattr__-and-__getattribute__-advanced)
- [8. Metaclasses and `__init_subclass__` (Advanced)](#8-metaclasses-and-__init_subclass__-advanced)
- [9. Bytecode and the `dis` module (Advanced)](#9-bytecode-and-the-dis-module-advanced)
- [10. The GIL and reference counting (Advanced)](#10-the-gil-and-reference-counting-advanced)
- [11. Typing: runtime versus static (Advanced)](#11-typing-runtime-versus-static-advanced)
- [12. Production-grade practices (Production)](#12-production-grade-practices-production)
- [13. AI engineer's lens](#13-ai-engineers-lens)
- [14. Capstone project](#14-capstone-project)
- [15. Solving this section's programming problems](#15-solving-this-sections-programming-problems)
- [16. Interview Q&A](#16-interview-qa)
- [17. Cheat sheet, common mistakes and further reading](#17-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

Nothing to install: everything is the standard library. You need Python 3.12 or newer; see [tutorial 01](../01-basics/tutorial.md) for installation. This section assumes you know classes ([tutorial 05](../05-oop/tutorial.md)), decorators ([tutorial 08](../08-iterators-generators-decorators/tutorial.md)) and threads ([tutorial 09](../09-concurrency-and-async/tutorial.md)).

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python --version
```

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

> [!NOTE]
> "CPython" is the reference implementation you download from python.org. Everything below describes CPython unless stated otherwise.

## 1. Objects, names and identity (Intermediate)

In Python every value is an **object** with an identity (`id()`, its address in CPython), a type and a value. A variable is a **name** bound to an object, not a box that holds a value. Assignment copies a reference. `is` compares identity; `==` compares values. This model explains aliasing, mutable default arguments and reference counting.

```python
a = [1, 2]
b = a                      # same object, two names
c = list(a)                # equal value, new object
print(a is b, a is c, a == c, id(a) == id(b))
b.append(3)
print(a, c)

def grow(item, bucket=[]):
    bucket.append(item)
    return bucket
print(grow(1), grow(2))      # the default list is created once, at definition time
```

```output
True False True True
[1, 2, 3] [1, 2]
[1, 2] [1, 2]
```

CPython caches small integers (-5 to 256) and interns some strings, so `is` can look like `==` by accident. Never use `is` to compare numbers or strings; use it for `None`, `True` and `False`.

```python
import sys

x = int("256"); y = int("256")
p = int("1000"); q = int("1000")
print(x is y, p == q)
s1 = sys.intern("hello world"); s2 = sys.intern("hello world")
print(s1 is s2)
```

```output
True True
True
```

## 2. Memory management: reference counting and the private heap (Intermediate)

CPython keeps all objects in a **private heap** managed by the interpreter; you never allocate or free memory yourself. Small objects (up to 512 bytes) come from `pymalloc`, an arena-based allocator that avoids calling the operating system for each object. Every object has a **reference count**: the number of references to it. Binding a name, putting it in a list or passing it to a function increases the count; deleting a name or leaving a scope decreases it. When the count reaches zero the object is destroyed immediately and its memory is reused. This makes cleanup deterministic (`__del__` runs right away) and is why `with` blocks and closing files promptly works.

`sys.getrefcount(obj)` reports the count, but it includes a temporary reference for the call argument, so it is one higher than you expect. [3.14+] the interpreter may skip that temporary (borrowed references), so absolute numbers can be lower: compare differences instead of absolute values. This is README problem 4.

```python
import sys

a = []
before = sys.getrefcount(a)
b = a
after_alias = sys.getrefcount(a)
holder = [a]
after_container = sys.getrefcount(a)
del b, holder
final = sys.getrefcount(a)
print(after_alias - before, after_container - after_alias, final == before)
print(sys.getrefcount(None) > 1000)       # immortal objects (3.12+) have a huge fixed count
```

```output
1 1 True
True
```

Destruction on zero references is observable with `__del__` or `weakref.finalize`:

```python
class Resource:
    def __init__(self, name):
        self.name = name
        print("acquired", name)

    def __del__(self):
        print("released", self.name)

r = Resource("db")
alias = r
del r
print("still referenced")
del alias
print("after last reference")
```

```output
acquired db
still referenced
released db
after last reference
```

Memory is returned to pymalloc arenas, and arenas are returned to the operating system only when completely empty, which is why a Python process can keep a high memory footprint after freeing many objects. Tools: `sys.getsizeof` (shallow size), `tracemalloc` (where memory was allocated), `gc.get_objects`.

```python
import sys
import tracemalloc

print(sys.getsizeof([]) < sys.getsizeof(list(range(100))), sys.getsizeof(1) < sys.getsizeof(2 ** 100))
tracemalloc.start()
data = [bytes(1000) for _ in range(1000)]
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(current > 900_000, peak >= current)
```

```output
True True
True True
```

> [!IMPORTANT]
> Interview (M1): CPython allocates objects in a private heap (small ones through pymalloc), frees an object as soon as its reference count reaches zero, and uses a cyclic garbage collector for the rest.

## 3. Garbage collection, generations and weak references (Advanced)

### 3.1 Reference cycles

Reference counting cannot free objects that reference each other: their counts never reach zero. The **cyclic garbage collector** (module `gc`) finds groups of objects that are unreachable except from each other and frees them. It tracks container objects (lists, dicts, instances) but not plain integers or strings.

```python
import gc
import weakref

class Node:
    def __init__(self):
        self.other = None

a, b = Node(), Node()
a.other, b.other = b, a            # a cycle
probe = weakref.ref(a)
del a, b
print("alive after del:", probe() is not None)
found = gc.collect()
print("collected cycle:", probe() is None, found >= 2)
```

```output
alive after del: True
collected cycle: True True
```

### 3.2 Generations

The collector assumes most objects die young. Objects start in **generation 0**; survivors of a collection are promoted to older generations that are examined less often. Collections trigger when allocations minus deallocations exceed a threshold (`gc.get_threshold()`). The details differ by version: the classic three-generation design is used in 3.12 and 3.13, an incremental collector with two generations shipped in 3.14.0 and was reverted in 3.14.5, so check the release notes of the exact version you run. `gc.collect()`, `gc.disable()`, `gc.freeze()` (move everything to a permanent generation, useful before `fork`) and `gc.get_stats()` are stable tools.

```python
import gc

print(len(gc.get_threshold()), gc.isenabled(), type(gc.get_stats()).__name__)
gc.disable()
print(gc.isenabled())
gc.enable()
print(gc.collect() >= 0)
```

```output
3 True list
False
True
```

### 3.3 Weak references

A **weak reference** does not increase the reference count, so it does not keep the object alive; calling it returns the object or `None` if it is gone. Use weak references for caches, observers and parent pointers that must not create cycles: `weakref.ref`, `WeakValueDictionary`, `WeakSet`, `weakref.finalize` (run cleanup when an object dies).

```python
import weakref

class Model:
    def __init__(self, name):
        self.name = name

cache = weakref.WeakValueDictionary()
m = Model("bert")
cache["bert"] = m
print(len(cache), cache["bert"].name)
weakref.finalize(m, print, "model object finalised")
del m
print(len(cache))
```

```output
1 bert
model object finalised
0
```

> [!WARNING]
> Built-in `list`, `dict`, `int` and `str` instances cannot be weakly referenced; subclasses and ordinary class instances can (a class using `__slots__` needs `"__weakref__"` in its slots).

> [!IMPORTANT]
> Interview (M2, H1): reference counting frees most objects immediately; the cyclic GC (generational) reclaims cycles; weak references let you refer to an object without keeping it alive, which avoids cycles and leaks in caches.

## 4. Python implementations (Intermediate)

| Implementation | What it is | Notes |
|---|---|---|
| **CPython** | the reference implementation, written in C | default; reference counting + GC; GIL (optional free-threaded build) |
| **PyPy** | alternative with a tracing JIT compiler | often much faster on long-running pure Python; weaker C-extension compatibility; garbage collection without reference counting |
| **Jython / IronPython** | Python on the JVM / .NET | historical, lag behind current Python versions |
| **MicroPython / CircuitPython** | Python for microcontrollers | subset of the language |
| **GraalPy** | Python on GraalVM | polyglot interop |
| **Cython, Nuitka, mypyc** | compile (typed) Python to C or machine code | ahead-of-time compilers |

CPython itself keeps evolving: the adaptive specialising interpreter (3.11+), an experimental copy-and-patch JIT (3.13+, off by default in most builds), and free-threaded builds without the GIL (see [tutorial 09](../09-concurrency-and-async/tutorial.md)).

```python
import platform
import sys

print(platform.python_implementation(), sys.implementation.name, sys.version_info >= (3, 12))
print(type(sys.flags).__name__)
```

```output
CPython cpython True
flags
```

> [!IMPORTANT]
> Interview (M3): CPython is the standard interpreter (bytecode virtual machine, reference counting and cyclic GC); PyPy adds a JIT for speed; others target the JVM, .NET or microcontrollers. Language behaviour is the same, performance and C-extension support differ.

## 5. `__slots__` (Intermediate)

Normally each instance stores its attributes in a per-instance dictionary (`__dict__`), which is flexible but memory-hungry. Declaring `__slots__ = ("x", "y")` replaces the dict with fixed storage slots: less memory, slightly faster attribute access, and **no new attributes** can be added. This is README problem 3.

```python
import sys

class WithDict:
    def __init__(self):
        self.x = 1
        self.y = 2

class WithSlots:
    __slots__ = ("x", "y")
    def __init__(self):
        self.x = 1
        self.y = 2

a, s = WithDict(), WithSlots()
print(hasattr(a, "__dict__"), hasattr(s, "__dict__"))
print(sys.getsizeof(a) + sys.getsizeof(a.__dict__) > sys.getsizeof(s))
a.z = 3
try:
    s.z = 3
except AttributeError as exc:
    print(type(exc).__name__, "'z' attribute rejected")
```

```output
True False
True
AttributeError 'z' attribute rejected
```

Trade-offs: no dynamic attributes, no `__weakref__` unless you list it, multiple inheritance with several slotted bases fails ("multiple bases have instance lay-out conflict"), `__slots__` in subclasses only helps if every class in the chain declares it, and class-level defaults conflict with slot names. Use it for millions of small objects (tokens, points, records). `@dataclass(slots=True)` generates it for you.

```python
from dataclasses import dataclass

@dataclass(slots=True)
class Token:
    text: str
    start: int

t = Token("hi", 0)
print(t, hasattr(t, "__dict__"))
```

```output
Token(text='hi', start=0) False
```

> [!IMPORTANT]
> Interview (M4): `__slots__` removes the per-instance `__dict__` to save memory and speed access, at the cost of flexibility (no extra attributes, restrictions with inheritance and weak references).

## 6. Descriptors (Advanced)

### 6.1 The protocol

A **descriptor** is an object stored as a class attribute that defines `__get__`, `__set__` or `__delete__`. When you access `instance.attr`, Python calls the descriptor's `__get__(self, instance, owner)`; assignment calls `__set__(self, instance, value)`. `__set_name__(self, owner, name)` (called when the class is created) tells the descriptor which attribute name it was given. A **data descriptor** defines `__set__` (or `__delete__`) and takes priority over the instance dictionary; a **non-data descriptor** defines only `__get__` and loses to the instance dictionary. This is README problem 1.

```python
class Positive:
    def __set_name__(self, owner, name):
        self.private = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private)

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError(f"{self.private[1:]} must be positive, got {value}")
        setattr(instance, self.private, value)

class Product:
    price = Positive()
    quantity = Positive()

    def __init__(self, price, quantity):
        self.price, self.quantity = price, quantity

p = Product(9.5, 3)
print(p.price, p.quantity)
try:
    p.price = -1
except ValueError as exc:
    print(exc)
print(type(Product.price).__name__, sorted(vars(p)))
```

```output
9.5 3
price must be positive, got -1
Positive ['_price', '_quantity']
```

### 6.2 `property`, methods and `staticmethod` are descriptors

`property` is a data descriptor implemented in C. A function stored on a class is a **non-data descriptor**: its `__get__` returns a **bound method** that remembers the instance, which is how `self` gets passed automatically. `classmethod` and `staticmethod` are descriptors too. You can reproduce a `property` and a caching attribute in a few lines:

```python
class my_property:
    def __init__(self, fget):
        self.fget = fget

    def __get__(self, instance, owner):
        return self if instance is None else self.fget(instance)

    def __set__(self, instance, value):
        raise AttributeError("read-only attribute")

class lazy:
    def __init__(self, func):
        self.func, self.name = func, func.__name__

    def __get__(self, instance, owner):
        if instance is None:
            return self
        value = self.func(instance)
        instance.__dict__[self.name] = value     # non-data descriptor: instance dict now wins
        return value

class Circle:
    def __init__(self, r):
        self.r = r

    @my_property
    def diameter(self):
        return self.r * 2

    @lazy
    def area(self):
        print("computing area")
        return 3 * self.r ** 2

c = Circle(2)
print(c.diameter, c.area, c.area)
try:
    c.diameter = 10
except AttributeError as exc:
    print(exc)

method = Circle.__dict__["diameter"]
print(type(Circle.__init__).__name__, type(c.__init__).__name__, c.__init__.__self__ is c)
```

```output
computing area
4 12 12
read-only attribute
function method True
```

> [!IMPORTANT]
> Interview (H2): descriptors implement `__get__`/`__set__`/`__delete__` on a class attribute; `property`, methods, `classmethod`, `staticmethod` and `functools.cached_property` are all descriptors; data descriptors override the instance dict, non-data descriptors do not.

## 7. Attribute lookup: `__getattr__` and `__getattribute__` (Advanced)

For `obj.name`, Python calls `type(obj).__getattribute__(obj, "name")`. The default implementation checks, in order:

1. a **data descriptor** named `name` found on the class or its bases (MRO, see tutorial 05);
2. the instance's `__dict__` (or slots);
3. a **non-data descriptor** or plain class attribute found on the class or its bases.

If that raises `AttributeError`, Python then calls `__getattr__(self, name)` if defined. So `__getattribute__` runs for **every** access and is rarely overridden; `__getattr__` runs only for **missing** attributes and is the safe hook for delegation and dynamic attributes. Inside `__getattribute__` use `object.__getattribute__(self, name)` to avoid infinite recursion. `__setattr__` and `__delattr__` do the same for assignment and deletion.

```python
class Trace:
    def __init__(self):
        self.real = 1

    def __getattribute__(self, name):
        print("getattribute", name)
        return object.__getattribute__(self, name)

    def __getattr__(self, name):
        print("getattr fallback", name)
        return f"<{name} not found>"

t = Trace()
print(t.real)
print(t.missing)
```

```output
getattribute real
1
getattribute missing
getattr fallback missing
<missing not found>
```

A practical use of `__getattr__` is a proxy that forwards everything to a wrapped object, and an attribute-style configuration object.

```python
class Config:
    def __init__(self, data):
        self._data = data

    def __getattr__(self, name):
        try:
            value = self._data[name]
        except KeyError:
            raise AttributeError(name) from None
        return Config(value) if isinstance(value, dict) else value

cfg = Config({"model": {"name": "bert", "layers": 12}, "debug": True})
print(cfg.model.name, cfg.model.layers, cfg.debug, hasattr(cfg, "missing"))
```

```output
bert 12 True False
```

> [!WARNING]
> In `__getattr__`, accessing `self.something` that is itself missing recurses forever. Raise `AttributeError` for unknown names, otherwise `hasattr` and `copy` behave strangely.

> [!IMPORTANT]
> Interview (H4): `__getattribute__` intercepts every attribute access; `__getattr__` is the fallback after normal lookup fails. Lookup order: data descriptors, instance dict, non-data descriptors and class attributes.

## 8. Metaclasses and `__init_subclass__` (Advanced)

### 8.1 Classes are objects, `type` builds them

A class is an object too, created by calling its **metaclass**; the default metaclass is `type`. `type(name, bases, namespace)` builds a class dynamically. A custom metaclass subclasses `type` and customises class creation (`__new__`, `__init__`, `__prepare__`) and class-level behaviour (`__call__`). This is README problem 2.

```python
Dog = type("Dog", (), {"speak": lambda self: "woof"})
print(Dog().speak(), type(Dog).__name__, type(type).__name__)

class Registry(type):
    classes = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        mcs.classes[name] = cls
        return cls

class A(metaclass=Registry):
    pass

class B(A):                         # subclasses inherit the metaclass
    pass

print(sorted(Registry.classes), Registry.classes["A"] is A, type(B).__name__)
```

```output
woof type type
['A', 'B'] True Registry
```

Real-world metaclasses: `abc.ABCMeta` (abstract base classes), `enum.EnumMeta`, ORMs and serialisation frameworks that read class attributes to build a schema. A metaclass can also control instantiation (a singleton by overriding `__call__`).

```python
class Singleton(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Settings(metaclass=Singleton):
    pass

print(Settings() is Settings())
```

```output
True
```

### 8.2 `__init_subclass__` and `__set_name__`

Since Python 3.6, `__init_subclass__` is a hook on a base class called whenever a subclass is created; it handles most "register every subclass" and "validate subclasses" needs without a metaclass. It is simpler, composes with other base classes, and avoids metaclass conflicts (a class can have only one metaclass).

```python
class Plugin:
    registry = {}

    def __init_subclass__(cls, name=None, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.registry[name or cls.__name__.lower()] = cls

class Csv(Plugin):
    pass

class Parquet(Plugin, name="pq"):
    pass

print(sorted(Plugin.registry), Plugin.registry["pq"] is Parquet)
```

```output
['csv', 'pq'] True
```

| | Metaclass | `__init_subclass__` |
|---|---|---|
| Runs | when the class object is created, can change the namespace beforehand (`__prepare__`, `__new__`) | after a subclass is created (on the parent) |
| Controls instantiation | yes (`__call__`) | no |
| Conflicts | one metaclass per class, conflicts when combining libraries | none |
| Use for | frameworks that must rewrite the class body | registries, validation, plugin hooks |

> [!IMPORTANT]
> Interview (H3, H7): a metaclass is the class of a class (`type` by default); use one only when you must alter class creation or instantiation itself; prefer `__init_subclass__`, class decorators or descriptors for registries and validation.

## 9. Bytecode and the `dis` module (Advanced)

CPython compiles source code to **bytecode**: a compact list of instructions for a stack-based virtual machine, stored in **code objects** (function attribute `__code__`) and cached in `.pyc` files under `__pycache__`. The interpreter loop executes the instructions one by one. `dis` shows them, which explains performance questions (for example why a local variable access is faster than a global one) and what `with`, comprehensions or `async` really do. Opcode names and details change between versions, so treat the output as an illustration, not an API.

```python
def add(a, b):
    total = a + b
    return total * 2

code = add.__code__
print(code.co_name, code.co_argcount, code.co_varnames)
names = {ins.opname for ins in __import__("dis").get_instructions(add)}
print("BINARY_OP" in names, any(n.startswith("LOAD_FAST") for n in names))
```

```output
add 2 ('a', 'b', 'total')
True True
```

<!-- py: <3.13 -->
```python
import dis

def add(a, b):
    total = a + b
    return total * 2

dis.dis(add)
```

```output
  3           0 RESUME                   0

  4           2 LOAD_FAST                0 (a)
              4 LOAD_FAST                1 (b)
              6 BINARY_OP                0 (+)
             10 STORE_FAST               2 (total)

  5          12 LOAD_FAST                2 (total)
             14 LOAD_CONST               1 (2)
             16 BINARY_OP                5 (*)
             20 RETURN_VALUE
```

Reading the 3.12 listing: each row is a source line, an offset, an opcode and its argument. `LOAD_FAST` pushes a local variable onto the stack, `BINARY_OP` pops two values and pushes the result, `STORE_FAST` pops into a local, `RETURN_VALUE` returns the top of the stack. Newer versions rename and merge instructions (superinstructions, `LOAD_FAST_BORROW`, `RETURN_CONST` changes) and the **specialising adaptive interpreter** (3.11+) rewrites hot instructions at run time to type-specific versions (`dis.dis(add, adaptive=True)` shows them after warm-up).

You can compile and inspect code from strings, and see why locals beat globals:

```python
import dis

code = compile("x = 1\nprint(x + 2)", "<demo>", "exec")
print(type(code).__name__, code.co_names)
opnames = [i.opname for i in dis.get_instructions(code)]
print("STORE_NAME" in opnames, "LOAD_NAME" in opnames)

def uses_global():
    return GLOBAL_VALUE

def uses_local(value=3):
    return value

GLOBAL_VALUE = 3
print("LOAD_GLOBAL" in {i.opname for i in dis.get_instructions(uses_global)},
      "LOAD_GLOBAL" in {i.opname for i in dis.get_instructions(uses_local)})
```

```output
code ('x', 'print')
True True
True False
```

Other uses: `dis.show_code(func)` summarises a code object, `py_compile`/`compileall` create `.pyc` files, and `python -X importtime`/`-X dev` help with start-up and diagnostics. Bytecode is not a stable interface and differs between Python versions and implementations.

> [!IMPORTANT]
> Interview (H5): Python compiles to bytecode (code objects, cached as `.pyc`) run by a stack-based virtual machine; `dis.dis(func)` shows the instructions; the format is version-specific.

## 10. The GIL and reference counting (Advanced)

Reference counts are plain integers modified on every assignment, call and deletion. If two threads updated one count at the same moment without protection, an increment could be lost and the object would be freed too early (a crash) or never (a leak). The **GIL** (global interpreter lock) serialises bytecode execution so only one thread changes interpreter state at a time; that makes reference counting cheap and safe without per-object locks. The price is that CPU-bound Python threads do not run in parallel (see [tutorial 09](../09-concurrency-and-async/tutorial.md)). The GIL does **not** make your own code thread-safe: `counter += 1` still spans several bytecodes and can be interrupted between them.

```python
import dis
import sys

def increment(box):
    box[0] += 1

ops = [i.opname for i in dis.get_instructions(increment)]
print("several separate steps:", sum(op.startswith(("BINARY_", "STORE_SUBSCR", "COPY", "LOAD_")) for op in ops) > 3)
print("GIL on:", getattr(sys, "_is_gil_enabled", lambda: True)())
```

```output
several separate steps: True
GIL on: True
```

Free-threaded builds (no GIL) need another scheme: **biased reference counting** (a fast non-atomic count for the owning thread and an atomic shared count for others), **deferred reference counting** for hot shared objects, and **immortal** objects (`None`, small ints, interned strings) that never change their count. Immortal objects (PEP 683, Python 3.12) also help copy-on-write sharing after `fork`. Extension modules use `Py_INCREF` and `Py_DECREF`, and must be audited for thread safety in free-threaded builds.

> [!IMPORTANT]
> Interview (H6): the GIL makes reference-count updates (and other interpreter internals) safe without per-object locks; it limits CPU parallelism and does not make your code thread-safe; free-threaded builds replace it with finer-grained schemes.

## 11. Typing: runtime versus static (Advanced)

Type hints are **annotations**: ordinary expressions stored on the function or class (`__annotations__`) and evaluated when the definition runs [before 3.14] or lazily on first access [3.14+, PEP 649/749]. Python itself never enforces them: a function annotated `x: int` happily accepts a string. **Static checkers** (mypy, pyright) read the source and report mismatches before the program runs. **Runtime** libraries (pydantic, `typeguard`, `beartype`, dataclass-style frameworks) read the annotations at run time to validate or convert data. Annotations do cost a little at definition time (evaluating the expressions), and `from __future__ import annotations` stores them as strings to avoid that and to allow forward references.

```python
from typing import get_type_hints

def double(x: int) -> int:
    return x * 2

print(double("ab"), double.__annotations__)        # no enforcement at run time
print(get_type_hints(double))

class Config:
    port: int
    host: str = "localhost"

print(Config.__annotations__, hasattr(Config, "port"), Config.host)

def coerce(cls, raw):
    hints = get_type_hints(cls)
    return {name: hints[name](value) for name, value in raw.items()}

print(coerce(Config, {"port": "8080", "host": 7}))
```

```output
abab {'x': <class 'int'>, 'return': <class 'int'>}
{'x': <class 'int'>, 'return': <class 'int'>}
{'port': <class 'int'>, 'host': <class 'str'>} False localhost
{'port': 8080, 'host': '7'}
```

> [!NOTE]
> [3.14+] Annotations are evaluated lazily, so a forward reference to a name defined later no longer needs quotes or the `__future__` import, and `annotationlib.get_annotations` reads them in several formats. On 3.12 and 3.13 an undefined name in an annotation raises `NameError` when the function is defined (unless quoted or using the `__future__` import).

<!-- py: 3.14+ -->
```python
def build(x: NotYetDefined) -> None:          # no NameError when the function is defined
    return None

print("defined without error")
try:
    build.__annotations__
except NameError as exc:
    print("evaluated lazily:", exc)
```

```output
defined without error
evaluated lazily: name 'NotYetDefined' is not defined
```

Static-only constructs (`TYPE_CHECKING` imports, `Protocol` without `runtime_checkable`, `Literal`, `cast`) have no effect at run time. `typing.cast(T, x)` does nothing at run time; `isinstance` works with classes, `runtime_checkable` Protocols and (since 3.10) union types.

> [!IMPORTANT]
> Interview (H8): hints are metadata that the interpreter ignores for behaviour; static tools check them ahead of time, runtime libraries can read them to validate or convert; they cost a bit at definition time and are evaluated lazily in 3.14+.

## 12. Production-grade practices (Production)

- **Do not use internals in application logic.** `id()`, `getrefcount`, `gc` tricks and bytecode are for understanding and debugging; they vary by version and implementation.
- **Release resources explicitly** (`with`, `close()`), not through `__del__`; finalisers run at unpredictable times for cycles and at interpreter shutdown.
- **Break cycles on purpose**: weak references for back-pointers and caches; avoid holding large objects in cycles with `__del__`-based cleanup.
- **Measure memory** with `tracemalloc`, `sys.getsizeof` plus `gc.get_referrers`, or profilers; use `__slots__` or compact structures (arrays, NumPy) only for millions of objects, after measuring.
- **Prefer simple tools over metaclasses**: functions, decorators, descriptors, `__init_subclass__`, dataclasses, `Protocol`s. Metaclass conflicts and debugging cost are real.
- **Keep `__getattr__` strict**: raise `AttributeError` for unknown names, forward only what you mean to, and document it.
- **Validate at the boundary** (descriptors, dataclass `__post_init__`, pydantic) and trust types inside.
- **Tune the GC only with evidence**: `gc.freeze()` before forking workers, `gc.disable()` for short batch jobs that create no cycles; re-enable and measure.
- **Pin and test on every supported Python version**: internals change (GC design, `getrefcount` values, bytecode, annotation evaluation).

```python
import gc
import weakref

class Cache:
    def __init__(self):
        self._items = weakref.WeakValueDictionary()

    def get(self, key, factory):
        value = self._items.get(key)
        if value is None:
            value = factory()
            self._items[key] = value
        return value

class Big:
    pass

cache = Cache()
first = cache.get("k", Big)
print(cache.get("k", Big) is first)
del first
gc.collect()
print(len(cache._items))
```

```output
True
0
```

## 13. AI engineer's lens

### 13.1 Validated hyperparameters with descriptors

```python
class Range:
    def __init__(self, low, high):
        self.low, self.high = low, high

    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, obj, owner):
        return self if obj is None else getattr(obj, self.name)

    def __set__(self, obj, value):
        if not self.low <= value <= self.high:
            raise ValueError(f"{self.name[1:]} must be in [{self.low}, {self.high}], got {value}")
        setattr(obj, self.name, value)

class TrainConfig:
    learning_rate = Range(1e-6, 1.0)
    dropout = Range(0.0, 0.9)

    def __init__(self, learning_rate, dropout):
        self.learning_rate, self.dropout = learning_rate, dropout

print(TrainConfig(0.001, 0.1).learning_rate)
try:
    TrainConfig(0.001, 1.5)
except ValueError as exc:
    print(exc)
```

```output
0.001
dropout must be in [0.0, 0.9], got 1.5
```

### 13.2 A model registry with `__init_subclass__`

```python
class Model:
    registry = {}

    def __init_subclass__(cls, key=None, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.registry[key or cls.__name__.lower()] = cls

    @classmethod
    def create(cls, key, **params):
        return cls.registry[key](**params)

class Linear(Model):
    def __init__(self, dim=2):
        self.dim = dim

class Tree(Model, key="gbt"):
    def __init__(self, depth=3):
        self.depth = depth

print(sorted(Model.registry), Model.create("gbt", depth=5).depth, Model.create("linear").dim)
```

```output
['gbt', 'linear'] 5 2
```

### 13.3 Lazy loading of heavy resources with `__getattr__`

```python
class LazyModel:
    loads = 0

    def __getattr__(self, name):
        if name == "weights":
            type(self).loads += 1
            self.weights = [0.1, 0.2, 0.3]           # cached in the instance: next access skips __getattr__
            return self.weights
        raise AttributeError(name)

m = LazyModel()
print(m.weights, m.weights, LazyModel.loads)
```

```output
[0.1, 0.2, 0.3] [0.1, 0.2, 0.3] 1
```

### 13.4 Memory per token object with `__slots__`

```python
import tracemalloc

class TokenDict:
    def __init__(self, text, start):
        self.text, self.start = text, start

class TokenSlots:
    __slots__ = ("text", "start")
    def __init__(self, text, start):
        self.text, self.start = text, start

def measure(cls, n=20_000):
    tracemalloc.start()
    items = [cls("a", i) for i in range(n)]
    current, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return current

print("slots use less memory:", measure(TokenSlots) < measure(TokenDict))
```

```output
slots use less memory: True
```

### 13.5 A weak-reference cache for embeddings

```python
import gc
import weakref

class Embedding:
    def __init__(self, vector):
        self.vector = vector

cache = weakref.WeakValueDictionary()

def embed(text):
    if text in cache:
        return cache[text]
    result = Embedding([float(len(text))])
    cache[text] = result
    return result

held = embed("hello")
print(embed("hello") is held, len(cache))
del held
gc.collect()
print(len(cache))
```

```output
True 1
0
```

### 13.6 Coercing configuration from annotations

```python
from dataclasses import dataclass, fields

@dataclass
class ServeConfig:
    port: int = 8000
    batch_size: int = 8
    use_gpu: bool = False

def load(cls, raw):
    kwargs = {}
    for f in fields(cls):
        if f.name in raw:
            value = raw[f.name]
            kwargs[f.name] = (str(value).lower() in {"1", "true", "yes"}) if f.type is bool else f.type(value)
    return cls(**kwargs)

print(load(ServeConfig, {"port": "9000", "use_gpu": "true"}))
```

```output
ServeConfig(port=9000, batch_size=8, use_gpu=True)
```

## 14. Capstone project

A tiny declarative **schema framework** (like a minimal ORM or pydantic) that combines the section's ideas: descriptors validate fields, `__set_name__` learns names, `__init_subclass__` collects fields and registers every schema in a weak registry, `__slots__` keeps instances small, and a generated `__init__` plus `to_dict` complete the API.

```python
import gc
import weakref

class Field:
    def __init__(self, kind, *, default=None, validator=None):
        self.kind, self.default, self.validator = kind, default, validator

    def __set_name__(self, owner, name):
        self.name = name
        self.slot = "_" + name

    def __get__(self, obj, owner):
        return self if obj is None else getattr(obj, self.slot)

    def __set__(self, obj, value):
        if not isinstance(value, self.kind):
            raise TypeError(f"{self.name} must be {self.kind.__name__}, got {type(value).__name__}")
        if self.validator and not self.validator(value):
            raise ValueError(f"{self.name} failed validation: {value!r}")
        setattr(obj, self.slot, value)

class Schema:
    registry = weakref.WeakValueDictionary()
    _fields = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        cls._fields = {n: f for base in reversed(cls.__mro__) for n, f in vars(base).items() if isinstance(f, Field)}
        cls.__slots__ = tuple(f.slot for f in cls._fields.values())
        Schema.registry[cls.__name__] = cls

    def __init__(self, **values):
        unknown = set(values) - set(self._fields)
        if unknown:
            raise TypeError(f"unknown fields: {sorted(unknown)}")
        for name, field in self._fields.items():
            setattr(self, name, values.get(name, field.default))

    def to_dict(self):
        return {name: getattr(self, name) for name in self._fields}

    def __repr__(self):
        args = ", ".join(f"{k}={v!r}" for k, v in self.to_dict().items())
        return f"{type(self).__name__}({args})"

class User(Schema):
    name = Field(str, validator=lambda s: s.strip() != "")
    age = Field(int, default=18, validator=lambda n: 0 <= n < 150)

user = User(name="Ann", age=30)
assert user.to_dict() == {"name": "Ann", "age": 30}
assert User(name="Bob").age == 18
assert repr(user) == "User(name='Ann', age=30)"
for bad in ({"name": 5}, {"name": "x", "age": 200}, {"name": "x", "colour": "red"}):
    try:
        User(**bad)
    except (TypeError, ValueError):
        pass
    else:
        raise AssertionError(bad)
assert Schema.registry["User"] is User and list(User._fields) == ["name", "age"]
user.age = 31
assert user.age == 31
print(user, sorted(Schema.registry))
```

```output
User(name='Ann', age=31) ['User']
```

## 15. Solving this section's programming problems

### 1. Validated Attribute Descriptor

**Question**
Implement a descriptor class `Positive` that only allows values greater than zero.

Use it as a class attribute so that assigning an invalid value raises `ValueError`.

**Example**
- Input: `class P: age = Positive()`, then `p = P(); p.age = -1` and `p.age = 5`
- Output: the first assignment raises `ValueError`; the second succeeds

**Hints.** (1) A descriptor is a class with `__get__` and `__set__` used as a class attribute. (2) Store the value on the instance under a private name; `__set_name__` tells the descriptor its attribute name. (3) Validate in `__set__` and raise `ValueError` for values less than or equal to zero.

**Edge cases.** Zero (invalid), floats, a missing value (the descriptor should raise `AttributeError` on read), class-level access (`P.age` returns the descriptor), two instances must not share the value.

**Complexity.** O(1) per access.

<details>
<summary>Reference solution</summary>

```python
class Positive:
    def __set_name__(self, owner, name):
        self.private = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private)

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError("value must be greater than zero")
        setattr(instance, self.private, value)

class P:
    age = Positive()

p = P()
try:
    p.age = -1
except ValueError:
    print("negative rejected")
p.age = 5
q = P()
q.age = 9
assert (p.age, q.age) == (5, 9)
try:
    p.age = 0
except ValueError:
    pass
else:
    raise AssertionError("zero must be rejected")
print(p.age)
```

```output
negative rejected
5
```

</details>


### 2. Registry Metaclass

**Question**
Write a metaclass `Registry` that records every class created with it in a dictionary, keyed by class name.

**Example**
- Input: define classes `A` and `B` with `metaclass=Registry`
- Output: `Registry.classes == {'A': A, 'B': B}`

**Hints.** (1) A metaclass subclasses `type`. (2) Override `__new__` (or `__init__`) to receive the class name and the finished class object. (3) Store it in a dictionary on the metaclass; classes that use `metaclass=Registry`, and their subclasses, are recorded.

**Edge cases.** Subclasses register too, two classes with the same name overwrite each other (key by qualified name in real projects), the registry class itself must not register.

**Complexity.** O(1) per class created.

<details>
<summary>Reference solution</summary>

```python
class Registry(type):
    classes = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        mcs.classes[name] = cls
        return cls

class A(metaclass=Registry):
    pass

class B(metaclass=Registry):
    pass

assert Registry.classes == {"A": A, "B": B}
class C(A):
    pass
assert Registry.classes["C"] is C
print(sorted(Registry.classes))
```

```output
['A', 'B', 'C']
```

</details>


### 3. `__slots__` Restriction

**Question**
Define a class that declares `__slots__ = ('x',)`.

Show that assigning an attribute not listed in `__slots__` fails.

**Example**
- Input: `s = S(); s.x = 1; s.y = 2`
- Output: `s.x = 1` works; `s.y = 2` raises `AttributeError`

**Hints.** (1) `__slots__ = ("x",)` defines the only allowed instance attributes. (2) Instances then have no `__dict__`. (3) Assigning `s.y` raises `AttributeError`.

**Edge cases.** Subclass without `__slots__` regains a `__dict__`, a class-level default with the same name as a slot is an error, add `"__weakref__"` if weak references are needed.

**Complexity.** O(1).

<details>
<summary>Reference solution</summary>

```python
class S:
    __slots__ = ("x",)

s = S()
s.x = 1
try:
    s.y = 2
except AttributeError as exc:
    print(type(exc).__name__, "'z' attribute rejected")
assert s.x == 1 and not hasattr(s, "__dict__")

class Child(S):
    pass

c = Child()
c.y = 5                      # the subclass has no __slots__, so it has a __dict__ again
assert c.y == 5 and hasattr(c, "__dict__")
```

```output
AttributeError 'z' attribute rejected
```

</details>


### 4. Reference Counting

**Question**
Create a list, bind a second name to the same object, and check its reference count with `sys.getrefcount`.

Explain why the result is higher than the number of variables.

**Example**
- Input: `a = []; b = a; sys.getrefcount(a)`
- Output: `3` (name `a`, name `b`, and the temporary argument of the call)

**Hints.** (1) `sys.getrefcount(obj)` returns the count including a temporary reference for the call argument. (2) Compare before and after creating the alias instead of trusting an absolute number. (3) [3.14+] the interpreter avoids some temporary references, so the absolute number can be one lower than on 3.12.

**Edge cases.** Immortal objects (`None`, small integers) have huge counts that never change; free-threaded builds report differently.

**Complexity.** O(1).

<details>
<summary>Reference solution</summary>

```python
import sys

a = []
before = sys.getrefcount(a)
b = a
alias = sys.getrefcount(a)
assert alias - before == 1, "binding a second name adds exactly one reference"
del b
assert sys.getrefcount(a) == before
print("increase from the alias:", alias - before, "| absolute count is at least 2:", before >= 2)
```

```output
increase from the alias: 1 | absolute count is at least 2: True
```

</details>


### Practice tasks from the README

1. **Descriptor for validated attributes:** problem 1, generalised in chapter 13.1 with a range.
2. **Registry metaclass:** problem 2; compare with `__init_subclass__` in chapter 8.2.
3. **Inspect `sys.getrefcount` and `gc` behaviour:** problem 4 and chapter 3; the check below shows a cycle surviving `del` until the collector runs.

```python
import gc
import sys
import weakref

class Node:
    pass

a = Node()
alias_count = sys.getrefcount(a)
holder = [a]
assert sys.getrefcount(a) == alias_count + 1

x, y = Node(), Node()
x.other, y.other = y, x
probe = weakref.ref(x)
del x, y
assert probe() is not None            # reference counting alone cannot free the cycle
gc.collect()
assert probe() is None
print("cycle collected by gc")
```

```output
cycle collected by gc
```

## 16. Interview Q&A

### Medium

### Medium

#### How does Python manage memory (reference counting, private heap)?

**Short answer.** CPython allocates objects in a private heap (small ones through the pymalloc arena allocator). Each object has a reference count; when it reaches zero the object is freed immediately. A cyclic garbage collector handles reference cycles.

**Go deeper:** [Chapter 2](#2-memory-management-reference-counting-and-the-private-heap-intermediate)


#### What is garbage collection and what are generations?

**Short answer.** The garbage collector finds unreachable reference cycles. It is generational: new objects start in generation 0, survivors move to older generations that are collected less often, because most objects die young. Details differ between versions.

**Go deeper:** [Chapter 3](#3-garbage-collection-generations-and-weak-references-advanced)


#### What is the difference between CPython, PyPy and other implementations?

**Short answer.** CPython is the reference implementation (C, bytecode VM, reference counting plus GC, GIL optional in free-threaded builds). PyPy has a tracing JIT and is often faster on pure Python but has weaker C-extension support. Others run on the JVM, .NET or microcontrollers.

**Go deeper:** [Chapter 4](#4-python-implementations-intermediate)


#### What does `__slots__` do and what are its trade-offs?

**Short answer.** `__slots__` fixes the allowed attributes and removes the per-instance `__dict__`, saving memory and speeding attribute access. Trade-offs: no new attributes, no weak references unless `__weakref__` is listed, and inheritance restrictions.

**Go deeper:** [Chapter 5](#5-__slots__-intermediate)


### Hard

### Hard

#### How do reference cycles get collected and what are weak references?

**Short answer.** Cycles are found by the cyclic GC (reference counts alone never reach zero). A weak reference does not increase the count and returns `None` once the target is gone, so caches and parent pointers built from weak references do not keep objects alive or create cycles.

**Go deeper:** [Chapter 3](#3-garbage-collection-generations-and-weak-references-advanced)


#### What are descriptors and how do `property` and methods use them?

**Short answer.** A descriptor is an object with `__get__`, `__set__` or `__delete__` stored on a class; attribute access on instances calls those methods. `property`, functions (which become bound methods), `classmethod` and `staticmethod` are descriptors. Data descriptors override the instance dict; non-data descriptors do not.

**Go deeper:** [Chapter 6](#6-descriptors-advanced)


#### What is a metaclass and when would you use one?

**Short answer.** A metaclass is the class of a class (`type` by default) and controls how classes are created and instantiated. Use one when you must change class construction itself (ABCs, enums, ORMs); otherwise prefer decorators, descriptors or `__init_subclass__`.

**Go deeper:** [Chapter 8](#8-metaclasses-and-__init_subclass__-advanced)


#### How does attribute lookup work (`__getattr__` vs `__getattribute__`)?

**Short answer.** `__getattribute__` runs for every attribute access; `__getattr__` runs only when normal lookup fails. Normal lookup order: data descriptors, instance `__dict__`, then non-data descriptors and class attributes along the MRO.

**Go deeper:** [Chapter 7](#7-attribute-lookup-__getattr__-and-__getattribute__-advanced)


#### What is the bytecode and how do you inspect it with `dis`?

**Short answer.** Bytecode is the instruction list a code object holds, executed by CPython's stack-based virtual machine. Inspect it with `dis.dis(func)` or `dis.get_instructions`; the instruction set changes between versions.

**Go deeper:** [Chapter 9](#9-bytecode-and-the-dis-module-advanced)


#### What is the role of the GIL in reference counting?

**Short answer.** Reference-count updates are not atomic, so the GIL makes them (and other interpreter state changes) safe by letting one thread run bytecode at a time. It does not make your own code thread-safe, and free-threaded builds replace it with biased and deferred reference counting and immortal objects.

**Go deeper:** [Chapter 10](#10-the-gil-and-reference-counting-advanced)


#### How does `__init_subclass__` differ from metaclasses?

**Short answer.** `__init_subclass__` is a hook on a base class called when a subclass is created; it handles registration and validation simply and combines with other bases. A metaclass can also rewrite the class body, intercept `__call__` and `__prepare__`, but only one metaclass per class is allowed, so conflicts arise.

**Go deeper:** [Chapter 8](#8-metaclasses-and-__init_subclass__-advanced)


#### What are `typing` runtime vs static behaviors, and how do type hints affect execution?

**Short answer.** Annotations are stored metadata that Python does not enforce; static checkers verify them before running; runtime libraries can read them to validate or convert. They are evaluated at definition time before 3.14 and lazily from 3.14 on.

**Go deeper:** [Chapter 11](#11-typing-runtime-versus-static-advanced)


## 17. Cheat sheet, common mistakes and further reading

| Topic | Remember |
|---|---|
| Names and objects | names are references; `is` is identity, `==` is equality |
| Reference counting | count hits zero, freed at once; `sys.getrefcount` is one higher |
| Cyclic GC | `gc.collect()`, generations, `gc.freeze()` |
| Weak references | `weakref.ref`, `WeakValueDictionary`, `finalize` |
| `__slots__` | no `__dict__`, less memory, no dynamic attributes |
| Descriptors | `__get__`, `__set__`, `__set_name__`; data beats instance dict |
| Lookup | data descriptor, instance dict, non-data descriptor/class; then `__getattr__` |
| Metaclass | class of a class; `type(name, bases, ns)` |
| `__init_subclass__` | subclass hook, simpler than a metaclass |
| Bytecode | `dis.dis`, code objects, `.pyc` |
| GIL | protects interpreter state and refcounts, not your logic |
| Typing | metadata only; checked statically or by libraries |

### Common mistakes

1. Using `is` to compare numbers or strings.
2. Mutable default arguments shared between calls.
3. Relying on `__del__` for cleanup. Use `with`.
4. Creating cycles with `__del__` or large objects and expecting instant release.
5. Treating `id()` or `getrefcount` values as stable across versions.
6. Using `__slots__` without measuring, or forgetting inheritance rules.
7. Storing descriptor values on the descriptor itself (shared by all instances).
8. Infinite recursion in `__getattribute__` or `__setattr__`. Use `object.__getattribute__`.
9. `__getattr__` that never raises `AttributeError`.
10. Reaching for a metaclass when `__init_subclass__` or a decorator is enough.
11. Believing the GIL makes `counter += 1` atomic.
12. Assuming annotations validate arguments at run time.
13. Using `typing.cast` as if it converted values.
14. Benchmarking or profiling reading bytecode instead of measuring.

### Further reading

- [Data model](https://docs.python.org/3/reference/datamodel.html)
- [Descriptor HowTo Guide](https://docs.python.org/3/howto/descriptor.html)
- [gc](https://docs.python.org/3/library/gc.html) and [weakref](https://docs.python.org/3/library/weakref.html)
- [dis](https://docs.python.org/3/library/dis.html)
- [Free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html)
- [Annotations best practices](https://docs.python.org/3/howto/annotations.html)

### Related sections

05-oop, 08-iterators-generators-decorators, 09-concurrency-and-async, 12-standard-library
