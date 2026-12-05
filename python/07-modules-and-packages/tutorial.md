# 07 - Modules and Packages: Complete Tutorial

> [!NOTE]
> **Audience.** Beginners who can write functions, up to engineers who ship installable, secure Python packages and want interview-ready answers.
>
> **Python version.** The baseline is Python 3.12. Every example is run on Python 3.12 and Python 3.15. Features newer than 3.12 are tagged [3.13+], [3.14+] or [3.15+].
>
> **Self-contained.** Everything needed for the questions and problems in [README.md](README.md) is taught here. Codes in notes (E1, M3, H2, P4) point to README items: E = Easy, M = Medium, H = Hard, P = programming problem.

## How to use this tutorial

Read chapters 0 to 15 in order. Chapter 16 covers production habits, 17 AI-engineering applications, 18 a capstone project, 19 solves the programming problems and 20 answers every README question as a self-test. Every `python` block is complete: copy it into a file and run it. Examples that need several files create them in a temporary directory and run them in a child Python process, so you see exactly what the command line would print. Commands are shown for Windows (PowerShell) and macOS/Linux (bash); on macOS and Linux, outside a virtual environment, the command is `python3`.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Modules, packages and imports (Beginner)](#1-modules-packages-and-imports-beginner)
- [2. `__name__`, `__main__` and running modules (Beginner)](#2-__name__-__main__-and-running-modules-beginner)
- [3. Packages and `__init__.py` (Intermediate)](#3-packages-and-__init__py-intermediate)
- [4. How Python finds modules (Intermediate)](#4-how-python-finds-modules-intermediate)
- [5. Absolute and relative imports (Intermediate)](#5-absolute-and-relative-imports-intermediate)
- [6. Circular imports (Advanced)](#6-circular-imports-advanced)
- [7. Namespace packages (Advanced)](#7-namespace-packages-advanced)
- [8. importlib: dynamic imports, resources and metadata (Advanced)](#8-importlib-dynamic-imports-resources-and-metadata-advanced)
- [9. Virtual environments (Beginner to Intermediate)](#9-virtual-environments-beginner-to-intermediate)
- [10. pip, requirements and dependency management (Beginner to Intermediate)](#10-pip-requirements-and-dependency-management-beginner-to-intermediate)
- [11. `pyproject.toml`, build backends and project layout (Intermediate)](#11-pyprojecttoml-build-backends-and-project-layout-intermediate)
- [12. Command-line entry points (Intermediate)](#12-command-line-entry-points-intermediate)
- [13. Building and publishing a package (Advanced)](#13-building-and-publishing-a-package-advanced)
- [14. Modern tooling: uv, pipx, pyenv and conda (Intermediate)](#14-modern-tooling-uv-pipx-pyenv-and-conda-intermediate)
- [15. Dependency security and reproducibility (Production)](#15-dependency-security-and-reproducibility-production)
- [16. Production-grade practices (Production)](#16-production-grade-practices-production)
- [17. AI engineer's lens](#17-ai-engineers-lens)
- [18. Capstone project](#18-capstone-project)
- [19. Solving this section's programming problems](#19-solving-this-sections-programming-problems)
- [20. Interview Q&A](#20-interview-qa)
- [21. Cheat sheet, common mistakes and further reading](#21-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

Install Python 3.12 or newer (see [tutorial 01](../01-basics/tutorial.md) for Windows, macOS and Linux). The tools used later are installed on demand; `pip` ships with Python.

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip build twine
```

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip build twine
```

> [!NOTE]
> **PATH** is the list of folders your shell searches for commands. A virtual environment puts its own `Scripts` (Windows) or `bin` (macOS/Linux) folder first, so `python` and `pip` mean the environment's copies. If PowerShell refuses `Activate.ps1`, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

The helper below appears in many examples: it writes files into a temporary folder and runs Python there.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

def run(folder, *args):
    proc = subprocess.run([sys.executable, *args], cwd=folder, capture_output=True,
                          text=True, encoding="utf-8")
    return proc.returncode, (proc.stdout + proc.stderr).strip()

with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "hello.py").write_text("print('hello from a child process')\n", encoding="utf-8")
    print(run(folder, "hello.py"))
```

```output
(0, 'hello from a child process')
```

## 1. Modules, packages and imports (Beginner)

### 1.1 Module, package, library

A **module** is one `.py` file; its name is the file name without `.py`, and it is a namespace holding functions, classes and variables. A **package** is a directory of modules (usually with an `__init__.py`). A **library** is reusable code you call (such as `json`); a **framework** calls your code (such as Django). Python code comes from three places: built-in modules, the standard library, and third-party packages installed with `pip`.

```python
import math
import sys

print(math.sqrt(16), math.__name__, type(math).__name__)
print("math" in sys.modules, "this_is_not_loaded" in sys.modules)
print([name for name in dir(math) if name in ("pi", "sqrt", "floor")])
```

```output
4.0 math module
True False
['floor', 'pi', 'sqrt']
```

### 1.2 Import forms

| Form | Effect |
|---|---|
| `import x` | binds the module as `x`; use `x.name` |
| `import x as y` | binds the module as `y` (aliases such as `import numpy as np`) |
| `from x import name` | binds just `name` in your namespace |
| `from x import *` | binds every public name; avoid it |

Star imports hide where names come from, can overwrite your own names and defeat static analysis. A module can limit what `*` exports with `__all__`.

```python
import math as m
from math import sqrt, pi
from collections import *   # noqa: F403 - demonstration only

print(m.floor(2.7), sqrt(9), round(pi, 2), OrderedDict is not None)
```

```output
2 3.0 3.14 True
```

### 1.3 Importing runs the module once

The first `import` finds the file, executes it top to bottom and stores the module object in `sys.modules`. Later imports reuse that cached object, so top-level code (side effects) runs once.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "noisy.py").write_text("print('noisy.py is executing')\nVALUE = 42\n", encoding="utf-8")
    (root / "main.py").write_text(
        "import noisy\nimport noisy\nfrom noisy import VALUE\nimport sys\n"
        "print(VALUE, noisy.__name__, 'noisy' in sys.modules)\n", encoding="utf-8")
    proc = subprocess.run([sys.executable, "main.py"], cwd=folder, capture_output=True, text=True)
    print(proc.stdout.strip())
```

```output
noisy.py is executing
42 noisy True
```

> [!IMPORTANT]
> Interview (E1, M1): a module is a file, a package is a directory of modules; `import x` keeps the namespace, `from x import y` copies a name, `*` imports everything public and should be avoided.

## 2. `__name__`, `__main__` and running modules (Beginner)

### 2.1 The main guard

Every module has a `__name__`. When the file is run as a script it is `"__main__"`; when imported it is the module's name. Wrapping the demo in `if __name__ == "__main__":` runs it only when the file is executed directly. This is README problem 2.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

util = '''def double(x):
    return x * 2

if __name__ == "__main__":
    print("run", double(21))
'''

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "util.py").write_text(util, encoding="utf-8")
    (root / "other.py").write_text("import util\nprint('imported', util.__name__, util.double(2))\n", encoding="utf-8")
    for script in ("util.py", "other.py"):
        out = subprocess.run([sys.executable, script], cwd=folder, capture_output=True, text=True).stdout
        print(script, "->", out.strip())
```

```output
util.py -> run 42
other.py -> imported util 4
```

### 2.2 `main()` pattern and `-m`

Put the logic in `main()`, call `sys.exit(main())` under the guard, and the module is testable and returns an exit code. `python -m package.module` runs a module by its import name (the current folder is on the path and relative imports work); `python file.py` runs a file by path. A package can be run with `python -m package` if it has `__main__.py`.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    pkg = root / "tool"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("", encoding="utf-8")
    (pkg / "__main__.py").write_text(
        "import sys\n\ndef main(argv=None):\n    print('tool ran with', argv or sys.argv[1:])\n    return 3\n\n"
        "if __name__ == '__main__':\n    sys.exit(main())\n", encoding="utf-8")
    proc = subprocess.run([sys.executable, "-m", "tool", "a", "b"], cwd=folder, capture_output=True, text=True)
    print(proc.stdout.strip(), "| exit code", proc.returncode)
```

```output
tool ran with ['a', 'b'] | exit code 3
```

> [!IMPORTANT]
> Interview (E2): the guard makes a file both importable and runnable without side effects on import.

## 3. Packages and `__init__.py` (Intermediate)

### 3.1 A regular package

A directory with an `__init__.py` is a **regular package**. That file runs the first time the package is imported, and what it imports becomes the package's public API. This builds README problem 1 (`mathx`).

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    pkg = root / "mathx"
    pkg.mkdir()
    (pkg / "add.py").write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")
    (pkg / "mul.py").write_text("def mul(a, b):\n    return a * b\n", encoding="utf-8")
    (pkg / "__init__.py").write_text(
        "from .add import add\nfrom .mul import mul\n\n__all__ = ['add', 'mul']\n__version__ = '0.1.0'\n",
        encoding="utf-8")
    code = "from mathx import add, mul; import mathx; print(add(2, 3), mul(2, 3), mathx.__version__)"
    print(subprocess.run([sys.executable, "-c", code], cwd=folder, capture_output=True, text=True).stdout.strip())
```

```output
5 6 0.1.0
```

### 3.2 Role of `__init__.py`, subpackages and lazy loading

The file marks the directory as a package (in classic form), runs package setup, re-exports names so users write `from mathx import add` instead of `from mathx.add import add`, and can define `__all__` and `__version__`. Keep it light: everything it imports adds to start-up time. A module-level `__getattr__` (PEP 562) loads heavy submodules only when first used.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

init = '''import importlib

def __getattr__(name):
    if name == "heavy":
        return importlib.import_module(".heavy", __name__)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
'''

with tempfile.TemporaryDirectory() as folder:
    pkg = Path(folder) / "lazy"
    pkg.mkdir()
    (pkg / "__init__.py").write_text(init, encoding="utf-8")
    (pkg / "heavy.py").write_text("print('heavy module loaded')\nANSWER = 42\n", encoding="utf-8")
    code = "import lazy; print('package imported'); print(lazy.heavy.ANSWER)"
    print(subprocess.run([sys.executable, "-c", code], cwd=folder, capture_output=True, text=True).stdout.strip())
```

```output
package imported
heavy module loaded
42
```

> [!IMPORTANT]
> Interview (M2): `__init__.py` marks a package, runs on first import, and defines the package's public interface.

## 4. How Python finds modules (Intermediate)

### 4.1 `sys.path` and `sys.modules`

On `import x`, Python first looks in `sys.modules` (the cache). If absent it searches each entry of `sys.path` in order: the script's directory (or the current directory for `-c` and the REPL), folders listed in `PYTHONPATH`, the standard library, then `site-packages` (and `.pth` files). The first match wins.

```python
import importlib.util
import sys

print(type(sys.path).__name__, len(sys.path) > 0)
spec = importlib.util.find_spec("json")
print(spec.name, spec.origin.endswith("__init__.py"))
print(importlib.util.find_spec("surely_not_installed_pkg"))

import json
print(sys.modules["json"] is json)
del sys.modules["json"]
import json as json2
print(json2 is json)
```

```output
list True
json True
None
True
False
```

Deleting from `sys.modules` forces a fresh import and creates a second module object, which is why it breaks `isinstance` checks; prefer `importlib.reload` for development only.

### 4.2 Shadowing

A file in your folder named after a standard-library module wins because the script directory comes first. This is the classic cause of baffling errors.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "random.py").write_text("print('my random.py was imported')\n", encoding="utf-8")
    (root / "main.py").write_text("import random\nprint(hasattr(random, 'randint'))\n", encoding="utf-8")
    out = subprocess.run([sys.executable, "main.py"], cwd=folder, capture_output=True, text=True).stdout
    print(out.strip())
```

```output
my random.py was imported
False
```

> [!WARNING]
> Never name your files `random.py`, `json.py`, `email.py`, `test.py` or after any installed package. `python -I` (isolated mode) ignores `PYTHONPATH` and the script directory.

`ModuleNotFoundError` checklist: wrong interpreter or environment not activated (`python -m pip` and `python -c "import sys; print(sys.executable)"`), package not installed, a typo, a missing `__init__.py` or running from the wrong directory.

> [!IMPORTANT]
> Interview (M3): `sys.modules` is the cache checked first; then `sys.path` is searched in order; modifying `sys.path` at run time is a last resort, installing the project properly is better.

## 5. Absolute and relative imports (Intermediate)

An **absolute** import names the full path from a top-level package (`from shop.models import Item`). A **relative** import is relative to the current package: `.` is this package, `..` the parent (`from . import util`, `from ..core import settings`). PEP 8 prefers absolute imports; relative ones are fine inside a package. Relative imports work only when the file is imported as part of a package, which is why running a package module directly fails.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    pkg = root / "shop"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("", encoding="utf-8")
    (pkg / "util.py").write_text("def tax(x):\n    return round(x * 1.2, 2)\n", encoding="utf-8")
    (pkg / "cart.py").write_text(
        "from . import util\nfrom shop.util import tax\n\nprint(util.tax(10), tax(10), __package__)\n",
        encoding="utf-8")
    ok = subprocess.run([sys.executable, "-m", "shop.cart"], cwd=folder, capture_output=True, text=True)
    print(ok.stdout.strip())
    bad = subprocess.run([sys.executable, "shop/cart.py"], cwd=folder, capture_output=True, text=True)
    print(bad.stderr.strip().splitlines()[-1])
```

```output
12.0 12.0 shop
ImportError: attempted relative import with no known parent package
```

> [!IMPORTANT]
> Interview (M4): absolute imports are explicit and robust; relative imports (`.`, `..`) keep a package movable but require running it as a package (`python -m`).

## 6. Circular imports (Advanced)

### 6.1 How they arise and the symptoms

`a` imports `b` while `b` imports `a`. Python starts executing `a`, reaches `import b`, starts `b`, which asks for a name from `a` that does not exist yet because `a` is only **partially initialised**. The result is `ImportError: cannot import name ...`; Python 3.12 adds "(most likely due to a circular import)" and newer versions word the hint differently. This is README problem 4.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "a.py").write_text("from b import b_func\n\ndef a_func():\n    return 'a'\n\nprint(b_func())\n", encoding="utf-8")
    (root / "b.py").write_text("from a import a_func\n\ndef b_func():\n    return 'b' + a_func()\n", encoding="utf-8")
    proc = subprocess.run([sys.executable, "a.py"], cwd=folder, capture_output=True, text=True)
    last = proc.stderr.strip().splitlines()[-1]
    print(last.split(":")[0], "cannot import name" in last)
```

```output
ImportError True
```

### 6.2 Fixes

1. **Move shared code to a third module** that both import (best: breaks the cycle).
2. **Import inside the function** that needs it, so it runs after both modules finish loading.
3. **`import module` and use `module.name` later** instead of `from module import name`.
4. **`TYPE_CHECKING` guard** for imports needed only for type hints.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "shared.py").write_text("def base():\n    return 'shared'\n", encoding="utf-8")
    (root / "b.py").write_text("from shared import base\n\ndef b_func():\n    return 'b+' + base()\n", encoding="utf-8")
    (root / "a.py").write_text(
        "from shared import base\nfrom b import b_func\n\ndef a_func():\n    return 'a+' + base()\n\n"
        "if __name__ == '__main__':\n    print(a_func(), b_func())\n", encoding="utf-8")
    print(subprocess.run([sys.executable, "a.py"], cwd=folder, capture_output=True, text=True).stdout.strip())

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from decimal import Decimal   # only seen by type checkers, never imported at run time

def total(prices: "list[Decimal]") -> "Decimal":
    return sum(prices)

print(total([1, 2]))
```

```output
a+shared b+shared
3
```

> [!IMPORTANT]
> Interview (H1): circular imports signal tangled design; extract the shared piece, defer the import into the function, or use `TYPE_CHECKING` for annotations.

## 7. Namespace packages (Advanced)

A **namespace package** (PEP 420) is a package without `__init__.py` whose contents can be spread over several directories on `sys.path`. Python merges every directory named `ns` into one package whose `__path__` lists them all. Companies use this to ship `company.billing` and `company.auth` as separate installable distributions.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    for part in ("one", "two"):
        sub = root / part / "ns"
        sub.mkdir(parents=True)
        (sub / f"{part}.py").write_text(f"NAME = {part!r}\n", encoding="utf-8")
    code = ("import sys; sys.path[:0] = ['one', 'two']\n"
            "import ns, ns.one, ns.two\n"
            "print(ns.one.NAME, ns.two.NAME, len(list(ns.__path__)), ns.__file__)")
    out = subprocess.run([sys.executable, "-c", code], cwd=folder, capture_output=True, text=True)
    print(out.stdout.strip())
```

```output
one two 2 None
```

> [!WARNING]
> Forgetting `__init__.py` by accident turns a regular package into a namespace package: imports still work from the right place but tools (test discovery, packaging, type checkers) may behave differently. Create the file unless you want a namespace package.

> [!IMPORTANT]
> Interview (H2): namespace packages need no `__init__.py`, can span directories and distributions, and are defined by PEP 420.

## 8. importlib: dynamic imports, resources and metadata (Advanced)

### 8.1 Import by name, reload, import from a path

`importlib.import_module("pkg.mod")` imports by string, ideal for plugin systems. `importlib.reload(module)` re-executes a module's code in the same module object (old references to functions and classes keep the old definitions). `importlib.util.spec_from_file_location` with `module_from_spec` and `exec_module` loads a file that is not on `sys.path`.

```python
import importlib
import importlib.util
import sys
import tempfile
from pathlib import Path

backend = importlib.import_module("json")
print(backend.dumps({"a": 1}))

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "plugin_x.py"
    path.write_text("def run():\n    return 'plugin v1'\n", encoding="utf-8")
    sys.path.insert(0, folder)
    module = importlib.import_module("plugin_x")
    print(module.run())

    path.write_text("def run():\n    return 'plugin v2'\n", encoding="utf-8")
    old_run = module.run
    importlib.invalidate_caches()
    importlib.reload(module)
    sys.path.remove(folder)
    print(old_run(), "|", module.run())
```

```output
{"a": 1}
plugin v1
plugin v1 | plugin v2
```

### 8.2 Resources and metadata

Use `importlib.resources.files("package")` to read data files that ship inside a package; `__file__` tricks break in zip files and wheels. `importlib.metadata` reads installed distribution information (version, entry points) and is how plugin discovery by entry points works.

```python
from importlib import metadata, resources

print(resources.files("json").joinpath("__init__.py").is_file())
try:
    metadata.version("surely-not-installed-pkg")
except metadata.PackageNotFoundError as exc:
    print("not installed:", exc)
print(isinstance(list(metadata.entry_points(group="console_scripts")), list))
```

```output
True
not installed: No package metadata was found for surely-not-installed-pkg
True
```

### 8.3 Lazy imports

Importing a heavy library (a machine-learning framework can take seconds) at start-up slows every command. [3.15+] the `lazy import` statement (PEP 810) defers loading until first use. On older versions import inside the function. `python -X importtime script.py` prints how long each import takes.

<!-- py: 3.15+ -->
```python
import sys

lazy import json

print("json" in sys.modules)
print(json.dumps([1, 2]))
print("json" in sys.modules)
```

```output
False
[1, 2]
True
```

```python
import sys

def to_json(obj):
    import json          # imported on first call (works on every version)
    return json.dumps(obj)

print("json" in sys.modules or "json not imported yet")
print(to_json([1, 2]))
```

```output
json not imported yet
[1, 2]
```

> [!IMPORTANT]
> Interview (H3): `importlib.import_module` imports by string, `reload` re-executes a module in place (stale references remain), and spec/loader APIs load arbitrary files.

## 9. Virtual environments (Beginner to Intermediate)

### 9.1 What and why

A **virtual environment** is an isolated folder with its own Python and its own `site-packages`. Different projects need different versions of the same library; one global installation cannot satisfy both, and installing into the system Python can break operating-system tools. Environments also make installs reproducible and need no administrator rights.

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1      # PowerShell
.venv\Scripts\activate.bat      # cmd.exe
deactivate
```

```bash
python3 -m venv .venv
source .venv/bin/activate       # bash and zsh (fish: activate.fish)
deactivate
```

Check which interpreter runs with `Get-Command python` (PowerShell), `which python` (macOS/Linux) or `python -c "import sys; print(sys.executable)"`. Never commit `.venv`; add it to `.gitignore`. In VS Code choose the interpreter with "Python: Select Interpreter".

```python
import tempfile
import venv
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    env_dir = Path(folder) / ".venv"
    venv.EnvBuilder(with_pip=False).create(env_dir)
    cfg = (env_dir / "pyvenv.cfg").read_text(encoding="utf-8").splitlines()
    keys = [line.split("=")[0].strip() for line in cfg]
    print("home" in keys, "include-system-site-packages" in keys)
```

```output
True True
```

Inside an active environment `sys.prefix != sys.base_prefix`. Option `--system-site-packages` lets the environment see global packages.

| Tool | What it is |
|---|---|
| `venv` | standard-library environments |
| `virtualenv` | faster, more options |
| `conda` / `mamba` | environments plus non-Python binaries (CUDA, C libraries) |
| `pipenv`, `poetry` | environment plus dependency and lock management |
| `uv` | very fast installer, environment, lock and Python manager (chapter 14) |

> [!IMPORTANT]
> Interview (E4): a virtual environment isolates a project's interpreter and packages so versions never clash.

## 10. pip, requirements and dependency management (Beginner to Intermediate)

### 10.1 pip essentials

**pip** installs packages from the Python Package Index (PyPI). Always run it as `python -m pip` so it targets the interpreter you mean.

```powershell
python -m pip install requests
python -m pip install "requests>=2.31,<3"
python -m pip install -r requirements.txt
python -m pip list
python -m pip show requests
python -m pip freeze > requirements.txt
python -m pip uninstall requests
```

```bash
python -m pip install requests
python -m pip install "requests>=2.31,<3"
python -m pip install -r requirements.txt
python -m pip freeze > requirements.txt
python -m pip install -e .          # editable install of the current project
```

| Specifier | Meaning |
|---|---|
| `==1.4.2` | exactly this version (pinning) |
| `>=1.4,<2` | range |
| `~=1.4.2` | compatible release: `>=1.4.2,<1.5` |
| `!=1.4.3` | exclude a version |
| `pkg[extra]` | optional feature set |

A `requirements.txt` lists dependencies one per line; applications pin exact versions for reproducibility, libraries declare ranges. Keep `requirements-dev.txt` for tools, use `-c constraints.txt` to cap versions and `--require-hashes` to verify downloads. `pip-tools` (`pip-compile`) or `uv pip compile` turn loose requirements into a fully pinned lock file.

```python
from pathlib import Path
import re
import tempfile

text = """# runtime
requests==2.32.3
numpy>=1.26,<3   # array maths
pydantic[email]~=2.7
-r base.txt
"""

def parse(path):
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("#")[0].strip()
        if line and not line.startswith("-"):
            m = re.match(r"([A-Za-z0-9_.-]+)(\[[^\]]+\])?\s*(.*)", line)
            yield m.group(1), m.group(3)

with tempfile.TemporaryDirectory() as folder:
    p = Path(folder) / "requirements.txt"
    p.write_text(text, encoding="utf-8")
    print(list(parse(p)))
```

```output
[('requests', '==2.32.3'), ('numpy', '>=1.26,<3'), ('pydantic', '~=2.7')]
```

> [!WARNING]
> On Debian, Ubuntu, Fedora and Homebrew Python, `pip install` outside a virtual environment fails with `error: externally-managed-environment` (PEP 668). Fix it by creating a virtual environment, or use `pipx` for command-line tools or `uv`. Do not use `--break-system-packages`.

> [!CAUTION]
> `--extra-index-url` makes pip consider several indexes and can install a malicious public package that shadows a private one (dependency confusion). Prefer a single trusted index.

A **wheel** (`.whl`) is a pre-built archive that installs by unpacking; an **sdist** (`.tar.gz`) is source that must be built, which needs compilers for C extensions. `pip` caches downloads and prefers wheels.

> [!IMPORTANT]
> Interview (E3): `pip` installs packages from PyPI; `requirements.txt` records the dependencies of a project, ideally pinned.

## 11. `pyproject.toml`, build backends and project layout (Intermediate)

`pyproject.toml` is the standard configuration file for a Python project. `[build-system]` names the build backend (PEP 517/518); `[project]` holds metadata and dependencies (PEP 621); `[tool.*]` tables configure tools. The old `setup.py` was an executable script (imperative, runs arbitrary code, `python setup.py install` is deprecated); `setup.cfg` was its declarative cousin. Modern projects use `pyproject.toml` only.

```python
import tomllib

PYPROJECT = """
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "mlkit"
version = "0.1.0"
description = "Tiny ML toolkit"
requires-python = ">=3.12"
dependencies = ["numpy>=1.26"]

[project.optional-dependencies]
dev = ["pytest>=8"]

[project.scripts]
mlkit = "mlkit.cli:main"

[tool.ruff]
line-length = 100
"""

data = tomllib.loads(PYPROJECT)
print(data["build-system"]["build-backend"])
print(data["project"]["name"], data["project"]["requires-python"])
print(data["project"]["scripts"], data["tool"]["ruff"])
```

```output
hatchling.build
mlkit >=3.12
{'mlkit': 'mlkit.cli:main'} {'line-length': 100}
```

Build backends include `setuptools`, `hatchling`, `flit-core`, `poetry-core`, `pdm-backend`, `maturin` (Rust) and `scikit-build-core` (C/C++). Versions follow PEP 440 (`1.2.3`, `1.2.3rc1`); follow semantic versioning (major.minor.patch: breaking.feature.fix). PEP 735 `[dependency-groups]` hold development-only groups.

**Layouts.** The `src/` layout (`src/mlkit/...`, `tests/` beside it) is recommended: tests then run against the installed package, not the folder, which catches missing files. A `py.typed` marker file (PEP 561) tells type checkers that the package ships type hints.

```text
mlkit/
  pyproject.toml
  README.md
  src/
    mlkit/
      __init__.py
      py.typed
      cli.py
  tests/
    test_cli.py
```

> [!IMPORTANT]
> Interview (M5): `pyproject.toml` is declarative, standardised and tool-agnostic; `setup.py` is an executable script, now legacy.

## 12. Command-line entry points (Intermediate)

### 12.1 `argparse`

`argparse` builds a command-line interface, generates `--help` and exits with code 2 and a usage message on bad input. Write `main(argv=None)` so tests can pass arguments. This is README problem 3.

```python
import argparse

def build_parser():
    parser = argparse.ArgumentParser(prog="greet", description="Say hello")
    parser.add_argument("--name", required=True, help="who to greet")
    parser.add_argument("--shout", action="store_true")
    return parser

def main(argv=None):
    args = build_parser().parse_args(argv)
    message = f"Hello, {args.name}!"
    print(message.upper() if args.shout else message)
    return 0

main(["--name", "Ann"])
main(["--name", "Bob", "--shout"])
try:
    main([])
except SystemExit as exc:
    print("exit code", exc.code)
```

```output
Hello, Ann!
HELLO, BOB!
usage: greet [-h] --name NAME [--shout]
greet: error: the following arguments are required: --name
exit code 2
```

### 12.2 Console scripts and subcommands

Declare `[project.scripts] mlkit = "mlkit.cli:main"` in `pyproject.toml`; when installed, pip generates an executable `mlkit` that calls `main()`. `python -m mlkit` works through `__main__.py`. Subcommands use `add_subparsers`. Third-party `click` and `typer` reduce boilerplate.

```python
import argparse

parser = argparse.ArgumentParser(prog="mlkit")
sub = parser.add_subparsers(dest="command", required=True)
train = sub.add_parser("train")
train.add_argument("--epochs", type=int, default=3)
predict = sub.add_parser("predict")
predict.add_argument("text")

print(parser.parse_args(["train", "--epochs", "5"]))
print(parser.parse_args(["predict", "hello"]).command)
```

```output
Namespace(command='train', epochs=5)
predict
```

> [!TIP]
> Return an integer from `main()` and call `sys.exit(main())`: 0 means success, 2 is the convention for usage errors, other non-zero values signal failures to shells and schedulers.

## 13. Building and publishing a package (Advanced)

### 13.1 Artifacts

Two artifacts are published: an **sdist** (source distribution, `.tar.gz`) and a **wheel** (`.whl`, a zip with the built code and a `.dist-info` folder holding the metadata). Installers prefer wheels because installing is just unpacking. Wheels for compiled code carry platform tags such as `manylinux`.

```python
import io
import zipfile

buf = io.BytesIO()
with zipfile.ZipFile(buf, "w") as whl:
    whl.writestr("mlkit/__init__.py", "__version__ = '0.1.0'\n")
    whl.writestr("mlkit-0.1.0.dist-info/METADATA", "Metadata-Version: 2.1\nName: mlkit\nVersion: 0.1.0\n")
    whl.writestr("mlkit-0.1.0.dist-info/WHEEL", "Wheel-Version: 1.0\nRoot-Is-Purelib: true\n")

with zipfile.ZipFile(buf) as whl:
    print(whl.namelist())
    print(whl.read("mlkit-0.1.0.dist-info/METADATA").decode().splitlines()[1])
```

```output
['mlkit/__init__.py', 'mlkit-0.1.0.dist-info/METADATA', 'mlkit-0.1.0.dist-info/WHEEL']
Name: mlkit
```

### 13.2 The release workflow

```powershell
python -m pip install --upgrade build twine
python -m build                         # creates dist\*.tar.gz and dist\*.whl
python -m twine check dist\*
python -m twine upload --repository testpypi dist\*
```

```bash
python -m pip install --upgrade build twine
python -m build
python -m twine check dist/*
python -m twine upload --repository testpypi dist/*
```

1. Bump the version (PEP 440) and update the changelog; tag the commit.
2. `python -m build` (needs network the first time: it downloads the build backend into an isolated environment).
3. `twine check` validates metadata; try the package from TestPyPI in a fresh environment.
4. Upload to PyPI with an **API token**, or better **Trusted Publishing**: your CI (for example GitHub Actions) proves its identity through OIDC so no long-lived secret is stored.
5. A mistaken release cannot be overwritten; **yank** it and publish a new version. `uv build` and `uv publish` do the same steps.

> [!CAUTION]
> Never publish secrets: build artifacts include everything the backend picks up. Inspect the archive listing before the first upload.

> [!IMPORTANT]
> Interview (H4): configure `pyproject.toml`, build sdist and wheel with `python -m build`, check with `twine`, upload to TestPyPI then PyPI with a token or Trusted Publishing.

## 14. Modern tooling: uv, pipx, pyenv and conda (Intermediate)

**uv** is a fast Python project manager. One tool replaces `pip`, `venv`, `pip-tools`, `pipx` and `pyenv`.

```bash
uv init demo && cd demo          # creates pyproject.toml
uv add requests                  # adds the dependency and updates uv.lock
uv remove requests
uv sync                          # create .venv and install exactly what uv.lock says
uv run python main.py            # run inside the project environment
uv python install 3.12           # install a Python version
uv python pin 3.12               # writes .python-version
uv tool install ruff             # install a CLI tool in its own environment
uvx ruff --version               # run a tool once without installing
uv pip install -r requirements.txt
uv build && uv publish
```

| Tool | Use it for |
|---|---|
| `uv` | everything above; fastest; lock files |
| `pipx` | installing Python command-line apps in isolation (`pipx install black`) |
| `pyenv` / `pyenv-win` | installing and switching Python versions |
| `conda` / `mamba` | scientific stacks with non-Python binaries (CUDA, MKL) |
| `tox` / `nox` | running tests across several Python versions |

> [!TIP]
> For a team, pick one workflow, commit the lock file and `.python-version`, and make CI run the same sync command developers run.

## 15. Dependency security and reproducibility (Production)

Your application is mostly other people's code, so treat dependencies as a supply chain.

- **Lock and pin.** Applications commit a lock file with exact versions and hashes (`uv.lock`, `pip-compile --generate-hashes`, then `pip install --require-hashes -r requirements.txt`). Libraries declare compatible ranges and test against the edges.
- **Scan.** `pip-audit` checks installed packages against vulnerability databases; Dependabot or Renovate open update pull requests.
- **Typosquatting and dependency confusion.** Check package names carefully; keep private packages on a private index and do not mix indexes with `--extra-index-url`.
- **Prefer wheels** (`--only-binary :all:`) to avoid running build scripts on install.
- **Reproducible builds.** Pin the interpreter version, set `SOURCE_DATE_EPOCH`, build in a clean container.
- **Publisher hygiene.** Two-factor authentication, Trusted Publishing, least-privilege tokens; consider an SBOM (software bill of materials) for audits.

```python
import re

def check_pins(lines):
    problems = []
    for line in lines:
        line = line.split("#")[0].strip()
        if line and not re.search(r"==\d", line):
            problems.append(line)
    return problems

print(check_pins(["requests==2.32.3", "numpy>=1.26", "pydantic", "# comment"]))
```

```output
['numpy>=1.26', 'pydantic']
```

## 16. Production-grade practices (Production)

- **Small public API.** Export deliberately with `__all__`; prefix internals with `_`. Everything public is a promise.
- **Deprecate before removing**: emit `DeprecationWarning` for at least one minor release and follow semantic versioning.
- **Ship types**: `py.typed`, type hints, and run `mypy` or `pyright` in CI.
- **Import time is a budget.** Measure with `python -X importtime`; lazy-import heavy dependencies.
- **Libraries never configure logging.** Attach a `NullHandler`; applications configure handlers.
- **Configuration from the environment**, not hard-coded values; never commit secrets.
- **Docker.** Use a slim base image, install pinned dependencies in an early layer for caching, copy code last, run as a non-root user and set `PYTHONUNBUFFERED=1`.
- **CI.** Cache the package manager, run `ruff`, type checks and tests on every supported Python version; use pre-commit hooks.

```python
import logging
import warnings

logging.getLogger("mylib").addHandler(logging.NullHandler())

def old_function():
    warnings.warn("old_function is deprecated; use new_function", DeprecationWarning, stacklevel=2)

with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    old_function()
print(caught[0].category.__name__)
```

```output
DeprecationWarning
```

## 17. AI engineer's lens

### 17.1 Reproducible ML environments

Pin exact versions of numeric and ML libraries and record the interpreter version. GPU builds of PyTorch come from a specific package index chosen by CUDA version, passed with `--index-url`; confirm the exact command on the project's install page. Keep one environment per project, and register it as a Jupyter kernel with `python -m ipykernel install --user --name myproj`.

```bash
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch
python -m pip freeze > requirements.lock.txt
```

### 17.2 Optional dependencies with a helpful error

Heavy libraries should be optional "extras" (`pip install mlkit[torch]`). Import them lazily and fail with an actionable message.

```python
import importlib

def require(module_name, extra):
    try:
        return importlib.import_module(module_name)
    except ImportError as exc:
        raise ImportError(
            f"{module_name} is required for this feature; install it with: pip install mlkit[{extra}]"
        ) from exc

print(require("json", "core").__name__)
try:
    require("torch_not_installed_demo", "torch")
except ImportError as exc:
    print(exc)
```

```output
json
torch_not_installed_demo is required for this feature; install it with: pip install mlkit[torch]
```

### 17.3 Plugin registry for model backends

A registry maps names to backends. Plugins can register themselves with a decorator or be discovered through entry points declared by other packages, which is how many tools find extensions.

```python
BACKENDS = {}

def register(name):
    def decorator(cls):
        BACKENDS[name] = cls
        return cls
    return decorator

@register("echo")
class EchoModel:
    def predict(self, text):
        return text

@register("upper")
class UpperModel:
    def predict(self, text):
        return text.upper()

def load_backend(name):
    try:
        return BACKENDS[name]()
    except KeyError:
        raise ValueError(f"unknown backend {name!r}; available: {sorted(BACKENDS)}") from None

print(load_backend("upper").predict("hello"))
try:
    load_backend("gpt")
except ValueError as exc:
    print(exc)
```

```output
HELLO
unknown backend 'gpt'; available: ['echo', 'upper']
```

### 17.4 Secrets and artifact versions

Read API keys from environment variables and never print them. Record the model version, the library versions and the data hash next to every artifact.

```python
import hashlib
import json
import os
import sys

os.environ["DEMO_API_KEY"] = "sk-demo-secret"
key = os.environ.get("DEMO_API_KEY", "")
print("key loaded:", bool(key), "| shown as:", key[:3] + "***")

manifest = {
    "model_version": "1.2.0",
    "python": "3.12+" if sys.version_info >= (3, 12) else "older",
    "data_sha256": hashlib.sha256(b"training data").hexdigest()[:12],
}
print(json.dumps(manifest, sort_keys=True))
```

```output
key loaded: True | shown as: sk-***
{"data_sha256": "56eabe5e6f9e", "model_version": "1.2.0", "python": "3.12+"}
```

### 17.5 Avoiding circular imports between config, data and model code

Layer the packages: `config` imports nothing from the project, `data` may import `config`, `model` may import `data` and `config`, and the CLI imports everything. Dependencies point one way. Pass objects in as arguments instead of importing them back upward.

## 18. Capstone project

An installable-style package `mlkit` with a `src/` layout, subpackages, a plugin registry, a `__main__` entry point and tests. The program creates the project in a temporary folder and runs it with `python -m mlkit` and with `python -c`.

```python
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

FILES = {
    "src/mlkit/__init__.py": '''
        from .registry import register, get_backend, available
        from . import backends  # noqa: F401 - registers the built-in backends
        __version__ = "0.1.0"
        __all__ = ["register", "get_backend", "available", "__version__"]
    ''',
    "src/mlkit/registry.py": '''
        _BACKENDS = {}

        def register(name):
            def decorator(cls):
                _BACKENDS[name] = cls
                return cls
            return decorator

        def get_backend(name):
            try:
                return _BACKENDS[name]()
            except KeyError:
                raise ValueError(f"unknown backend {name!r}; choose from {available()}") from None

        def available():
            return sorted(_BACKENDS)
    ''',
    "src/mlkit/backends/__init__.py": '''
        from . import echo, upper  # noqa: F401
    ''',
    "src/mlkit/backends/echo.py": '''
        from ..registry import register

        @register("echo")
        class Echo:
            def predict(self, text):
                return text
    ''',
    "src/mlkit/backends/upper.py": '''
        from ..registry import register

        @register("upper")
        class Upper:
            def predict(self, text):
                return text.upper()
    ''',
    "src/mlkit/cli.py": '''
        import argparse
        from . import get_backend, available, __version__

        def main(argv=None):
            parser = argparse.ArgumentParser(prog="mlkit")
            parser.add_argument("--version", action="version", version=__version__)
            sub = parser.add_subparsers(dest="command", required=True)
            predict = sub.add_parser("predict")
            predict.add_argument("text")
            predict.add_argument("--backend", default="echo")
            sub.add_parser("list")
            args = parser.parse_args(argv)
            if args.command == "list":
                print(" ".join(available()))
                return 0
            try:
                print(get_backend(args.backend).predict(args.text))
            except ValueError as exc:
                print("error:", exc)
                return 1
            return 0
    ''',
    "src/mlkit/__main__.py": '''
        import sys
        from .cli import main

        if __name__ == "__main__":
            sys.exit(main())
    ''',
}

def run(cwd, *args):
    proc = subprocess.run([sys.executable, *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    return proc.returncode, proc.stdout.strip()

with tempfile.TemporaryDirectory() as folder:
    for name, body in FILES.items():
        path = Path(folder) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(body).lstrip("\n"), encoding="utf-8")
    src = Path(folder) / "src"
    assert run(src, "-m", "mlkit", "list") == (0, "echo upper")
    assert run(src, "-m", "mlkit", "predict", "hi", "--backend", "upper") == (0, "HI")
    code, out = run(src, "-m", "mlkit", "predict", "hi", "--backend", "nope")
    assert code == 1 and out.startswith("error: unknown backend")
    assert run(src, "-m", "mlkit", "--version") == (0, "0.1.0")
    assert run(src, "-c", "import mlkit; print(mlkit.__all__[0])") == (0, "register")
    print("capstone checks passed")
```

```output
capstone checks passed
```

An editable install (`pip install -e .`) with a `[project.scripts]` entry would additionally create an `mlkit` command; it needs network access for the build backend, so it is shown in chapters 11 and 12 rather than run here.

## 19. Solving this section's programming problems

### 1. Package With Submodules

**Question**
Create a package `mathx/` containing `add.py` and `mul.py`, each defining one function.

Use `__init__.py` so that both functions can be imported directly from `mathx`.

**Example**
- Input: `from mathx import add, mul; print(add(2, 3), mul(2, 3))`
- Output: `5 6`

**Hints.** (1) Each function lives in its own module inside the folder `mathx/`. (2) `__init__.py` re-exports them with relative imports. (3) Users then write `from mathx import add, mul`.

**Edge cases.** Missing `__init__.py` (namespace package, still works but is not regular), import cycles between submodules, forgetting `__all__`.

**Complexity.** Not applicable: package structure.

<details>
<summary>Reference solution</summary>

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    pkg = Path(folder) / "mathx"
    pkg.mkdir()
    (pkg / "add.py").write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")
    (pkg / "mul.py").write_text("def mul(a, b):\n    return a * b\n", encoding="utf-8")
    (pkg / "__init__.py").write_text("from .add import add\nfrom .mul import mul\n__all__ = ['add', 'mul']\n", encoding="utf-8")
    code = "from mathx import add, mul; print(add(2, 3), mul(2, 3))"
    out = subprocess.run([sys.executable, "-c", code], cwd=folder, capture_output=True, text=True).stdout.strip()
    assert out == "5 6"
    print(out)
```

```output
5 6
```

</details>


### 2. Main Guard

**Question**
Write `util.py` containing a function and a demo call that prints `run`.

The demo must execute only when the file is run directly, not when it is imported.

**Example**
- Input: `python util.py`, then `import util` from another file
- Output: `run` is printed for the first, and nothing for the second

**Hints.** (1) Define the function, then put the demo call under `if __name__ == "__main__":`. (2) Run the file directly and import it from another file to compare.

**Edge cases.** Code outside the guard runs on import; do not put expensive work at module level.

**Complexity.** O(1).

<details>
<summary>Reference solution</summary>

```python
import subprocess
import sys
import tempfile
from pathlib import Path

util = 'def hello():\n    return "run"\n\nif __name__ == "__main__":\n    print(hello())\n'
with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "util.py").write_text(util, encoding="utf-8")
    (root / "user.py").write_text("import util\n", encoding="utf-8")
    direct = subprocess.run([sys.executable, "util.py"], cwd=folder, capture_output=True, text=True).stdout.strip()
    imported = subprocess.run([sys.executable, "user.py"], cwd=folder, capture_output=True, text=True).stdout.strip()
    assert direct == "run" and imported == ""
    print(repr(direct), repr(imported))
```

```output
'run' ''
```

</details>


### 3. CLI Entry Point

**Question**
Write `greet.py` using `argparse` that accepts a required `--name` option and prints a greeting.

If `--name` is missing, it should print a usage error and exit with a non-zero code.

**Example**
- Input: `python greet.py --name Ann`
- Output: `Hello, Ann!`

**Hints.** (1) `argparse.ArgumentParser` with `add_argument("--name", required=True)`. (2) Missing options make `argparse` print a usage message to stderr and exit with code 2. (3) Put the logic in `main(argv=None)`.

**Edge cases.** Name with spaces (quoted by the shell), empty `--name ""`, `--help`.

**Complexity.** O(1).

<details>
<summary>Reference solution</summary>

```python
import subprocess
import sys
import tempfile
from pathlib import Path

greet = '''import argparse

def main(argv=None):
    parser = argparse.ArgumentParser(prog="greet")
    parser.add_argument("--name", required=True)
    args = parser.parse_args(argv)
    print(f"Hello, {args.name}!")

if __name__ == "__main__":
    main()
'''
with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "greet.py").write_text(greet, encoding="utf-8")
    ok = subprocess.run([sys.executable, "greet.py", "--name", "Ann"], cwd=folder, capture_output=True, text=True)
    bad = subprocess.run([sys.executable, "greet.py"], cwd=folder, capture_output=True, text=True)
    assert ok.stdout.strip() == "Hello, Ann!" and ok.returncode == 0
    assert bad.returncode == 2 and "--name" in bad.stderr
    print(ok.stdout.strip(), bad.returncode)
```

```output
Hello, Ann! 2
```

</details>


### 4. Resolve Circular Import

**Question**
`a.py` imports a function from `b.py`, and `b.py` imports a function from `a.py`, which raises an `ImportError`.

Refactor the code so both modules work, for example by moving the shared code into a third module or by importing inside the function.

**Example**
- Input: `python a.py` after the refactor
- Output: runs with no `ImportError`

**Hints.** (1) Find what both modules need and move it into a third module. (2) Alternatively import inside the function that uses the other module. (3) Verify with `python a.py`.

**Edge cases.** Cycles of three or more modules; a cycle created only by type hints (use `TYPE_CHECKING`).

**Complexity.** Not applicable.

<details>
<summary>Reference solution</summary>

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    # Fix 1: shared code moved to a third module
    (root / "shared.py").write_text("def shared():\n    return 'shared'\n", encoding="utf-8")
    (root / "b.py").write_text("from shared import shared\ndef b_func():\n    return 'b'+shared()\n", encoding="utf-8")
    (root / "a.py").write_text("from b import b_func\nprint(b_func())\n", encoding="utf-8")
    one = subprocess.run([sys.executable, "a.py"], cwd=folder, capture_output=True, text=True)
    # Fix 2: import inside the function
    (root / "b.py").write_text("def b_func():\n    from a2 import a_func\n    return 'b'+a_func()\n", encoding="utf-8")
    (root / "a2.py").write_text("from b import b_func\ndef a_func():\n    return 'a'\nif __name__ == '__main__':\n    print(b_func())\n", encoding="utf-8")
    two = subprocess.run([sys.executable, "a2.py"], cwd=folder, capture_output=True, text=True)
    assert one.stdout.strip() == "bshared" and two.stdout.strip() == "ba"
    print(one.stdout.strip(), two.stdout.strip())
```

```output
bshared ba
```

</details>


### Practice tasks from the README

1. **Build a small package with submodules:** problem 1 and the capstone of chapter 18.
2. **Add a CLI entry point:** problem 3 plus `[project.scripts]` from chapter 12.
3. **Create and use a virtual environment:** follow chapter 9 and verify with the check below.

```python
import sys
import sysconfig
import tempfile
import venv
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    env_dir = Path(folder) / ".venv"
    venv.EnvBuilder(with_pip=False).create(env_dir)
    scripts = env_dir / ("Scripts" if sys.platform == "win32" else "bin")
    print(scripts.is_dir(), any(p.name.lower().startswith("python") for p in scripts.iterdir()))
```

```output
True True
```

## 20. Interview Q&A

### Easy

### Easy

#### What is the difference between a module and a package?

**Short answer.** A module is a single `.py` file (a namespace); a package is a directory of modules, normally with an `__init__.py`. Packages let you organise code hierarchically (`package.module`).

**Go deeper:** [Chapter 1](#1-modules-packages-and-imports-beginner)


#### What does `if __name__ == "__main__":` do?

**Short answer.** `__name__` equals `"__main__"` when the file is run directly and the module's name when imported. The guard lets a file serve as both a script and an importable module without running the demo code on import.

**Go deeper:** [Chapter 2](#2-__name__-__main__-and-running-modules-beginner)


#### What is `pip` and what is `requirements.txt`?

**Short answer.** `pip` is Python's package installer (use `python -m pip`) that downloads from PyPI. `requirements.txt` lists a project's dependencies, usually pinned, so `pip install -r requirements.txt` recreates the environment.

**Go deeper:** [Chapter 10](#10-pip-requirements-and-dependency-management-beginner-to-intermediate)


#### What is a virtual environment and why use one?

**Short answer.** An isolated directory with its own interpreter and `site-packages`. It stops projects with conflicting dependency versions from interfering, keeps the system Python clean and makes installs reproducible.

**Go deeper:** [Chapter 9](#9-virtual-environments-beginner-to-intermediate)


### Medium

### Medium

#### What is the difference between `import x`, `from x import y` and `from x import *`?

**Short answer.** `import x` binds the module name (`x.f()`); `from x import y` binds only `y`; `from x import *` binds all public names (or `__all__`), which pollutes the namespace and hides origins, so avoid it.

**Go deeper:** [Chapter 1](#1-modules-packages-and-imports-beginner)


#### What is the role of `__init__.py`?

**Short answer.** It marks a directory as a regular package, runs on first import, and sets the package's public API through re-exports, `__all__` and `__version__`. Keep it light because it runs at import time.

**Go deeper:** [Chapter 3](#3-packages-and-__init__py-intermediate)


#### How does Python find modules (`sys.path`, `sys.modules`)?

**Short answer.** `import` checks the `sys.modules` cache first, then searches `sys.path` in order: script directory, `PYTHONPATH`, standard library, `site-packages`. The first match wins; cached modules run their code only once.

**Go deeper:** [Chapter 4](#4-how-python-finds-modules-intermediate)


#### What are relative vs absolute imports?

**Short answer.** Absolute imports spell the full path from the top-level package (`from shop.util import tax`); relative imports use dots (`from . import util`, `from ..core import x`). Prefer absolute; relative works only when run as part of a package (`python -m`).

**Go deeper:** [Chapter 5](#5-absolute-and-relative-imports-intermediate)


#### What is `pyproject.toml` and how does it differ from `setup.py`?

**Short answer.** `pyproject.toml` is the declarative standard file for build system, metadata, dependencies and tool settings (PEP 517/518/621). `setup.py` is an executable build script, now legacy and discouraged.

**Go deeper:** [Chapter 11](#11-pyprojecttoml-build-backends-and-project-layout-intermediate)


### Hard

### Hard

#### How do you resolve circular imports?

**Short answer.** Remove the cycle: move shared code into a third module, import inside the function that needs it, use `import module` and attribute access at call time, or use `TYPE_CHECKING` for annotation-only imports. A cycle usually means the design needs layering.

**Go deeper:** [Chapter 6](#6-circular-imports-advanced)


#### What are namespace packages?

**Short answer.** PEP 420 packages without `__init__.py`. Their `__path__` merges every same-named directory on `sys.path`, so one package can be spread over several directories or distributions (for example `company.billing` and `company.auth`).

**Go deeper:** [Chapter 7](#7-namespace-packages-advanced)


#### How does `importlib` allow dynamic imports and reloading?

**Short answer.** `importlib.import_module("pkg.mod")` imports by string name (plugins); `importlib.reload(mod)` re-executes the module in place but old references keep old objects; `spec_from_file_location` plus `exec_module` loads a module from a path.

**Go deeper:** [Chapter 8](#8-importlib-dynamic-imports-resources-and-metadata-advanced)


#### How do you build and publish a package?

**Short answer.** Describe the project in `pyproject.toml`, run `python -m build` to create sdist and wheel, validate with `twine check`, test on TestPyPI, then upload with `twine upload` using an API token or Trusted Publishing.

**Go deeper:** [Chapter 13](#13-building-and-publishing-a-package-advanced)


## 21. Cheat sheet, common mistakes and further reading

| Task | Command or code |
|---|---|
| Create environment | `python -m venv .venv` |
| Activate (PowerShell / bash) | `.venv\Scripts\Activate.ps1` / `source .venv/bin/activate` |
| Install | `python -m pip install pkg` |
| Freeze | `python -m pip freeze > requirements.txt` |
| Editable install | `python -m pip install -e .` |
| Run a module | `python -m package.module` |
| Build | `python -m build` |
| Check a release | `python -m twine check dist/*` |
| Import by name | `importlib.import_module("pkg.mod")` |
| Import time | `python -X importtime script.py` |

### Common mistakes

1. Naming a file after a standard-library module (`random.py`). Rename it.
2. Using bare `pip` and installing into the wrong interpreter. Use `python -m pip`.
3. Installing into the system Python. Use a virtual environment.
4. Committing `.venv`. Add it to `.gitignore`.
5. Star imports. Import names explicitly.
6. Running a package file as a script and getting "attempted relative import with no known parent package". Run `python -m package.module`.
7. Circular imports. Extract shared code or import lazily.
8. Missing `__init__.py` by accident. Add it, or knowingly use a namespace package.
9. Heavy work at import time. Move it into functions.
10. Editing `sys.path` in code. Install the project (`pip install -e .`).
11. Unpinned application dependencies. Commit a lock file.
12. Using `--extra-index-url` with private packages (dependency confusion). Use one trusted index.
13. Forgetting `py.typed` and `requires-python`.
14. Publishing secrets or large files. Inspect the archive first.

### Further reading

- [Modules (tutorial)](https://docs.python.org/3/tutorial/modules.html)
- [The import system](https://docs.python.org/3/reference/import.html)
- [importlib](https://docs.python.org/3/library/importlib.html)
- [venv](https://docs.python.org/3/library/venv.html)
- [argparse](https://docs.python.org/3/library/argparse.html)
- [Python Packaging User Guide](https://packaging.python.org/)

### Related sections

01-basics, 06-error-handling-and-files, 11-testing-and-debugging, 12-standard-library
