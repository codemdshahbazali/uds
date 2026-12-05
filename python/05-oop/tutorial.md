# 05 - Object-Oriented Programming: Complete Tutorial

> [!NOTE]
> **Audience.** Beginners who know functions and the basic data types, up to engineers who want production-grade object design and interview-ready answers.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+].
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 11 in order. Chapters 12 to 14 cover production habits, AI-engineering applications and a capstone project, chapter 15 solves the programming problems, and chapter 16 answers every README question as a self-test. Every `python` block is complete: copy it into a file and run it. The block after it shows its output, and `...` stands for elided text. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Classes, objects, `self` and `__init__` (Beginner)](#1-classes-objects-self-and-__init__-beginner)
- [2. Attributes and method kinds (Beginner to Intermediate)](#2-attributes-and-method-kinds-beginner-to-intermediate)
- [3. The four pillars of OOP in Python (Beginner to Intermediate)](#3-the-four-pillars-of-oop-in-python-beginner-to-intermediate)
- [4. Encapsulation, properties and name mangling (Intermediate)](#4-encapsulation-properties-and-name-mangling-intermediate)
- [5. Inheritance, `super()` and the MRO (Intermediate to Advanced)](#5-inheritance-super-and-the-mro-intermediate-to-advanced)
- [6. String representations and special methods (Intermediate)](#6-string-representations-and-special-methods-intermediate)
- [7. Dataclasses (Intermediate)](#7-dataclasses-intermediate)
- [8. Abstract base classes, protocols and duck typing (Advanced)](#8-abstract-base-classes-protocols-and-duck-typing-advanced)
- [9. Operator overloading and rich comparisons (Advanced)](#9-operator-overloading-and-rich-comparisons-advanced)
- [10. `__new__`, `__init__` and the singleton pattern (Advanced)](#10-__new__-__init__-and-the-singleton-pattern-advanced)
- [11. Composition over inheritance and design patterns (Advanced)](#11-composition-over-inheritance-and-design-patterns-advanced)
- [12. Production-grade practices (Production)](#12-production-grade-practices-production)
- [13. AI engineer's lens](#13-ai-engineers-lens)
- [14. Capstone project](#14-capstone-project)
- [15. Solving this section's programming problems](#15-solving-this-sections-programming-problems)
- [16. Interview Q&A](#16-interview-qa)
- [17. Cheat sheet, common mistakes and further reading](#17-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

Nothing to install: everything here is the standard library. You need Python 3.12 or newer and a terminal. Create an isolated environment once per project.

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
> If PowerShell refuses to run `Activate.ps1`, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once. The complete installation guide for Windows, macOS and Linux is in [tutorial 01](../01-basics/tutorial.md).

## 1. Classes, objects, `self` and `__init__` (Beginner)

### 1.1 A class is a blueprint, an object is a thing built from it

A **class** describes what a kind of thing knows (its data, called attributes) and can do (its functions, called methods). An **object**, also called an **instance**, is one concrete thing built from the class. A cookie cutter is the class; each cookie is an object. Objects of one class share behaviour but hold their own data.

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name} says woof"

rex = Dog("Rex")
fido = Dog("Fido")
print(rex.bark())
print(fido.bark())
print(type(rex).__name__, isinstance(rex, Dog), rex is fido, rex == fido)
```

```output
Rex says woof
Fido says woof
Dog True False False
```

### 1.2 What `self` and `__init__` do

`__init__` is the **initializer**. Python calls it right after it creates a new, empty object so you can fill in the attributes. (The method that creates the object is `__new__`; see chapter 10.) `self` is only a naming convention for the first parameter: it receives the object the method was called on. So `obj.method(x)` is shorthand for `Class.method(obj, x)`.

```python
class Counter:
    def __init__(self, start=0):
        self.value = start

    def increment(self):
        self.value += 1
        return self.value

c = Counter()
print(c.increment())
print(Counter.increment(c))      # the same call, written out in full
print(c.__dict__)                # attributes live in a dict on the instance
```

```output
1
2
{'value': 2}
```

> [!WARNING]
> `__init__` must return `None`. Returning anything else raises a `TypeError`, as the next block shows. Constructing an object never returns what `__init__` returns.

```python
class Broken:
    def __init__(self):
        return 5

try:
    Broken()
except TypeError as exc:
    print(exc)
```

```output
__init__() should return None, not 'int'
```

### 1.3 Everything is an object

Numbers, strings, functions and even classes are objects. A class is an object whose type is `type`. That fact matters for metaclasses (tutorial 13).

```python
class Dog:
    pass

for thing in (5, "a", len, Dog, Dog()):
    print(type(thing).__name__)
```

```output
int
str
builtin_function_or_method
type
Dog
```

A realistic first class: a prompt template used in an LLM application. It bundles data (the template text) with behaviour (rendering).

```python
class PromptTemplate:
    def __init__(self, template):
        self.template = template

    def render(self, **values):
        return self.template.format(**values)

qa = PromptTemplate("Answer briefly: {question}")
print(qa.render(question="What is a class?"))
```

```output
Answer briefly: What is a class?
```

> [!IMPORTANT]
> **Interview note (E1, E2).** A class is the blueprint and an object is an instance of it. `self` is the explicit first parameter that receives the instance, and `__init__` initializes an already-created object; it is not the constructor.

## 2. Attributes and method kinds (Beginner to Intermediate)

### 2.1 Instance attributes versus class attributes

An **instance attribute** belongs to one object (set through `self`). A **class attribute** is defined in the class body and shared by every instance. Attribute lookup checks the instance first, then the class, then the parent classes.

```python
class Model:
    created = 0                    # class attribute: shared

    def __init__(self, name):
        self.name = name           # instance attribute: one per object
        Model.created += 1

a, b = Model("a"), Model("b")
print(Model.created, a.created)
a.created = 99                     # creates an instance attribute that shadows the class one
print(a.created, b.created, Model.created)
print("created" in a.__dict__, "created" in b.__dict__)
```

```output
2 2
99 2 2
True False
```

> [!WARNING]
> A mutable class attribute such as a list is shared by every instance. Create mutable state in `__init__` instead.

```python
class Bad:
    tags = []                      # one list for ALL instances

    def add(self, tag):
        self.tags.append(tag)

x, y = Bad(), Bad()
x.add("a")
print(y.tags, x.tags is y.tags)
```

```output
['a'] True
```

### 2.2 Instance, class and static methods

| Kind | First parameter | Receives | Typical use |
| --- | --- | --- | --- |
| instance method | `self` | the instance | behaviour that uses instance data |
| `@classmethod` | `cls` | the class (or subclass) | alternative constructors, factories |
| `@staticmethod` | none | nothing automatic | a utility that belongs to the class namespace |

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        return cls((fahrenheit - 32) * 5 / 9)      # cls, so subclasses get their own type

    @staticmethod
    def is_valid(celsius):
        return celsius >= -273.15

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

class Reading(Temperature):
    pass

t = Temperature.from_fahrenheit(212)
print(t.celsius, t.to_fahrenheit(), Temperature.is_valid(-300))
print(type(Reading.from_fahrenheit(32)).__name__)
```

```output
100.0 212.0 False
Reading
```

A classmethod is the Pythonic way to offer several constructors, for example loading a config from a dict or a JSON string.

```python
import json

class Config:
    def __init__(self, host, port):
        self.host, self.port = host, port

    @classmethod
    def from_json(cls, text):
        return cls(**json.loads(text))

cfg = Config.from_json('{"host": "localhost", "port": 8080}')
print(cfg.host, cfg.port)
```

```output
localhost 8080
```

> [!IMPORTANT]
> **Interview note (E3, M1).** Class attributes are shared and instance attributes are per object; assigning through an instance creates a new instance attribute. Use `@classmethod` when the method needs the class (factories), `@staticmethod` for a plain function that lives in the class namespace, and an instance method otherwise.

## 3. The four pillars of OOP in Python (Beginner to Intermediate)

### 3.1 Encapsulation, abstraction, inheritance, polymorphism

- **Encapsulation**: bundle data with the methods that use it and control access to it. Python relies on conventions (`_name`) and properties rather than enforced privacy.
- **Abstraction**: expose a simple interface and hide the details. Callers use `notifier.send(message)` without knowing how.
- **Inheritance**: a subclass reuses and extends a parent class (chapter 5).
- **Polymorphism**: different classes answer the same method call in their own way.

Python adds **duck typing**: if an object has the method you call, it works, whatever its class.

```python
class Notifier:
    def send(self, message):
        raise NotImplementedError

class Email(Notifier):
    def send(self, message):
        return f"email: {message}"

class Sms(Notifier):
    def send(self, message):
        return f"sms: {message}"

class Console:                       # no common parent: duck typing still works
    def send(self, message):
        return f"console: {message}"

for channel in (Email(), Sms(), Console()):
    print(channel.send("deploy finished"))
```

```output
email: deploy finished
sms: deploy finished
console: deploy finished
```

> [!TIP]
> OOP is a tool, not a goal. A plain function or a dataclass (chapter 7) is often simpler than a class with behaviour. Reach for inheritance last (chapter 11).

> [!IMPORTANT]
> **Interview note (E4).** Name the four pillars, then add that Python favours duck typing and conventions over declared interfaces and enforced private members.

## 4. Encapsulation, properties and name mangling (Intermediate)

### 4.1 Conventions and `@property`

A single leading underscore (`_balance`) means "internal, do not touch". A **property** looks like an attribute but runs code, which lets you validate on assignment, compute values on demand, or make an attribute read-only without changing the calling code.

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius                 # goes through the setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):                      # computed, read-only
        return self._celsius * 9 / 5 + 32

t = Temperature(25)
print(t.fahrenheit)
try:
    t.celsius = -300
except ValueError as exc:
    print(exc)
try:
    t.fahrenheit = 1
except AttributeError as exc:
    print(type(exc).__name__)
```

```output
77.0
below absolute zero
AttributeError
```

### 4.2 Name mangling with a double underscore

A name that starts with two underscores and does not end with two (`__token`) is renamed inside the class to `_ClassName__token`. This prevents accidental clashes with subclasses; it is not security.

```python
class Secret:
    def __init__(self):
        self.__token = "abc"

s = Secret()
print(hasattr(s, "__token"), s._Secret__token)
print(sorted(vars(s)))
```

```output
False abc
['_Secret__token']
```

> [!IMPORTANT]
> **Interview note (M4).** Single underscore is a convention, double underscore triggers name mangling to avoid subclass clashes, and `@property` with a setter gives controlled access. Python has no truly private attributes.

## 5. Inheritance, `super()` and the MRO (Intermediate to Advanced)

### 5.1 Inheritance and `super()`

A subclass inherits attributes and methods and may override them. `super()` returns a proxy that calls the **next class in the method resolution order**, which is the parent in simple cases.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Dog(Animal):
    def __init__(self, name, tricks):
        super().__init__(name)             # reuse the parent initializer
        self.tricks = tricks

    def speak(self):
        return "woof"

d = Dog("Rex", ["sit"])
print(d.name, d.speak(), isinstance(d, Animal), issubclass(Dog, Animal))
```

```output
Rex woof True True
```

### 5.2 Method resolution order, C3 and the diamond problem

With several parents, Python must decide which class to search first. The **method resolution order (MRO)** is that list, computed by **C3 linearization**: the class itself, then a merge of the parents' own linearizations that keeps every class before its parents and keeps the order of the base list. The **diamond problem** is a class `D(B, C)` where `B` and `C` both inherit from `A`: C3 guarantees `A` is visited once, after both `B` and `C`.

```python
class A:
    def hello(self):
        return ["A"]

class B(A):
    def hello(self):
        return ["B"] + super().hello()

class C(A):
    def hello(self):
        return ["C"] + super().hello()

class D(B, C):
    def hello(self):
        return ["D"] + super().hello()

print(D().hello())
print([k.__name__ for k in D.__mro__])
```

```output
['D', 'B', 'C', 'A']
['D', 'B', 'C', 'A', 'object']
```

The merge for `D(B, C)`: `L[D] = D + merge(L[B], L[C], [B, C])` with `L[B] = [B, A, object]` and `L[C] = [C, A, object]`. Take `B` (it is not in the tail of any other list); `A` is blocked because it is in the tail of `L[C]`, so take `C`; then `A`, then `object`. Inconsistent orderings have no valid merge:

```python
class X: pass
class Y(X): pass

try:
    class Z(X, Y):
        pass
except TypeError as exc:
    print(" ".join(str(exc).split()))
```

```output
Cannot create a consistent method resolution order (MRO) for bases X, Y
```

### 5.3 Cooperative multiple inheritance and mixins

Every `__init__` in a cooperative hierarchy accepts `**kwargs` and passes the rest up with `super()`. A **mixin** is a small class that adds one behaviour and is meant to be combined with others.

```python
import json

class JsonMixin:
    def to_json(self):
        return json.dumps(self.__dict__, sort_keys=True)

class Base:
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

class User(JsonMixin, Base):
    def __init__(self, name, **kwargs):
        super().__init__(**kwargs)
        self.name = name

print(User("ann").to_json())
print([k.__name__ for k in User.__mro__])
```

```output
{"name": "ann"}
['User', 'JsonMixin', 'Base', 'object']
```

> [!IMPORTANT]
> **Interview note (M2, M3, H3).** `super()` follows the MRO, not necessarily the direct parent. C3 linearization gives a consistent order in which each class precedes its parents; `Class.__mro__` shows it. The diamond problem is solved because each class appears once in that order.

## 6. String representations and special methods (Intermediate)

### 6.1 `__str__` versus `__repr__`

`__repr__` is for developers: unambiguous, ideally something you could paste back into code. `__str__` is for users: readable. `print` and `str()` use `__str__`; the REPL, containers and `repr()` use `__repr__`. If only `__repr__` exists, it is used for both.

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Point({self.x!r}, {self.y!r})"

    def __str__(self):
        return f"({self.x}, {self.y})"

p = Point(1, 2)
print(p, repr(p), [p], f"{p!r}")

class Plain:
    pass

print(repr(Plain()).startswith("<__main__.Plain object at 0x"))
```

```output
(1, 2) Point(1, 2) [Point(1, 2)] Point(1, 2)
True
```

### 6.2 The data model: special methods Python calls for you

Special (dunder) methods let your objects behave like built-ins. You never call them directly; Python does, when you use an operator or a built-in function.

| You write | Python calls |
| --- | --- |
| `len(x)` | `x.__len__()` |
| `x[i]` | `x.__getitem__(i)` |
| `for a in x` | `x.__iter__()` |
| `a in x` | `x.__contains__(a)` |
| `x()` | `x.__call__()` |
| `bool(x)` | `x.__bool__()` or `__len__` |
| `x == y` | `x.__eq__(y)` |
| `hash(x)` | `x.__hash__()` |

```python
class Playlist:
    def __init__(self, *songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        return self._songs[index]

    def __contains__(self, song):
        return song in self._songs

    def __call__(self):
        return f"{len(self)} songs"

p = Playlist("a", "b", "c")
print(len(p), p[1], "b" in p, list(p), p(), bool(Playlist()))
```

```output
3 b True ['a', 'b', 'c'] 3 songs False
```

> [!IMPORTANT]
> **Interview note (M5).** `__repr__` is unambiguous and for developers; `__str__` is readable and for users; define `__repr__` first because it is the fallback.

## 7. Dataclasses (Intermediate)

### 7.1 What `@dataclass` generates

A **dataclass** writes `__init__`, `__repr__` and `__eq__` for you from annotated fields. Use it for classes that mainly hold data. Mutable defaults need `field(default_factory=...)`.

```python
from dataclasses import dataclass, field, asdict, replace

@dataclass
class Sample:
    text: str
    label: int = 0
    tags: list = field(default_factory=list)

s = Sample("hello")
s.tags.append("a")
print(s)
print(s == Sample("hello", 0, ["a"]))
print(asdict(s))
print(replace(s, label=1))
```

```output
Sample(text='hello', label=0, tags=['a'])
True
{'text': 'hello', 'label': 0, 'tags': ['a']}
Sample(text='hello', label=1, tags=['a'])
```

> [!WARNING]
> A mutable default such as `[]` is rejected, protecting you from the shared-state bug of chapter 2.

```python
from dataclasses import dataclass

try:
    @dataclass
    class Bad:
        items: list = []
except ValueError as exc:
    print(exc)
```

```output
mutable default <class 'list'> for field items is not allowed: use default_factory
```

### 7.2 `frozen`, `order`, `slots`, `kw_only` and `__post_init__`

```python
from dataclasses import dataclass, field, FrozenInstanceError

@dataclass(frozen=True, order=True, slots=True)
class Version:
    major: int
    minor: int = 0

v1, v2 = Version(1, 2), Version(1, 10)
print(v1 < v2, hash(v1) == hash(Version(1, 2)))
try:
    v1.major = 2
except FrozenInstanceError as exc:
    print(type(exc).__name__)
print(hasattr(v1, "__dict__"))

@dataclass
class Rect:
    width: float
    height: float
    area: float = field(init=False)

    def __post_init__(self):
        self.area = self.width * self.height

print(Rect(2, 3))

@dataclass(kw_only=True)
class Job:
    name: str
    retries: int = 3

print(Job(name="train"))
```

```output
True True
FrozenInstanceError
False
Rect(width=2, height=3, area=6)
Job(name='train', retries=3)
```

> [!WARNING]
> A dataclass with `eq=True` that is not frozen sets `__hash__` to `None`, so its instances cannot be dict keys or set members. Use `frozen=True` for value objects.

```python
from dataclasses import dataclass

@dataclass
class P:
    x: int

try:
    hash(P(1))
except TypeError as exc:
    print(exc)
```

```output
unhashable type: 'P'
```

Compared with alternatives: `namedtuple` is an immutable tuple; a plain class gives full control; libraries such as `pydantic` add runtime validation and parsing. Dataclasses add no validation by default.

> [!IMPORTANT]
> **Interview note (M6).** Use dataclasses for data-holding classes: they remove boilerplate, support defaults, ordering, immutability and slots, and `__post_init__` for derived fields.

## 8. Abstract base classes, protocols and duck typing (Advanced)

### 8.1 `abc`: enforcing an interface

An **abstract base class** declares methods that subclasses must implement. Instantiating a class with unimplemented abstract methods fails immediately, which catches mistakes early.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

try:
    Shape()
except TypeError as exc:
    print(exc)
print(Square(3).area())
```

```output
Can't instantiate abstract class Shape without an implementation for abstract method 'area'
9
```

### 8.2 Duck typing, `Protocol` and `register`

Duck typing needs no declaration: call the method and handle `AttributeError` (EAFP: easier to ask forgiveness than permission). A **`typing.Protocol`** describes the interface structurally so a type checker can verify it without inheritance. A **virtual subclass** is declared with `register`.

```python
from abc import ABC
from typing import Protocol, runtime_checkable

@runtime_checkable
class Closeable(Protocol):
    def close(self) -> None: ...

class Resource:
    def close(self) -> None:
        print("closed")

print(isinstance(Resource(), Closeable), isinstance(object(), Closeable))

class Plugin(ABC):
    pass

class External:                        # not a subclass of Plugin
    pass

Plugin.register(External)
print(issubclass(External, Plugin), isinstance(External(), Plugin))
```

```output
True False
True True
```

| Approach | Checked | Needs inheritance | Best for |
| --- | --- | --- | --- |
| duck typing | at call time | no | small scripts, flexibility |
| ABC | at instantiation | yes (or `register`) | frameworks that must reject incomplete subclasses |
| `Protocol` | by a type checker | no | typed code with structural interfaces |

> [!IMPORTANT]
> **Interview note (H1).** ABCs enforce a nominal interface at runtime; duck typing trusts the object has the method; protocols give duck typing static checking.

## 9. Operator overloading and rich comparisons (Advanced)

### 9.1 Arithmetic and equality

Implement `__add__` and friends to make `+` work. Return `NotImplemented` (not raise) for types you do not understand, so Python can try the other operand's reflected method (`__radd__`) before raising `TypeError`. If you define `__eq__`, define `__hash__` consistently or the class becomes unhashable.

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        if not isinstance(k, (int, float)):
            return NotImplemented
        return Vector(self.x * k, self.y * k)

    __rmul__ = __mul__                       # makes 3 * v work too

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

a, b = Vector(1, 2), Vector(3, 4)
print(a + b, b - a, a * 3, 3 * a, a == Vector(1, 2), abs(b))
print(len({a, Vector(1, 2)}))
try:
    a + 1
except TypeError as exc:
    print(exc)
```

```output
Vector(4, 6) Vector(2, 2) Vector(3, 6) Vector(3, 6) True 5.0
1
unsupported operand type(s) for +: 'Vector' and 'int'
```

### 9.2 Ordering with `total_ordering`

Define `__eq__` and one ordering method; `functools.total_ordering` derives the rest.

```python
from functools import total_ordering

@total_ordering
class Money:
    def __init__(self, cents):
        self.cents = cents

    def __eq__(self, other):
        return isinstance(other, Money) and self.cents == other.cents

    def __lt__(self, other):
        return self.cents < other.cents

    def __hash__(self):
        return hash(self.cents)

    def __repr__(self):
        return f"Money({self.cents})"

print(sorted([Money(500), Money(100), Money(300)]))
print(Money(1) <= Money(2), max(Money(5), Money(7)))
```

```output
[Money(100), Money(300), Money(500)]
True Money(7)
```

> [!IMPORTANT]
> **Interview note (H2).** Implement `__add__`, `__eq__`, `__lt__` and return `NotImplemented` for unsupported operands. Keep `__eq__` and `__hash__` consistent. Prefer immutable value objects when overloading operators.

## 10. `__new__`, `__init__` and the singleton pattern (Advanced)

### 10.1 `__new__` creates, `__init__` initializes

`__new__(cls, ...)` is a static method that returns a new instance; `__init__(self, ...)` then initializes it. Override `__new__` to control creation, or when subclassing immutable types such as `str`, `int` or `tuple`, whose value is fixed at creation.

```python
class Upper(str):
    def __new__(cls, value):
        return super().__new__(cls, value.upper())

print(Upper("abc"), isinstance(Upper("x"), str))
```

```output
ABC True
```

### 10.2 Singleton variants

A **singleton** guarantees one instance. The most Pythonic version is simply a module-level object or a cached factory function. The class-based version overrides `__new__`.

```python
class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}            # initialize ONCE, here
        return cls._instance

a, b = Config(), Config()
a.settings["debug"] = True
print(a is b, b.settings)
```

```output
True {'debug': True}
```

> [!WARNING]
> If `__init__` also assigns state, Python runs it on **every** `Config()` call and resets the shared state.

```python
class Bad:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        self.settings = {}              # runs on every Bad() call

x = Bad()
x.settings["k"] = 1
y = Bad()
print(x is y, y.settings)
```

```output
True {}
```

```python
import threading
from functools import cache

@cache
def get_settings():                     # a cached factory is the simplest singleton
    return {"debug": False}

print(get_settings() is get_settings())

class Registry:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:             # double-checked locking for threads
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

ids = set()
threads = [threading.Thread(target=lambda: ids.add(id(Registry()))) for _ in range(8)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(len(ids))
```

```output
True
1
```

> [!TIP]
> Singletons hide global state and make tests harder. Prefer passing an object in (dependency injection) and create one instance at the application's entry point.

> [!IMPORTANT]
> **Interview note (H4).** `__new__` builds the object, `__init__` fills it in. A singleton overrides `__new__`; keep initialization out of `__init__`, or guard it.

## 11. Composition over inheritance and design patterns (Advanced)

### 11.1 "Has-a" beats "is-a" more often than you think

**Inheritance** couples a subclass to its parent's internals (the fragile base class problem). **Composition** builds an object from collaborators and delegates to them, so behaviour can be swapped at runtime.

```python
class CountingList(list):
    def __init__(self, *args):
        super().__init__(*args)
        self.adds = 0

    def append(self, item):
        self.adds += 1
        super().append(item)

c = CountingList()
c.extend([1, 2, 3])          # extend does not call append: the "override" misses it
c.append(4)
print(c.adds, len(c))
```

```output
1 4
```

```python
class Engine:
    def start(self):
        return "engine on"

class ElectricEngine:
    def start(self):
        return "silent engine on"

class Car:
    def __init__(self, engine):          # dependency injection: the engine is passed in
        self.engine = engine

    def start(self):
        return self.engine.start()       # delegation

print(Car(Engine()).start(), "|", Car(ElectricEngine()).start())
```

```output
engine on | silent engine on
```

### 11.2 Strategy, observer and delegation

A **strategy** is an interchangeable behaviour passed as a callable. An **observer** list lets objects subscribe to events. `__getattr__` can forward unknown attributes to a wrapped object.

```python
class Pricing:
    def __init__(self, strategy):
        self.strategy = strategy

    def total(self, amount):
        return self.strategy(amount)

regular = lambda amount: amount
member = lambda amount: round(amount * 0.9, 2)
print(Pricing(regular).total(100), Pricing(member).total(100))

class EventSource:
    def __init__(self):
        self._listeners = []

    def subscribe(self, callback):
        self._listeners.append(callback)

    def emit(self, event):
        for callback in self._listeners:
            callback(event)

seen = []
source = EventSource()
source.subscribe(seen.append)
source.subscribe(lambda e: seen.append(e.upper()))
source.emit("saved")
print(seen)

class Wrapper:
    def __init__(self):
        self._items = []

    def __getattr__(self, name):         # called only when normal lookup fails
        return getattr(self._items, name)

w = Wrapper()
w.append(1)
w.append(2)
print(w._items, w.count(1))
```

```output
100 90.0
['saved', 'SAVED']
[1, 2] 1
```

> [!IMPORTANT]
> **Interview note (H5).** Prefer composition because it avoids tight coupling, allows swapping behaviour at runtime, is easier to test with fakes, and avoids deep hierarchies. Use inheritance for a genuine "is-a" relationship with a stable base class.

## 12. Production-grade practices (Production)

### 12.1 Model values as immutable objects, and never use floats for money

A **value object** has no identity of its own: two `Money(5, "USD")` are interchangeable. Make it frozen so it cannot change after creation, validate in `__post_init__`, and compare by value. For money use `Decimal` (or integer cents), because binary floats cannot represent most decimal fractions exactly.

```python
from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency: str = "USD"

    def __post_init__(self):
        if not isinstance(self.amount, Decimal):
            raise TypeError("amount must be a Decimal")

    def __add__(self, other):
        if not isinstance(other, Money) or other.currency != self.currency:
            return NotImplemented
        return Money(self.amount + other.amount, self.currency)

print(Money(Decimal("19.99")) + Money(Decimal("0.01")))
print(0.1 + 0.2, Decimal("0.1") + Decimal("0.2"))
try:
    Money(19.99)
except TypeError as exc:
    print(exc)
```

```output
Money(amount=Decimal('20.00'), currency='USD')
0.30000000000000004 0.3
amount must be a Decimal
```

### 12.2 Design an exception hierarchy

Give a library or application one base exception and specific subclasses. Callers can catch the whole family or one case, and you can add attributes without breaking them.

```python
class AppError(Exception):
    """Base class for every error this application raises on purpose."""

class ValidationError(AppError):
    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field

class NotFoundError(AppError):
    pass

def find_user(users, user_id):
    if user_id not in users:
        raise NotFoundError(f"user {user_id} not found")
    return users[user_id]

for call in (lambda: find_user({1: "ann"}, 2), lambda: (_ for _ in ()).throw(ValidationError("age", "must be positive"))):
    try:
        call()
    except AppError as exc:
        print(type(exc).__name__, "->", exc)
```

```output
NotFoundError -> user 2 not found
ValidationError -> age: must be positive
```

### 12.3 Inject collaborators so tests can use fakes

Pass clocks, random generators, clients and repositories into objects instead of creating them inside. A test then substitutes a **fake** with predictable behaviour.

```python
class FakeClock:
    def __init__(self, now):
        self.now = now

    def time(self):
        return self.now

class Session:
    def __init__(self, clock, ttl):
        self.clock, self.ttl = clock, ttl
        self.created = clock.time()

    def expired(self):
        return self.clock.time() - self.created > self.ttl

clock = FakeClock(100)
session = Session(clock, ttl=60)
print(session.expired())
clock.now = 161
print(session.expired())
```

```output
False
True
```

> [!TIP]
> Checklist for class design: keep classes small and cohesive; prefer composition; make value objects frozen; validate at the boundary; give every class a useful `__repr__` for logs; avoid mutable class attributes and global singletons; document invariants; use `__slots__` or `@dataclass(slots=True)` when you create millions of small objects (tutorial 13); protect shared mutable state with locks (tutorial 09); and keep deep hierarchies out of public APIs.

## 13. AI engineer's lens

Real AI code is full of the patterns above. These examples use only the standard library and fake models, so they run anywhere.

### 13.1 The estimator protocol: `fit` and `predict`

scikit-learn established a convention: `fit(X, y)` learns and returns `self`; `predict(X)` uses what was learned (attributes ending in `_`). Any class that follows it plugs into pipelines through duck typing.

```python
class MeanBaseline:
    def fit(self, X, y):
        self.mean_ = sum(y) / len(y)
        return self

    def predict(self, X):
        return [self.mean_ for _ in X]

model = MeanBaseline().fit([[1], [2], [3]], [10, 20, 30])
print(model.predict([[4], [5]]), model.mean_)
```

```output
[20.0, 20.0] 20.0
```

### 13.2 Callable models with parameter registration and hooks

PyTorch's `nn.Module` finds parameters by intercepting attribute assignment (`__setattr__`) and runs the model through `__call__`, which also runs hooks. The same idea in miniature:

```python
class Parameter:
    def __init__(self, value):
        self.value = value

class Module:
    def __init__(self):
        object.__setattr__(self, "_params", {})
        object.__setattr__(self, "_hooks", [])

    def __setattr__(self, name, value):
        if isinstance(value, Parameter):
            self._params[name] = value
        object.__setattr__(self, name, value)

    def parameters(self):
        return sorted(self._params)

    def add_hook(self, fn):
        self._hooks.append(fn)

    def __call__(self, x):
        out = self.forward(x)
        for hook in self._hooks:
            hook(self, x, out)
        return out

class Linear(Module):
    def __init__(self, weight, bias):
        super().__init__()
        self.weight = Parameter(weight)
        self.bias = Parameter(bias)

    def forward(self, x):
        return self.weight.value * x + self.bias.value

layer = Linear(2.0, 1.0)
calls = []
layer.add_hook(lambda module, x, out: calls.append((x, out)))
print(layer(3.0), layer.parameters(), calls)
```

```output
7.0 ['bias', 'weight'] [(3.0, 7.0)]
```

### 13.3 The dataset protocol and batching

A dataset is anything with `__len__` and `__getitem__`. A data loader needs nothing more.

```python
class TextDataset:
    def __init__(self, rows):
        self.rows = list(rows)

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, index):
        return self.rows[index]

def batches(dataset, size):
    for start in range(0, len(dataset), size):
        yield [dataset[i] for i in range(start, min(start + size, len(dataset)))]

ds = TextDataset(["a", "b", "c", "d", "e"])
print(len(ds), list(batches(ds, 2)))
```

```output
5 [['a', 'b'], ['c', 'd'], ['e']]
```

### 13.4 Frozen, validated configuration

Hyperparameters belong in an immutable, validated object so a run is reproducible and mistakes fail fast.

```python
from dataclasses import dataclass

@dataclass(frozen=True, kw_only=True)
class TrainConfig:
    learning_rate: float = 1e-3
    epochs: int = 3
    batch_size: int = 32

    def __post_init__(self):
        if not 0 < self.learning_rate < 1:
            raise ValueError("learning_rate must be in (0, 1)")
        if self.epochs < 1:
            raise ValueError("epochs must be >= 1")

print(TrainConfig(epochs=5))
try:
    TrainConfig(learning_rate=5)
except ValueError as exc:
    print(exc)
```

```output
TrainConfig(learning_rate=0.001, epochs=5, batch_size=32)
learning_rate must be in (0, 1)
```

### 13.5 Tool classes with an automatic registry

An agent framework needs to find tools by name. `__init_subclass__` runs whenever a subclass is defined, so every tool registers itself (tutorial 13 explains the hook).

```python
class Tool:
    registry = {}
    name = None

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if cls.name:
            Tool.registry[cls.name] = cls

    def run(self, **kwargs):
        raise NotImplementedError

class Add(Tool):
    name = "add"

    def run(self, a, b):
        return a + b

class Upper(Tool):
    name = "upper"

    def run(self, text):
        return text.upper()

def call_tool(request):
    return Tool.registry[request["tool"]]().run(**request["args"])

print(sorted(Tool.registry))
print(call_tool({"tool": "add", "args": {"a": 2, "b": 3}}), call_tool({"tool": "upper", "args": {"text": "hi"}}))
```

```output
['add', 'upper']
5 HI
```

### 13.6 A `Protocol`-typed embedder injected into a retriever

The retriever depends on the *shape* of an embedder, not a class, so a real model client and a test fake are interchangeable.

```python
import math
from typing import Protocol

class Embedder(Protocol):
    def embed(self, text: str) -> list[float]: ...

class LetterEmbedder:                       # fake: counts of the letters a to e
    def embed(self, text):
        return [float(text.lower().count(c)) for c in "abcde"]

def cosine(u, v):
    dot = sum(a * b for a, b in zip(u, v))
    norm = math.sqrt(sum(a * a for a in u)) * math.sqrt(sum(b * b for b in v))
    return dot / norm if norm else 0.0

class Retriever:
    def __init__(self, embedder: Embedder, docs):
        self.embedder = embedder
        self.docs = [(d, embedder.embed(d)) for d in docs]

    def top(self, query, k=1):
        q = self.embedder.embed(query)
        ranked = sorted(self.docs, key=lambda item: cosine(q, item[1]), reverse=True)
        return [d for d, _ in ranked[:k]]

retriever = Retriever(LetterEmbedder(), ["bead", "cab", "deed"])
print(retriever.top("abc"), retriever.top("deed", 2))
```

```output
['cab'] ['deed', 'bead']
```

## 14. Capstone project

Build an inventory system with a frozen value object, a repository, a service that enforces rules, domain exceptions, money as `Decimal`, and an observer hook. The checks at the end are the tests.

```python
from decimal import Decimal
from dataclasses import dataclass

class InventoryError(Exception):
    pass

class OutOfStock(InventoryError):
    pass

class UnknownProduct(InventoryError):
    pass

@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: Decimal

class InMemoryRepository:
    def __init__(self):
        self._products, self._stock = {}, {}

    def add(self, product):
        self._products[product.sku] = product
        self._stock.setdefault(product.sku, 0)

    def get(self, sku):
        try:
            return self._products[sku]
        except KeyError:
            raise UnknownProduct(sku) from None

    def stock(self, sku):
        self.get(sku)
        return self._stock[sku]

    def set_stock(self, sku, quantity):
        self.get(sku)
        self._stock[sku] = quantity

    def skus(self):
        return sorted(self._products)

class Inventory:
    def __init__(self, repository):
        self.repo = repository
        self._listeners = []

    def subscribe(self, listener):
        self._listeners.append(listener)

    def _emit(self, event, sku, quantity):
        for listener in self._listeners:
            listener(event, sku, quantity)

    def receive(self, sku, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self.repo.set_stock(sku, self.repo.stock(sku) + quantity)
        self._emit("received", sku, quantity)

    def ship(self, sku, quantity):
        have = self.repo.stock(sku)
        if quantity > have:
            raise OutOfStock(f"{sku}: wanted {quantity}, have {have}")
        self.repo.set_stock(sku, have - quantity)
        self._emit("shipped", sku, quantity)

    def total_value(self):
        values = (self.repo.get(s).price * self.repo.stock(s) for s in self.repo.skus())
        return sum(values, Decimal("0"))

repo = InMemoryRepository()
repo.add(Product("A1", "Keyboard", Decimal("49.90")))
repo.add(Product("B2", "Mouse", Decimal("19.50")))
inventory = Inventory(repo)
log = []
inventory.subscribe(lambda event, sku, qty: log.append((event, sku, qty)))

inventory.receive("A1", 10)
inventory.receive("B2", 4)
inventory.ship("A1", 3)
assert repo.stock("A1") == 7
assert inventory.total_value() == Decimal("49.90") * 7 + Decimal("19.50") * 4
try:
    inventory.ship("B2", 99)
except OutOfStock as exc:
    print("refused:", exc)
try:
    inventory.receive("Z9", 1)
except UnknownProduct as exc:
    print("unknown:", exc)
assert repo.stock("B2") == 4
print(log)
print(inventory.total_value())
```

```output
refused: B2: wanted 99, have 4
unknown: Z9
[('received', 'A1', 10), ('received', 'B2', 4), ('shipped', 'A1', 3)]
427.30
```

## 15. Solving this section's programming problems

### 1. Bank Account

**Question**
Design an `Account` class created with an initial balance.

It needs `deposit(amount)` and `withdraw(amount)` methods, and a read-only `balance` property.

Withdrawing more than the balance must raise a custom `InsufficientFundsError` and leave the balance unchanged.

**Example**
- Input: `a = Account(100); a.deposit(50); a.withdraw(30); a.balance`
- Output: `120`; then `a.withdraw(500)` raises `InsufficientFundsError`

**Hints.** (1) Money is not a float: store `Decimal` or integer cents. (2) Expose `balance` as a read-only `@property` and change `_balance` only inside methods. (3) Validate first and mutate last, so a failed `withdraw` leaves the balance untouched.

**Edge cases.** Depositing zero or a negative amount; withdrawing exactly the balance; withdrawing more than the balance; assigning to `balance` directly.

**Complexity.** Every operation is O(1).

<details>
<summary>Reference solution</summary>

```python
from decimal import Decimal

class InsufficientFundsError(Exception):
    pass

class Account:
    def __init__(self, balance=0):
        self._balance = Decimal(balance)

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        amount = Decimal(amount)
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def withdraw(self, amount):
        amount = Decimal(amount)
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self._balance:
            raise InsufficientFundsError(f"balance {self._balance}, requested {amount}")
        self._balance -= amount

a = Account(100)
a.deposit(50)
a.withdraw(30)
assert a.balance == 120
try:
    a.withdraw(500)
except InsufficientFundsError:
    assert a.balance == 120
try:
    a.balance = 0
except AttributeError:
    pass
print(a.balance)
```

```output
120
```

</details>


### 2. Shape Polymorphism

**Question**
Create a base class `Shape` with an abstract method `area()`.

Implement `Circle(radius)` and `Rectangle(width, height)` as subclasses.

Calling `area()` on a list of mixed shapes must work without checking their types.

**Example**
- Input: `[Circle(1), Rectangle(2, 3)]`, calling `.area()` on each
- Output: `3.14` (rounded to 2 decimals), `6`

**Hints.** (1) Polymorphism means the caller treats every shape the same. (2) Declare `area()` as an abstract method on a `Shape(ABC)` so incomplete subclasses cannot be created. (3) Loop over a mixed list and call `.area()` without checking types.

**Edge cases.** Instantiating `Shape` directly must fail; `Rectangle(2, 3).area()` is an int `6`, so round only where needed.

**Complexity.** Each `area()` call is O(1).

<details>
<summary>Reference solution</summary>

```python
import math
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height

areas = [round(s.area(), 2) for s in [Circle(1), Rectangle(2, 3)]]
assert areas == [3.14, 6]
try:
    Shape()
except TypeError:
    pass
print(areas)
```

```output
[3.14, 6]
```

</details>


### 3. Vector Operator Overloading

**Question**
Implement a `Vector(x, y)` class that supports `+`, `-`, `==` and a readable `repr`.

Adding two vectors adds their components.

**Example**
- Input: `Vector(1, 2) + Vector(3, 4)`
- Output: `Vector(4, 6)`

**Hints.** (1) `+` calls `__add__`, `-` calls `__sub__`, `==` calls `__eq__`, `repr()` calls `__repr__`. (2) Return `NotImplemented` for operands you do not understand. (3) If you define `__eq__`, also define `__hash__` (or accept that the class is unhashable).

**Edge cases.** `Vector(1, 2) + 1` should raise `TypeError`; equal vectors must hash equally; `repr` should look like the constructor call.

**Complexity.** Every operation is O(1).

<details>
<summary>Reference solution</summary>

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

assert Vector(1, 2) + Vector(3, 4) == Vector(4, 6)
assert Vector(3, 4) - Vector(1, 2) == Vector(2, 2)
assert repr(Vector(4, 6)) == "Vector(4, 6)"
assert Vector(1, 2) != Vector(2, 1)
print(Vector(1, 2) + Vector(3, 4))
```

```output
Vector(4, 6)
```

</details>


### 4. Singleton

**Question**
Implement a `Config` class so that every call to `Config()` returns the same single instance.

The `__init__` logic must not reset existing state on later calls.

**Example**
- Input: `Config() is Config()`
- Output: `True`

**Hints.** (1) `__new__` decides whether to create a new object. (2) Store the single instance on the class and return it every time. (3) Do the one-time setup inside the `if` in `__new__`, not in `__init__`, which would re-run on every call.

**Edge cases.** State set through one reference must be visible through another and must survive later `Config()` calls; subclasses and threads need extra care.

**Complexity.** O(1) per call.

<details>
<summary>Reference solution</summary>

```python
class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.values = {}
        return cls._instance

assert Config() is Config()
Config().values["mode"] = "prod"
assert Config().values == {"mode": "prod"}
print(Config() is Config())
```

```output
True
```

</details>


### Practice tasks from the README

The README lists four practice tasks. The bank account, shape hierarchy and `Vector` are problems 1 to 3 above, and the inventory system is the capstone in chapter 14. This smaller skeleton is a good first step before the full version:

```python
class Inventory:
    def __init__(self):
        self.items = {}

    def add(self, name, qty):
        self.items[name] = self.items.get(name, 0) + qty

    def remove(self, name, qty):
        if self.items.get(name, 0) < qty:
            raise ValueError(f"not enough {name}")
        self.items[name] -= qty

inv = Inventory()
inv.add("pen", 5)
inv.remove("pen", 2)
assert inv.items == {"pen": 3}
print(inv.items)
```

```output
{'pen': 3}
```

## 16. Interview Q&A

### Easy

#### What is the difference between a class and an object?

**Short answer.** A class is the blueprint: it defines attributes and methods. An object (instance) is a concrete thing built from it, with its own data. `Dog` is the class; `Dog("Rex")` is an object.

**Follow-ups interviewers ask.** What is a class itself? (An object whose type is `type`.) Can two objects of one class differ in behaviour? (Yes, if they hold different data or have instance-level overrides.)

**Go deeper:** [Chapter 1](#1-classes-objects-self-and-__init__-beginner)

#### What is `self` and what does `__init__` do?

**Short answer.** `self` is the first parameter of an instance method; Python passes the object the method was called on, so `obj.m(x)` equals `Class.m(obj, x)`. `__init__` initializes an object that already exists; it is not the constructor (`__new__` creates the object) and must return `None`.

**Common trap.** The name `self` is only a convention, but breaking it confuses every reader.

**Go deeper:** [Chapter 1](#1-classes-objects-self-and-__init__-beginner)

#### What is the difference between instance and class attributes?

**Short answer.** An instance attribute belongs to one object and is set through `self`; a class attribute is defined in the class body and shared by all instances. Lookup goes instance, then class, then parents. Assigning through an instance creates a new instance attribute that shadows the class one.

**Common trap.** A mutable class attribute (a list or dict) is shared by every instance.

**Go deeper:** [Chapter 2](#2-attributes-and-method-kinds-beginner-to-intermediate)

#### What are the four pillars of OOP?

**Short answer.** Encapsulation, abstraction, inheritance and polymorphism. In Python, encapsulation is by convention and properties (no enforced private members), abstraction uses ABCs or protocols, inheritance supports multiple parents, and polymorphism works through duck typing.

**Go deeper:** [Chapter 3](#3-the-four-pillars-of-oop-in-python-beginner-to-intermediate)

### Medium

#### What is the difference between `@staticmethod`, `@classmethod` and instance methods?

**Short answer.** An instance method receives the instance (`self`). A `@classmethod` receives the class (`cls`), so it suits alternative constructors and works with subclasses. A `@staticmethod` receives nothing and is a plain function living in the class namespace.

**Follow-ups interviewers ask.** Why a classmethod factory instead of a module function? (It returns `cls(...)`, so subclasses get their own type.)

**Go deeper:** [Chapter 2](#2-attributes-and-method-kinds-beginner-to-intermediate)

#### How does inheritance work, and what is `super()`?

**Short answer.** A subclass inherits and may override the parent's attributes and methods. `super()` returns a proxy that delegates to the next class in the method resolution order, which is the parent in single inheritance. Use `super().__init__(...)` to reuse parent initialization.

**Go deeper:** [Chapter 5](#5-inheritance-super-and-the-mro-intermediate-to-advanced)

#### What is the Method Resolution Order (MRO)? How does C3 linearization work?

**Short answer.** The MRO is the order in which Python searches classes for an attribute; `Class.__mro__` shows it. C3 linearization builds it by merging the parents' linearizations so that every class comes before its parents and the order of the base list is kept. If no consistent merge exists, class creation raises `TypeError`.

**Go deeper:** [Chapter 5](#5-inheritance-super-and-the-mro-intermediate-to-advanced)

#### How do you implement encapsulation with `_`, `__` and `@property`?

**Short answer.** A leading underscore (`_x`) marks an attribute as internal by convention. A double underscore (`__x`) triggers name mangling to `_Class__x`, which avoids clashes in subclasses and is not security. `@property` with a setter gives validated or read-only access while keeping attribute syntax.

**Go deeper:** [Chapter 4](#4-encapsulation-properties-and-name-mangling-intermediate)

#### What are `__str__` vs `__repr__`?

**Short answer.** `__repr__` is unambiguous and meant for developers (logs, the REPL, containers); `__str__` is readable and meant for users (`print`, `str()`). If only `__repr__` is defined, it is used for both, so define `__repr__` first.

**Go deeper:** [Chapter 6](#6-string-representations-and-special-methods-intermediate)

#### What are dataclasses and when should you use them?

**Short answer.** `@dataclass` generates `__init__`, `__repr__` and `__eq__` from annotated fields and supports defaults, `field(default_factory=...)`, `frozen`, `order`, `slots`, `kw_only` and `__post_init__`. Use it for classes that mostly hold data. It adds no validation by itself.

**Common trap.** `eq=True` without `frozen=True` makes instances unhashable.

**Go deeper:** [Chapter 7](#7-dataclasses-intermediate)

### Hard

#### What are abstract base classes (`abc`) and how do they differ from duck typing?

**Short answer.** An ABC enforces an interface at instantiation: a class with unimplemented `@abstractmethod`s cannot be created. Duck typing checks nothing in advance and simply calls the method (EAFP). A `Protocol` gives duck typing static checking by structure. Use ABCs for frameworks that must reject incomplete subclasses, duck typing for flexibility, protocols for typed code.

**Go deeper:** [Chapter 8](#8-abstract-base-classes-protocols-and-duck-typing-advanced)

#### How do you implement operator overloading (`__add__`, `__eq__`, `__lt__`)?

**Short answer.** Implement the special methods: `__add__`, `__sub__`, `__mul__`, `__eq__`, `__lt__` and so on. Return `NotImplemented` for unsupported operand types so Python can try the reflected method, keep `__eq__` and `__hash__` consistent, and use `functools.total_ordering` to derive the rest of the comparisons.

**Go deeper:** [Chapter 9](#9-operator-overloading-and-rich-comparisons-advanced)

#### What is the diamond problem and how does Python resolve it?

**Short answer.** In a diamond (`D(B, C)` with both inheriting `A`), a naive search could visit `A` twice or too early. Python's C3 MRO visits `D`, `B`, `C`, `A` once each, and cooperative `super()` calls follow that order, so shared base code runs once.

**Go deeper:** [Chapter 5](#5-inheritance-super-and-the-mro-intermediate-to-advanced)

#### Explain `__new__` vs `__init__` and implement a singleton.

**Short answer.** `__new__(cls)` creates and returns the instance; `__init__(self)` then initializes it. A singleton overrides `__new__` to return one cached instance (chapter 10 and problem 4 show the code). Do the one-time setup in `__new__` or guard `__init__`, because `__init__` re-runs on every call.

**Go deeper:** [Chapter 10](#10-__new__-__init__-and-the-singleton-pattern-advanced)

#### What is composition and why is it often preferred over inheritance?

**Short answer.** Composition ("has-a") builds behaviour from collaborators, which avoids the tight coupling and fragility of inheritance, lets you swap behaviour at runtime, and makes testing with fakes easy. Choose inheritance only for a genuine "is-a" relationship with a stable base class.

**Go deeper:** [Chapter 11](#11-composition-over-inheritance-and-design-patterns-advanced)


## 17. Cheat sheet, common mistakes and further reading

### Cheat sheet

| Need | Use |
| --- | --- |
| Data holder with defaults | `@dataclass` (`frozen=True` for value objects) |
| Alternative constructor | `@classmethod` returning `cls(...)` |
| Computed or validated attribute | `@property` with an optional setter |
| Enforce an interface | `ABC` plus `@abstractmethod`, or a `Protocol` |
| Make `+`, `==`, `<` work | `__add__`, `__eq__`, `__lt__` (+ `total_ordering`) |
| Readable and debug output | `__str__` and `__repr__` |
| Control object creation | `__new__` |
| Swap behaviour | composition with an injected object or callable |

### Common mistakes

1. Mutable class attributes shared between instances: create mutable state in `__init__`.
2. Mutable default arguments in `__init__`: use `None` or `field(default_factory=...)`.
3. Returning a value from `__init__`: it must return `None`.
4. Forgetting `super().__init__()` in a subclass: the parent state is never set up.
5. Defining `__eq__` without `__hash__`: instances become unhashable.
6. Raising instead of returning `NotImplemented` in operator methods: breaks reflected operations.
7. Using `isinstance` chains instead of polymorphism: add a method to each class.
8. Deep inheritance hierarchies: prefer composition and small mixins.
9. Putting setup in `__init__` of a `__new__`-based singleton: state resets on every call.
10. Using floats for money: use `Decimal` or integer cents.
11. Overriding built-in container methods and expecting others to call them (`list.extend` ignores an overridden `append`): wrap instead.

### Further reading

- [The Python tutorial: Classes](https://docs.python.org/3/tutorial/classes.html)
- [Data model reference](https://docs.python.org/3/reference/datamodel.html)
- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html) and [`abc`](https://docs.python.org/3/library/abc.html)
- [The Python 2.3 Method Resolution Order](https://docs.python.org/3/howto/mro.html)
- [Descriptor HowTo Guide](https://docs.python.org/3/howto/descriptor.html)

### Related sections

04-functions (closures, callables), 06-error-handling-and-files (custom exceptions), 08-iterators-generators-decorators (class-based decorators), 13-advanced-python-internals (descriptors, metaclasses, `__slots__`).
