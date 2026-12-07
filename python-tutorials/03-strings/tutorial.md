# 03 - Strings: Complete Tutorial

> [!NOTE]
> **Audience:** beginners who can save and run a Python file, and anyone preparing for string questions in an interview.
> **Python version:** 3.12 or newer (tested on 3.13). Only the standard library is used.
> **Self-contained:** every example is complete. Practice questions for this section live in the [README](README.md).

Almost everything an AI system handles starts out as text: prompts, model replies, log lines, configuration and JSON. This tutorial teaches how Python represents and manipulates text, from the first quote mark to the habits that keep string code correct, fast and safe.

By the end you will be able to:

- explain what a string is, why it is immutable, and what follows from that;
- slice, search, split, join, clean and format text;
- tell text (`str`) from binary data (`bytes`) and convert between them;
- read and write basic regular expressions and spot greedy-matching bugs;
- solve the classic string interview problems and explain the trade-offs aloud.

## How to use this tutorial

1. Read the chapters in order. Each one builds on the previous one.
2. Run every `python` block yourself and compare your result with the `output` block below it.
3. Try each **Your turn** exercise before opening the answer.
4. When you finish, solve the README problems yourself, then compare with chapter 15.

| Level tag | What it means |
| --- | --- |
| Beginner | Core ideas every Python programmer needs. Read all of it. |
| Intermediate | Everyday engineering topics. Read once, then keep as a reference. |
| Advanced | Edge cases and internals that interviewers probe. |
| Production | Habits for code that runs unattended. |

In an output block, a line containing only `...` means lines are left out, and `...` inside a line stands for text that changes from run to run.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup](#0-setup)
- [1. Strings and immutability (Beginner)](#1-strings-and-immutability-beginner)
- [2. Indexing, slicing and reversing (Beginner)](#2-indexing-slicing-and-reversing-beginner)
- [3. String methods you will use every day (Beginner)](#3-string-methods-you-will-use-every-day-beginner)
- [4. Formatting strings (Beginner)](#4-formatting-strings-beginner)
- [5. Building strings efficiently (Intermediate)](#5-building-strings-efficiently-intermediate)
- [6. Palindromes and two pointers (Intermediate)](#6-palindromes-and-two-pointers-intermediate)
- [7. str, bytes, bytearray and encodings (Intermediate)](#7-str-bytes-bytearray-and-encodings-intermediate)
- [8. Regular expressions: the basics (Intermediate)](#8-regular-expressions-the-basics-intermediate)
- [9. Greedy versus non-greedy matching (Advanced)](#9-greedy-versus-non-greedy-matching-advanced)
- [10. String interning and identity (Advanced)](#10-string-interning-and-identity-advanced)
- [11. Sliding window: longest substring without repeats (Advanced)](#11-sliding-window-longest-substring-without-repeats-advanced)
- [12. Production-grade practices (Production)](#12-production-grade-practices-production)
- [13. AI engineer's lens](#13-ai-engineers-lens)
- [14. Capstone project](#14-capstone-project)
- [15. Solving this section's programming problems](#15-solving-this-sections-programming-problems)
- [16. Interview Q&A](#16-interview-qa)
- [17. Cheat sheet, common mistakes and further reading](#17-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup

You need Python 3.12 or newer and a text editor; nothing to install. If Python is missing, follow the setup in the [01-basics tutorial](../01-basics/tutorial.md) first. Save any example as `example.py` and run it:

```powershell
python --version
python example.py
```

```bash
python3 --version
python3 example.py
```

> [!TIP]
> If non-ASCII output looks garbled on Windows, set `PYTHONUTF8=1` in your terminal. Always pass `encoding="utf-8"` to `open()` so files behave the same everywhere.

## 1. Strings and immutability (Beginner)

### 1.1 Analogy: a printed sign

A string is a **sequence of characters**, like a printed sign. You cannot repaint one letter on the sign; to change it you print a new sign. That is **immutability**: a `str` never changes after it is created, and every "modification" gives you a new string.

Quotes make a string. Single and double quotes are the same; triple quotes allow several lines:

```python
a = 'single'
b = "double with 'quotes' inside"
c = """line one
line two"""
raw = r"C:\new\table"   # raw string: backslashes stay as typed
print(a, b, sep=" | ")
print(c)
print(raw)
print(len("hello"), type("hello"))
```

```output
single | double with 'quotes' inside
line one
line two
C:\new\table
5 <class 'str'>
```

### 1.2 What immutable means in practice

Try to change a character and Python refuses. Methods such as `upper()` return a new string and leave the original alone:

```python
s = "hello"
try:
    s[0] = "J"
except TypeError as exc:
    print("TypeError:", exc)

t = s.upper()
print(s, t)
print(id(s) == id(t))
```

```output
TypeError: 'str' object does not support item assignment
hello HELLO
False
```

Because strings never change, they are **hashable**, so they work as dictionary keys and set members, and they are safe to share between variables.

**Common mistake:** calling a method and ignoring the result.

```python
name = "  ada  "
name.strip()          # result thrown away
print(repr(name))
name = name.strip()   # assign it back
print(repr(name))
```

```output
'  ada  '
'ada'
```

**Your turn:** make `"python"` into `"Jython"` without editing the original string in place.

<details>
<summary>Answer</summary>

```python
s = "python"
new = "J" + s[1:]
print(new)
```

```output
Jython
```

</details>

### 1.3 Escapes and raw strings

A backslash starts an escape: `\n` is a newline, `\t` a tab, `\\` one backslash. A raw string (`r"..."`) turns that off, which is handy for Windows paths and regular expressions:

```python
print("a\tb\nc")
print(r"a\tb\nc")
print(len("\n"), len(r"\n"))
```

```output
a	b
c
a\tb\nc
1 2
```

## 2. Indexing, slicing and reversing (Beginner)

### 2.1 Analogy: numbered seats in a row

Each character sits in a numbered seat starting at 0. Negative numbers count from the end: `-1` is the last seat.

```python
s = "python"
print(s[0], s[1], s[-1], s[-2])
try:
    s[10]
except IndexError as exc:
    print("IndexError:", exc)
```

```output
p y n o
IndexError: string index out of range
```

### 2.2 Slicing: `s[start:stop:step]`

A slice takes seats from `start` up to but **not including** `stop`. Leave a bound out to mean "the end". Out-of-range slice bounds are clipped quietly, unlike a single index:

```python
s = "python"
print(s[1:4])     # yth
print(s[:2])      # py
print(s[2:])      # thon
print(s[-3:])     # hon
print(s[::2])     # pto
print(s[2:100])   # clipped, no error
print(s[4:2])     # empty
```

```output
yth
py
thon
hon
pto
thon
```

Remember: `s[:n] + s[n:] == s` for any `n`, and `len(s[a:b])` is `b - a` when both are in range.

### 2.3 Reversing

A negative step walks backwards, so `s[::-1]` reverses. `reversed()` gives an iterator you join:

```python
s = "stressed"
print(s[::-1])
print("".join(reversed(s)))

words = "one two three".split()
print(" ".join(words[::-1]))
```

```output
desserts
desserts
three two one
```

**Common mistake:** assuming a slice is free. It copies, so it costs time proportional to its length. Also, reversing flips code points, not what a human sees as one character (chapter 7 notes the accent case).

**Your turn:** return the last three characters of any string reversed.

<details>
<summary>Answer</summary>

```python
s = "interview"
print(s[-3:][::-1])
```

```output
wei
```

</details>

## 3. String methods you will use every day (Beginner)

### 3.1 Analogy: a Swiss army knife

Strings come with dozens of methods. A handful cover almost every task. All of them return new strings or values; none change the original.

| Task | Method |
| --- | --- |
| Case | `lower()`, `upper()`, `title()`, `casefold()` |
| Clean edges | `strip()`, `lstrip()`, `rstrip()` |
| Search | `in`, `find()`, `index()`, `startswith()`, `endswith()`, `count()` |
| Replace | `replace(old, new)`, `removeprefix()`, `removesuffix()` |
| Split / join | `split()`, `splitlines()`, `join()` |
| Test | `isdigit()`, `isalpha()`, `isalnum()`, `isspace()` |

```python
s = "Hello"
print(s.upper(), s.lower(), s)   # the original never changes
```

```output
HELLO hello Hello
```

### 3.2 split, join and strip

`split(sep)` cuts into a list; with no argument it splits on any whitespace and drops empties. `sep.join(items)` glues strings back together. `strip(chars)` removes characters from both ends:

```python
line = "  alice, bob,carol  "
parts = [p.strip() for p in line.strip().split(",")]
print(parts)
print(" | ".join(parts))
print("a  b   c".split())
print("a  b   c".split(" "))
print("xxhixx".strip("x"))
print("a,b,c,d".split(",", 1))
```

```output
['alice', 'bob', 'carol']
alice | bob | carol
['a', 'b', 'c']
['a', '', 'b', '', '', 'c']
hi
['a', 'b,c,d']
```

**Common mistake:** `strip("ab")` removes any mix of `a` and `b` from the ends. It is not a prefix remover. Use `removeprefix` and `removesuffix` for exact text:

```python
print("abba-data-ba".strip("ab"))
print("test_report.txt".removesuffix(".txt"))
print("https://x.io".removeprefix("https://"))
```

```output
-data-
test_report
x.io
```

`join` needs strings, so convert numbers first:

```python
nums = [1, 2, 3]
try:
    ",".join(nums)
except TypeError as exc:
    print("TypeError:", exc)
print(",".join(str(n) for n in nums))
```

```output
TypeError: sequence item 0: expected str instance, int found
1,2,3
```

### 3.3 Searching and replacing

`in` answers yes or no. `find` returns an index or `-1`; `index` raises `ValueError` instead:

```python
text = "the cat sat on the mat"
print("cat" in text)
print(text.find("sat"), text.find("dog"))
print(text.count("the"), text.startswith("the"), text.endswith("mat"))
print(text.replace("the", "a", 1))
try:
    text.index("dog")
except ValueError as exc:
    print("ValueError:", exc)
```

```output
True
8 -1
2 True True
a cat sat on the mat
ValueError: substring not found
```

### 3.4 Case and character tests

Use `casefold()` for caseless comparison; it is stricter than `lower()`. The `is...` tests are handy for validation:

```python
print("Hello World".lower(), "hello world".title())
print("Stra\u00dfe".lower() == "STRASSE".lower())
print("Stra\u00dfe".casefold() == "STRASSE".casefold())
print("123".isdigit(), "12a".isdigit(), "abc".isalpha(), "a1".isalnum())
print("".isdigit())
```

```output
hello world Hello World
False
True
True False True True
False
```

**Common mistake:** `"".isdigit()` is `False`, and `"-5".isdigit()` is `False` too. For numbers, try `int(s)` and catch `ValueError`.

**Your turn:** given `"  Hello, World  "`, produce `"hello,world"` using `strip`, `lower` and `replace`.

<details>
<summary>Answer</summary>

```python
s = "  Hello, World  "
print(s.strip().lower().replace(" ", ""))
```

```output
hello,world
```

</details>

## 4. Formatting strings (Beginner)

### 4.1 Analogy: a form letter

A form letter has blanks ("Dear ___") that you fill in. Formatting does the same: a template with placeholders plus values. Python has three common ways.

```python
name, age, price = "Ada", 36, 1234.5
print(f"{name} is {age}")                    # f-string: the default choice
print("{} is {}".format(name, age))          # str.format
print("%s is %d" % (name, age))              # printf style, older code
```

```output
Ada is 36
Ada is 36
Ada is 36
```

### 4.2 The format-spec mini-language

After a colon in `{}` you can control width, alignment, separators and precision. It works in f-strings and `str.format`:

```python
price = 1234.5
print(f"{price:,.2f}")       # thousands separator, 2 decimals
print(f"{0.256:.1%}")        # percentage
print(f"{42:05d}")           # zero padded
print(f"[{'left':<8}] [{'right':>8}] [{'mid':^8}]")
print(f"{255:#x} {255:b}")
user = "ada"
print(f"{user!r} {user=}")   # repr and self-documenting forms
```

```output
1,234.50
25.6%
00042
[left    ] [   right] [  mid   ]
0xff 11111111
'ada' user='ada'
```

Format specs shine for tables:

```python
rows = [("apple", 3, 0.5), ("melon", 12, 2.25)]
for item, qty, cost in rows:
    print(f"{item:<8}{qty:>4}{cost:>8.2f}")
```

```output
apple      3    0.50
melon     12    2.25
```

**Common mistake:** nesting the same quote type inside an f-string expression on older Pythons, and building SQL or shell commands with f-strings (chapter 12). Also, `%` formatting with a single tuple argument is a trap:

```python
point = (1, 2)
try:
    print("%s" % point)
except TypeError as exc:
    print("TypeError:", exc)
print("%s" % (point,))
```

```output
TypeError: not all arguments converted during string formatting
(1, 2)
```

### 4.3 string.Template for user-written templates

`string.Template` only substitutes plain `$names`, so a template written by a user cannot reach into your objects the way `str.format` fields can:

```python
from string import Template

tpl = Template("Hello $name, you owe $$$amount")
print(tpl.substitute(name="Ada", amount=10))
print(tpl.safe_substitute(name="Ada"))
```

```output
Hello Ada, you owe $10
Hello Ada, you owe $$amount
```

**Your turn:** print `3.14159` rounded to 3 decimals, right-aligned in a field of width 10.

<details>
<summary>Answer</summary>

```python
print(f"{3.14159:>10.3f}")
```

```output
     3.142
```

</details>

## 5. Building strings efficiently (Intermediate)

### 5.1 Analogy: re-typing the whole page

Since strings are immutable, `s += "x"` conceptually copies the whole old string into a new one. Doing that thousands of times is like retyping a page every time you add a word. The fix is to collect the pieces in a list and glue them once with `join`.

```python
import time

def with_plus(n):
    s = ""
    for i in range(n):
        s += str(i)
    return s

def with_join(n):
    return "".join(str(i) for i in range(n))

n = 200_000
assert with_plus(n) == with_join(n)
t0 = time.perf_counter(); with_plus(n); plus = time.perf_counter() - t0
t0 = time.perf_counter(); with_join(n); joined = time.perf_counter() - t0
print("both give the same result")
print("join is faster or similar:", joined <= plus * 2)
```

```output
both give the same result
join is faster or similar: True
```

> [!NOTE]
> CPython has an optimisation that can make `+=` on a variable look fast. It is an implementation detail that does not apply everywhere, so do not rely on it. `join` is O(n) in the total length on every implementation.

### 5.2 Other builders

`io.StringIO` behaves like a file in memory, useful when code expects `write()`. A list plus `join` is the usual choice:

```python
import io

parts = []
for word in ["build", "once", "join", "once"]:
    parts.append(word.upper())
print("-".join(parts))

buf = io.StringIO()
print("line one", file=buf)
print("line two", file=buf)
print(repr(buf.getvalue()))
```

```output
BUILD-ONCE-JOIN-ONCE
'line one\nline two\n'
```

**Common mistake:** concatenating inside a loop and then doing it again outside in another loop. Collect, then join one time.

**Your turn:** build `"1,2,3,...,10"` with `join`.

<details>
<summary>Answer</summary>

```python
print(",".join(str(i) for i in range(1, 11)))
```

```output
1,2,3,4,5,6,7,8,9,10
```

</details>

## 6. Palindromes and two pointers (Intermediate)

### 6.1 Analogy: two people walking toward each other

A palindrome reads the same both ways. Put one finger at each end and walk them inward, comparing letters. If every pair matches, it is a palindrome. That is the **two-pointer** technique: two indexes moving toward each other so you never build a reversed copy.

The simple version cleans the text and compares with its reverse:

```python
def is_pal_simple(s):
    t = [c.casefold() for c in s if c.isalnum()]
    return t == t[::-1]

print(is_pal_simple("A man, a plan, a canal: Panama"))
print(is_pal_simple("race a car"))
print(is_pal_simple(""))
```

```output
True
False
True
```

### 6.2 Two pointers, O(1) extra space

Skip non-alphanumeric characters on the fly:

```python
def is_pal(s):
    i, j = 0, len(s) - 1
    while i < j:
        while i < j and not s[i].isalnum():
            i += 1
        while i < j and not s[j].isalnum():
            j -= 1
        if s[i].casefold() != s[j].casefold():
            return False
        i += 1
        j -= 1
    return True

for case in ["A man, a plan, a canal: Panama", "race a car", ".,", "ab"]:
    print(repr(case), is_pal(case))
```

```output
'A man, a plan, a canal: Panama' True
'race a car' False
'.,' True
'ab' False
```

**Common mistake:** forgetting `i < j` in the inner loops. A string of only punctuation then runs the index off the end and raises `IndexError`.

**Your turn:** write `is_pal_strict(s)` that is case-sensitive and counts every character (no cleaning).

<details>
<summary>Answer</summary>

```python
def is_pal_strict(s):
    return s == s[::-1]

print(is_pal_strict("abba"), is_pal_strict("Abba"))
```

```output
True False
```

</details>

## 7. str, bytes, bytearray and encodings (Intermediate)

### 7.1 Analogy: a letter versus the envelope it travels in

A `str` is the letter: text made of characters. `bytes` is the envelope's raw contents: numbers 0 to 255 that files and networks carry. **Encoding** turns text into bytes; **decoding** turns bytes back into text. You must use the same rule both ways, and UTF-8 is the standard choice.

| Type | Holds | Mutable? |
| --- | --- | --- |
| `str` | text (Unicode characters) | No |
| `bytes` | raw bytes | No |
| `bytearray` | raw bytes | Yes |

```python
text = "caf\u00e9"
data = text.encode("utf-8")
print(text, len(text))
print(data, len(data))
print(data.decode("utf-8"))
print(b"abc"[0], bytes([72, 105]))

ba = bytearray(b"hello")
ba[0] = ord("J")
print(ba, bytes(ba))
```

```output
café 4
b'caf\xc3\xa9' 5
café
97 b'Hi'
bytearray(b'Jello') b'Jello'
```

The accented letter is one character but two bytes in UTF-8. That is why `len(text)` and `len(data)` differ.

### 7.2 Unicode in one paragraph

**Unicode** gives every character a number called a code point (`ord("A")` is 65, `chr(233)` is the accented e). A `str` is a sequence of code points. UTF-8 is an encoding that stores each code point in 1 to 4 bytes, and ASCII text is identical in UTF-8. Python decides nothing for you silently: you pick the encoding when you cross the text/bytes boundary.

```python
print(ord("A"), chr(233), "\u00e9" == "\N{LATIN SMALL LETTER E WITH ACUTE}")
for ch in ["a", "\u00e9", "\u4e2d", "\U0001F600"]:
    print(f"U+{ord(ch):04X}", len(ch.encode("utf-8")), "bytes")
```

```output
65 é True
U+0061 1 bytes
U+00E9 2 bytes
U+4E2D 3 bytes
U+1F600 4 bytes
```

One visible character can be several code points. `"e"` plus a combining accent looks like one letter but has length 2, and normalizing joins them:

```python
import unicodedata

a = "\u00e9"        # single code point
b = "e\u0301"       # e plus combining accent
print(a == b, len(a), len(b))
print(unicodedata.normalize("NFC", b) == a)
```

```output
False 1 2
True
```

### 7.3 Decoding errors

Decoding with the wrong encoding raises an error or produces garbled text (**mojibake**). The `errors` argument chooses what to do:

```python
raw = "na\u00efve".encode("utf-8")
try:
    raw.decode("ascii")
except UnicodeDecodeError as exc:
    print("UnicodeDecodeError:", exc.reason)
print(raw.decode("utf-8"))
print(raw.decode("latin-1"))             # wrong but never fails: mojibake
print(raw.decode("ascii", errors="replace"))
print("na\u00efve".encode("ascii", errors="ignore"))
```

```output
UnicodeDecodeError: ordinal not in range(128)
naïve
naÃ¯ve
na��ve
b'nave'
```

**Common mistake:** opening text files without `encoding="utf-8"`. The default depends on the operating system, so the same code can behave differently on another machine.

**Your turn:** encode `"h\u00e9llo"` to UTF-8 and print the number of bytes.

<details>
<summary>Answer</summary>

```python
print(len("h\u00e9llo".encode("utf-8")))
```

```output
6
```

</details>

## 8. Regular expressions: the basics (Intermediate)

### 8.1 Analogy: a search pattern with wildcards

A regular expression (**regex**) describes a pattern of text, like a wildcard search with superpowers. Use it when `in`, `find` and `split` are not flexible enough. Always write patterns as raw strings (`r"..."`) so backslashes survive.

| Pattern | Meaning |
| --- | --- |
| `\d` `\w` `\s` | digit, word character, whitespace |
| `.` | any character except newline |
| `+` `*` `?` | one or more, zero or more, optional |
| `{m,n}` | between m and n repeats |
| `[abc]` `[^abc]` | one of these, none of these |
| `^` `$` | start, end |
| `( )` | capture group |

```python
import re

print(re.search(r"\d{3}-\d{4}", "call 555-1234 now").group())
```

```output
555-1234
```

### 8.2 match, search, findall

- `re.match` only tries at the **start** of the string.
- `re.search` finds the first match **anywhere**.
- `re.findall` returns **every** match as a list.
- `re.fullmatch` requires the **whole** string to match.

```python
import re

text = "order 123 shipped, order 456 pending"
print(re.match(r"\d+", text))
print(re.search(r"\d+", text).group())
print(re.findall(r"\d+", text))
print(bool(re.fullmatch(r"\d+", "123")), bool(re.fullmatch(r"\d+", "123a")))
```

```output
None
123
['123', '456']
True False
```

`match` and `search` return a match object or `None`, so check before calling `.group()`:

```python
import re

m = re.search(r"(\w+)@(\w+)\.com", "mail ada@example.com now")
if m:
    print(m.group(0), m.group(1), m.group(2))

m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})", "date: 2024-05-17")
print(m.groupdict())
```

```output
ada@example.com ada example
{'year': '2024', 'month': '05'}
```

### 8.3 sub, split and compile

`re.sub` replaces matches, and can use a function. `re.compile` pre-builds a pattern you use many times:

```python
import re

print(re.sub(r"\s+", " ", "too    many   spaces"))
print(re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "a1 b22 c3"))
print(re.split(r"[,;]\s*", "a, b;c,  d"))

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
print(EMAIL.findall("write to ada@x.io or bob.k@mail.example.org"))
```

```output
too many spaces
a2 b44 c6
['a', 'b', 'c', 'd']
['ada@x.io', 'bob.k@mail.example.org']
```

> [!IMPORTANT]
> `findall` with **groups** returns only the groups, not the whole match. Use `finditer` if you need full match objects.

```python
import re

print(re.findall(r"(\d+)-(\d+)", "1-2 and 30-40"))
print([m.group() for m in re.finditer(r"(\d+)-(\d+)", "1-2 and 30-40")])
```

```output
[('1', '2'), ('30', '40')]
['1-2', '30-40']
```

**Common mistake:** validating with `match` and forgetting the end anchor. `re.match(r"\d+", "123abc")` succeeds. Use `fullmatch`.

**Your turn:** extract every word that starts with a capital letter from `"Ada met Bob in Paris"`.

<details>
<summary>Answer</summary>

```python
import re

print(re.findall(r"\b[A-Z]\w*", "Ada met Bob in Paris"))
```

```output
['Ada', 'Bob', 'Paris']
```

</details>

## 9. Greedy versus non-greedy matching (Advanced)

### 9.1 Analogy: grabbing as much cake as you can

By default quantifiers such as `*` and `+` are **greedy**: they take as much text as possible, then give back only if the rest of the pattern fails. Adding `?` makes them **non-greedy** (lazy): they take as little as possible.

```python
import re

html = "<b>bold</b> and <i>italic</i>"
print(re.findall(r"<.+>", html))     # greedy: one giant match
print(re.findall(r"<.+?>", html))    # lazy: each tag
print(re.findall(r"<[^>]+>", html))  # often clearer: anything but >
```

```output
['<b>bold</b> and <i>italic</i>']
['<b>', '</b>', '<i>', '</i>']
['<b>', '</b>', '<i>', '</i>']
```

The greedy pattern ran from the first `<` to the very last `>`, because `.+` swallowed as much as it could.

### 9.2 When lazy matters

Extracting quoted text is the classic case:

```python
import re

line = 'say "hi" then "bye"'
print(re.findall(r'".*"', line))
print(re.findall(r'".*?"', line))
print(re.findall(r'"([^"]*)"', line))
```

```output
['"hi" then "bye"']
['"hi"', '"bye"']
['hi', 'bye']
```

> [!WARNING]
> Nested quantifiers such as `(a+)+$` can take exponential time on inputs that almost match (**catastrophic backtracking**). Never run a pattern like that on untrusted input; prefer simple, unambiguous patterns and limit input length.

**Common mistake:** parsing HTML or nested structures with regex. Use a real parser for those.

**Your turn:** pull the text between the first pair of parentheses in `"f(a) + g(b)"`.

<details>
<summary>Answer</summary>

```python
import re

print(re.search(r"\((.*?)\)", "f(a) + g(b)").group(1))
```

```output
a
```

</details>

## 10. String interning and identity (Advanced)

### 10.1 Analogy: one shared copy of a popular word

**Interning** means CPython keeps a single shared copy of some strings, so equal strings can be the very same object. It saves memory and makes dictionary lookups faster. It happens automatically for identifier-like literals and short compile-time constants, and you can ask for it with `sys.intern`.

`==` compares values; `is` compares identity (same object). Never use `is` to compare strings:

```python
import sys

a = "".join(["py", "thon"])    # built at run time
b = "".join(["py", "thon"])
print(a == b)
print(a is b)                   # normally False: two objects

c = sys.intern(a)
d = sys.intern(b)
print(c is d)                   # True: same interned object
```

```output
True
False
True
```

**What an interviewer wants to hear:**

- Interning is an optimisation, not a promise. Which strings are interned is a CPython implementation detail that can change between versions.
- Compile-time constants and names (variable and attribute names) are interned; strings built at run time usually are not.
- `sys.intern` is useful when you hold millions of repeated strings and compare them a lot. Otherwise, ignore it.

**Common mistake:** writing `if s is "yes":`. It may work in a test and fail in production. Always use `==`.

**Your turn:** explain in one line why `a == b` can be `True` while `a is b` is `False`.

<details>
<summary>Answer</summary>

`==` compares contents and `is` compares object identity; two equal strings built at run time are usually separate objects.

</details>

## 11. Sliding window: longest substring without repeats (Advanced)

### 11.1 Analogy: a window that slides along a train

Picture a window you can stretch on the right and shrink on the left as you walk along the string. Stretch while all letters inside are different. When a repeat appears, shrink from the left until the repeat is gone. You visit each character about once, so the work is O(n).

The trick: remember the **last index** where each character was seen, so the left edge can jump straight past a repeat.

```python
def longest_unique(s):
    last = {}
    start = best = 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best

for case in ["abcabcbb", "bbbbb", "pwwkew", "", "abba"]:
    print(repr(case), longest_unique(case))
```

```output
'abcabcbb' 3
'bbbbb' 1
'pwwkew' 3
'' 0
'abba' 2
```

### 11.2 Walking through `abba`

At `i=3` (the second `a`) the previous `a` is at index 0, but `start` is already 2, so we must not move `start` backwards. That is the purpose of the `last[ch] >= start` check, and `"abba"` is the classic test that catches its omission.

```python
def trace(s):
    last, start = {}, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        print(i, ch, "window:", repr(s[start:i + 1]))

trace("abba")
```

```output
0 a window: 'a'
1 b window: 'ab'
2 b window: 'b'
3 a window: 'ba'
```

**Common mistake:** shrinking with a plain `start = last[ch] + 1` and no `>= start` guard, which can pull the window backwards.

**Your turn:** return the longest substring itself (not just its length) for `"pwwkew"`.

<details>
<summary>Answer</summary>

```python
def longest_unique_text(s):
    last, start, best = {}, 0, ""
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        if i - start + 1 > len(best):
            best = s[start:i + 1]
    return best

print(longest_unique_text("pwwkew"))
```

```output
wke
```

</details>

## 12. Production-grade practices (Production)

### 12.1 Never build queries or commands with string formatting

Pasting user text into SQL or shell commands lets an attacker change the meaning of the command (**injection**). Pass values as parameters instead:

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (name TEXT)")
conn.execute("INSERT INTO users VALUES ('ada'), ('bob')")

evil = "x' OR '1'='1"
bad = conn.execute(f"SELECT name FROM users WHERE name = '{evil}'").fetchall()
good = conn.execute("SELECT name FROM users WHERE name = ?", (evil,)).fetchall()
print("string formatting:", bad)
print("parameters:", good)
```

```output
string formatting: [('ada',), ('bob',)]
parameters: []
```

> [!CAUTION]
> The demo above is harmless, but the pattern is a real vulnerability. Use parameters for SQL and argument lists for subprocesses, never concatenated strings.

### 12.2 Normalize, validate, and keep logs safe

- Normalize text before comparing: `strip()`, `casefold()` and, for accents, `unicodedata.normalize("NFC", s)`.
- Validate with `fullmatch` and a length limit, not with a clever regex.
- Do not log secrets. Mask them before they reach the log line.
- Use `repr()` in error messages so invisible characters show up.

```python
import re
import unicodedata

def normalize(s):
    return unicodedata.normalize("NFC", s).strip().casefold()

def valid_username(s):
    return len(s) <= 20 and re.fullmatch(r"[a-z][a-z0-9_]*", s) is not None

def mask(token):
    return token[:4] + "*" * max(len(token) - 4, 0)

print(normalize("  Caf\u00e9 ") == normalize("cafe\u0301"))
print(valid_username("ada_99"), valid_username("9ada"), valid_username("a" * 30))
print(mask("sk-secret-12345"))
print(repr("tab\there"))
```

```output
True
True False False
sk-s***********
'tab\there'
```

## 13. AI engineer's lens

Prompts, model replies and log lines are all strings. Two jobs come up constantly: fill prompt templates safely and clean up model output.

### 13.1 Building prompts

Keep templates in one place and fill them with named values. Missing values should fail loudly:

```python
PROMPT = """You are a helpful assistant.
Summarize the text in {n} bullet points.

Text:
{text}"""

def build_prompt(text, n=3):
    return PROMPT.format(text=text.strip(), n=n)

print(build_prompt("  Strings are immutable.  ", n=2))
try:
    PROMPT.format(text="x")
except KeyError as exc:
    print("missing value:", exc)
```

```output
You are a helpful assistant.
Summarize the text in 2 bullet points.

Text:
Strings are immutable.
missing value: 'n'
```

### 13.2 Cleaning model output

Models often wrap JSON in a code fence or add chatter around it. Extract the payload, then parse it:

```python
import json
import re

reply = 'Sure! Here you go:\n```json\n{"label": "spam", "score": 0.93}\n```\nHope it helps.'

def extract_json(text):
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    raw = m.group(1) if m else text
    return json.loads(raw)

print(extract_json(reply))
```

```output
{'label': 'spam', 'score': 0.93}
```

### 13.3 Tokens are not characters

Language models read **tokens**, chunks of text that are often shorter than a word, so character and word counts only approximate cost. Cut long input by a character budget on word boundaries, not mid-word:

```python
def truncate(text, limit):
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0]
    return cut + "..."

print(truncate("Strings are the raw material of every prompt", 25))
```

```output
Strings are the raw...
```

## 14. Capstone project

Build a small **log analyzer** that parses lines, counts levels and finds the most common error words. It uses `split`, regex, `Counter`, f-strings and `join`.

```python
import re
from collections import Counter

LOG = """\
2025-01-05 10:00:01 INFO  user=ada action=login
2025-01-05 10:00:07 ERROR user=bob action=upload reason=timeout
2025-01-05 10:01:12 WARN  user=ada action=search slow=true
2025-01-05 10:02:30 ERROR user=cara action=upload reason=timeout
2025-01-05 10:03:00 ERROR user=bob action=login reason=badpassword
bad line without structure
"""

LINE = re.compile(r"(?P<date>\S+) (?P<time>\S+) (?P<level>[A-Z]+)\s+(?P<rest>.*)")

def parse(line):
    m = LINE.fullmatch(line)
    if not m:
        return None
    fields = dict(pair.split("=", 1) for pair in m["rest"].split() if "=" in pair)
    return {"level": m["level"], "time": m["time"], **fields}

def analyze(text):
    records, skipped = [], 0
    for line in text.splitlines():
        rec = parse(line)
        if rec:
            records.append(rec)
        else:
            skipped += 1
    levels = Counter(r["level"] for r in records)
    reasons = Counter(r["reason"] for r in records if "reason" in r)
    return records, levels, reasons, skipped

records, levels, reasons, skipped = analyze(LOG)
print(f"parsed={len(records)} skipped={skipped}")
print("levels:", ", ".join(f"{k}={v}" for k, v in levels.most_common()))
print("top reason:", reasons.most_common(1)[0])
```

```output
parsed=5 skipped=1
levels: ERROR=3, INFO=1, WARN=1
top reason: ('timeout', 2)
```

Stretch ideas: accept a file path from the command line, group errors per user, or add a `--level` filter.

## 15. Solving this section's programming problems

### 1. Valid Palindrome

**Question**
Given a string `s`, return `True` if it reads the same forwards and backwards, otherwise `False`.

Consider only alphanumeric characters and ignore letter case.

**Example**
- Input: `s = "A man, a plan, a canal: Panama"`
- Output: `True`

**Hints.** (1) Keep only letters and digits and ignore case. (2) Compare the cleaned text with its reverse, or walk two indexes inward. (3) The two-pointer version needs no extra string: skip non-alphanumeric characters on each side.

**Edge cases.** Empty string or only punctuation (a palindrome); mixed case; digits; a single character.

**Complexity.** O(n) time; O(n) space for the cleaned copy, O(1) for two pointers.

<details>
<summary>Reference solution</summary>

```python
def is_palindrome(s):
    cleaned = [c.casefold() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]

def is_palindrome_two_pointers(s):
    i, j = 0, len(s) - 1
    while i < j:
        while i < j and not s[i].isalnum():
            i += 1
        while i < j and not s[j].isalnum():
            j -= 1
        if s[i].casefold() != s[j].casefold():
            return False
        i, j = i + 1, j - 1
    return True

text = "A man, a plan, a canal: Panama"
for check in (is_palindrome, is_palindrome_two_pointers):
    assert check(text) is True
    assert check("race a car") is False
    assert check("") is True and check(".,") is True and check("a") is True
print(is_palindrome(text))
```

```output
True
```

</details>

### 2. Check Anagrams

**Question**
Given two strings `s` and `t`, return `True` if `t` is an anagram of `s`.

An anagram uses exactly the same characters with the same counts, in any order.

**Example**
- Input: `s = "listen", t = "silent"`
- Output: `True`

**Hints.** (1) Anagrams have the same characters with the same counts. (2) Compare sorted strings, or compare character counts. (3) Check the lengths first so most non-anagrams exit early.

**Edge cases.** Different lengths; empty strings; repeated letters; uppercase versus lowercase (the README does not specify, so this solution is case-sensitive).

**Complexity.** Sorting: O(n log n). `Counter`: O(n) time and O(k) space for k distinct characters.

<details>
<summary>Reference solution</summary>

```python
from collections import Counter

def is_anagram(s, t):
    return len(s) == len(t) and Counter(s) == Counter(t)

def is_anagram_sorted(s, t):
    return sorted(s) == sorted(t)

for check in (is_anagram, is_anagram_sorted):
    assert check("listen", "silent") is True
    assert check("rat", "car") is False
    assert check("a", "ab") is False
    assert check("", "") is True
print(is_anagram("listen", "silent"))
```

```output
True
```

</details>

### 3. String Compression

**Question**
Given a string `s`, compress consecutive repeated characters into the character followed by its run length.

A character that appears once is still followed by `1`.

**Example**
- Input: `s = "aaabbc"`
- Output: `"a3b2c1"`

**Hints.** (1) Walk the string and count how long each run is. (2) `itertools.groupby` already groups consecutive equal items. (3) Always write the count, even for a run of one, and build the result with a list and `join`.

**Edge cases.** The empty string; a single character; no repeats (`"abc"` gives `"a1b1c1"`); runs longer than 9.

**Complexity.** O(n) time and space.

<details>
<summary>Reference solution</summary>

```python
from itertools import groupby

def compress(s):
    return "".join(f"{ch}{len(list(run))}" for ch, run in groupby(s))

def compress_loop(s):
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(f"{s[i]}{j - i}")
        i = j
    return "".join(out)

for check in (compress, compress_loop):
    assert check("aaabbc") == "a3b2c1"
    assert check("") == ""
    assert check("abc") == "a1b1c1"
    assert check("a" * 12) == "a12"
print(compress("aaabbc"))
```

```output
a3b2c1
```

</details>

### 4. Character Frequency

**Question**
Given a string `s`, return a dictionary that maps each character to the number of times it appears.

The keys should follow the order of first appearance.

**Example**
- Input: `s = "hello"`
- Output: `{'h': 1, 'e': 1, 'l': 2, 'o': 1}`

**Hints.** (1) A dictionary remembers insertion order, so the first-appearance order comes free. (2) `dict.get(ch, 0) + 1` counts without a missing-key error. (3) `collections.Counter` does the same job.

**Edge cases.** Empty string (empty dictionary); spaces and punctuation count as characters; uppercase and lowercase are different keys.

**Complexity.** O(n) time, O(k) space for k distinct characters.

<details>
<summary>Reference solution</summary>

```python
from collections import Counter

def char_frequency(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

assert char_frequency("") == {}
assert char_frequency("aA") == {"a": 1, "A": 1}
assert dict(Counter("hello")) == char_frequency("hello")
print(char_frequency("hello"))
```

```output
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

</details>

## 16. Interview Q&A

Each answer has a short version you can say aloud and a follow-up that interviewers often ask next. Questions are grouped as in the README.

### Easy

#### Are strings mutable? What follows from that?

**Short answer.** No. A `str` is immutable: `s[0] = "x"` raises `TypeError`, and methods such as `replace` or `upper` return a new string. Consequences: strings are hashable (usable as dict keys and set members), safe to share, and building a long string by repeated concatenation creates many temporary copies.

**Go deeper:** [Chapter 1](#1-strings-and-immutability-beginner)

**Follow-up:** How do you change one character? Build a new string from slices (`s[:i] + "x" + s[i + 1:]`), or convert to a list, edit and `"".join` it back.

#### How do you reverse a string?

**Short answer.** Slice with a negative step: `s[::-1]`. It is O(n) and returns a new string. `"".join(reversed(s))` does the same more explicitly. Both reverse code points, not visible characters.

**Go deeper:** [Chapter 2](#2-indexing-slicing-and-reversing-beginner)

**Follow-up:** Why can reversing break accented text? One visible character can be several code points (`"e\u0301"`), and reversing separates the accent from its letter.

#### What is the difference between `split`, `join` and `strip`?

**Short answer.** `s.split(sep)` cuts a string into a list; with no argument it splits on runs of whitespace and drops empties. `sep.join(items)` does the opposite and every item must be a `str`. `s.strip(chars)` removes leading and trailing characters (whitespace by default); the argument is a set of characters, not a prefix.

**Go deeper:** [Chapter 3](#3-string-methods-you-will-use-every-day-beginner)

**Follow-up:** How do you remove an exact prefix or suffix? `removeprefix` and `removesuffix`.

#### How does slicing work, including negative indices?

**Short answer.** `s[start:stop:step]` returns characters from `start` up to, not including, `stop`, moving by `step`; omitted bounds default to the ends. Negative indices count from the end: `s[-1]` is the last character and `s[-3:]` the last three. Out-of-range slice bounds are clipped silently, while an out-of-range single index raises `IndexError`.

**Go deeper:** [Chapter 2](#2-indexing-slicing-and-reversing-beginner)

**Follow-up:** Is slicing free? No, a slice copies its characters, so it costs O(k) for k characters.

#### Name three ways to format strings.

**Short answer.** f-strings (`f"{name} is {age}"`, the default choice), `str.format` (`"{} is {}".format(name, age)`) and printf-style `%` (`"%s is %d" % (name, age)`). f-strings and `str.format` share the format-spec mini-language, such as `{price:,.2f}`. `string.Template` is a fourth option that only substitutes plain names.

**Go deeper:** [Chapter 4](#4-formatting-strings-beginner)

**Follow-up:** Why avoid `str.format` on user-supplied templates? Format fields can reach attributes such as `{0.__class__}` and leak internals; see [Chapter 12](#12-production-grade-practices-production).

### Medium

#### How do you check whether a string is a palindrome?

**Short answer.** Normalize first: keep alphanumeric characters and lower-case with `casefold()`. Then compare with the reverse (`t == t[::-1]`), or move two pointers inward from both ends. Both are O(n) time; two pointers use O(1) extra space when they skip non-alphanumeric characters on the fly.

**Go deeper:** [Chapter 6](#6-palindromes-and-two-pointers-intermediate)

**Follow-up:** What are the edge cases? The empty string, punctuation only, and a single character are all palindromes.

#### Why is `+=` in a loop slow for building strings? What is the alternative?

**Short answer.** Strings are immutable, so each `+=` can copy the whole string so far, giving O(n squared) in the worst case. Collect the pieces in a list and call `"".join(parts)` once, which is O(n). CPython sometimes optimises `+=`, but you cannot count on it.

**Go deeper:** [Chapter 5](#5-building-strings-efficiently-intermediate)

**Follow-up:** When is `io.StringIO` useful? When the code expects a file-like object with `write()`.

#### What is the difference between `str`, `bytes` and `bytearray`?

**Short answer.** `str` is immutable text (Unicode code points). `bytes` is immutable raw bytes (integers 0 to 255). `bytearray` is mutable raw bytes. You convert with `text.encode("utf-8")` and `data.decode("utf-8")`.

**Go deeper:** [Chapter 7](#7-str-bytes-bytearray-and-encodings-intermediate)

**Follow-up:** Why does `len("caf\u00e9")` differ from the length of its UTF-8 bytes? The accented letter is one character but two bytes.

#### How does Python handle Unicode and encoding/decoding?

**Short answer.** A `str` holds Unicode code points. Crossing to files or networks requires an explicit encoding, normally UTF-8: `encode` turns text into bytes and `decode` reverses it. Decoding with the wrong encoding raises `UnicodeDecodeError` or yields mojibake. Always pass `encoding="utf-8"` to `open()`.

**Go deeper:** [Chapter 7](#7-str-bytes-bytearray-and-encodings-intermediate)

**Follow-up:** Why can two equal-looking strings compare unequal? One may use a combining accent; normalize both with `unicodedata.normalize("NFC", s)`.

#### What is the difference between `re.match`, `re.search` and `re.findall`?

**Short answer.** `re.match` tries only at the start of the string. `re.search` finds the first match anywhere. `re.findall` returns a list of all matches (or of the groups, if the pattern has groups). `re.fullmatch` requires the whole string to match, which is what validation needs.

**Go deeper:** [Chapter 8](#8-regular-expressions-the-basics-intermediate)

**Follow-up:** Why does `findall` sometimes return tuples? With two or more groups it returns the groups; use `finditer` for full matches.

### Hard

#### What is string interning and when does it happen?

**Short answer.** Interning keeps one shared copy of some strings so equal strings can be the same object, saving memory and speeding up comparisons. CPython interns identifier-like literals and many compile-time constants automatically, and `sys.intern(s)` does it on demand. It is an implementation detail, so compare strings with `==`, never `is`.

**Go deeper:** [Chapter 10](#10-string-interning-and-identity-advanced)

**Follow-up:** When would you call `sys.intern`? When you store millions of repeated strings and compare them often.

#### Explain greedy vs non-greedy regex matching.

**Short answer.** Greedy quantifiers (`*`, `+`, `?`, `{m,n}`) match as much as possible and back off only if the rest fails. Non-greedy ones (`*?`, `+?`) match as little as possible. On `<b>x</b><i>y</i>`, `<.+>` matches the whole text while `<.+?>` matches one tag at a time.

**Go deeper:** [Chapter 9](#9-greedy-versus-non-greedy-matching-advanced)

**Follow-up:** What is a safer alternative to lazy matching? A negated class such as `<[^>]+>`, which also avoids heavy backtracking.

#### How would you find the longest substring without repeating characters?

**Short answer.** Use a sliding window with a dictionary of each character's last index. Move the right edge one step at a time; when the character was seen inside the current window, jump the left edge to just past its last position. Track the best length. O(n) time, O(k) space.

**Go deeper:** [Chapter 11](#11-sliding-window-longest-substring-without-repeats-advanced)

**Follow-up:** Why the `last[ch] >= start` check? Without it the left edge can move backwards, as in `"abba"`.

## 17. Cheat sheet, common mistakes and further reading

### Cheat sheet

| Need | Use |
| --- | --- |
| Reverse | `s[::-1]` |
| Last n characters | `s[-n:]` |
| Split / join | `s.split(sep)`, `sep.join(items)` |
| Clean edges | `strip()`; exact text: `removeprefix`, `removesuffix` |
| Case-insensitive compare | `a.casefold() == b.casefold()` |
| Format | `f"{x:,.2f}"`, `f"{x!r}"`, `f"{x=}"` |
| Build in a loop | list + `"".join(parts)` |
| Text to bytes and back | `s.encode("utf-8")`, `b.decode("utf-8")` |
| Regex | `fullmatch` to validate, `search` to find, `findall` / `finditer` for all |
| Count characters | `collections.Counter(s)` |
| Compare strings | `==`, never `is` |

### Common mistakes

- Ignoring the return value of a string method; strings never change in place.
- Using `strip("abc")` as a prefix remover.
- Joining non-strings without converting them.
- Validating with `re.match` instead of `re.fullmatch`.
- Building SQL or shell commands with f-strings.
- Opening files without `encoding="utf-8"`.
- Comparing strings with `is`.
- Parsing HTML or nested data with regex.

### Further reading

- [Python docs: built-in string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python docs: format-spec mini-language](https://docs.python.org/3/library/string.html#format-specification-mini-language)
- [Python docs: `re` module](https://docs.python.org/3/library/re.html)
- [Python Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)
