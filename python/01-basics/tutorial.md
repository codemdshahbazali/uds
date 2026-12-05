# 01 - Python Basics: Complete Tutorial

> [!NOTE]
> **Audience.** You may never have written a line of code. Every term is defined the first time it appears, and each idea grows from a small example to a realistic one. If you already program in another language, read the pitfalls and interview notes first, then fill the gaps.
>
> **Goal.** After this tutorial you can set up Python on Windows, macOS or Linux, write and debug small programs, explain every concept behind the interview questions in [README.md](README.md), and solve its four programming problems.
>
> **Prerequisites.** A computer on which you may install software, and a terminal (PowerShell on Windows, Terminal on macOS, any shell on Linux). Nothing else.
>
> **Python version.** The baseline is Python 3.12. Every example is tested on Python 3.12 and Python 3.15. Features that arrived after 3.12 are tagged [3.13+], [3.14+] or [3.15+] in the text, and code that needs them comes with a fallback or a note for older versions.

## How to use this tutorial

This is the first of thirteen tutorials in the `python` folder (see [../README.md](../README.md)). Each section folder has a `README.md` with interview questions and programming problems, and a tutorial like this one that teaches everything needed to answer them.

### How the chapters are built

A chapter title ends with a level tag:

| Tag | Meaning |
| --- | --- |
| (Beginner) | Needs nothing beyond the earlier chapters. |
| (Intermediate) | Combines several earlier ideas; expect to re-read. |
| (Advanced) | Internals and edge cases that interviewers probe. |
| (Production) | Habits for code that other people run and maintain. |

Chapters without a tag are setup, application, practice and reference material. Inside a tagged chapter, every concept (a third-level heading) follows the same six steps:

1. A plain-English explanation with an analogy.
2. A minimal example you can run, followed by its output.
3. A real-world example (AI, data or backend flavored where it fits), followed by its output.
4. Pitfalls, shown as a warning callout, with a runnable demo when the behavior is surprising.
5. A production or performance note, shown as a tip callout, where it applies.
6. An interview note, shown as an important callout, often citing the question codes described below.

### Callouts

| Callout | Used for |
| --- | --- |
| NOTE | Version or operating-system details. |
| TIP | Production advice. |
| WARNING | Pitfalls and surprising behavior. |
| IMPORTANT | Interview notes. |
| CAUTION | Security risks. |

### Running the examples

- Every `python` block is complete. It contains its own imports and never depends on another block. Copy it into a file that ends in `.py` and run it. When a block starts with a comment such as `# hello.py`, save it under that name, because a later command refers to the name.
- The block after an example shows its output. A line that contains only `...` stands for lines that were left out. `...` inside a line stands for text that differs between machines, such as a file path.
- A block that starts with `>>>` shows an interactive session. Type only the text after the prompt.
- Terminal commands appear twice when they differ: PowerShell blocks for Windows, bash blocks for macOS and Linux (bash blocks also work in zsh, the default shell on macOS).
- This tutorial writes `python`. On macOS and Linux, outside a virtual environment, the command is `python3`. Inside an activated virtual environment, `python` works on every system.
- Version tags such as [3.14+] mark features that do not exist on older interpreters. The code for them is shown together with a version that runs on 3.12, or with a note about what to do on older versions.

### Interview codes

The questions and problems in [README.md](README.md) are cited by code: E for Easy, M for Medium, H for Hard and P for programming problem. The number is the position in the README, so M3 is the third Medium question. This table shows where each topic is taught. Chapter [15](#15-interview-qa) answers every README question in interview form, and chapter [14](#14-solving-this-sections-programming-problems) solves the four problems.

| Code | Topic | Chapter |
| --- | --- | --- |
| E1 | Built-in primitive types | [3](#3-numbers-and-the-built-in-types-beginner-to-intermediate) |
| E2 | `is` versus `==` | [2](#2-names-objects-and-dynamic-typing-beginner) |
| E3 | Dynamic versus static typing | [2](#2-names-objects-and-dynamic-typing-beginner) |
| E4 | `/`, `//` and `%` | [3](#3-numbers-and-the-built-in-types-beginner-to-intermediate) |
| E5 | Falsy values | [5](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate) |
| E6 | `break`, `continue` and `pass` | [7](#7-control-flow-and-loops-beginner) |
| E7 | `range(start, stop, step)` | [7](#7-control-flow-and-loops-beginner) |
| M1 | Mutable and immutable types | [6](#6-mutability-references-and-argument-passing-intermediate) |
| M2 | Passing arguments: value or reference | [6](#6-mutability-references-and-argument-passing-intermediate) |
| M3 | `for ... else` and `while ... else` | [7](#7-control-flow-and-loops-beginner) |
| M4 | Short-circuit evaluation of `and` and `or` | [5](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate) |
| M5 | Integer caching (small int interning) | [6](#6-mutability-references-and-argument-passing-intermediate) |
| M6 | The walrus operator `:=` | [5](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate) |
| H1 | Why `0.1 + 0.2 != 0.3`, and safe float comparison | [4](#4-floating-point-numbers-and-big-integers-in-depth-advanced) |
| H2 | `match` and `case` | [9](#9-structural-pattern-matching-intermediate-to-advanced) |
| H3 | Arbitrarily large integers | [4](#4-floating-point-numbers-and-big-integers-in-depth-advanced) |
| P1 to P4 | FizzBuzz, leap year, digit sum, swap | [14](#14-solving-this-sections-programming-problems) |

### Suggested reading paths

- **New to programming.** Read chapters 0 and 1 first, then chapters 2 to 11 in order. Chapters 12 and 13 apply everything to AI-engineering work, and chapters 14 to 16 are practice and revision.
- **Comfortable with another language.** Skim chapter 1, read chapters 4, 6 and 9 closely, and use chapter 15 as a self-test.
- **Preparing for an interview.** Work through chapter 15 and chapter 14, follow every "Go deeper" link where your answer feels thin, and finish with the cheat sheet in chapter 16.

## Table of contents

- [How to use this tutorial](#how-to-use-this-tutorial)
- [0. Setup for this section](#0-setup-for-this-section)
- [1. Running Python: the REPL, scripts and reading tracebacks (Beginner)](#1-running-python-the-repl-scripts-and-reading-tracebacks-beginner)
- [2. Names, objects and dynamic typing (Beginner)](#2-names-objects-and-dynamic-typing-beginner)
- [3. Numbers and the built-in types (Beginner to Intermediate)](#3-numbers-and-the-built-in-types-beginner-to-intermediate)
- [4. Floating-point numbers and big integers in depth (Advanced)](#4-floating-point-numbers-and-big-integers-in-depth-advanced)
- [5. Operators, truthiness and short-circuiting (Beginner to Intermediate)](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate)
- [6. Mutability, references and argument passing (Intermediate)](#6-mutability-references-and-argument-passing-intermediate)
- [7. Control flow and loops (Beginner)](#7-control-flow-and-loops-beginner)
- [8. Sorting basics (Beginner)](#8-sorting-basics-beginner)
- [9. Structural pattern matching (Intermediate to Advanced)](#9-structural-pattern-matching-intermediate-to-advanced)
- [10. Scripts, input and the command line (Beginner to Intermediate)](#10-scripts-input-and-the-command-line-beginner-to-intermediate)
- [11. Production-grade practices (Production)](#11-production-grade-practices-production)
- [12. AI engineer's lens](#12-ai-engineers-lens)
- [13. Capstone project](#13-capstone-project)
- [14. Solving this section's programming problems](#14-solving-this-sections-programming-problems)
- [15. Interview Q&A](#15-interview-qa)
- [16. Cheat sheet, common mistakes and further reading](#16-cheat-sheet-common-mistakes-and-further-reading)

## 0. Setup for this section

This chapter is the only place in the series that covers installation in full. Later tutorials link back here and repeat only a short version. Do it once and you reuse the result for all thirteen tutorials.

By the end you need three things:

1. A Python interpreter, version 3.12 or newer.
2. A virtual environment for your projects (an isolated set of installed packages).
3. An editor that can run and debug Python.

If you already have all three, jump to [Verify your installation](#verify-your-installation) and the [Setup checklist](#setup-checklist).

### What you are installing

**Python** is a programming language: a set of rules for writing instructions. To run those instructions you need an **interpreter**, a program that reads your source code (plain text files that end in `.py`) and carries it out. "Installing Python" means installing the interpreter together with its standard library.

The interpreter almost everyone uses is **CPython**, the reference implementation. It is written in C and distributed by the Python Software Foundation. Other implementations exist (PyPy, MicroPython, GraalPy) and matter later, in tutorial 13. In this tutorial, "Python" means CPython.

The **standard library** is the collection of ready-made modules that ships with the interpreter, such as `math`, `json` and `pathlib`. That is why Python is called a "batteries included" language. Everything else comes from **PyPI**, the Python Package Index, a public repository of third-party **packages**. You install them with a tool called **pip** (covered below).

A version number such as `3.12.4` has three parts: major (3), minor (12) and micro (4). The Python developers publish a new minor version every year in October. A minor version can add features and remove deprecated ones; micro versions only fix bugs. Python 2 is gone (Python 2.7 reached end of life on 2020-01-01), and everything in this tutorial is Python 3.

You type commands in a **terminal**, the window that accepts text commands. The program inside it that reads and runs those commands is the **shell**: PowerShell on Windows, zsh or bash on macOS and Linux.

### Which Python version to install

Every minor version moves through phases and then retires. This table shows the state in December 2026, taken from the Python Developer's Guide. Dates for future events are schedules and can shift slightly.

| Version | Phase | First release | End of life | What it means for you |
| --- | --- | --- | --- | --- |
| 3.15 | bugfix | 2026-10-09 | 2031-10 | The newest stable release. |
| 3.14 | bugfix | 2025-10-07 | 2030-10 | The previous stable release. |
| 3.13 | security | 2024-10-07 | 2029-10 | Receives only security fixes. |
| 3.12 | security | 2023-10-02 | 2028-10 | The baseline of this tutorial. |
| 3.11 | security | 2022-10-24 | 2027-10 | The oldest version that still gets security fixes. |
| 3.10 | end of life | 2021-10-04 | 2026-10-01 | No fixes at all; upgrade. |

The phases mean:

- **bugfix**: bug fixes and security fixes are accepted, and new installers are built roughly every two months.
- **security**: after two years (18 months for versions before 3.13) only security fixes are accepted, and no more binaries (installers) are built. New releases may appear as source code only.
- **end of life**: five years after the first release, support ends. Not even security problems get fixed.

**Which one to pick.** Use 3.12 or newer for this tutorial. If nothing forces your choice, install the newest stable release.

Two practical caveats apply to real projects. First, libraries with compiled code (machine-learning frameworks, for example) often add support for a new Python release some time after it ships, so read the installation page of the libraries you need before you commit to a version. Second, a company's servers may be pinned to an older version. Both are reasons to learn the tools in this chapter that keep several Python versions side by side.

> [!NOTE]
> Some installers offer a **free-threaded build**. Its executable name ends in `t` (for example `python3.15t`). It runs without the global interpreter lock (GIL), the rule that normally lets only one thread execute Python code at a time. It is optional, adds overhead to single-threaded programs, and some third-party packages may switch the GIL back on. You do not need it for this tutorial; tutorial 09 explains it.

### Install on Windows

Windows does not include Python. The CPython team distributes Python for Windows through the **Python install manager** (also called PyManager). It is a small program that gives you the global commands `python`, `py` and `pymanager` and downloads Python versions (called **runtimes**) on request. The official documentation is [Using Python on Windows](https://docs.python.org/3/using/windows.html). Python 3.15 supports Windows 10 and newer; older Windows versions need an older Python release.

#### Get the Python install manager

There are three equivalent routes. The Microsoft Store package and the python.org package are identical.

1. **Microsoft Store.** Open the Store app, search for "Python install manager" and select Install.
2. **python.org.** On the Downloads page, download the Python install manager (an MSIX package, Microsoft's app package format). Double-click it and select Install, or run `Add-AppxPackage` with the path to the file in PowerShell.
3. **winget**, the package manager that ships with supported Windows versions. Run one of these commands in PowerShell:

```powershell
# interactive
winget install 9NQ7512CXL7T -e

# unattended (the form shown in the official documentation)
winget install 9NQ7512CXL7T -e --accept-package-agreements --disable-interactivity
```

Open a new terminal window afterwards so that it sees the new commands. Installing the install manager does not yet install a Python runtime. That happens the first time you run `python` or `py` (the newest stable release is installed automatically if you have none) or when you run `py install`. When you install a runtime for the first time you may be asked to add `%LocalAppData%\Python\bin` to your `PATH`. That is optional if you use `py`; it only adds names such as `python3.15.exe`.

```powershell
python --version
py list
```

#### The commands you get

| Command | What it does |
| --- | --- |
| `python` | Starts the default runtime. If a virtual environment is active, or the script's first line names a version (a shebang line, covered in chapter 1), that runtime is used instead. |
| `py` | Does what `python` does, and also takes options that select a version (`py -3.12`, `py -V:3.12`) and subcommands that manage installs (`py list`, `py install`). Prefer it whenever you juggle several versions. |
| `pymanager` | The unambiguous name of the install manager. Use it in scripts, because `py` may belong to an older launcher (see below). Without arguments it prints help. |
| `pythonw`, `pyw`, `pywmanager` | Windowed variants that do not open a console window, for graphical programs. |
| `python3` | Exists only to catch accidental use of the Unix name. Not meant for regular use. |

#### Install, list and remove Python versions

A runtime is identified by a **tag**: `3.15`, `3.12`, or `3.15t` for the free-threaded build. Runtimes are always installed per user, because the install manager does not support per-machine installs.

```powershell
py list                    # runtimes that are installed
py list --online           # runtimes that you can install
py install 3.15            # install Python 3.15
py install 3.12            # install 3.12 next to it
py install 3.15t           # the free-threaded build of 3.15
py -3.12 --version         # run one specific runtime (same as py -V:3.12 --version)
py -3.12 -m venv .venv     # create a virtual environment with Python 3.12
py install --update        # update every runtime the install manager installed
py uninstall 3.12          # remove a runtime
py help install            # help for one subcommand
```

The `-V:<TAG>` form must come before every other option. For official releases whose tag starts with `3`, the `V:` may be left out, which gives the short form `py -3.12`. To run a free-threaded runtime use `py -V:3.15t`.

> [!TIP]
> To change which runtime `python` and `py` start by default, set the **environment variable** `PYTHON_MANAGER_DEFAULT` to a tag such as `3.12` (an environment variable is a named setting that programs read from the system), or change the `default_tag` setting in `%AppData%\Python\pymanager.json`. `py list` always shows the current default.

#### The older installer and launcher

Older tutorials tell you to download a full installer (`python-3.x.y-amd64.exe`), tick "Add python.exe to PATH" and use a separate program called the Python launcher. Both are **deprecated since Python 3.14** and will not be built for Python 3.16 or later. Prefer the install manager.

If you already have the legacy launcher, its `py` command takes priority over the install manager's `py`. Use `pymanager` to install and uninstall runtimes, or uninstall the old launcher from "Installed apps". An MSI package of the install manager exists for rare cases where an MSIX package cannot be installed, such as Windows Server 2019.

#### Windows troubleshooting

These fixes come from the official troubleshooting table.

| Symptom | What to check |
| --- | --- |
| `python` says "command not found", or opens the Microsoft Store | Did you install the Python install manager? Click Start, open "Manage app execution aliases", and make sure the aliases for "Python (default)" are on. If they already are, switch them off and on again. "Python (default windowed)" and "Python install manager" may need the same refresh. Check that `py` and `pymanager` work. |
| `python` and `py` still fail | Make sure your `PATH` contains `%UserProfile%\AppData\Local\Microsoft\WindowsApps`. Windows adds it by default, after your other user paths. |
| `py` says "can't open file" (for example after `py list`), or warns that a command "is unavailable because this is the legacy py.exe command" | The legacy launcher has priority over the install manager. Click Start, open "Installed apps", search for "Python launcher" and uninstall it. |
| `python` and `py` start different versions | Remove old Python installations (or modify them and disable their `PATH` option), and check that the `python.exe` alias is set to "Python (default)". Also check `PYTHON_MANAGER_DEFAULT`. |
| `pip` says "command not found" | Run `python -m pip` instead (see the pip section). Or activate your virtual environment first, or run `py install --refresh`. |
| A package installed its command, but the terminal cannot find it | Activate your virtual environment, or run `py install --refresh` to refresh the global shortcuts. |

> [!NOTE]
> In PowerShell, `where` is an alias of `Where-Object`, not the program that locates executables. To see which `python` runs, type `where.exe python` or `Get-Command python`. In the old Command Prompt, `where python` works as expected.

### Install on macOS

Python on a Mac behaves much like Python on other Unix systems, with some differences in installation. The official documentation is [Using Python on macOS](https://docs.python.org/3/using/mac.html). Your Mac already has a `python3` command, but it belongs to Apple (see the warning below), so you install your own.

#### Option 1: the installer from python.org

1. Download the macOS installer (a `.pkg` file) for your chosen version from the macOS downloads page on python.org. Current installers are **universal2** builds, which run natively on Apple Silicon and Intel Macs.
2. Double-click the file. Continue through the Read Me, agree to the license, choose Install and enter the password of a macOS user with administrator privileges. The installed Python is available to every user of the Mac.
3. When the summary window appears, open the folder `/Applications/Python 3.15/` (the number matches your version) and double-click **Install Certificates.command**. It opens a Terminal window and installs the SSL root certificates that this Python uses to verify HTTPS servers. The messages "Successfully installed certifi" and "update complete" mean it worked.
4. Open a new Terminal window and check the installation.

```bash
python3 --version
which python3
python3 -c "import urllib.request; print(urllib.request.urlopen('https://www.python.org').status)"
```

The first command prints the version you installed. `which python3` must not print `/usr/bin/python3`, which is Apple's. The last command downloads a web page over HTTPS and prints the status code:

```text
200
```

If you skipped the certificates step, that last command fails with `CERTIFICATE_VERIFY_FAILED`.

The installer puts IDLE (a simple editor) and a Python Launcher in `/Applications/Python 3.15/`, the interpreter and libraries in `/Library/Frameworks/Python.framework`, and symbolic links to the interpreter in `/usr/local/bin`. To uninstall Python, remove those three things.

> [!WARNING]
> Recent versions of macOS include `/usr/bin/python3`. It belongs to Apple's developer tools (Xcode or the Command Line Tools), it is usually older and incomplete, and Apple-provided or third-party software depends on it. Never modify or delete it, and never install packages into it with `sudo pip`. The python.org installer creates a second, independent installation, and its default options make its `python3` come first on your path.

> [!NOTE]
> The python.org installer for 3.15 also installs a free-threaded build by default, as `python3.15t` in `/usr/local/bin`. The Customize button on the Installation Type step lets you leave it out. The free-threaded build has its own `site-packages` and its own pip, so use `python3.15t -m pip install ...` and `python3.15t -m venv ...` with it. Details are in the official page on [free-threaded binaries for macOS](https://docs.python.org/3/using/mac.html#installing-free-threaded-binaries).

#### Option 2: Homebrew

Homebrew is a third-party package manager for macOS. The Python documentation lists it, like MacPorts and Anaconda, as an alternative distribution that the core team does not maintain.

```bash
brew install python
python3 --version
```

Homebrew's Python is typically marked as externally managed, so `pip install` into it directly is refused; the section on PEP 668 below explains why and what to do instead. Versioned formulas such as `python@3.13` exist for side-by-side installs; `brew search python@` lists them. A third option on macOS is uv, described below.

#### macOS troubleshooting

| Symptom | Fix |
| --- | --- |
| `python: command not found` | On macOS the command is `python3`. Inside an activated virtual environment `python` also exists. |
| A dialog offers to install the "command line developer tools" when you type `python3` | You reached Apple's `python3`. Install Python from python.org (or use uv), then open a new Terminal window. |
| `CERTIFICATE_VERIFY_FAILED` when Python opens an HTTPS address | Run `Install Certificates.command` from `/Applications/Python 3.15/`. |
| `python3` still shows an old version after you installed a new one | Open a new Terminal window and run `which -a python3` to list every match in `PATH` order. |

### Install on Linux

The official page is [Using Python on Unix platforms](https://docs.python.org/3/using/unix.html). Python comes preinstalled on most Linux distributions and is available as a package on all others. The distribution's own tools depend on that interpreter, so treat it as part of the operating system: do not remove it and do not install packages into it with `sudo pip`.

On Unix, the Python 3 interpreter is installed under the name `python3`, not `python`. Start by checking what you have:

```bash
python3 --version
python3 -m pip --version
```

If a command fails, or the version is below 3.12, use the matching package commands below or one of the options for newer versions.

```bash
# Debian, Ubuntu, Linux Mint
sudo apt update
sudo apt install python3 python3-venv python3-pip

# Fedora, RHEL, CentOS
sudo dnf install python3 python3-pip

# Arch, Manjaro
sudo pacman -S python python-pip

# openSUSE
sudo zypper install python3 python3-pip

# Alpine
sudo apk add python3 py3-pip
```

Package names can differ between releases; search your distribution's package list if one is not found. On Debian and Ubuntu, `venv` support lives in a separate package. Without `python3-venv`, `python3 -m venv` fails with an error that mentions `ensurepip` and asks you to install it. If a tool insists on the command `python`, Debian and Ubuntu offer the package `python-is-python3`; you do not need it inside virtual environments.

#### Newer or several versions

Your distribution decides which Python it ships, and a long-term-support release can be several versions behind. Your options, from least to most effort:

- **uv** (next section) downloads any Python version into your home directory. It needs no administrator rights and keeps versions side by side.
- A **third-party package archive** for your distribution, such as the "deadsnakes" archive for Ubuntu. It is not maintained by the Python core team.
- **pyenv**, which builds versions from source for you (see the table of version managers below).
- **Building from source**, shown next.

On Windows you can also run a real Linux inside Windows with the Windows Subsystem for Linux (WSL); inside it, follow this section.

#### Build from source

Download the source release from the python.org downloads page, then run the usual three steps. The build needs a C compiler, `make` and the development headers of the libraries Python uses (OpenSSL, zlib, SQLite and others); the official list is in [Build requirements](https://docs.python.org/3/using/configure.html#build-requirements). At the end of `make`, Python prints the optional modules it could not build because a header was missing; fix that and rebuild.

```bash
tar -xf Python-3.15.2.tgz
cd Python-3.15.2
./configure --enable-optimizations
make -j"$(nproc)"
sudo make altinstall
python3.15 --version
```

Replace `3.15.2` with the version you downloaded. `--enable-optimizations` turns on profile-guided optimization, which makes the build slower and the interpreter faster.

> [!WARNING]
> Use `make altinstall`, never `make install`. According to the official documentation, `make install` can overwrite or masquerade the `python3` binary that your system depends on. `make altinstall` installs only the versioned `python3.15`.

### uv: Python versions, environments and packages in one tool

**uv** is a fast command-line tool from Astral, written in Rust. One program installs Python versions, creates virtual environments, installs packages and runs scripts, and it behaves the same on Windows, macOS and Linux. It is optional here, but it removes most of the version juggling described above.

Install it with the standalone installer for your system, or with a package manager:

```powershell
# Windows: standalone installer
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Windows: winget
winget install --id=astral-sh.uv -e
```

```bash
# macOS and Linux: standalone installer
curl -LsSf https://astral.sh/uv/install.sh | sh

# If curl is missing
wget -qO- https://astral.sh/uv/install.sh | sh

# macOS (Homebrew)
brew install uv

# Any system that already has pipx
pipx install uv
```

> [!CAUTION]
> The standalone installers download a script from the internet and run it at once. Do that only for sources you trust, and read the script first: the uv documentation suggests `curl -LsSf https://astral.sh/uv/install.sh | less` on macOS and Linux, and `powershell -c "irm https://astral.sh/uv/install.ps1 | more"` on Windows. A package manager such as winget or Homebrew is the alternative. The installer may also edit your shell profile so that `uv` is on your `PATH`; set `UV_NO_MODIFY_PATH=1` to prevent that. If you installed with the standalone installer, `uv self update` updates uv later.

Open a new terminal and try the commands that matter for this chapter:

```bash
uv --version
uv python install 3.15          # download and install Python 3.15
uv python install 3.12 3.15     # several versions at once
uv python install 3.15t         # the free-threaded build
uv python list                  # versions that are available or installed
uv python upgrade 3.12          # move 3.12 to its latest patch release
```

uv downloads ready-made Python builds from Astral's python-build-standalone project. By default it installs only the versioned command (`python3.15`); the experimental `--default` option also installs `python` and `python3`. If you already have Python installed, uv finds and uses it. If a command needs a version that is missing, uv downloads it for you; `uv venv` on a machine without Python installs the newest release first. This table shows how uv replaces the separate tools that the rest of this chapter describes:

| Task | With uv | Without uv |
| --- | --- | --- |
| Install a Python version | `uv python install 3.12` | An installer, `py install 3.12`, or your distribution's package |
| Create a virtual environment | `uv venv` | `python -m venv .venv` |
| Install a package into it | `uv pip install requests` | `python -m pip install requests` |
| Run a script | `uv run script.py` | Activate the environment, then `python script.py` |

`uv run` runs a command in the right environment and creates that environment when it is missing. The full project workflow (`uv init`, `uv add`, `uv sync`) belongs to tutorial 07.

### Other version managers: pyenv, pyenv-win and conda

You will meet other tools in documentation and job descriptions. This table gives you enough to recognize them.

| Tool | What it does | Where you meet it |
| --- | --- | --- |
| Python install manager (`py`) | Installs and launches CPython versions on Windows. | Windows default |
| uv | Python versions, virtual environments, packages and projects in one tool. | New projects on every system |
| pyenv | Builds each requested CPython version from source on macOS and Linux and switches between versions with small wrapper programs ("shims") on your `PATH`. | Older projects and CI scripts (CI is continuous integration, the automated builds that test your code) |
| pyenv-win | A community port of the pyenv idea for Windows. | Windows teams that already use pyenv |
| conda | A package and environment manager (Miniconda, Anaconda, conda-forge) that also installs non-Python libraries. | Data-science stacks |
| Homebrew, apt, dnf | System package managers that ship one or a few Python versions. | System tools |

Pick one tool to manage Python versions and stay with it. Mixing several is the most common reason for the question "which Python is this?". Tutorial 07 compares these tools in more detail.

### Verify your installation

Open a new terminal and run these commands. The first prints the version, the second runs one line of Python (the `-c` option is explained in chapter 1), and the others show which executable your terminal found.

```powershell
python --version
python -c "import sys; print(sys.version)"
where.exe python
Get-Command python
py list
```

```bash
python3 --version
python3 -c "import sys; print(sys.version)"
which python3
type -a python3
```

The version line looks like this; your numbers will differ, but the first two must be 3.12 or higher:

```text
Python 3.15.2
```

`python -VV` prints the long version string, which also says whether the build is free-threaded. Now check from inside Python. This block is also the idiom used in code to test the interpreter version:

```python
import platform
import sys

print(sys.version_info >= (3, 12))
print(sys.version_info.major)
print(platform.python_implementation())
```

```output
True
3
CPython
```

`sys.version_info` is a record of the version numbers. Comparing it with a **tuple**, a fixed group of values such as `(3, 12)`, works element by element, so `True` means "3.12 or newer". If the first line prints `False`, the interpreter is older than this tutorial needs.

### PATH: how the terminal finds Python

When you type `python`, the shell does not search your whole disk. It walks through the **`PATH`**: an ordered list of directories (separated by `;` on Windows and `:` on macOS and Linux) and runs the first file with that name it finds. Think of several bookshelves checked in a fixed order: the first copy of the book wins.

Three consequences matter in practice. Installing a new Python does not change which one runs unless its directory comes earlier in the list. Uninstalling one can suddenly reveal another that was hiding behind it. And the commands `where.exe python` (Windows) and `which -a python3` (macOS, Linux) list every candidate, which is the first step for any "wrong Python" problem.

```powershell
$env:Path -split ';'
where.exe python
```

```bash
echo "$PATH" | tr ':' '\n'
which -a python3
```

The standard library function `shutil.which` performs the same lookup. This demo creates two folders that each contain a program called `mytool`, then searches them in two different orders:

```python
import os
import shutil
import tempfile
from pathlib import Path

name = "mytool.exe" if os.name == "nt" else "mytool"

with tempfile.TemporaryDirectory() as tmp:
    first = Path(tmp) / "first"
    second = Path(tmp) / "second"
    for folder in (first, second):
        folder.mkdir()
        tool = folder / name
        tool.write_text("placeholder", encoding="utf-8")
        tool.chmod(0o755)

    search_a = os.pathsep.join([str(first), str(second)])
    search_b = os.pathsep.join([str(second), str(first)])
    print(Path(shutil.which("mytool", path=search_a)).parent.name)
    print(Path(shutil.which("mytool", path=search_b)).parent.name)
    print(shutil.which("mytool", path=str(Path(tmp) / "empty")))
```

```output
first
second
None
```

The first folder in the search list wins, reversing the list changes the winner, and a list without the program returns `None`. Typing `python` follows exactly this rule, which is why the order of `PATH` decides what runs.

Installers and version managers normally edit `PATH` for you. To change it by hand on Windows, click Start and search for "Edit environment variables for your account". On macOS and Linux, edit the startup file of your shell (for example `~/.zshrc` for zsh).

### python, python3 or py?

The right command depends on the system and on whether a virtual environment is active.

| Situation | Command |
| --- | --- |
| Windows, no virtual environment | `python` for the default runtime, `py` when you need a version (`py -3.12`). |
| macOS or Linux, outside a virtual environment | `python3`, or a versioned name such as `python3.12`. |
| Any system, inside an activated virtual environment | `python` (and `python3` on macOS and Linux). Both start the environment's interpreter. |
| Without activating the environment | The full path: `.venv\Scripts\python.exe` on Windows, `.venv/bin/python` elsewhere. |

This tutorial writes `python`. On macOS and Linux, outside a virtual environment, read it as `python3`.

### Virtual environments: a quick start

Imagine one shared toolbox for every project on your computer. Project A needs version 1 of a library, project B needs version 2, and one of them breaks as soon as you install the other's tools. A **virtual environment** gives each project its own toolbox. It is a folder that holds a link to (or copy of) an interpreter plus its own `site-packages` directory, the place where installed packages live. While the environment is **active**, the commands `python` and `pip` mean the ones inside that folder.

Create one per project, name it `.venv`, and keep it inside the project folder. Create it once, activate it every time you open a new terminal for that project. Tutorial 07 covers environments in depth; this section is the short version that you need from now on.

```powershell
cd path\to\your\project
python -m venv .venv
.venv\Scripts\Activate.ps1
```

```bash
cd path/to/your/project
python3 -m venv .venv
source .venv/bin/activate
```

After activation your prompt starts with `(.venv)`. Leave the environment with the command `deactivate`. The activation command depends on your shell:

| Shell | Activation command |
| --- | --- |
| PowerShell (Windows) | `.venv\Scripts\Activate.ps1` |
| Command Prompt (`cmd.exe`) | `.venv\Scripts\activate.bat` |
| bash or zsh (macOS, Linux) | `source .venv/bin/activate` |
| fish | `source .venv/bin/activate.fish` |
| csh or tcsh | `source .venv/bin/activate.csh` |
| PowerShell on macOS or Linux | `.venv/bin/Activate.ps1` |

If PowerShell says that running scripts is disabled on this system, allow locally created scripts for your user account once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

`RemoteSigned` lets scripts you wrote or created on your own computer run, and demands a digital signature for scripts downloaded from the internet. It is the command given in the official `venv` documentation.

You do not have to activate an environment. Running its interpreter by full path (`.venv\Scripts\python.exe script.py` or `.venv/bin/python script.py`) works the same way, and programs installed into the environment find their interpreter by themselves.

A virtual environment is disposable and not movable: its programs contain absolute paths. If you move the project, delete `.venv` and create a new one from your list of requirements.

The next demo creates an environment in a temporary folder and asks its interpreter whether it runs inside a virtual environment. The standard test is `sys.prefix != sys.base_prefix`: `sys.prefix` points at the environment and `sys.base_prefix` at the Python it was created from.

```python
import subprocess
import sys
import tempfile
import venv
from pathlib import Path

CHECK = "import sys; print(sys.prefix != sys.base_prefix)"

with tempfile.TemporaryDirectory() as tmp:
    env_dir = Path(tmp) / "demo-env"
    venv.create(env_dir, with_pip=False)
    bin_dir, exe = ("Scripts", "python.exe") if sys.platform == "win32" else ("bin", "python")
    env_python = env_dir / bin_dir / exe
    result = subprocess.run([str(env_python), "-c", CHECK], capture_output=True, text=True, check=True)
    print("inside the new environment:", result.stdout.strip())
    cfg = (env_dir / "pyvenv.cfg").read_text(encoding="utf-8")
    print("pyvenv.cfg has a home entry:", "home" in cfg)
```

```output
inside the new environment: True
pyvenv.cfg has a home entry: True
```

`venv.create` is the Python form of `python -m venv`. Here it skips installing pip (`with_pip=False`) to stay fast; real projects keep pip. The file `pyvenv.cfg` records which Python the environment was built from in its `home` entry.

> [!TIP]
> Name the folder `.venv`: editors, `uv` and many other tools look for exactly that name. Keep it out of Git, the version-control tool, by listing `.venv/` in `.gitignore` (since Python 3.13 the `venv` module also writes a `.gitignore` inside the environment). Write down your dependencies in a requirements file so that anyone, including you next month, can rebuild the environment.

> [!IMPORTANT]
> Interview question: "What is a virtual environment and why use one?" Answer: an isolated directory with its own interpreter link and installed packages, so that each project has its own dependency versions. It isolates Python packages only. It is not a container and does not isolate the operating system or other resources.

### pip basics

**pip** is the package installer. It downloads packages from PyPI and installs them into the active environment. These commands are identical in PowerShell and bash when a virtual environment is active:

```bash
python -m pip install requests                  # the latest version
python -m pip install "requests>=2,<3"          # a version range: always quote it
python -m pip install -r requirements.txt       # everything listed in a file
python -m pip list                              # installed packages
python -m pip show requests                     # details of one package
python -m pip freeze > requirements.txt         # exact versions, one per line
python -m pip uninstall requests
python -m pip install --upgrade pip             # upgrade pip itself
```

Quote version ranges, because `>` and `<` mean redirection to the shell. Write `python -m pip` instead of plain `pip`. A bare `pip` is found through `PATH` and can belong to a different Python than the `python` you intend, while `python -m pip` runs pip as a module of exactly that interpreter. The Windows documentation recommends it for the same reason.

> [!CAUTION]
> Installing a package means trusting its authors: a source package can run code while it installs, and every package runs code when you import it. Look-alike package names exist, so check the exact spelling, prefer well-known projects, and never install from a link you cannot verify.

> [!TIP]
> Pin the versions you tested (a requirements file or a lock file) and install the same set everywhere: on your laptop, in CI and in production. Tutorial 07 covers lock files, hashes and the build tools behind them.

> [!IMPORTANT]
> Interview question: "What is the difference between `pip` and `python -m pip`?" Answer: `pip` is whichever executable `PATH` finds first, while `python -m pip` guarantees that the pip of that exact interpreter runs and installs into that interpreter's environment.

### The externally-managed-environment error (PEP 668)

On many Linux distributions and on Homebrew, `pip install` into the system Python is refused:

```text
error: externally-managed-environment
```

The message continues with advice that depends on the system. This is deliberate. PEP 668 lets a distributor mark its Python with a file called `EXTERNALLY-MANAGED`; pip then refuses to change packages outside a virtual environment, because the system's own package manager (apt, dnf, brew) owns those files, and mixing two owners can break the operating system's tools. Fix it in this order of preference:

1. **A virtual environment** for your own projects. This is the right answer almost every time.
2. **pipx** for command-line applications you only want to use. It creates one private virtual environment per application.
3. **uv**, which creates environments and installs into them without touching the system Python.
4. **The distribution's package** for system-wide tools: for example `sudo apt install python3-requests`.

Tutorial 07 covers these workflows in depth.

```bash
# 1. a virtual environment
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests

# 2. an application with its own private environment
pipx install ruff

# 3. uv: an environment plus fast installs
uv venv
uv pip install requests

# 4. a system package (Debian, Ubuntu)
sudo apt install python3-requests
```

> [!WARNING]
> The option `--break-system-packages` overrides the protection. It exists for rare cases, such as a throwaway container, and it can leave your operating system's tools broken. Do not use it on a machine you care about, and never combine it with `sudo`.

### Editors and IDEs

You can write Python in any text editor. A code editor or **IDE** (integrated development environment) adds what you need every day: syntax coloring, autocompletion, underlined mistakes before you run anything, a debugger and a built-in terminal.

#### Visual Studio Code

Visual Studio Code (VS Code) is a free editor from Microsoft and a common choice for Python.

1. Install VS Code from its website.
2. Open the Extensions view (`Ctrl+Shift+X`, or `Cmd+Shift+X` on macOS) and install the **Python** extension from Microsoft. It normally brings two companions: **Pylance**, a language server that provides completion, type checking and "go to definition", and the **Python Debugger** extension.
3. Open your project folder with File, Open Folder, then open the built-in terminal with Terminal, New Terminal. Create the `.venv` there, as shown earlier.
4. Select the interpreter: open the Command Palette (`Ctrl+Shift+P`, or `Cmd+Shift+P` on macOS), run **Python: Select Interpreter** and pick the one inside `.venv`. The status bar shows the choice.
5. Run a file with the Run Python File button (a triangle at the top right of the editor) or by typing the command in the terminal.
6. Debug by clicking left of a line number to set a breakpoint (a red dot), then press `F5` and choose Python File. The program stops at the breakpoint. The Variables panel shows current values; `F10` steps over a line, `F11` steps into a function, `Shift+F11` steps out, and `F5` continues.

Most cases of "it works in the terminal but not in the editor" (or the reverse) are two different interpreters. Make the editor use the same one as the terminal.

#### PyCharm

PyCharm is a full Python IDE from JetBrains with free and paid tiers. It creates and manages a virtual environment when you create a project, and it has strong refactoring and debugging tools. It is heavier than VS Code. Choose whichever you will use every day; the code in this tutorial runs the same in both.

#### IDLE

IDLE is a basic editor and interactive shell that comes with the standard distribution of Python. On some Linux distributions it is a separate package (`idle` on Debian and Ubuntu, `python3-idle` on Fedora, openSUSE and Alpine).

#### Jupyter notebooks and Google Colab

A **notebook** is a document made of **cells**: code cells that you run one at a time, and text cells. The output of each code cell (numbers, tables, charts) appears under it and is saved in the file, which ends in `.ipynb`. Behind the notebook runs a **kernel**, a Python process that keeps your variables alive between cells.

**Jupyter** is the open-source software that provides notebooks, and **JupyterLab** is its browser interface; VS Code can open notebooks as well. **Google Colab** is a hosted notebook service from Google: you open a notebook in the browser and its code runs on a machine owned by Google, so nothing is installed on your computer. Colab can offer GPUs and TPUs within usage limits. That machine is temporary: files stored on it can disappear when the session ends, so save results somewhere permanent.

```bash
python -m pip install jupyterlab
jupyter lab
```

Inside a notebook, install packages with the magic command `%pip install package-name`, which targets the kernel's own environment (a plain `!pip` may reach a different Python).

| | Notebook | Script or module |
| --- | --- | --- |
| Best for | Exploring data and prompts, plots, teaching, sharing results | Reusable code, services, scheduled jobs, tests |
| Execution | Cells can run in any order | Runs top to bottom every time |
| Version control | Noisy diffs (the file stores outputs) | Clean diffs |
| Production | Rarely deployed as it is | The normal form |

AI engineers use notebooks to explore data, inspect model outputs and prototype, and then move proven code into `.py` modules with tests. That is the style this tutorial teaches.

> [!WARNING]
> Because cells can run in any order, a notebook can show results that a clean top-to-bottom run would not reproduce. Before you share a notebook, restart the kernel and run all cells.

### Documentation, help() and dir()

The official documentation at `docs.python.org` is the final authority and is well written. The address `docs.python.org/3/` shows the newest stable release, and the pages for older versions live under addresses such as `docs.python.org/3.12/`. Start with these:

- [The Python Tutorial](https://docs.python.org/3/tutorial/index.html) walks through the language.
- [The Python Standard Library](https://docs.python.org/3/library/index.html) documents every module and built-in function.
- [The Python Language Reference](https://docs.python.org/3/reference/index.html) defines the syntax and the object model precisely.
- [What's New in Python](https://docs.python.org/3/whatsnew/index.html) lists the changes of every release.
- [The Glossary](https://docs.python.org/3/glossary.html) defines terms such as iterable and decorator.

Python also documents itself. `help(obj)` prints the manual of an object, and `dir(obj)` lists the names it offers. Chapter 1 shows both in action in [Exploring objects with print(), type(), dir() and help()](#exploring-objects-with-print-type-dir-and-help).

### When something does not work

| Symptom | Likely cause and fix |
| --- | --- |
| `python` is "not recognized" or "command not found" | Windows: see the Windows troubleshooting table. macOS and Linux: the command is `python3`. |
| The version printed is not the one you installed | Another Python comes first in `PATH`, or a virtual environment is active. Run `where.exe python` or `which -a python3`. |
| `ModuleNotFoundError: No module named 'requests'` right after `pip install requests` | The package went into a different interpreter than the one running your code. Install with `python -m pip`, and make your editor use the same interpreter. |
| `error: externally-managed-environment` | Your system Python is managed by the operating system. Use a virtual environment (see the PEP 668 section). |
| PowerShell says running scripts is disabled | Run the `Set-ExecutionPolicy` command from the virtual-environment section. |
| `python3 -m venv` fails and mentions `ensurepip` (Debian, Ubuntu) | Install the package: `sudo apt install python3-venv`. |
| `No module named pip` | Debian and Ubuntu: `sudo apt install python3-pip`. Elsewhere try `python -m ensurepip --upgrade`. |
| `CERTIFICATE_VERIFY_FAILED` | macOS: run `Install Certificates.command`. On a company network that inspects HTTPS traffic, Python may need the company's root certificate; ask your IT team. |
| `Permission denied` while installing packages | You are writing into a system location. Use a virtual environment instead of `sudo`. |
| Works in the terminal but not in the editor | The editor uses another interpreter. Run Python: Select Interpreter. |

### Setup checklist

- `python --version` (Windows) or `python3 --version` (macOS and Linux) prints 3.12 or newer.
- `where.exe python` or `which python3` points at the interpreter you expect.
- A project folder contains a `.venv` that you created and activated; the prompt starts with `(.venv)`.
- `python -m pip --version` prints a path inside `.venv`.
- Your editor uses the interpreter inside `.venv`.

Chapter 1 starts with the interactive interpreter.

## 1. Running Python: the REPL, scripts and reading tracebacks (Beginner)

Python code can reach the interpreter in several ways. This chapter shows each of them, then teaches the most valuable debugging skill you will ever learn: reading a traceback.

| Way to run Python | Command | Use it for |
| --- | --- | --- |
| Interactive interpreter (REPL) | `python` | Trying ideas, quick calculations, reading documentation |
| Script | `python script.py` | Programs you keep and run again |
| One-liner | `python -c "code"` | Tiny checks in a terminal or in a shell script |
| Module | `python -m module` | Tools shipped as modules: `venv`, `pip`, `json.tool`, `http.server` |
| Script, then REPL | `python -i script.py` | Running a script and keeping its variables to inspect |
| Notebook | Jupyter, Colab | Exploration (see chapter 0) |

### The interactive interpreter (REPL)

Type `python` (Windows) or `python3` (macOS and Linux) with no file name, and Python starts an **interactive interpreter**, also called the **REPL**: Read, Evaluate, Print, Loop. It reads what you type, evaluates it, prints the result and waits for the next line. Think of a calculator that remembers: a value you store stays available until you leave.

The prompt `>>>` means "ready for input". When a statement needs more lines, for example a block that ends with a colon, Python shows `...`, the **continuation prompt**; a blank line ends the block. The value of the last expression is stored in the variable `_`. Leave with `exit()` or `quit()`, or type the end-of-file key: `Ctrl+Z` then Enter on Windows, `Ctrl+D` on macOS and Linux.

[3.13+] Python ships a new REPL with multiline editing (the arrow keys bring back a whole block, and the history is kept), colored prompts and tracebacks, `F1` for interactive help, `F2` for history browsing that skips output and prompts, `F3` for a paste mode, and the commands `exit`, `quit` and `help` without parentheses. Set the environment variable `PYTHON_BASIC_REPL` to get the old REPL back, and `NO_COLOR` to switch the colors off. The official page is [A better interactive interpreter](https://docs.python.org/3/whatsnew/3.13.html#a-better-interactive-interpreter).

A minimal session: arithmetic, a stored value, and the `_` variable.

```pycon
>>> 2 + 3
5
>>> name = "Ada"
>>> "Hello, " + name
'Hello, Ada'
>>> _
'Hello, Ada'
```

A realistic use is back-of-the-envelope arithmetic. How many documents of 1,500 tokens (a **token** is the unit of text a language model reads) fit into a 128,000-token context window if 4,000 tokens are reserved for the answer? The operator `//` divides and rounds down, so the answer is a whole number:

```pycon
>>> context_window = 128_000
>>> reserved_for_answer = 4_000
>>> doc_tokens = 1_500
>>> (context_window - reserved_for_answer) // doc_tokens
82
>>> for i in range(3):
...     print(i)
...
0
1
2
>>> 1 / 0
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

The `for` loop shows the continuation prompt: the indented line belongs to the loop, and the empty line at the end finishes it. The last example shows that an error in the REPL does not end the session. Python prints a traceback (explained later in this chapter) and gives you a fresh prompt.

> [!WARNING]
> The REPL prints the value of every expression you type, but a script does not. `price * 3` on a line of its own is evaluated in a script and then forgotten; to see a value you must call `print`. Also, everything you stored disappears when you exit the REPL. And on Python 3.12, typing `exit` without parentheses prints a reminder instead of leaving.

```python
price = 4
price * 3
print("script finished")
```

```output
script finished
```

> [!TIP]
> Use the REPL for one-line experiments and for reading documentation, and keep anything you want to reuse in a file. To run a script and then keep its variables for inspection, start it with `python -i script.py`. Richer interactive shells exist (IPython, and the notebooks from chapter 0), but the plain REPL is always there, even on a remote server that you reach over SSH (a secure remote terminal login).

> [!IMPORTANT]
> Interview question: "What is the REPL?" Answer: the Read-Eval-Print Loop, an interactive session that evaluates one statement at a time and echoes expression results. It is the quickest way to check how a built-in behaves.

### Running a script file

A **script** is a text file that contains Python statements. `python hello.py` starts the interpreter, which reads the file from the top, carries out each statement in order and exits. The REPL is a conversation; a script is a recipe card: the same steps in the same order, every run.

Behind the scenes Python first **compiles** your source into **bytecode**, a compact list of low-level instructions, and then a virtual machine executes it. For modules you import, Python caches the bytecode in a `__pycache__` folder so that the next import starts faster. The script you run directly is compiled again every time. Tutorial 13 goes deeper.

The smallest script:

<!-- file: hello.py -->
```python
# hello.py
print("Hello, Python!")
```

Save it, open a terminal in the folder that contains it and run it:

```bash
python hello.py
```

<!-- run: python hello.py -->
```output
Hello, Python!
```

A realistic script computes something from data. A **list** (values in square brackets) keeps several values in order, and the built-in functions `sum`, `len` and `max` work on it:

```python
# latency_report.py
latencies_ms = [120, 95, 210, 88, 143]

average = sum(latencies_ms) / len(latencies_ms)
slowest = max(latencies_ms)

print("requests:", len(latencies_ms))
print("average ms:", average)
print("slowest ms:", slowest)
```

```output
requests: 5
average ms: 131.2
slowest ms: 210
```

> [!WARNING]
> Two mistakes cost beginners hours. First, the file name you give must exist relative to the folder your terminal is in. Otherwise Python exits with status 2 and a "No such file or directory" message. Second, never name your script after a module you import. A script called `random.py` or `json.py` shadows the standard library module, because Python looks in the script's folder first; Python 3.13 and newer even add a hint that says "consider renaming" to the error. Tutorial 07 covers import shadowing in depth.

```python
import subprocess
import sys

result = subprocess.run([sys.executable, "missing.py"], capture_output=True, text=True)
print("exit code:", result.returncode)
print("No such file or directory" in result.stderr)
```

```output
exit code: 2
True
```

> [!TIP]
> A scheduler or a CI job starts your script from a different folder than your terminal does, so relative file paths silently point somewhere else. In scripts that read files next to themselves, build the path from `Path(__file__).parent` instead of assuming the current folder. Chapters 10 and 12 show the pattern.

> [!IMPORTANT]
> Interview question: "What happens when you run `python script.py`?" Answer: Python compiles the source to bytecode, then its virtual machine executes the bytecode, and the file runs as the module named `__main__`. That is also the answer to "is Python compiled or interpreted?": both. It compiles to bytecode and then interprets that bytecode.

### Running code with -c, -m and -i

Three options change where Python gets its code. **`-c`** runs the text you give it. **`-m`** (module) looks for a module by its importable name and runs it as a script, as if you had typed its file path. **`-i`** (inspect) keeps the REPL open after a script finishes. Think of `-c` as a sticky note you hand to Python, `-m` as asking for a tool by its name from the toolbox, and `-i` as staying behind to ask questions.

<!-- run: python -c "print(2 ** 10)" -->
```output
1024
```

The `-m` form is how the standard library ships command-line tools. This one prints a calendar for February 2000:

<!-- run: python -m calendar 2000 2 -->
```output
   February 2000
Mo Tu We Th Fr Sa Su
    1  2  3  4  5  6
 7  8  9 10 11 12 13
14 15 16 17 18 19 20
21 22 23 24 25 26 27
28 29
```

Why prefer `-m`? It finds the tool through the same interpreter that runs it, so `python -m pip` is guaranteed to be the pip of that Python. It also works for tools that live inside packages. For a script, Python puts the script's folder first on its module search path; for `-c` and `-m` it puts the current folder first.

A realistic use is checking and pretty-printing JSON, a text format for structured data that language-model APIs (services that programs call over a network) use for messages and tool calls. Save this as `call.json`:

<!-- file: call.json -->
```json
{"name": "get_weather", "arguments": {"city": "Paris", "unit": "celsius"}}
```

Then run the `json.tool` module on it:

```bash
python -m json.tool call.json
```

<!-- run: python -m json.tool call.json -->
```output
{
    "name": "get_weather",
    "arguments": {
        "city": "Paris",
        "unit": "celsius"
    }
}
```

[3.14+] `python -m json call.json` does the same and is the preferred spelling.

The `-i` option is useful when a script computes something and you want to poke at the result. Python runs the whole script first and then leaves you at a `>>>` prompt in which the script's variables still exist:

```bash
python -i latency_report.py
```

Here `latencies_ms`, `average` and `slowest` can be inspected after the report is printed. Other tools you will use through `-m`:

| Command | What it does |
| --- | --- |
| `python -m pip install package` | Installs a package with this interpreter's pip |
| `python -m venv .venv` | Creates a virtual environment |
| `python -m http.server 8000` | Serves the current folder over HTTP (port 8000 is the default) |
| `python -m timeit "sum(range(100))"` | Times a small snippet |
| `python -m unittest` or `python -m pytest` | Runs tests |
| `python -m this` | Prints the Zen of Python |

> [!CAUTION]
> `python -m http.server` serves every file in the current folder to anyone who can reach your machine on that port, because it listens on all network interfaces by default. The official documentation says it is not recommended for production. Use it for quick local tests only, and restrict it to your own machine with `python -m http.server --bind 127.0.0.1`.

> [!WARNING]
> `-m` takes a module name, not a file name: `python -m hello` is right and `python -m hello.py` is wrong. Python even tells you so. Quoting also bites with `-c`: in PowerShell and `cmd.exe` wrap the code in double quotes and use single quotes inside (`python -c "print('hi')"`).

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "hello.py").write_text('print("hi")\n', encoding="utf-8")
    run = subprocess.run([sys.executable, "-m", "hello.py"], cwd=tmp, capture_output=True, text=True)
    print("exit code:", run.returncode)
    print("Try using 'hello' instead of 'hello.py'" in run.stderr)
```

```output
exit code: 1
True
```

> [!TIP]
> Run installed tools as `python -m tool` (`python -m pytest`, `python -m ruff`, `python -m mypy`). The tool then always matches the interpreter and the virtual environment you are in, and it does not depend on what `PATH` happens to contain.

> [!IMPORTANT]
> Interview question: "What does `python -m` do and how does it differ from running a file?" Answer: it locates a module through the import system and runs it as `__main__`, so the module's package context and the current folder are on the search path; running a file puts the file's own folder on the path instead.

### Passing arguments to a script

Words you type after the script name are **command-line arguments**. Python collects them in `sys.argv`, a list of strings. `sys` is a module of the standard library, a file of ready-made tools that you make available with `import`. Element 0 of `sys.argv` is the script name as you typed it; the arguments follow in order. Think of the arguments as the order slip you hand to a kitchen: the recipe stays the same and the slip changes what gets cooked.

<!-- file: show_args.py -->
```python
# show_args.py
import sys

print(sys.argv)
```

```bash
python show_args.py Ada 3
python show_args.py "two words" 3
```

<!-- run: python show_args.py Ada 3 -->
```output
['show_args.py', 'Ada', '3']
```

<!-- run: python show_args.py "two words" 3 -->
```output
['show_args.py', 'two words', '3']
```

The shell splits the line at spaces, so quote an argument that contains spaces. For `-c` the first element is `-c`, for `-m` it is the full path of the module, and in the REPL it is an empty string.

A realistic script reads settings from its arguments and falls back to defaults. The `if` statements check how many arguments were given before reading them (`len(sys.argv)` counts the script name too), and `float()` converts text to a number:

<!-- file: run_eval.py -->
```python
# run_eval.py
import sys

model = "tiny-model"
temperature = 0.0

if len(sys.argv) > 1:
    model = sys.argv[1]
if len(sys.argv) > 2:
    temperature = float(sys.argv[2])

print(f"model={model} temperature={temperature}")
```

```bash
python run_eval.py
python run_eval.py big-model 0.7
```

<!-- run: python run_eval.py -->
```output
model=tiny-model temperature=0.0
```

<!-- run: python run_eval.py big-model 0.7 -->
```output
model=big-model temperature=0.7
```

The `f"..."` in the last line is an f-string: Python replaces each `{name}` with the value of that variable (chapter 10 explains them).

> [!WARNING]
> Every argument is a string, even when it looks like a number. Adding `1` to `"0.7"` does not do arithmetic, and reading `sys.argv[2]` when only one argument was given raises `IndexError`. This block simulates the arguments by assigning to `sys.argv`, a handy trick in tests:

```python
import sys

sys.argv = ["run_eval.py", "big-model", "0.7"]
print(type(sys.argv[2]).__name__)
print(sys.argv[2] + "1")
print(float(sys.argv[2]) + 1)
```

```output
str
0.71
1.7
```

> [!TIP]
> Use `sys.argv` for throwaway scripts only. For a real tool, the standard library module `argparse` gives you named options, type conversion, default values, automatic `--help` text and clear error messages. Chapter 10 introduces it and tutorial 12 covers it in full.

> [!IMPORTANT]
> Interview question: "What is `sys.argv[0]`?" Answer: the script name as given on the command line (the module's full path with `-m`, `-c` with `-c`, and an empty string in the REPL). The real arguments start at index 1, and all of them are strings.

### Shebang lines and executable scripts

On Linux and macOS, a **shebang** is a first line that starts with `#!` and names the program that should run the file. It acts like a note on the cover of a document: "open this with program X". Together with the permission to execute (`chmod +x`), it lets you start a script by name. The portable choice is `#!/usr/bin/env python3`: the `env` program searches `PATH` for `python3`, so it works wherever Python is installed. Hard-coding `/usr/bin/python3` fails on systems that keep Python elsewhere. To Python itself, the shebang is only a comment, because it begins with `#`.

```python
#!/usr/bin/env python3
print("The shebang line is just a comment to Python")
```

```output
The shebang line is just a comment to Python
```

On Windows the shebang is not used when you type a script name, but the Python install manager reads it when you start a script with `python` or `py`: `#!/usr/bin/env python3` selects the default runtime, and a line such as `#!/usr/bin/python3.12` selects that version. A small command-line tool shows the idea. For English text, about four characters per token is a crude rule of thumb; real tokenizers (chapter 12) differ:

<!-- file: tokcount.py -->
```python
#!/usr/bin/env python3
"""Print a rough token estimate for the text given as arguments."""
import sys

text = " ".join(sys.argv[1:])
print(len(text) // 4)
```

`sys.argv[1:]` is a **slice**: every element except the first. `" ".join(...)` glues the words together with spaces, and `//` rounds the division down.

```powershell
py tokcount.py hello world from python
```

```bash
chmod +x tokcount.py
./tokcount.py hello world from python
```

<!-- run: python tokcount.py hello world from python -->
```output
5
```

> [!WARNING]
> Two failures are common. Without `chmod +x`, the shell answers "Permission denied". And if an editor saves the file with Windows line endings (CRLF), a Linux or macOS system reads the interpreter name as `python3` followed by an invisible carriage return and fails with an error that looks like this:

```text
env: 'python3\r': No such file or directory
```

The exact wording differs between systems. Fix it by saving the file with Unix line endings (LF), which every editor can do, or with the `dos2unix` tool.

> [!TIP]
> For tools you distribute, do not rely on shebang lines. Declare an entry point in the package metadata (tutorial 07) and let the installer generate the right launcher for each operating system.

> [!IMPORTANT]
> Interview question: "How do you make a Python script executable on Linux?" Answer: put `#!/usr/bin/env python3` on the first line and run `chmod +x script.py`. The operating system, not Python, reads that first line.

### Comments and docstrings

A **comment** starts with `#` and runs to the end of the line. Python ignores it completely. A **docstring** is a string literal that is the first statement of a module, function or class. Python keeps it as the documentation of that object, and `help()` and editors display it. A comment is a note in the margin for whoever reads the source; a docstring is the instruction manual printed on the box for whoever uses the code.

The next example uses `def`, which defines a function: a named block of code that you can call (chapter 4 covers functions in full). The text in triple quotes right under `def` is the docstring:

```python
def add(a, b):
    """Return the sum of a and b."""
    return a + b


# The docstring is stored on the function object.
print(add.__doc__)
print(add(2, 3))
```

```output
Return the sum of a and b.
5
```

Real code documents what a function promises, not how it works. `help()` formats the docstring into a manual page:

```python
def estimate_tokens(text):
    """Return a rough token count for English text.

    The rule of thumb is about four characters per token. Real tokenizers
    differ, so use this only for budgeting.
    """
    return len(text) // 4


help(estimate_tokens)
```

```output
Help on function estimate_tokens in module __main__:

estimate_tokens(text)
    Return a rough token count for English text.

    The rule of thumb is about four characters per token. Real tokenizers
    differ, so use this only for budgeting.
```

> [!WARNING]
> A docstring must be the first statement. A string placed later is evaluated and thrown away, and a triple-quoted string used to "comment out" code is not a comment either. Also avoid comments that repeat the code (`# add one` above `i += 1`), and update comments when the code changes, because a stale comment is worse than none.

```python
def total(prices):
    count = len(prices)
    """This string is not a docstring because it is not the first statement."""
    return sum(prices) / count


print(total.__doc__)
```

```output
None
```

> [!NOTE]
> [3.13+] The compiler strips the common leading whitespace from every line of a docstring, which makes `.pyc` files smaller. Code that reads `__doc__` directly sees different text on 3.12 and on 3.13 and newer. The function `inspect.getdoc` returns the same cleaned text on every version, so use it when you process docstrings.

```python
def f():
    """Summary line.

    Details line.
    """


print(repr(f.__doc__))
```

<!-- py: <3.13 -->
```output
'Summary line.\n\n    Details line.\n    '
```

<!-- py: 3.13+ -->
```output
'Summary line.\n\nDetails line.\n'
```

> [!TIP]
> Comment the **why**: the reason for a choice, a trade-off, a link to a specification or a bug report. Let good names and docstrings explain the **what**. Pick one docstring style for the whole project (Google, NumPy and reStructuredText are the common ones) so that editors and documentation tools can read them consistently.

> [!IMPORTANT]
> Interview question: "What is the difference between a comment and a docstring?" Answer: a comment is ignored by Python and is for readers of the source; a docstring is a string kept at runtime in `__doc__` and used by `help()`, editors and documentation tools.

### Indentation and blocks

Many languages mark the beginning and end of a block of code with braces. Python uses **indentation**, the spaces at the start of a line. A line that ends with a colon (`:`) opens a **block**, and the lines of that block are indented one level deeper than the line that owns them. The block ends at the first line that is indented less. Think of an outline or a nested bullet list: the indentation shows what belongs to what. The convention (PEP 8, covered later in this chapter) is four spaces per level, and you must never mix tabs and spaces.

An `if` statement runs its block only when a condition is true, and `else` runs when it is not (chapter 7 covers them in full):

```python
temperature = 0.7

if temperature > 1.0:
    print("too random")
    print("lower the temperature")
else:
    print("temperature is fine")

print("done")
```

```output
temperature is fine
done
```

The last line is not indented, so it is outside the `if` statement and always runs. A realistic example validates a request that a client sends to a language-model API. A **dictionary** (curly brackets) stores values under names called keys, and `request["max_tokens"]` looks one up (chapter 3 covers dictionaries):

```python
request = {"model": "tiny-model", "max_tokens": 256, "stream": False}

if request["max_tokens"] > 4096:
    print("rejected: max_tokens is too large")
elif request["stream"]:
    print("streaming response")
else:
    print("single response")
    print("tokens allowed:", request["max_tokens"])
```

```output
single response
tokens allowed: 256
```

> [!WARNING]
> Wrong indentation causes two kinds of trouble. The loud kind is an error before the program starts. `compile` builds code from text without running it, which makes it a convenient way to show syntax errors safely. Each of these four sources is wrong in a different way:

```python
cases = {
    "missing block": "if True:\nprint('hi')\n",
    "unexpected indent": "x = 1\n    y = 2\n",
    "bad dedent": "if True:\n    x = 1\n  y = 2\n",
    "mixed tabs and spaces": "if True:\n        x = 1\n\ty = 2\n",
}

for label, source in cases.items():
    try:
        compile(source, "<demo>", "exec")
    except SyntaxError as exc:
        print(f"{label}: {type(exc).__name__} - {exc.msg}")
```

```output
missing block: IndentationError - expected an indented block after 'if' statement on line 1
unexpected indent: IndentationError - unexpected indent
bad dedent: IndentationError - unindent does not match any outer indentation level
mixed tabs and spaces: TabError - inconsistent use of tabs and spaces in indentation
```

The quiet kind is worse: one indented line can change what a program means without any error. In the first loop below the `print` is inside the loop, in the second it is not:

```python
prices = [3, 4, 5]

total = 0
for price in prices:
    total += price
    print("running total:", total)
print("final:", total)

print("---")

total = 0
for price in prices:
    total += price
print("running total:", total)
print("final:", total)
```

```output
running total: 3
running total: 7
running total: 12
final: 12
---
running total: 12
final: 12
```

> [!TIP]
> Set your editor so that the Tab key inserts four spaces, switch on "show whitespace", and let a formatter such as `ruff format` or `black` normalize everything on save (chapter 11). Then indentation mistakes appear while you type instead of at run time.

> [!IMPORTANT]
> Interview question: "How does Python define blocks?" Answer: by indentation (significant whitespace), conventionally four spaces per level, after a line that ends with a colon. Python 3 refuses to mix tabs and spaces inconsistently and raises `TabError`.

### Reading a traceback, line by line

When Python cannot continue, it stops and prints a **traceback**: a report of the chain of calls that led to the error. Imagine a stack of plates, one plate per function call. When the top plate breaks, the report lists the stack from the first plate to the broken one. The habit that matters is to read it from the bottom up.

A traceback has three parts:

1. The header `Traceback (most recent call last):`. It tells you the order: the oldest call is at the top and the newest at the bottom.
2. One **frame** for every function call that was active, with two lines each: `File "...", line N, in name` and the source line. Since Python 3.11 a marker line under the source shows the exact part of the line that was running.
3. The last line: the **exception type**, a colon and a message.

This program fails on bad data. Run it and compare your output with the one below (`...` stands for the path of your file):

<!-- exit: 1 -->
```python
def parse_price(text):
    return float(text)


def total_cost(prices):
    total = 0.0
    for text in prices:
        total += parse_price(text)
    return total


def main():
    cart = ["1.50", "2.25", "free"]
    print(total_cost(cart))


main()
```

<!-- py: <3.13 -->
```output
Traceback (most recent call last):
  File "...", line 17, in <module>
    main()
  File "...", line 14, in main
    print(total_cost(cart))
          ^^^^^^^^^^^^^^^^
  File "...", line 8, in total_cost
    total += parse_price(text)
             ^^^^^^^^^^^^^^^^^
  File "...", line 2, in parse_price
    return float(text)
           ^^^^^^^^^^^
ValueError: could not convert string to float: 'free'
```

<!-- py: 3.13+ -->
```output
Traceback (most recent call last):
  File "...", line 17, in <module>
    main()
    ~~~~^^
  File "...", line 14, in main
    print(total_cost(cart))
          ~~~~~~~~~~^^^^^^
  File "...", line 8, in total_cost
    total += parse_price(text)
             ~~~~~~~~~~~^^^^^^
  File "...", line 2, in parse_price
    return float(text)
ValueError: could not convert string to float: 'free'
```

The marker characters changed in Python 3.13 (the first output is from 3.12, the second from 3.13 and newer); the lines you read do not. Read from the bottom:

1. **What happened?** `ValueError: could not convert string to float: 'free'`. A `ValueError` means the type of the value was acceptable but its content was not.
2. **Where?** The last frame: file line 2, in `parse_price`, at `return float(text)`.
3. **How did we get there?** Read upwards. `total_cost` called `parse_price` at line 8, inside the loop. `main` called `total_cost` at line 14, and the module called `main()` at line 17.

The failing call is `float(text)`, but the bug is the data: the cart contains `"free"`. A traceback tells you where Python gave up; you still have to decide where the mistake really is.

A **syntax error** is different. Python reads the whole file before running anything, so it reports the problem without a traceback header. Save this file and run it:

<!-- file: broken.py -->
```python
# broken.py
print("Total tokens:", 1200 + 350
print("done")
```

```bash
python broken.py
```

<!-- exit: 1 -->
<!-- run: python broken.py -->
```output
  File "...", line 2
    print("Total tokens:", 1200 + 350
         ^
SyntaxError: '(' was never closed
```

The caret points at the opening bracket that was never closed. Python 3.10 and newer report such mistakes precisely; older versions complained about the next line instead.

Modern Python also tries to help with typos. The next block catches two errors and prints the last line of each traceback, which is where the suggestion appears:

```python
import traceback


def last_line(exc):
    return "".join(traceback.format_exception(exc)).splitlines()[-1]


counter = 1
try:
    print(conter)
except NameError as exc:
    print(last_line(exc))

try:
    "hello".uper()
except AttributeError as exc:
    print(last_line(exc))
```

<!-- py: <3.15 -->
```output
NameError: name 'conter' is not defined. Did you mean: 'counter'?
AttributeError: 'str' object has no attribute 'uper'. Did you mean: 'upper'?
```

<!-- py: 3.15+ -->
```output
NameError: name 'conter' is not defined. Did you mean: 'counter'?
AttributeError: 'str' object has no attribute 'uper'. Did you mean '.upper' instead of '.uper'?
```

[3.15+] words the attribute suggestion differently (`Did you mean '.upper' instead of '.uper'?`). [3.13+] also suggests the right keyword argument when you misspell one. In real code you meet the same few exception types again and again. This block triggers six of them on purpose, using `try` and `except` to catch each error and print its type and message (tutorial 06 explains the mechanism):

```python
try:
    len(5)
except TypeError as exc:
    print("TypeError:", exc)

try:
    int("abc")
except ValueError as exc:
    print("ValueError:", exc)

try:
    [1, 2, 3][5]
except IndexError as exc:
    print("IndexError:", exc)

try:
    {"a": 1}["b"]
except KeyError as exc:
    print("KeyError:", exc)

try:
    1 / 0
except ZeroDivisionError as exc:
    print("ZeroDivisionError:", exc)

try:
    open("missing.txt", encoding="utf-8")
except FileNotFoundError as exc:
    print("FileNotFoundError:", exc)
```

```output
TypeError: object of type 'int' has no len()
ValueError: invalid literal for int() with base 10: 'abc'
IndexError: list index out of range
KeyError: 'b'
ZeroDivisionError: division by zero
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```

| Exception | Typical cause | First thing to check |
| --- | --- | --- |
| `SyntaxError`, `IndentationError` | Code that is not valid Python | The reported line and the one before it: a missing bracket, colon or quote |
| `NameError` | A name that does not exist yet (typo, or used before assignment) | Spelling, and whether the assignment ran before this line |
| `TypeError` | An operation on the wrong type (`len(5)`, `"a" + 1`) | The types of the values involved, with `type(x)` |
| `ValueError` | Right type, unusable content (`int("abc")`) | The actual value, with `repr(x)` |
| `IndexError`, `KeyError` | A position or key that does not exist | The length of the sequence, or the keys of the dictionary |
| `AttributeError` | The object has no such attribute or method | `dir(obj)` and the type of the object |
| `ZeroDivisionError` | Dividing by zero | The divisor |
| `ModuleNotFoundError` | A module that is not installed, or misspelled | The spelling, and the active environment |
| `FileNotFoundError` | A path that does not exist | The current folder and the path you gave |

Library code adds frames of its own to a traceback. Here a call into the `json` module fails. The lines marked `...` are frames inside the standard library; the two frames from your own file tell the story:

<!-- exit: 1 -->
```python
import json


def load_event(raw):
    return json.loads(raw)


print(load_event('{"user": "ada", "tokens": }'))
```

```output
Traceback (most recent call last):
  File "...", line 8, in <module>
    print(load_event('{"user": "ada", "tokens": }'))
...
  File "...", line 5, in load_event
    return json.loads(raw)
...
json.decoder.JSONDecodeError: Expecting value: line 1 column 27 (char 26)
```

Sometimes a traceback holds two blocks, joined by "During handling of the above exception, another exception occurred" or "The above exception was the direct cause of the following exception". Read the last block first, then the block above it for the original cause. Tutorial 06 explains exception chaining.

> [!WARNING]
> Three habits make tracebacks harder than they are. Reading only the last line hides where the error happened, so find the last frame in your own code. Trusting the reported line blindly misleads when the real mistake is earlier (the bad value was created long before it failed). And catching exceptions only to ignore them (`except: pass`) destroys the traceback that would have told you what went wrong. When you ask a colleague or an AI assistant for help, paste the full traceback as text together with the code and the Python version.

> [!CAUTION]
> A traceback shows file paths, source lines and sometimes data. Never show it to end users or return it from a public API. Show a short, safe message and keep the full traceback in your private logs.

> [!TIP]
> In a service, do not `print` tracebacks. Use `logging.exception("what you were doing")` inside an `except` block, which records your message together with the traceback at error level (chapter 11).

> [!IMPORTANT]
> Interview question: "How do you debug a failure from a traceback?" Answer: read from the bottom. The last line says what happened, the last frame in your own code says where, and the frames above show how execution got there. Then reproduce the failure with the smallest input.

### Exploring objects with print(), type(), dir() and help()

Four built-in functions (functions that are always available, with no `import`) let you investigate any object. Picture an unfamiliar gadget: `print` shows what it looks like, `type` tells you what kind of gadget it is, `dir` lists its buttons and `help` opens its manual. `print(x)` writes a human-friendly text form of `x`; the REPL echoes a developer-friendly form called the `repr`. Chapter 10 covers the options of `print`.

The first session asks `type` about the basic kinds of values (chapter 3 explains each one):

```pycon
>>> type(42)
<class 'int'>
>>> type(3.5)
<class 'float'>
>>> type("hi")
<class 'str'>
>>> type([1, 2])
<class 'list'>
>>> type(None)
<class 'NoneType'>
>>> print("hi")
hi
>>> len("hello")
5
```

A realistic question is "what can I do with this object?". `dir(str)` lists every name a string offers. Names that start with an underscore are internal, so the list comprehension below (a compact loop, previewed in chapter 7) keeps only the public ones. `dir()` without an argument lists the names defined in the current scope, and `help(str.upper)` or `str.upper.__doc__` shows the documentation:

```python
names = [name for name in dir(str) if not name.startswith("_")]
print(len(names) > 40)
print(names[:5])
print("upper" in names)
print(str.upper.__doc__)

x = 10
print("x" in dir())
```

```output
True
['capitalize', 'casefold', 'center', 'count', 'encode']
True
Return a copy of the string converted to uppercase.
True
```

> [!WARNING]
> `print` hides types. `print("5")` and `print(5)` look identical, although one is text and the other a number. When a value surprises you, look at its `repr` or its type. Also remember that `help()` opens a pager in a terminal: press `q` to leave it.

```python
print("5", 5)
print(repr("5"), repr(5))
print(type("5").__name__, type(5).__name__)
```

```output
5 5
'5' 5
str int
```

> [!TIP]
> Use `print` for quick checks, but do not leave it in production code: use the `logging` module (chapter 11), which can filter, format and route messages. For debug output, an f-string with an equals sign (`print(f"{value=}")`) prints both the expression and its value.

> [!IMPORTANT]
> Interview question: "What is the difference between `str()` and `repr()`?" Answer: `str` aims at readers of the output and is what `print` uses; `repr` aims at developers and, where possible, shows text that would recreate the value. The REPL echoes `repr`. Chapter 2 adds `isinstance`, which is usually better than comparing `type()` results.

### Your first real program

A program is a script that does useful work: it keeps data in variables, calculates, and shows a result. A **variable** is a name for a value (chapter 2 explains what that really means). Think of a recipe: the ingredients are the variables, the steps are the calculations and the finished dish is the output. The smallest version has three steps:

```python
name = "Ada"
print("Hello,", name)
print("Your name has", len(name), "letters")
```

```output
Hello, Ada
Your name has 3 letters
```

A realistic version estimates what one chat request costs from its token counts. The prices are invented for this example; real prices differ between providers and change often. Notice the conventions: underscores inside long numbers (`1_200`), capital letters for values that never change, and comments that explain why. The `:.4f` inside the braces of an f-string means "show four digits after the decimal point":

```python
# cost_estimate.py
# Estimate the cost of one chat request. The prices are made up.
PRICE_PER_MILLION_INPUT = 2.50    # dollars per million input tokens
PRICE_PER_MILLION_OUTPUT = 10.00  # dollars per million output tokens

prompt_tokens = 1_200
completion_tokens = 350

input_cost = prompt_tokens / 1_000_000 * PRICE_PER_MILLION_INPUT
output_cost = completion_tokens / 1_000_000 * PRICE_PER_MILLION_OUTPUT
total_cost = input_cost + output_cost

print(f"input:  ${input_cost:.4f}")
print(f"output: ${output_cost:.4f}")
print(f"total:  ${total_cost:.4f}")
```

```output
input:  $0.0030
output: $0.0035
total:  $0.0065
```

When you need the same calculation for several requests, wrap it in a function and call it in a loop. The `for` loop walks through a list of pairs, and chapter 4 explains functions in full:

```python
PRICE_PER_MILLION_INPUT = 2.50
PRICE_PER_MILLION_OUTPUT = 10.00


def estimate_cost(prompt_tokens, completion_tokens):
    """Return the cost in dollars of one request (made-up prices)."""
    input_cost = prompt_tokens / 1_000_000 * PRICE_PER_MILLION_INPUT
    output_cost = completion_tokens / 1_000_000 * PRICE_PER_MILLION_OUTPUT
    return input_cost + output_cost


requests = [(1_200, 350), (8_000, 1_000), (200, 20)]
for prompt, completion in requests:
    print(f"{prompt} in, {completion} out: ${estimate_cost(prompt, completion):.4f}")
```

```output
1200 in, 350 out: $0.0065
8000 in, 1000 out: $0.0300
200 in, 20 out: $0.0007
```

> [!WARNING]
> Three beginner mistakes show up in programs like this. Editing a file and running it without saving, so that the old version runs. Misspelling a variable name, which raises `NameError` (read the traceback, as above). And treating floating-point numbers as exact money: they are fine for estimates like these, but accounting needs integers of the smallest unit or the `decimal` module. Chapter 4 explains why.

> [!TIP]
> In real systems keep prices in configuration instead of in code, because they change. And prefer the token counts that an API returns with its response (most language-model APIs report usage) over estimates based on characters.

> [!IMPORTANT]
> Interview note: when you are asked to write a small program, build the smallest working version first and refine it, exactly as the three-line program grows into the function above. Chapter 14 follows that pattern for the four README problems.

### PEP 8: a first look at Python style

A **PEP** is a Python Enhancement Proposal, a numbered design document. **PEP 8** is the style guide for Python code. Style rules are like spelling and punctuation: breaking them does not stop a program from running, but code that follows them is easier to read. Python programmers read far more code than they write, so a shared style pays off. The most important rules:

| Topic | Rule | Example |
| --- | --- | --- |
| Indentation | Four spaces per level | |
| Line length | 79 characters for code and 72 for comments and docstrings; many teams pick 88 or 100 and let a formatter enforce it | |
| Names | `snake_case` for variables, functions and modules; `PascalCase` for classes; `UPPER_SNAKE_CASE` for constants | `max_tokens`, `ChatClient`, `MAX_RETRIES` |
| Spaces | Around operators and after commas; none inside brackets or before the bracket of a call | `x = a + b`, `f(a, b)` |
| Blank lines | Two around top-level functions and classes, one between methods | |
| Imports | At the top of the file, one module per line, grouped: standard library, third-party, your own | `import json` |
| Comparisons | Use `is None` and `is not None`; do not compare with `True` or `False` | `if flag:` |

The same program written carelessly and carefully behaves identically. Only the second can be read at a glance:

```python
def   Calc( a,b ):
  return a+b*2
X=Calc(1,2)
print( X )
```

```output
5
```

```python
def calc(a, b):
    return a + b * 2


result = calc(1, 2)
print(result)
```

```output
5
```

A realistic piece of code uses the same rules for names, constants, spacing and a docstring:

```python
MAX_CONTEXT_TOKENS = 8_000


def fits_in_context(prompt_tokens, reserved_tokens=500):
    """Return True when the prompt plus the reserved answer budget fits."""
    return prompt_tokens + reserved_tokens <= MAX_CONTEXT_TOKENS


print(fits_in_context(7_000))
print(fits_in_context(7_800))
```

```output
True
False
```

> [!WARNING]
> PEP 8 is a guide, not a law. It even says so: consistency within a project matters more than strict agreement with the guide. Do not reformat unrelated lines inside a bug fix, because it buries the real change. And never choose names that shadow built-in names such as `list`, `str`, `id` or `type`: the built-in stops working in that scope.

```python
list = [1, 2, 3]
try:
    print(list("abc"))
except TypeError as exc:
    print("TypeError:", exc)

del list
print(list("abc"))
```

```output
TypeError: 'list' object is not callable
['a', 'b', 'c']
```

> [!TIP]
> Let tools enforce style so that reviewers can discuss design instead: a formatter rewrites the code and a linter reports problems. `ruff` does both; `black` is a popular formatter. Chapter 11 sets them up for real.

```bash
python -m pip install ruff
python -m ruff format .
python -m ruff check .
```

> [!IMPORTANT]
> Interview question: "What is PEP 8?" Answer: Python's style guide. Mention four spaces, `snake_case` for functions and variables, `PascalCase` for classes, `UPPER_SNAKE_CASE` for constants, and that a formatter or linter should enforce it automatically.

### The Zen of Python

The Zen of Python is a short list of guiding principles for Python's design, written by Tim Peters and recorded as PEP 20. Python carries it as an Easter egg: importing the module `this` prints it. Think of it as the culture of the language in nineteen lines, closer to a proverb collection than to a rulebook.

```python
import this
```

```output
The Zen of Python, by Tim Peters

Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Complex is better than complicated.
Flat is better than nested.
Sparse is better than dense.
Readability counts.
Special cases aren't special enough to break the rules.
Although practicality beats purity.
Errors should never pass silently.
Unless explicitly silenced.
In the face of ambiguity, refuse the temptation to guess.
There should be one-- and preferably only one --obvious way to do it.
Although that way may not be obvious at first unless you're Dutch.
Now is better than never.
Although never is often better than *right* now.
If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good idea.
Namespaces are one honking great idea -- let's do more of those!
```

Six lines shape everyday code more than the rest:

| Line | What it means in daily code |
| --- | --- |
| Explicit is better than implicit | Name things clearly, import what you use, pass values in as arguments instead of reading hidden global state. |
| Simple is better than complex | Write the plain loop before the clever one-liner. |
| Flat is better than nested | Return early instead of stacking `if` blocks. |
| Readability counts | Choose names for the reader. PEP 8 exists for this reason. |
| Errors should never pass silently | Do not write `except: pass`. Raise an error or log it. |
| In the face of ambiguity, refuse the temptation to guess | Validate input and fail with a clear message instead of assuming what the caller meant. |

"Flat is better than nested" is the easiest one to see. Both functions below return the same answers; the second one checks the bad cases first and returns early, so the normal path is not buried under indentation. The `assert` statement stops the program with an `AssertionError` when its condition is false (chapter 11 covers it):

```python
def check_nested(request):
    if request is not None:
        if "model" in request:
            if request["max_tokens"] <= 4096:
                return "ok"
            else:
                return "too many tokens"
        else:
            return "missing model"
    else:
        return "empty request"


def check_flat(request):
    if request is None:
        return "empty request"
    if "model" not in request:
        return "missing model"
    if request["max_tokens"] > 4096:
        return "too many tokens"
    return "ok"


samples = [None, {}, {"model": "m", "max_tokens": 9000}, {"model": "m", "max_tokens": 256}]
for sample in samples:
    assert check_nested(sample) == check_flat(sample)
    print(check_flat(sample))
```

```output
empty request
missing model
too many tokens
ok
```

> [!WARNING]
> The Zen contradicts itself on purpose ("practicality beats purity"), and "there should be one obvious way to do it" does not mean there is only one way. Do not quote a line as if it settled a design argument. Use it to explain a choice you can also justify with concrete reasons.

> [!TIP]
> `python -m this` prints the same text without writing a script. It is a good way to check that `-m` works on your machine.

> [!IMPORTANT]
> Interview question: "Name three lines of the Zen of Python and show how they change your code." A good answer pairs each line with a concrete habit: explicit names, early returns, and no silent exceptions.

## 2. Names, objects and dynamic typing (Beginner)

Every Python program is built from **objects** (numbers, text, lists and so on) and **names** that refer to them. Many behaviors that look strange later in this tutorial, from `==` versus `is` to what happens when you pass a list to a function, follow from how names and objects relate. This chapter builds that model and uses it to answer E2 (`is` versus `==`) and E3 (dynamic versus static typing).

### Variables are names for objects

A **variable** in Python is a name attached to an object. It is not a box that stores a value. The object (a number, a piece of text, a list) lives on its own, and the name is a label stuck on it. `a = [1, 2, 3]` creates a list object and sticks the label `a` on it. `b = a` sticks a second label on the same object and copies nothing. The `=` operation is called **assignment** or **binding**. The table that records which names refer to which objects is a **namespace**; `dir()` without arguments lists the names in the current one.

Picture sticky notes on storage boxes: a box can carry two notes, and moving a note to another box changes neither box.

The first example attaches two names to one list, changes the list through one name, and then moves one name to a different object:

```python
a = [1, 2, 3]     # create a list object, stick the label "a" on it
b = a             # stick a second label on the SAME object: nothing is copied
b.append(4)       # change the object through one label ...
print(a)          # ... and the other label sees the change
print(a is b)     # one object with two names

b = [9]           # move the label "b" to a brand-new object
print(a, b)       # "a" still points at the old object
```

```output
[1, 2, 3, 4]
True
[1, 2, 3, 4] [9]
```

Changing an object through one name is **mutation**. Moving a name to another object is **rebinding**. In the example, `b.append(4)` mutated the list and `b = [9]` only rebound `b`. Chapter 6 studies the difference in depth.

A realistic version of the same surprise: two parts of a program share one settings dictionary.

```python
default_config = {"model": "fake-small", "temperature": 0.2}

experiment = default_config            # a second name, not a copy
experiment["temperature"] = 0.9        # "just tweak this experiment" ...
print(default_config["temperature"])   # ... but the defaults changed as well

safe = dict(default_config)            # dict(...) builds a new, independent dictionary
safe["temperature"] = 0.0
print(default_config["temperature"], safe["temperature"])
```

```output
0.9
0.9 0.0
```

> [!WARNING]
> `b = a` never copies. For lists, dictionaries and other mutable objects a copy must be requested explicitly (`list(a)`, `a.copy()`, `copy.deepcopy(a)`; chapter 6). Assigning to a name only ever changes what that one name refers to.

> [!TIP]
> When one function hands a settings object to another, decide who owns it: pass a copy, or agree that the object is read-only. Shared mutable state is the usual cause of "it worked until I ran two experiments" bugs.

> [!IMPORTANT]
> Interview note (E2, E3, M1, M2): Python variables are names bound to objects, not memory locations that hold values. This one model explains identity versus equality, mutable versus immutable behavior and argument passing.

### Every object has an identity, a type and a value

The language reference ([Objects, values and types](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types)) says that every object has three properties. Its **identity** never changes while the object exists. `id(obj)` returns it as an integer; in CPython that is the memory address, and the language only promises that it is unique among objects that are alive at the same time. Its **type** decides which operations make sense and never changes either; `type(obj)` returns it. Its **value** is the content. The value of a mutable object such as a list can change, the value of an immutable object such as a number or a string cannot.

Think of a parcel: the tracking number is the identity, "letter" or "box" is the type, and what is inside is the value. You can swap the contents of a box, but never its tracking number.

`isinstance(obj, cls)` asks whether `obj` is an instance of `cls` or of a subclass of `cls`. A tuple of classes means "any of these".

```python
number = 42
text = "token"
numbers = [1, 2, 3]

print(type(number), type(text), type(numbers))
print(isinstance(number, int), isinstance(number, str))
print(isinstance(number, (int, float)))      # a tuple means "any of these types"

alias = numbers
print(id(alias) == id(numbers))              # same object, same identity
print(id(numbers) == id([1, 2, 3]))          # an equal list is still another object
```

```output
<class 'int'> <class 'str'> <class 'list'>
True False
True
True
False
```

The last two lines compare identities and never print the raw `id()` numbers, because those numbers differ from run to run.

Data from a JSON API arrives as values of several types, and code often branches on what it received:

```python
def describe(value):
    if isinstance(value, bool):          # test bool BEFORE int: bool is a subtype of int
        return "flag"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, (list, tuple)):
        return f"sequence of {len(value)}"
    return "missing" if value is None else type(value).__name__


for item in [True, 3, 2.5, [1, 2], None, {"a": 1}]:
    print(repr(item), "->", describe(item))
```

```output
True -> flag
3 -> number
2.5 -> number
[1, 2] -> sequence of 2
None -> missing
{'a': 1} -> dict
```

> [!WARNING]
> Two traps. An `id()` is only unique while its object is alive: after an object is freed, a later object may reuse the number (the documentation says so), so never keep ids as long-lived keys. And `type(x) == int` rejects subclasses, so decisions belong to `isinstance`. Remember that `bool` is a subclass of `int` (chapter 3), which is why `describe` tests `bool` first.

> [!IMPORTANT]
> Interview question: "How do you check the type of a value?" Answer: `isinstance(value, Type)` for decisions, because it respects inheritance; `type(value)` for reporting; `type(value) is Type` only when you need the exact class and no subclass.

### Identity versus equality: `is` and `==` (E2)

Two different questions can be asked about two names. "Do they hold equal values?" is answered by `==`, which calls the objects' `__eq__` method, so a class can customize it. "Are they the very same object?" is answered by `is`, which compares identities (like `id(a) == id(b)`) and which no class can change. Two printed copies of a book are equal (same text) but not identical; one copy with two bookmarks is identical to itself.

```python
a = [1, 2]
b = [1, 2]       # a new list with the same content
c = a            # another name for the first list

print(a == b, a is b)    # equal values, different objects
print(a == c, a is c)    # the same object, so also equal
print(a is not b)
```

```output
True False
True True
True
```

`None` is a **singleton**: exactly one object of type `NoneType` exists, so "is this `None`?" is an identity question. PEP 8, the official style guide, requires `is None` and `is not None`. The next example shows why `==` is the wrong tool, and why `is None` is also better than a truthiness check such as `if not timeout`:

```python
class Wildcard:
    """A class whose == claims to equal everything."""

    def __eq__(self, other):
        return True


w = Wildcard()
print(w == None, w == 42)    # == follows the class's __eq__, so it can be fooled
print(w is None)             # is compares identities and cannot be fooled


def pick_timeout(timeout=None):
    if timeout is None:      # "was nothing passed?" is an identity question
        return 30
    return timeout


print(pick_timeout(), pick_timeout(0), pick_timeout(5))   # 0 is a valid timeout
```

```output
True True
False
30 0 5
```

> [!WARNING]
> Never use `is` to compare numbers, strings or other values. It sometimes appears to work because CPython reuses some small integers and short strings (chapter 6 explains the integer cache), but the result depends on implementation details. Since Python 3.8 the compiler warns about it with a `SyntaxWarning`. The next block compiles a snippet and captures the warning, so nothing noisy is printed.

```python
import warnings

source = "x = 1000\nresult = x is 1000\n"
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    compile(source, "<example>", "exec")

for warning in caught:
    print(warning.category.__name__, "-", warning.message)
```

```output
SyntaxWarning - "is" with 'int' literal. Did you mean "=="?
```

> [!TIP]
> Linters catch both mistakes for you. Ruff (a fast linter, chapter 11) reports `x == None` as E711 and `x is 1000` as F632.

> [!IMPORTANT]
> Interview question (E2): "What is the difference between `is` and `==`?" Answer: `==` compares values by calling `__eq__`; `is` compares object identity and cannot be overridden. Use `is` for `None` and other singletons (`True`, `False`, sentinel objects), and `==` for everything else. Expect the follow-up "why is `256 is 256` sometimes `True`?" (small-integer caching, chapter 6).

### Dynamic typing versus static typing (E3)

In a **dynamically typed** language the type belongs to the object, and one name can refer to objects of different types over time. The interpreter checks types while the program runs. In a **statically typed** language (Java, C, C++, Go, Rust) the type belongs to the variable, you declare it, and a compiler checks it before the program runs. Static typing is like shelves labeled "books only". Dynamic typing is like open shelves where every item carries its own label.

```python
value = 10
print(type(value).__name__)
value = "ten"                 # same name, now bound to a str: perfectly legal
print(type(value).__name__)
value = [1, 0]
print(type(value).__name__)


def double(x):
    return x * 2


print(double(21), double("ab"), double([1, 2]))   # one function, three types

try:
    double(None)
except TypeError as exc:
    print("TypeError:", exc)
```

```output
int
str
list
42 abab [1, 2, 1, 2]
TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'
```

| | Dynamic typing (Python, JavaScript, Ruby) | Static typing (Java, C, C++, Go, Rust) |
| --- | --- | --- |
| The type belongs to | the object | the variable or expression |
| Types written in the code | optional hints | required declarations |
| Checked | while the program runs | before it runs, by the compiler |
| One name can refer to | objects of different types over time | one declared type |
| A type mistake shows up | at the line that executes it, as a `TypeError` | as a compile error, before any code runs |
| Usual trade-off | fast to write and change; errors surface later | more typing up front; errors surface earlier |

Dynamic versus static is one question. **Strong versus weak** typing is another: does the language silently convert unrelated types? Python is dynamically and strongly typed. `"1" + 1` raises a `TypeError`, where JavaScript quietly produces `"11"`, so you convert on purpose (`int("1") + 1`, `"1" + str(1)`).

A realistic consequence: a settings file delivers text where the code expects a number, and the mistake appears only when that line finally runs.

```python
def remaining_budget(limit, used):
    return limit - used


print(remaining_budget(4096, 1500))
try:
    print(remaining_budget("4096", 1500))    # the config file gave text, not a number
except TypeError as exc:
    print("caught at run time:", exc)
```

```output
2596
caught at run time: unsupported operand type(s) for -: 'str' and 'int'
```

> [!WARNING]
> Because checking happens at run time, a type mistake on a rarely executed path (an error handler, a nightly job) can hide for months. The same is true for a misspelled name: it raises `NameError` only when that line runs. Do not mistake "dynamic" for "weak": Python refuses to guess, which is exactly why these errors are loud.

> [!TIP]
> Convert and validate data once, at the boundary where it enters your program (settings, files, HTTP requests), and use type hints plus tests inside. The type hints concept below shows how.

> [!IMPORTANT]
> Interview question (E3): "What is dynamic typing? How does it differ from static typing?" Answer: types attach to objects and are checked at run time, so a name can be rebound to any type; static languages attach types to variables and check them at compile time. Mention that Python is also strongly typed and that type hints add optional static checking.

### Duck typing

"If it walks like a duck and quacks like a duck, it is a duck." **Duck typing** means Python cares about what an object can do, not about its class. A function that calls `.generate(...)` works with any object that has a `generate` method; `len()` works with strings, lists, dictionaries and any class that defines `__len__`. Think of a power socket: it does not ask what brand of plug you hold, only whether the pins fit.

```python
for thing in ["hello", [1, 2, 3], {"a": 1}, range(5)]:
    print(type(thing).__name__, len(thing))      # len() never checks the type, only that a length exists
```

```output
str 5
list 3
dict 1
range 5
```

This is why AI code can swap a real model client for a fake one in tests: the calling code only needs the `generate` method.

```python
class EchoModel:
    def generate(self, prompt):
        return f"echo: {prompt}"


class ShoutModel:
    def generate(self, prompt):
        return prompt.upper()


def run(model, prompt):
    return model.generate(prompt)     # no isinstance check: only behavior matters


for model in (EchoModel(), ShoutModel()):
    print(run(model, "hello"))

try:
    run(42, "hello")
except AttributeError as exc:
    print("not a duck:", type(exc).__name__)
```

```output
echo: hello
HELLO
not a duck: AttributeError
```

The style of trying an operation and handling the failure is called **EAFP** ("easier to ask forgiveness than permission"). Checking first with `isinstance` or `hasattr` is **LBYL** ("look before you leap"). Python code usually prefers EAFP when the check would duplicate what the operation does anyway.

> [!WARNING]
> Duck typing accepts anything that fits, including things you did not mean. A `str` is a sequence of characters, so passing one prompt where a batch (a list of prompts) is expected silently turns every character into its own item, and no error is raised.

```python
def batch_size(prompts):
    return len(list(prompts))


print(batch_size(["translate this", "summarize that"]))
print(batch_size("translate this"))      # a single str: every character counts as a prompt
```

```output
2
14
```

> [!TIP]
> Guard such boundaries explicitly (`if isinstance(prompts, str): prompts = [prompts]`) and add type hints (`list[str]`). Tutorial 05 shows `Protocol`, which lets a type checker verify duck typing statically.

> [!IMPORTANT]
> Interview question (E3 follow-up): "What is duck typing and what are its risks?" Answer: behavior, not class, decides compatibility, which keeps code flexible and easy to fake in tests; the risk is that mismatches appear at run time, so add hints, tests and boundary checks.

### Type hints: documentation that tools can check

**Type hints** (also called annotations) are optional labels such as `x: int` or `-> str` that tell readers and tools which types you intend. The interpreter stores them but never enforces them. Separate programs called **static type checkers**, for example mypy and pyright, read your code without running it and report mismatches. Pylance, the VS Code language server, is built on pyright. Hints are signs on a shelf: they inform, and an inspector (the checker) walks the aisles and reports violations.

```python
def double(x: int) -> int:
    return x * 2


print(double(21))
print(double("ab"))              # runs without complaint: hints are not enforced
print(double.__annotations__)
```

```output
42
abab
{'x': <class 'int'>, 'return': <class 'int'>}
```

Modern syntax writes container contents in brackets (`list[float]`) and "this or `None`" with a vertical bar (`float | None`). A checker finds mistakes in code that is never run. Save the function below, with two deliberate mistakes at the end, in a file named `scores.py`:

<!-- file: scores.py -->
```python
def average_score(scores: list[float], default: float | None = None) -> float | None:
    """Return the mean of scores, or default when the list is empty."""
    if not scores:
        return default
    return sum(scores) / len(scores)


print(average_score([0.5, 1.0]))
print(average_score("0.5"))
print(average_score([0.5]) + 1)
```

Install mypy and check the file (the commands are identical in PowerShell, bash and zsh):

```bash
python -m pip install mypy
python -m mypy scores.py
```

With mypy 2.4.1 the report is:

```text
scores.py:9: error: Argument 1 to "average_score" has incompatible type "str"; expected "list[float]"  [arg-type]
scores.py:10: error: Unsupported operand types for + ("None" and "int")  [operator]
scores.py:10: note: Left operand is of type "float | None"
Found 2 errors in 1 file (checked 1 source file)
```

The second error is the valuable one: the function may return `None`, and adding `1` to `None` would crash at run time.

> [!WARNING]
> A wrong hint is worse than no hint, because readers trust it. Hints also do not validate data at run time: a JSON document that contains a string where `float` is declared passes through untouched. Libraries such as pydantic exist to enforce types at run time.

> [!TIP]
> Hint the public functions of your code first (parameters and return types), run a checker in your editor and in continuous integration, and add hints gradually. Tutorial 04 covers hints for functions, and chapter 11 shows the checker workflow.

> [!IMPORTANT]
> Interview question: "Does Python enforce type hints?" Answer: no. They are stored in `__annotations__` and ignored by the interpreter; tools such as mypy and pyright check them statically, and run-time validators such as pydantic enforce them on data.

### Assignment forms: multiple assignment, unpacking and `del`

Python can bind several names in one statement. **Unpacking** assigns the items of an iterable to names in order. The right side is fully evaluated first, which makes the swap idiom `a, b = b, a` work without a temporary variable. Think of dealing cards: each name receives the next item. A starred name (`*rest`) collects the leftover items into a list. **Chained assignment** (`a = b = 0`) binds several names to one object.

```python
x, y = 3, 7              # unpack a pair into two names
x, y = y, x              # swap: the right side is built first, then assigned
print(x, y)

first, *middle, last = [10, 20, 30, 40, 50]
print(first, middle, last)

width = height = 0       # chained assignment: two names, one int object
print(width, height)
```

```output
7 3
10 [20, 30, 40] 50
0 0
```

Unpacking is everywhere in real code: records (`model, tokens_in, tokens_out = record`), dictionary items (`for name, score in scores.items()`) and function results (`quotient, remainder = divmod(7, 2)`). By convention `_` names a value you ignore.

`del name` removes the **name**, not the object. The object disappears only when no name (or other reference) points to it any more. In CPython that happens immediately, through reference counting, which the next block makes visible with a destructor (`__del__`) that prints a message.

```python
class Resource:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print("freed", self.name)


first = Resource("model-weights")
second = first                   # two names, one object
del first                        # removes one name only
print("after del first")
del second                       # the last name is gone: CPython frees the object now
print("after del second")
```

```output
after del first
freed model-weights
after del second
```

> [!NOTE]
> The prompt freeing shown above is CPython behavior. The language does not promise when an unreachable object is destroyed, and other implementations such as PyPy may do it later.

> [!WARNING]
> Chained assignment with a mutable value shares one object, and unpacking needs matching counts.

```python
rows = cols = []             # one list with two names
rows.append(1)
print(cols, rows is cols)

try:
    a, b = [1, 2, 3]
except ValueError as exc:
    print(str(exc).split(" (")[0])
```

```output
[1] True
too many values to unpack
```

> [!TIP]
> You rarely need `del`. To release a large object early (an embedding matrix, a loaded model), drop every reference to it; the memory comes back only when nothing else, such as a cache or a stored traceback, still holds it.

> [!IMPORTANT]
> Interview question: "How do you swap two variables in Python?" Answer: `a, b = b, a`. The right-hand tuple is built first, so no temporary is needed (chapter 14 compares it with the XOR and arithmetic tricks).

### Naming rules, conventions and constants

Names work like street addresses: the language fixes which addresses are valid, and conventions say which style your neighbors expect. A name (an **identifier**) may contain letters, digits and underscores, must not start with a digit, is case-sensitive (`total` and `Total` differ), and must not be a **keyword** such as `class` or `if`. `str.isidentifier()` and `keyword.iskeyword()` check these rules for you.

```python
import keyword

for name in ["total_tokens", "Total", "_hidden", "2fast", "my-var", "class"]:
    print(f"{name!r:15} identifier={name.isidentifier()} keyword={keyword.iskeyword(name)}")

print("match" in keyword.softkwlist)    # soft keywords are special only in some places
```

```output
'total_tokens'  identifier=True keyword=False
'Total'         identifier=True keyword=False
'_hidden'       identifier=True keyword=False
'2fast'         identifier=False keyword=False
'my-var'        identifier=False keyword=False
'class'         identifier=True keyword=True
True
```

Rules are enforced by the language; **conventions** (from PEP 8) are enforced by habit and linters:

| Kind of name | Convention | Example |
| --- | --- | --- |
| variables, functions, modules | `snake_case` | `total_tokens`, `parse_prompt()` |
| classes | `CapWords` | `TokenBudget` |
| constants | `UPPER_SNAKE_CASE` | `MAX_TOKENS` |
| internal use | leading underscore | `_cache` |
| avoid a keyword clash | trailing underscore | `class_` |
| special names owned by Python | double underscores | `__init__` |

Python has no real constants. An uppercase name is a promise, not a lock, and `typing.Final` asks type checkers to enforce the promise:

```python
from typing import Final

MAX_TOKENS: Final = 4096         # Final asks type checkers to flag any reassignment
PRICE_PER_1K_TOKENS = 0.002      # a plain constant: only the UPPER_CASE name says "do not change"


def estimate_cost(token_count):
    return token_count / 1000 * PRICE_PER_1K_TOKENS


print(MAX_TOKENS, estimate_cost(1000))
PRICE_PER_1K_TOKENS = 0.003      # Python allows this; only conventions and linters object
print(estimate_cost(1000))
```

```output
4096 0.002
0.003
```

> [!WARNING]
> Do not reuse the names of built-in functions (`list`, `dict`, `str`, `sum`, `max`, `id`, `input`, `type`) for your variables. The assignment succeeds and silently **shadows** the built-in in that scope, and the failure shows up later, far from the cause.

```python
numbers = [3, 1, 2]
sum = 0                      # shadows the built-in sum() in this module
for n in numbers:
    sum += n
print(sum)

try:
    sum(numbers)             # "sum" is now the int 6, not the function
except TypeError as exc:
    print("TypeError:", exc)

del sum                      # remove the module-level name; the built-in is visible again
print(sum(numbers))
```

```output
6
TypeError: 'int' object is not callable
6
```

> [!TIP]
> Name things for what they mean (`token_count`, not `n`), keep names pronounceable, and let a formatter and a linter enforce the conventions (chapter 11). A module must also not be named after a standard-library module (`random.py`, `json.py`), because your file would shadow the real one (tutorial 07).

> [!IMPORTANT]
> Interview question: "Does Python have constants?" Answer: no. By convention, `UPPER_CASE` names are constants and `typing.Final` lets type checkers flag reassignment; true read-only data uses immutable types such as `tuple` and `frozenset`.

## 3. Numbers and the built-in types (Beginner to Intermediate)

A **type** decides what an object can do: numbers add, text concatenates, lists append. This chapter tours the built-in types you will use every day, studies how numbers and the operators `/`, `//` and `%` behave, and answers E1 (the built-in types) and E4. Floating-point precision and very large integers get their own deep dive in [chapter 4](#4-floating-point-numbers-and-big-integers-in-depth-advanced).

### The built-in types at a glance (E1)

Python has no "primitive types" in the Java or C sense, where an `int` is a bare number stored directly in a variable. In Python **everything is an object**, even `5` and `True`: each one has an identity, a type and methods. What Python does have is a small set of **basic value types**, each used as one value, and **containers**, each holding many values. Picture single Lego bricks and boxes of bricks.

| Type | Literal example | Holds |
| --- | --- | --- |
| `int` | `42`, `-7`, `1_000` | whole numbers of any size |
| `float` | `3.14`, `1e-3` | 64-bit binary floating-point numbers |
| `complex` | `2+3j` | a real part and an imaginary part |
| `bool` | `True`, `False` | the two truth values (a subtype of `int`) |
| `str` | `"text"` | text: a sequence of Unicode characters |
| `bytes` | `b"raw"` | a sequence of bytes (integers from 0 to 255) |
| `NoneType` | `None` | the single "no value" object |

All of these are **immutable**: an object cannot change after it is created (chapter 6). The built-in containers are `list`, `tuple`, `dict`, `set`, `frozenset`, `range` and `bytearray` (a mutable `bytes`); tutorial 02 covers them.

```python
samples = [42, 3.14, 2 + 3j, True, "text", b"raw", None, [1], (1,), {"k": 1}, {1}, range(3)]
for item in samples:
    print(f"{item!r:12} {type(item).__name__}")

print((255).bit_length(), (2.5).is_integer(), (3 + 4j).conjugate())   # even literals have methods
```

```output
42           int
3.14         float
(2+3j)       complex
True         bool
'text'       str
b'raw'       bytes
None         NoneType
[1]          list
(1,)         tuple
{'k': 1}     dict
{1}          set
range(0, 3)  range
8 False (3-4j)
```

A realistic use is inspecting data that arrives as JSON text. The `json` module maps JSON onto these types (`true` becomes `True`, `null` becomes `None`):

```python
import json

text = '{"id": 17, "score": 0.93, "label": "spam", "is_valid": true, "note": null, "tokens": [12, 7, 9]}'
record = json.loads(text)
print({key: type(value).__name__ for key, value in record.items()})   # a loop that builds a dict
```

```output
{'id': 'int', 'score': 'float', 'label': 'str', 'is_valid': 'bool', 'note': 'NoneType', 'tokens': 'list'}
```

> [!WARNING]
> Python has no `char` and no `byte` value type: indexing a `str` gives a `str` of length 1, but indexing `bytes` gives an `int`. There is no `long` or `short` either, and a Python `int` is not a C `int`, because it never overflows (chapter 4).

> [!IMPORTANT]
> Interview question (E1): "What are Python's built-in primitive types?" Answer: Python has no primitives in the Java sense, because every value is an object. The basic value types are `int`, `float`, `complex`, `bool`, `str`, `bytes` and `NoneType`; the built-in containers are `list`, `tuple`, `dict`, `set` and `frozenset` (plus `range` and `bytearray`). Name which are immutable.

### Integers, floats, complex numbers and numeric literals

An `int` is a whole number of unlimited size (chapter 4 shows how). A `float` stores a number with a fractional part in binary and is approximate. A `complex` holds a real and an imaginary part and is written with a `j` suffix (`3 + 4j`); signal processing, such as Fourier transforms, uses it. When types mix in arithmetic, Python widens the narrower operand: `int` with `float` gives `float`, and anything with `complex` gives `complex`. A **literal** is a value written directly in the code, and one quantity can be written several ways, like 255, `0xFF` and `0b11111111`. The next block shows the forms:

```python
big = 1_000_000          # underscores are ignored: they only help human eyes
mask = 0xFF              # hexadecimal (base 16)
perms = 0o755            # octal (base 8)
flags = 0b1010           # binary (base 2)
tiny = 1.5e-3            # scientific notation: 1.5 * 10**-3
z = 3 + 4j               # complex: real part 3, imaginary part 4

print(big, mask, perms, flags, tiny)
print(z.real, z.imag, abs(z), z.conjugate(), z * z)
print(type(2 * 3).__name__, type(1 + 1.0).__name__, type(1 + 1j).__name__)
```

```output
1000000 255 493 10 0.0015
3.0 4.0 5.0 (3-4j) (-7+24j)
int float complex
```

Binary and hexadecimal literals appear whenever you work with flags, bytes or colors. Bitwise operators (`|` combines bits, `&` tests them) get their own treatment in chapter 5.

```python
READ, WRITE, EXECUTE = 0b100, 0b010, 0b001      # permission flags, one bit each

mode = READ | WRITE                             # combine flags with bitwise OR
print(f"{mode:03b}", bool(mode & WRITE), bool(mode & EXECUTE))

hex_color = "1e90ff"
red = int(hex_color[0:2], 16)                   # two hex digits give 0..255
green = int(hex_color[2:4], 16)
blue = int(hex_color[4:6], 16)
print(red, green, blue)

print(f"{1234567:,}", f"{1234567:_}", f"{255:#x}", f"{0.256:.1%}")   # f-string formats: chapter 10
```

```output
110 True False
30 144 255
1,234,567 1_234_567 0xff 25.6%
```

> [!WARNING]
> A leading zero does not mean octal: `0777` is a `SyntaxError` (write `0o777`), while the text `"010"` converts to the decimal number 10. Underscores must sit between digits (`1__0` and `1_` are errors).

> [!IMPORTANT]
> Interview question (E1 follow-up): "Is there a limit on the size of a Python integer?" Answer: no, `int` has arbitrary precision and is limited only by memory (chapter 4), while `float` is a 64-bit double with about 15 to 17 significant decimal digits.

### Division, floor division and modulo: `/`, `//`, `%` and `divmod` (E4)

Three operators answer three questions about sharing 7 cookies between 2 children. `/` asks "what is the exact quotient?" (3.5 cookies each). `//`, **floor division**, asks "how many whole cookies each?" (3). `%`, the **modulo** or remainder, asks "how many are left over?" (1). `divmod(a, b)` returns `(a // b, a % b)` in one call. The result of `/` is always a `float`, even for `6 / 3`.

The quick checks below are REPL transcripts (a `pycon` block). Pay attention to the negative numbers:

```pycon
>>> 7 / 2, 7 // 2, 7 % 2
(3.5, 3, 1)
>>> -7 / 2, -7 // 2, -7 % 2
(-3.5, -4, 1)
>>> 7 // -2, 7 % -2
(-4, -1)
>>> divmod(-7, 2)
(-4, 1)
```

Two rules explain every result. `//` **floors**: it rounds toward negative infinity, not toward zero, so `-3.5` becomes `-4`. `%` takes the **sign of the divisor** (the right operand), and the two operators always satisfy `a == (a // b) * b + a % b`. C, Java and JavaScript instead truncate toward zero, so `-7 % 2` is `-1` there. The table compares the Python results with `int(a / b)` (truncation) and `math.fmod` (the C-style remainder):

```python
import math

print("  a   b |  a//b  a%b | int(a/b)  fmod")
for a, b in [(7, 2), (-7, 2), (7, -2), (-7, -2)]:
    q, r = divmod(a, b)
    assert a == q * b + r                      # the identity that ties // and % together
    print(f"{a:>3} {b:>3} | {q:>5} {r:>4} | {int(a / b):>8} {math.fmod(a, b):>5}")
```

```output
  a   b |  a//b  a%b | int(a/b)  fmod
  7   2 |     3    1 |        3   1.0
 -7   2 |    -4    1 |       -3  -1.0
  7  -2 |    -4   -1 |       -3   1.0
 -7  -2 |     3   -1 |        3  -1.0
```

Why Python chose this: with a positive divisor `%` is never negative, which makes wrap-around arithmetic and splitting work correctly. Typical jobs are converting seconds to hours, planning batches and stepping around a ring buffer:

```python
def to_hms(total_seconds):
    minutes, seconds = divmod(total_seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return hours, minutes, seconds


def batch_plan(n_items, batch_size):
    full_batches, leftover = divmod(n_items, batch_size)
    total_batches = -(-n_items // batch_size)      # ceiling division without floats
    return full_batches, leftover, total_batches


print(to_hms(3725))
print(batch_plan(10, 4))                           # 2 full batches, 2 items left, 3 batches in all
slots = 5                                          # a ring of 5 slots
print((0 - 1) % slots, (4 + 1) % slots)            # before slot 0 comes slot 4; after slot 4 comes 0
```

```output
(1, 2, 5)
(2, 2, 3)
4 0
```

> [!WARNING]
> All three operators raise `ZeroDivisionError` when the right operand is zero, floats included (NumPy, by contrast, returns `inf` or `nan` with a warning). And `/` converts both sides to `float`, so for large integers use `//`: `int(a / b)` silently loses digits, as the next lines show.

```python
print(10**20 // 3)           # exact integer arithmetic
print(int(10**20 / 3))       # went through a float and lost digits
```

```output
33333333333333333333
33333333333333331968
```

> [!IMPORTANT]
> Interview question (E4): "What is the difference between `/`, `//` and `%`?" Answer: `/` is true division and always returns a float; `//` is floor division and rounds toward negative infinity; `%` is the remainder and takes the sign of the divisor, with `a == (a // b) * b + a % b`. Be ready to evaluate `-7 // 2` (`-4`) and `-7 % 2` (`1`).

### Powers, rounding and the `math` module

`**` raises a number to a power (`pow(x, y)` is the same). A negative exponent gives a `float`. `**` binds more tightly than a minus sign on its left, so `-2 ** 2` means `-(2 ** 2)`. `abs()` returns the magnitude. `round(x)` rounds to the nearest integer, and an exact tie goes to the even neighbor: `round(2.5)` is `2` and `round(3.5)` is `4`. This is called **banker's rounding** (round half to even). Always rounding ties up would favor one side, like a scale that reads a little high every time, so ties go to the even neighbor. `round(x, n)` keeps `n` decimal places, and a negative `n` rounds to tens, hundreds and so on.

```python
print(2 ** 10, 2 ** -1, 10 ** 2, -2 ** 2, (-2) ** 2)
print(round(0.5), round(1.5), round(2.5), round(3.5))        # ties go to the even neighbor
print(round(1234.5678, 2), round(1234.5678, -2), round(1250, -2))
```

```output
1024 0.5 100 -4 4
0 2 2 4
1234.57 1200.0 1200
```

Four related functions turn a float into an integer in different ways. `int()` and `math.trunc` cut toward zero, `math.floor` goes down, `math.ceil` goes up, and `round` goes to the nearest. The difference shows on negative numbers and ties:

```python
import math

print("     x floor ceil trunc round")
for x in [-2.5, -0.5, 0.5, 2.5, 2.6]:
    print(f"{x:>6} {math.floor(x):>5} {math.ceil(x):>4} {math.trunc(x):>5} {round(x):>5}")
```

```output
     x floor ceil trunc round
  -2.5    -3   -2    -2    -2
  -0.5    -1    0     0     0
   0.5     0    1     0     0
   2.5     2    3     2     2
   2.6     2    3     2     3
```

The `math` module holds the numeric toolbox: roots, logarithms, trigonometry, `gcd`, `comb`, `prod`, and vector helpers. Comparing two embeddings (lists of floats that represent meaning) is the classic AI use:

```python
import math

a, b = [1.0, 2.0, 2.0], [2.0, 0.0, 1.0]
cosine = math.sumprod(a, b) / (math.hypot(*a) * math.hypot(*b))   # sumprod: Python 3.12+
print(round(cosine, 4), math.dist(a, b))                          # similarity and distance
print(math.isqrt(10**30), math.gcd(12, 18), math.comb(5, 2), math.prod([1, 2, 3, 4]))
```

```output
0.5963 2.449489742783178
1000000000000000 6 10 24
```

> [!WARNING]
> `round(2.675, 2)` gives `2.67`, not the `2.68` you might expect. The float closest to 2.675 is slightly below it (chapter 4), so there is no tie to break. The official documentation warns about this explicitly. Also remember that `round(x)` returns an `int`, while `round(x, 0)` returns a `float`. For money, round with `Decimal` and an explicit rounding mode.

```python
from decimal import Decimal, ROUND_HALF_UP

print(round(2.675, 2))                                                      # 2.67
print(Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))   # 2.68
print(round(2.5), round(2.5, 0), type(round(2.5)).__name__, type(round(2.5, 0)).__name__)
```

```output
2.67
2.68
2 2.0 int float
```

> [!TIP]
> Prefer `math.isqrt` for exact integer square roots of any size, `math.fsum` for float sums (chapter 4) and `math.isclose` for float comparisons (chapter 4). `math.sqrt(-1)` raises `ValueError`; the `cmath` module handles complex results.

> [!IMPORTANT]
> Interview question: "What does `round(2.5)` return?" Answer: `2`. Python rounds exact halves to the nearest even number (banker's rounding), so `round(3.5)` is `4`. It also surprises people that `round(2.675, 2)` is `2.67` because of binary representation.

### Booleans and `None`

`True` and `False` are the only two objects of type `bool`, and `bool` is a **subclass** of `int` (a type built on top of another one; tutorial 05 covers inheritance): `True` behaves like `1` and `False` like `0`. `None` is the single object of type `NoneType` and means "no value". It is what a function returns when it never reaches a `return` statement. Three different ideas, three different objects: `False` means "no", `0` means "the number zero", and `None` means "nothing here".

```python
print(True + True, True * 10, False + 5)
print(isinstance(True, int), type(True).__name__)
print(sum([True, False, True, True]))            # counts how many are true
print(None is None, type(None).__name__)
print(bool(0), bool(""), bool([]), bool(None), bool("False"))
```

```output
2 10 5
True bool
3
True NoneType
False False False False True
```

Counting comparisons is the standard way to compute an accuracy metric, and a function that forgets its `return` quietly produces `None`:

```python
predictions = ["cat", "dog", "cat", "bird", "dog"]
labels = ["cat", "dog", "dog", "bird", "dog"]

correct = 0
for predicted, actual in zip(predictions, labels):
    correct += predicted == actual               # True adds 1, False adds 0
print(correct, correct / len(labels))


def first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n                             # no return at the end: the function gives back None


print(first_even([1, 3, 4]), first_even([1, 3]))
print([3, 1, 2].sort())                          # sort() changes the list in place and returns None
```

```output
4 0.8
4 None
None
```

> [!WARNING]
> Because `True == 1` and `hash(True) == hash(1)`, the keys `1`, `True` and `1.0` are one and the same dictionary key. `isinstance(True, int)` is also `True`, so a validator that means "an integer" must reject `bool` explicitly. The documentation recommends converting with `int()` instead of relying on the subclass relationship.

```python
print({1: "a", True: "b", 1.0: "c"})             # one key, last value wins


def parse_count(value):
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("count must be an int")
    return value


print(parse_count(3))
try:
    parse_count(True)
except TypeError as exc:
    print("rejected:", exc)
```

```output
{1: 'c'}
3
rejected: count must be an int
```

> [!IMPORTANT]
> Interview question (E1 follow-up): "Is `bool` a separate type?" Answer: yes, but it subclasses `int`, so `True + True == 2`, `isinstance(True, int)` is `True` and `type(True) is bool`. Test `is None` for missing values and never `== None` (chapter 2).

### Text and bytes in one minute

A `str` holds **text**: a sequence of Unicode characters. A `bytes` object holds **raw 8-bit values**. Files, networks and APIs carry bytes, so text must be **encoded** into bytes (`str.encode`) and bytes **decoded** back into text (`bytes.decode`) with an agreed **encoding**; UTF-8 is the standard choice. Think of text as a message and bytes as that message written down in a particular alphabet. Tutorial 03 covers strings in depth. The example uses the escape `\u00e9` (the single character e-acute) so the output stays ASCII:

```python
text = "caf\u00e9"                 # \u00e9 is one character: e with an acute accent
data = text.encode("utf-8")        # text -> bytes
print(len(text), len(data), data)
print(data.decode("utf-8") == text)
print(type(text[0]).__name__, type(data[0]).__name__, data[0])
```

```output
4 5 b'caf\xc3\xa9'
True
str int 99
```

Characters and bytes are different units, and limits in APIs are often counted in bytes or tokens, not characters:

```python
def fits_payload(text, max_bytes):
    return len(text.encode("utf-8")) <= max_bytes


message = "caf\u00e9 " * 3
print(len(message), len(message.encode("utf-8")))
print(fits_payload(message, 20), fits_payload(message, 15))
```

```output
15 18
True False
```

> [!WARNING]
> Python 3 never mixes the two types implicitly: `"id: " + b"17"` raises `TypeError`. Always say which encoding you mean, and pass `encoding="utf-8"` when you open text files.

> [!IMPORTANT]
> Interview question: "What is the difference between `str` and `bytes`?" Answer: `str` is Unicode text, `bytes` is a sequence of integers 0 to 255; convert with `encode` and `decode`, and always name the encoding.

### Type conversion and parsing text

Think of a customs desk: each conversion function is a checkpoint that lets a value through in the new form or rejects it. The conversion functions carry the name of the type: `int()`, `float()`, `str()`, `bool()`, `complex()`. Python converts implicitly only between numbers (`int` to `float` to `complex` inside arithmetic). Everything else needs an explicit call. `int()` cuts floats toward zero, strips surrounding whitespace in text, accepts single underscores, and takes an optional base (base 0 reads a `0x`, `0o` or `0b` prefix).

```python
print(int("42") + 1, float("3.5") * 2, str(7) + "!", int(3.99), int(-3.99))
print(int("  42\n"), int("1_000"), int("ff", 16), int("0b101", 0), float("1e3"))
print(bool("0"), bool(0), int(True), float(10))
```

```output
43 7.0 7! 3 -3
42 1000 255 5 1000.0
True False 1 10.0
```

Bad input fails loudly, and the type of the failure tells you what went wrong. A `ValueError` means the type was acceptable but the content was not (`"forty-two"`). A `TypeError` means the type itself cannot be converted (`None`):

```python
for text in ["42", "4.2", "forty-two", "", "1,000"]:
    try:
        print(repr(text), "->", int(text))
    except ValueError:
        print(repr(text), "-> ValueError")

for bad in (None, [1, 2]):
    try:
        int(bad)
    except TypeError:
        print(type(bad).__name__, "-> TypeError")
```

```output
'42' -> 42
'4.2' -> ValueError
'forty-two' -> ValueError
'' -> ValueError
'1,000' -> ValueError
NoneType -> TypeError
list -> TypeError
```

Data from files, command lines and APIs is text, so real programs wrap conversion in a small, defensive parser. `float()` also accepts `"nan"` and `"inf"`, which would poison later statistics, so the parser rejects non-finite values:

```python
import math


def parse_float(text, default=None):
    """Convert text to a finite float, or return default."""
    try:
        value = float(text)
    except (TypeError, ValueError):
        return default
    return value if math.isfinite(value) else default


rows = ["0.75", " 1e-3 ", "n/a", "", "nan", "inf", None, "1_000.5"]
print([parse_float(row) for row in rows])      # a list comprehension: a loop that builds a list
```

```output
[0.75, 0.001, None, None, None, None, None, 1000.5]
```

> [!WARNING]
> `int()` accepts any Unicode decimal digit, not only `0` to `9`, so validating input with `int()` alone admits look-alike digits. `bool("False")` is `True` because any non-empty string is true, and `int("3.0")` fails: go through `float` first.

```python
arabic_three = "\u0663"          # ARABIC-INDIC DIGIT THREE
print(int(arabic_three), arabic_three.isdecimal(), arabic_three.isascii())
```

```output
3 True False
```

> [!IMPORTANT]
> Interview question: "What is the difference between `ValueError` and `TypeError` when converting?" Answer: `int("abc")` raises `ValueError` (right type, bad content); `int(None)` raises `TypeError` (the type cannot be converted at all). Also note that `int(-3.99)` is `-3`: conversion truncates, it does not round.

### `Decimal` and `Fraction`: exact numbers, a first look

`float` is fast but stores numbers in binary, so many decimal fractions are approximate (chapter 4 explains why). The standard library offers two exact alternatives. `decimal.Decimal` does decimal arithmetic like pencil and paper, which suits money. `fractions.Fraction` keeps an exact ratio of two integers. A binary ruler cannot mark 0.1 exactly, a decimal ruler can, and a fraction needs no ruler at all.

```python
from decimal import Decimal
from fractions import Fraction

print(0.1 + 0.2 == 0.3)                                      # float: False
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))     # Decimal: True
print(Fraction(1, 10) + Fraction(2, 10) == Fraction(3, 10))  # Fraction: True
print(Decimal("1.10") + Decimal("2.20"), Fraction(1, 3) + Fraction(1, 6))
```

```output
False
True
True
3.30 1/2
```

A thousand line items of 0.10 each show the difference at business scale:

```python
from decimal import Decimal

prices = ["0.10"] * 1000          # prices arrive as text from a file or an API

float_total = 0.0
for price in prices:
    float_total += float(price)

decimal_total = Decimal("0")
for price in prices:
    decimal_total += Decimal(price)

print(float_total)
print(decimal_total)
print(decimal_total == Decimal("100.00"))
```

```output
99.9999999999986
100.00
True
```

> [!WARNING]
> Create a `Decimal` from a **string**, never from a float: `Decimal(0.1)` faithfully copies the float's binary error (chapter 4 prints the digits). A `Decimal` also refuses to mix with `float` in arithmetic and raises `TypeError`.

> [!IMPORTANT]
> Interview question (H1 preview): "How would you store a price?" Answer: as an integer number of the smallest unit (cents) or as a `Decimal` created from a string, never as a `float`; chapter 4 explains the reason and the rounding modes.

## 4. Floating-point numbers and big integers in depth (Advanced)

Two README questions need internals: why `0.1 + 0.2 != 0.3` and how to compare floats safely (H1), and how Python stores integers of any size (H3). This chapter answers both from the bit layout up, and shows the tools that production code uses: `math.isclose`, `math.fsum`, `decimal`, `fractions` and `pow` with a modulus.

### How a float is stored: IEEE 754 binary64

A Python `float` is a 64-bit number in the IEEE 754 **binary64** format, the "double" of C, Java and JavaScript. The 64 bits are one **sign** bit, 11 **exponent** bits and 52 **fraction** bits. It is scientific notation in base 2: the value is `(-1)**sign * 1.fraction * 2**(exponent - 1023)`, where the leading `1.` is implied. A float therefore keeps 53 significant bits, about 15 to 17 decimal digits. Think of scientific notation with a fixed number of digits: you can write 6.02e23 and 6.03e23 but nothing in between, and the gaps between neighbors grow with the size of the number.

```python
import struct


def bits(x):
    raw = int.from_bytes(struct.pack(">d", x), "big")      # the 8 bytes of the float as one integer
    text = format(raw, "064b")
    return f"{text[0]} {text[1:12]} {text[12:]}"           # sign, exponent, fraction


print(bits(1.0))
print(bits(0.5))
print(bits(0.1))
print((0.1).hex(), (1.0).hex(), (-2.0).hex())              # hexadecimal form: exact and compact
```

```output
0 01111111111 0000000000000000000000000000000000000000000000000000
0 01111111110 0000000000000000000000000000000000000000000000000000
0 01111111011 1001100110011001100110011001100110011001100110011010
0x1.999999999999ap-4 0x1.0000000000000p+0 -0x1.0000000000000p+1
```

`0x1.999999999999ap-4` reads "1.999999999999a in base 16, times 2 to the power -4". The fraction of 0.1 is the repeating pattern `1001 1001 ...` cut off and rounded, and that cut-off is where the error comes from. `math.ulp(x)` (unit in the last place) gives the gap to the next float, and `sys.float_info` collects the constants of the format:

```python
import math
import sys

info = sys.float_info
print(info.mant_dig, info.dig, info.epsilon)       # significant bits, safe decimal digits, gap above 1.0
for x in (1.0, 1_000.0, 1e16):
    print(x, math.ulp(x))                          # the gap to the next float grows with x

print(float(2**53) + 1 == float(2**53))            # beyond 2**53 floats skip integers
print(2**53 + 1 == float(2**53 + 1))               # int-versus-float comparison is exact: the int is larger
```

```output
53 15 2.220446049250313e-16
1.0 2.220446049250313e-16
1000.0 1.1368683772161603e-13
1e+16 2.0
True
False
```

> [!WARNING]
> Above 2**53 a float cannot hold every integer. A 64-bit identifier that travels through a `float`, or through JavaScript (whose numbers are doubles) via JSON, can silently change, which is why many APIs send large ids as strings. Machine-learning frameworks often use 32-bit floats (24 significant bits, about 7 decimal digits) or smaller, so rounding effects there are far larger.

> [!IMPORTANT]
> Interview question (H1): "How are floats stored?" Answer: IEEE 754 binary64 with 1 sign bit, 11 exponent bits and 52 fraction bits (53 significant bits including the implied leading 1). Only some numbers are representable, and the spacing grows with magnitude. The gap above 1.0, machine epsilon, is about 2.2e-16.

### Why `0.1 + 0.2 != 0.3` (H1)

The decimal fraction 0.1 is 1/10. In binary, 1/10 is an infinite repeating fraction (`0.000110011...`), just as 1/3 is `0.333...` in decimal, so no finite number of bits can hold it. Python stores the nearest 53-bit value, which is slightly larger than 0.1. The stored 0.2 is slightly larger than 0.2 too, and their sum, rounded to a float again, lands on the float just above the one nearest to 0.3. This is not a Python bug: C, Java, JavaScript and every IEEE 754 machine give the same answer.

Python's `repr` prints the **shortest** decimal string that converts back to the same float (`sys.float_repr_style` is `'short'`, the behavior since Python 3.1). That is why `0.1` looks exact when it is not. `Decimal` and `as_integer_ratio` reveal the true stored values:

```python
import sys
from decimal import Decimal

print(0.1 + 0.2, 0.1 + 0.2 == 0.3, sys.float_repr_style)
print(Decimal(0.1))                  # the exact value stored for "0.1"
print(Decimal(0.2))
print(Decimal(0.1 + 0.2))            # the sum is the float just above ...
print(Decimal(0.3))                  # ... the float nearest to 0.3
print((0.1).as_integer_ratio())      # 0.1 is really this fraction
```

```output
0.30000000000000004 False short
0.1000000000000000055511151231257827021181583404541015625
0.200000000000000011102230246251565404236316680908203125
0.3000000000000000444089209850062616169452667236328125
0.299999999999999988897769753748434595763683319091796875
(3602879701896397, 36028797018963968)
```

The same effect appears whenever probabilities or weights are accumulated: a distribution that "should" sum to 1 fails an exact test.

```python
probs = [0.1] * 10                   # ten equally likely outcomes
total = 0.0
for p in probs:
    total += p

print(total, total == 1.0)
print(abs(total - 1.0) < 1e-9)       # a tolerance passes; the next concept does this properly
```

```output
0.9999999999999999 False
True
```

> [!WARNING]
> Only fractions whose denominator is a power of two (0.5, 0.25, 0.375) are exact in binary. Most short decimal fractions (0.1, 0.01, 2.675) are not. Printing fewer digits (`f"{x:.2f}"`) hides the error without removing it, and rounding both sides before `==` fails at rounding boundaries.

> [!IMPORTANT]
> Interview question (H1): "Why does `0.1 + 0.2 != 0.3`? How do you compare floats safely?" Answer: 0.1, 0.2 and 0.3 have no exact binary representation, so the stored values carry tiny errors and the sum is `0.30000000000000004`. Compare with `math.isclose` (a relative tolerance, plus an absolute one near zero), or use `Decimal` or `Fraction` when exact decimal or rational arithmetic is required.

### Comparing floats safely: `math.isclose`

Because results carry tiny errors, compare floats for "close enough" instead of equality. `math.isclose(a, b, rel_tol=1e-09, abs_tol=0.0)` is true when `abs(a - b) <= max(rel_tol * max(abs(a), abs(b)), abs_tol)`. The **relative** tolerance scales with the size of the numbers, so it suits huge and tiny values alike, like accepting an error of a millimeter on a table but not on a microchip. The **absolute** tolerance is needed near zero, where a relative test has nothing to scale against. The function is documented in [math.isclose](https://docs.python.org/3/library/math.html#math.isclose).

```python
import math

print(0.1 + 0.2 == 0.3, math.isclose(0.1 + 0.2, 0.3))
print(math.isclose(1e10, 1e10 + 1))              # a difference of 1 is tiny next to 1e10
print(math.isclose(1.0, 1.0000001))              # relative difference 1e-7 is above the 1e-9 default
print(math.isclose(1e-10, 0.0))                  # near zero a relative test cannot work ...
print(math.isclose(1e-10, 0.0, abs_tol=1e-9))    # ... so supply an absolute tolerance
```

```output
False True
True
False
False
True
```

A fixed "epsilon" such as `abs(a - b) < 1e-9` is the usual home-made version, and it fails in both directions:

```python
import math

neighbors = (1e20, 1e20 + 16384.0)               # adjacent floats: one ulp apart
tiny = (1e-12, 2e-12)                            # one value is twice the other

print(abs(neighbors[0] - neighbors[1]) < 1e-9, math.isclose(*neighbors))
print(abs(tiny[0] - tiny[1]) < 1e-9, math.isclose(*tiny))


def mean(values):
    return sum(values) / len(values)


assert math.isclose(mean([0.1, 0.2, 0.3, 0.4]), 0.25)     # a unit test with a tolerance
```

```output
False True
True False
```

> [!WARNING]
> The default `abs_tol` is `0.0`, so `math.isclose(x, 0.0)` is false for every `x` that is not exactly zero. `isclose` is not transitive (a close to b and b close to c does not make a close to c), `nan` is never close to anything, itself included, and infinities are close only to themselves. Pick tolerances from the problem, for example 1e-4 for a metric reported to four decimals.

> [!TIP]
> In test suites use `math.isclose` or `pytest.approx` (tutorial 11). Do not use floats as dictionary keys or set members when "equal" should mean "close"; round to a fixed number of places or use integers.

> [!IMPORTANT]
> Interview question (H1, second half): "How do you compare floats safely?" Answer: never with `==`; use `math.isclose(a, b, rel_tol=..., abs_tol=...)`, and give an `abs_tol` whenever one side can be zero.

### Accumulated error: a loop, `sum()` and `math.fsum`

Every float addition rounds its exact result to the nearest representable value, so errors pile up as you add many numbers. Adding a tiny number to a huge one can lose it completely, because it falls inside the gap between neighbors. `math.fsum` avoids this by keeping several exact partial sums and rounding only once at the end. Compare counting coins into a jar and rounding to the nearest dollar after every coin with keeping a ledger and rounding once.

```python
import math


def loop_sum(values):
    total = 0.0
    for value in values:
        total += value
    return total


for n in (10, 1_000, 1_000_000):
    values = [0.1] * n
    print(n, loop_sum(values), sum(values), math.fsum(values))
```

```output
10 0.9999999999999999 1.0 1.0
1000 99.9999999999986 100.0 100.0
1000000 100000.00000133288 100000.0 100000.0
```

> [!NOTE]
> Python 3.12 changed `sum()` for floats to a compensated algorithm ("higher accuracy and better commutativity on most builds", says the [documentation](https://docs.python.org/3/builtins/functions.html#sum)). On Python 3.11 and older, `sum([0.1] * 10)` prints `0.9999999999999999`, like the loop. The examples here are tested on 3.12 and later; code that must also run on older versions should call `math.fsum`.

Order matters for a plain loop. A dataset that is summed in shards or batches arriving in a different order gives a different total, which makes experiments hard to reproduce:

```python
import math
import random


def loop_sum(values):
    total = 0.0
    for value in values:
        total += value
    return total


random.seed(0)
losses = [random.uniform(0, 1) * 10 ** random.randint(-8, 8) for _ in range(10_000)]
shuffled = losses[:]
random.shuffle(shuffled)

print(loop_sum(losses) == loop_sum(shuffled))      # a naive loop: the order changes the answer
print(math.fsum(losses) == math.fsum(shuffled))    # fsum: the same result in any order
```

```output
False
True
```

> [!WARNING]
> Subtracting two large, nearly equal numbers, called **catastrophic cancellation**, leaves only rounding noise. The textbook shortcut for variance (mean of squares minus square of the mean) shows it. The true variance of the data below is 22.5.

```python
import statistics

data = [1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]
n = len(data)
naive = sum(x * x for x in data) / n - (sum(data) / n) ** 2     # sum of squares: a loop inside the call (chapter 7)
print(naive, statistics.pvariance(data))
```

```output
0.0 22.5
```

Compute variance from deviations from the mean (`statistics.pvariance`, or Welford's one-pass algorithm) instead of subtracting two huge numbers.

> [!IMPORTANT]
> Interview question (H1 follow-up): "How do you add many floats accurately?" Answer: use `math.fsum` (exactly rounded) or compensated summation; a plain loop accumulates error and depends on the order of the data.

### `Decimal` and `Fraction` in depth

`decimal.Decimal` works like a calculator that does arithmetic in base 10, digit by digit, as you do on paper, so 0.1 is exact. Arithmetic results are rounded to the **context**, a settings object that holds the precision (28 significant digits by default) and the rounding mode (`ROUND_HALF_EVEN` by default). `localcontext()` changes the context temporarily. The constructor is always exact; only arithmetic rounds.

```python
from decimal import Decimal, getcontext, localcontext

print(getcontext().prec, getcontext().rounding)
print(Decimal(1) / Decimal(7))
with localcontext() as ctx:                  # a temporary copy of the settings
    ctx.prec = 5
    print(Decimal(1) / Decimal(7))
print(Decimal(1) / Decimal(7))               # the original settings are back
```

```output
28 ROUND_HALF_EVEN
0.1428571428571428571428571429
0.14286
0.1428571428571428571428571429
```

`quantize()` rounds to a fixed number of decimal places, the usual way to round prices and taxes. The rounding mode matters at exact ties: `ROUND_HALF_EVEN` is the default, and many tax rules demand `ROUND_HALF_UP`:

```python
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_EVEN, ROUND_HALF_UP

CENT = Decimal("0.01")
modes = (ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_DOWN)

print("value  half-even  half-up  down")
for text in ("2.665", "2.675", "2.685"):
    a, b, c = (Decimal(text).quantize(CENT, rounding=mode) for mode in modes)
    print(f"{text}  {a:>9}  {b:>7}  {c:>4}")
```

```output
value  half-even  half-up  down
2.665       2.66     2.67  2.66
2.675       2.68     2.68  2.67
2.685       2.68     2.69  2.68
```

A short invoice applies it: prices arrive as text, the sum stays exact, and the tax is rounded once, half up:

```python
from decimal import Decimal, ROUND_HALF_UP

prices = [Decimal("49.99"), Decimal("7.50"), Decimal("19.95")]
subtotal = sum(prices)                                   # Decimal sums stay exact
tax = (subtotal * Decimal("0.0825")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
print(subtotal, tax, subtotal + tax)
```

```output
77.44 6.39 83.83
```

`fractions.Fraction` keeps an exact ratio of two integers, always in lowest terms, and `limit_denominator()` finds the closest simple fraction:

```python
import math
from fractions import Fraction

at_least_one_six = 1 - (1 - Fraction(1, 6)) ** 3     # three dice rolls: the exact probability
print(at_least_one_six, float(at_least_one_six))
print(Fraction(math.pi).limit_denominator(100), Fraction(math.pi).limit_denominator(1000))

harmonic = sum(Fraction(1, k) for k in range(1, 31))   # 1 + 1/2 + ... + 1/30, computed exactly
print(harmonic, len(str(harmonic.denominator)))
```

```output
91/216 0.4212962962962963
311/99 355/113
9304682830147/2329089562800 13
```

> [!WARNING]
> A `Decimal` built from a float copies its binary error (`Decimal(0.1)` printed the digits earlier in this chapter). `Decimal` and `float` do not mix in arithmetic (`TypeError`), and `Decimal("0.1") == 0.1` is `False` because the comparison is exact. Exact fractions grow: the harmonic sum above already has a 13-digit denominator. Both types are slower than `float`. By default `Decimal(1) / 0` raises `DivisionByZero` and `Decimal("abc")` raises `InvalidOperation`.

> [!TIP]
> Keep money as `Decimal` in Python, as `NUMERIC` in databases and as strings in JSON, and never pass it through `float`. Use `Fraction` for exact tests and small rational problems, and `float` for bulk numeric work.

> [!IMPORTANT]
> Interview question: "When would you use `Decimal` or `Fraction` instead of `float`?" Answer: `Decimal` when decimal rounding rules matter (money, taxes), `Fraction` for exact rational results, `float` for speed where small relative errors are acceptable.

### `inf` and `nan`: the special float values

IEEE 754 reserves bit patterns for **infinity** (`inf`, `-inf`) and **not a number** (`nan`). They appear when arithmetic overflows (`1e308 * 10`), when an undefined operation runs (`inf - inf`, `0 * inf`) and when you parse the text `"nan"` or read data produced by other tools. Python raises exceptions for several operations that return `inf` or `nan` in other languages (`1 / 0.0`, `math.sqrt(-1)`), but special values still enter through overflow, parsing, C libraries and data files. `nan` is like an error light on a sensor: it is not a reading, and it never matches another reading, not even another error light. Its defining property is that it is not equal to anything, itself included.

```python
import math

inf = float("inf")
nan = float("nan")
print(inf > 10**308, inf + 1, inf - inf, inf * 0)
print(nan == nan, nan != nan, nan < 1, nan > 1)
print(math.isnan(nan), math.isinf(inf), math.isfinite(1e308))
print(1e308 * 10, 0.0 == -0.0, math.copysign(1, -0.0))      # overflow gives inf; zero has a sign
```

```output
True inf nan nan
False True False False
True True True
inf True -1.0
```

In training and evaluation code the useful pattern is to fail fast when a loss stops being finite:

```python
import math


def check_loss(step, loss):
    if not math.isfinite(loss):
        raise ValueError(f"loss is {loss} at step {step}")
    return loss


for step, loss in enumerate([0.9, 0.7, float("nan")]):
    try:
        check_loss(step, loss)
        print(step, "ok")
    except ValueError as exc:
        print("stop:", exc)
```

```output
0 ok
1 ok
stop: loss is nan at step 2
```

> [!WARNING]
> `nan` breaks every operation that relies on ordering or equality: `max` and `min` depend on argument order, and the `in` operator tests identity before equality, so the same `nan` object is "found" while an equal-looking one is not.

```python
nan = float("nan")
print(max(1, nan), max(nan, 1))                          # the result depends on argument order
print(nan in [nan], float("nan") in [float("nan")])      # `in` tests identity first, then ==
```

```output
1 nan
True False
```

Sorting with a `nan` has no defined result, and it even changed between Python versions:

```python
nan = float("nan")
print(sorted([nan, 3.0, 1.0, 2.0]))
```

Python 3.12 prints:

<!-- py: <3.13 -->
```output
[nan, 1.0, 2.0, 3.0]
```

Python 3.13 and later print:

<!-- py: 3.13+ -->
```output
[1.0, nan, 2.0, 3.0]
```

Filter `nan` out explicitly (`[x for x in data if not math.isnan(x)]`) before sorting or ranking. In JSON, `json.dumps(float("nan"))` writes `NaN`, which is not valid JSON; pass `allow_nan=False` to make it raise `ValueError` instead.

> [!IMPORTANT]
> Interview question: "How do you test for `nan`?" Answer: `math.isnan(x)` (or `x != x`), never `x == nan`; use `math.isfinite` to reject both `nan` and the infinities.

### How Python stores arbitrarily large integers (H3)

A Python `int` has no fixed size. CPython stores it as a sign plus a variable-length array of **digits** in base 2**30. Each digit sits in a 32-bit slot but holds 30 bits, so the product of two digits plus a carry still fits in a 64-bit machine word. A bigger number simply uses more digits, so the only limit is memory. This kind of number is called a **bignum**, or arbitrary-precision integer. [`sys.int_info`](https://docs.python.org/3/library/sys.html#sys.int_info) reports the layout of your build, and `sys.getsizeof` shows the cost: a fixed header plus 4 bytes per digit. Imagine a numeral system whose single "digit" has over a billion symbols, with as many digit slots as the number needs.

```python
import sys

bits_per_digit = sys.int_info.bits_per_digit
print(bits_per_digit, sys.int_info.sizeof_digit)

print("bits  digits  bytes")
for exponent in (0, 29, 30, 60, 90, 1000, 10_000):
    n = 2 ** exponent
    digits = max(1, -(-n.bit_length() // bits_per_digit))      # ceiling division
    print(f"{n.bit_length():>5} {digits:>7} {sys.getsizeof(n):>6}")
```

```output
30 4
bits  digits  bytes
    1       1     28
   30       1     28
   31       2     32
   61       3     36
   91       4     40
 1001      34    160
10001     334   1360
```

A one-digit `int` takes 28 bytes on the 64-bit CPython builds used for this tutorial: a 24-byte header plus one 4-byte digit. Every further 30 bits add 4 bytes, so memory grows linearly with the number of digits. Exact big integers make results such as factorials trivial, where a float would round:

```python
import math

exact = math.factorial(25)
print(exact, float(exact))
print(int(float(exact)) == exact)                 # the float lost the low digits
print(len(str(math.factorial(1000))), "digits in 1000!")
```

```output
15511210043330985984000000 1.5511210043330986e+25
False
2568 digits in 1000!
```

> [!WARNING]
> Exactness has a price. Every `int` is a full object (28 bytes for the value 1) and a list adds an 8-byte pointer per element, so a thousand ids above the small-integer cache stored in a list take more than three times the memory of the same ids in a typed `array` (measured with `sys.getsizeof` on the build used here; the same holds for NumPy and PyTorch arrays). Small integers from -5 to 256 are shared and cost nothing extra (chapter 6).

> [!IMPORTANT]
> Interview question (H3): "How does Python handle arbitrarily large integers internally?" Answer: an `int` is a sign plus a variable-length array of 30-bit digits (base 2**30, `sys.int_info`), so arithmetic works digit by digit with carries and never overflows; memory and time grow with the number of digits.

### The integer-to-string conversion limit

Turning a huge integer into decimal text, or decimal text into a huge integer, takes super-linear time, because the decimal base is not a power of two. An attacker who sends a million-digit number to a service could keep a CPU busy for seconds (CVE-2020-10735). Since Python 3.11, and in security releases of older versions, CPython therefore refuses decimal conversions of more than **4300 digits** and raises `ValueError`. The limit applies to decimal and other non-power-of-two bases; `hex()`, `bin()`, `oct()`, `int(text, 16)`, `int.from_bytes`, `float(text)` and `Decimal(text)` are not limited. The limit works like a post office that refuses oversized parcels instead of letting them block the sorting machines. See [Integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#int-max-str-digits).

```python
import sys

print(sys.get_int_max_str_digits(), sys.int_info.default_max_str_digits, sys.int_info.str_digits_check_threshold)
print(len(str(10**4299)))                    # 4300 digits: allowed
big = 10**4300                               # 4301 digits
try:
    str(big)
except ValueError as exc:
    print("ValueError:", str(exc).split(";")[0])

print(len(hex(big)), len(bin(big)))          # power-of-two bases are not limited
```

```output
4300 4300 640
4300
ValueError: Exceeds the limit (4300 digits) for integer string conversion
3574 14287
```

The right defense for untrusted input is to validate it before converting, not to loosen the limit:

```python
def parse_id(text, max_digits=19):
    """Parse an id from untrusted text: ASCII digits only, bounded length."""
    if not (text.isascii() and text.isdecimal()) or len(text) > max_digits:
        raise ValueError("invalid id")
    return int(text)


print(parse_id("9007199254740993"))
for bad in ["12x", "\u0663", "9" * 5000, ""]:
    try:
        parse_id(bad)
    except ValueError:
        print("rejected", len(bad))
```

```output
9007199254740993
rejected 3
rejected 1
rejected 5000
rejected 0
```

> [!CAUTION]
> Do not call `sys.set_int_max_str_digits(0)` (which disables the limit) in a program that parses untrusted input: it reopens the denial-of-service risk. If you need a larger limit, set a bounded value, and validate length first as above. The setting is per interpreter; you can also set it with the `PYTHONINTMAXSTRDIGITS` environment variable or `-X int_max_str_digits=N`, and any non-zero value below 640 is rejected.

> [!IMPORTANT]
> Interview question (H3 follow-up): "Why does `str(10**5000)` raise `ValueError`?" Answer: since Python 3.11 decimal int-to-string conversions are limited to 4300 digits as a denial-of-service defense; hexadecimal and binary conversions are unlimited, and `sys.set_int_max_str_digits` configures the limit.

### Modular exponentiation: `pow(a, b, mod)` and the cost of big integers

`pow(base, exp, mod)` computes `(base ** exp) % mod` without ever building the huge intermediate number. It squares the base repeatedly and reduces modulo `mod` after every step, so it needs only about `log2(exp)` multiplications of numbers the size of `mod`. Picture a clock face: you only care where the hand ends up, so you wrap around after every step instead of counting all the laps. With a negative exponent, `pow(a, -1, mod)` returns the modular inverse. Cryptography, hashing schemes and primality tests all rely on it.

```python
import time

modulus = 10**9 + 7
start = time.perf_counter()
fast = pow(3, 100_000, modulus)
fast_time = time.perf_counter() - start

start = time.perf_counter()
slow = (3 ** 100_000) % modulus              # builds a 158,000-bit number first
slow_time = time.perf_counter() - start

print(fast == slow, slow_time > 50 * fast_time)
print(pow(3, -1, 11), 3 * pow(3, -1, 11) % 11)      # modular inverse: 3 * 4 = 12, which is 1 modulo 11
```

```output
True True
4 1
```

The classic use is testing whether a huge number is prime. Fermat's little theorem says that for a prime `n` and a base `a` that `n` does not divide, `pow(a, n - 1, n)` equals 1, and the check is instant even for numbers with hundreds of digits. `2**127 - 1` is a known Mersenne prime with 39 digits. The number 561 is the smallest Carmichael number, a composite that fools this simple test, which is why real libraries use the stronger Miller-Rabin test built on the same `pow` call.

```python
def fermat_test(n, base=2):
    """True means 'probably prime'; False means 'certainly composite'."""
    return n > 3 and pow(base, n - 1, n) == 1


print(fermat_test(2**127 - 1), fermat_test(2**127 + 1), fermat_test(561))   # 561 is a false positive
print(fermat_test(2**521 - 1))
```

```output
True False True
True
```

How expensive is big-integer arithmetic? Addition and comparison take time proportional to the number of digits. Multiplication is slower than that: CPython uses the schoolbook algorithm for small operands and switches to Karatsuba multiplication when both numbers have more than 70 digits (`KARATSUBA_CUTOFF` in `Objects/longobject.c`; a digit is 30 bits, so about 2100 bits).

> [!WARNING]
> `(a ** b) % m` with a large `b` is a classic trap. `3 ** (10**9)` would have about 1.6 billion bits and need roughly 200 MB before the `%` even starts. Always use the three-argument `pow`. A negative exponent needs a modulus and a base that is coprime to it: `pow(2, -1, 4)` raises `ValueError`.

> [!IMPORTANT]
> Interview question (H3 follow-up): "What does the three-argument `pow` do and why is it faster?" Answer: it performs square-and-multiply exponentiation with a modulus reduction at every step, so intermediate numbers stay small and the cost is logarithmic in the exponent.

### Fixed-width integers versus Python integers

C, Java, Rust, GPU tensors and NumPy arrays use **fixed-width** integers: 8, 16, 32 or 64 bits, like a car odometer with a fixed number of wheels that rolls over from 999999 to 000000. A result that does not fit either wraps around (two's complement), raises an error or is undefined, depending on the language. The NumPy documentation, for example, notes that `100 ** 9` computed in 32-bit integers silently gives a wrong value. A Python `int` never overflows. When you need fixed-width behavior (hash functions, random generators, binary file formats), you ask for it explicitly with a mask or a conversion.

```python
import ctypes
from array import array

print(100 ** 9, ctypes.c_int32(100 ** 9).value)             # the same product squeezed into 32 bits
print(ctypes.c_int8(200).value, ctypes.c_uint8(-1).value)   # C-style wrap-around
try:
    array("b", [200])                        # a typed array refuses instead of wrapping
except OverflowError as exc:
    print("OverflowError:", exc)
try:
    (2**63).to_bytes(8, "little", signed=True)
except OverflowError as exc:
    print("OverflowError:", exc)
print(2**63 + 1, -1 & 0xFF, bin(-5 & 0xFF))              # Python never wraps; masks emulate it
```

```output
1000000000000000000 -1486618624
-56 255
OverflowError: signed char is greater than maximum
OverflowError: int too big to convert
9223372036854775809 255 0b11111011
```

Emulating a 64-bit hash is the classic real-world case. FNV-1a, a simple string hash, relies on multiplication that wraps at 64 bits, so Python must mask the result. Unlike the built-in `hash()` of a string, which changes from one run to the next by design, this hash is stable, which is what you need for bucket ids, caches and shards:

```python
FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK_64 = 0xFFFFFFFFFFFFFFFF


def fnv1a_64(data):
    """64-bit FNV-1a: the multiplication must wrap around like a C uint64."""
    h = FNV_OFFSET
    for byte in data:
        h ^= byte
        h = (h * FNV_PRIME) & MASK_64            # Python ints never overflow, so mask to 64 bits
    return h


print(hex(fnv1a_64(b"")), hex(fnv1a_64(b"a")), hex(fnv1a_64(b"foobar")))   # published test vectors
print(fnv1a_64(b"user-42") % 16)                 # a stable bucket id
```

```output
0xcbf29ce484222325 0xaf63dc4c8601ec8c 0x85944171f73967e8
11
```

> [!WARNING]
> Values cross the boundary in both directions. A Python `int` converted into a NumPy `int64` or a tensor must fit the range (NumPy's `numpy.iinfo` reports it), and results that came back from fixed-width arithmetic may already have wrapped. Check ranges before converting, and keep money, ids and counters that must stay exact in Python integers.

> [!IMPORTANT]
> Interview question (H3 follow-up): "How do Python integers differ from C or NumPy integers?" Answer: Python integers have arbitrary precision and never overflow, at the cost of memory and speed; C and NumPy integers have a fixed width and wrap around or raise when a result does not fit.

## 5. Operators, truthiness and short-circuiting (Beginner to Intermediate)

An **operator** is a symbol or keyword that combines values, called **operands**, into a new value: in `3 + 4` the operator is `+` and the operands are `3` and `4`. An **expression** is any code that produces a value, such as `3 + 4` or `price * quantity`. This chapter tours the operator families, then spends most of its time on three ideas that decide how real programs branch: which values count as true, what `and` and `or` actually return, and when Python skips work on purpose (**short-circuiting**).

| Family | Operators | Result | Where it is taught |
| --- | --- | --- | --- |
| Arithmetic | `+` `-` `*` `/` `//` `%` `**` `@` | a number (a new sequence for `+` and `*` on lists and strings) | [chapter 3](#3-numbers-and-the-built-in-types-beginner-to-intermediate) |
| Comparison | `==` `!=` `<` `<=` `>` `>=` | `True` or `False` | [Comparison operators](#comparison-operators-and-chained-comparisons) |
| Bitwise | `&` `\|` `^` `~` `<<` `>>` | an `int` | [Bitwise operators](#bitwise-operators-and-shifts) |
| Membership | `in` `not in` | `True` or `False` | [Membership and identity](#membership-and-identity-operators) |
| Identity | `is` `is not` | `True` or `False` | [chapter 2](#2-names-objects-and-dynamic-typing-beginner) |
| Logical | `and` `or` `not` | one of the operands (`not`: always a `bool`) | [and, or and not](#and-or-and-not-return-operands) |
| Assignment | `=` `+=` `:=` and friends | stores a value (`:=` also returns it) | [Augmented assignment](#augmented-assignment-operators), [walrus](#assignment-expressions-the-walrus-operator) |

The arithmetic operators, including `/`, `//` and `%` with negative numbers, are taught in chapter 3 and are not repeated here.

### Comparison operators and chained comparisons

A **comparison** asks a yes-or-no question about two values and answers with a **boolean**, one of the two values `True` and `False` (type `bool`). The six operators are `==` (equal), `!=` (not equal), `<`, `<=`, `>` and `>=`. Python also lets you chain them: `0 < x < 10` reads like school mathematics and means `0 < x and x < 10`, except that `x` is evaluated only once. Think of two markers on a road and the question "is this car between them?".

```python
age = 25
print(age >= 18, age != 25)    # True False
print(18 <= age < 65)          # True: a chained comparison
print("apple" < "banana")      # True: strings compare character by character
print("Zebra" < "apple")       # True: capital letters have smaller character codes
print([1, 2, 3] < [1, 2, 4])   # True: lists compare item by item
```

```output
True False
True
True
True
True
```

Chapter 8 shows how to sort text without the capital-letter surprise. A chained comparison is the natural way to validate settings. The function below rejects model parameters outside their allowed ranges (the `f"..."` strings put values into text, see chapter 10). Read `not 0.0 <= temperature <= 2.0` as `not (0.0 <= temperature <= 2.0)`: comparisons are evaluated before `not`.

```python
def validate_sampling(temperature, top_p):
    if not 0.0 <= temperature <= 2.0:
        raise ValueError(f"temperature out of range: {temperature}")
    if not 0.0 < top_p <= 1.0:
        raise ValueError(f"top_p out of range: {top_p}")
    return True

for temperature, top_p in [(0.7, 0.9), (0.0, 1.0), (2.5, 0.9), (0.7, 0.0)]:
    try:
        print((temperature, top_p), validate_sampling(temperature, top_p))
    except ValueError as exc:
        print((temperature, top_p), "->", exc)
```

```output
(0.7, 0.9) True
(0.0, 1.0) True
(2.5, 0.9) -> temperature out of range: 2.5
(0.7, 0.0) -> top_p out of range: 0.0
```

> [!WARNING]
> Chaining works for every comparison operator, including `==`, `in` and `is`, and each link is tested separately. So `5 > 3 == True` means `5 > 3 and 3 == True`, which is `False` because `3` is not equal to `True`. The middle value is evaluated once, and the chain stops at the first link that fails. Also, `<` and friends refuse to compare unrelated types, while `==` just answers `False` (`1 == "1"` is `False`). And never compare computed floats with `==`; chapter 4 shows `math.isclose`.

```python
def show(name, value):
    print("evaluating", name)
    return value

print(show("a", 5) < show("b", 3) < show("c", 9))   # c is never evaluated
print(5 > 3 == True, (5 > 3) == True)
try:
    print("10" < 9)
except TypeError as exc:
    print("TypeError:", exc)
```

```output
evaluating a
evaluating b
False
False True
TypeError: '<' not supported between instances of 'str' and 'int'
```

> [!IMPORTANT]
> Interview note: Python rewrites `a < b < c` as `a < b and b < c`, evaluating `b` once and stopping early when the first test fails. A follow-up is why `5 > 3 == True` is `False`.

### Bitwise operators and shifts

Inside the computer an integer is a row of **bits**, the binary digits 0 and 1. A **bitwise** operator works on every position of that row separately: `&` (AND) keeps a 1 only where both numbers have a 1, `|` (OR) keeps a 1 where either has one, `^` (XOR, exclusive or) keeps a 1 where exactly one has one, and `~` (NOT) flips every bit. The shifts slide the whole row: `x << n` multiplies by `2 ** n` and `x >> n` divides by `2 ** n`, rounding down. Picture two rows of light switches: `&` asks "which are on in both rows?", `|` asks "which are on in at least one?", and `^` asks "where do the rows disagree?".

```python
a, b = 0b1100, 0b1010          # 12 and 10 written in binary (chapter 3)

print(format(a & b, "04b"))    # 1000: format(n, "04b") shows n as 4 binary digits
print(format(a | b, "04b"))    # 1110
print(format(a ^ b, "04b"))    # 0110
print(~a)                      # -13, because ~x is always -x - 1
print(1 << 4, 100 >> 2)        # 16 25
print(-5 >> 1)                 # -3: right shifts round toward negative infinity
```

```output
1000
1110
0110
-13
16 25
-3
```

The classic real-world use is a set of on/off flags packed into one integer: file permissions, feature flags, or the options of a configuration. Each flag owns one bit; `|` combines, `&` tests, `& ~flag` clears.

```python
READ, WRITE, EXECUTE = 1, 2, 4          # one bit each: 001, 010, 100

permissions = READ | WRITE              # combine flags
print(bool(permissions & WRITE), bool(permissions & EXECUTE))

permissions |= EXECUTE                  # switch a flag on
permissions &= ~WRITE                   # switch a flag off
print(permissions, format(permissions, "03b"))

def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0   # a power of two has exactly one 1-bit

print([n for n in (1, 3, 8, 12, 64) if is_power_of_two(n)])   # a list comprehension, see chapter 7
```

```output
True False
5 101
[1, 8, 64]
```

> [!WARNING]
> `&` and `|` are not `and` and `or`. They work on the bits of integers (and on sets, where they mean intersection and union), they never short-circuit, and they bind more tightly than comparisons. That last rule bites: `a == 1 & b == 2` is parsed as `a == (1 & b) == 2`, a chained comparison that is almost never what you meant (with `a = 1` and `b = 2` it is `False`, while `a == 1 and b == 2` is `True`).

> [!TIP]
> NumPy arrays and pandas columns use `&`, `|` and `~` for element-wise logic because `and`, `or` and `not` cannot be overloaded, which is why data code is full of `(x > 0) & (x < 1)` with parentheses. For named flags prefer `enum.IntFlag` (tutorial 05). `int.bit_count()` counts the 1-bits of an integer.

> [!IMPORTANT]
> Interview note: `x & (x - 1)` clears the lowest set bit, so it is `0` exactly when `x` is a power of two (or zero). `~x == -x - 1` and the XOR swap are favorite follow-ups; chapter 14 shows why the XOR swap is not better than tuple unpacking in Python.

### Membership and identity operators

`x in container` asks "is `x` one of the things inside?", and `x not in container` is its negation. The answer depends on the container: a string looks for a substring, a list or tuple compares item after item with `==`, a `range` computes the answer with arithmetic, and a set or dictionary jumps straight to the item through a hash (a number computed from the value, explained in tutorial 02). A dictionary only looks at its **keys**. The identity operators `is` and `is not` ask something different: not "are these equal?" but "are these the very same object?" (chapter 2). Membership is a guest-list check; identity asks whether two names on the door belong to the same person.

```python
print("an" in "banana", "z" not in "banana")                 # True True: substring test
print(3 in [1, 2, 3], 30 in range(0, 100, 5))                # True True
print("temperature" in {"temperature": 0.7, "top_p": 0.9})   # True: a dict tests its keys
print(0.7 in {"temperature": 0.7, "top_p": 0.9})             # False: values are not searched
```

```output
True True
True True
True
False
```

Membership tests are everywhere in data code, and the container you choose decides the speed. A list is scanned from the start (time grows with its length), a set is hashed (time stays almost constant). Here a tokenizer's vocabulary (the set of tokens it knows) is checked 1,000 times; `sum(q in vocab for q in queries)` counts the hits because `True` counts as 1.

```python
import time

vocab_list = [f"tok{i}" for i in range(20_000)]
vocab_set = set(vocab_list)
queries = [f"tok{i}" for i in range(19_000, 20_000)]   # near the end of the list

start = time.perf_counter()
hits_list = sum(q in vocab_list for q in queries)
list_seconds = time.perf_counter() - start

start = time.perf_counter()
hits_set = sum(q in vocab_set for q in queries)
set_seconds = time.perf_counter() - start

print(hits_list, hits_set)
print("set is at least 10x faster:", list_seconds / set_seconds > 10)
```

```output
1000 1000
set is at least 10x faster: True
```

> [!WARNING]
> A dictionary tests keys, never values. `in` on a string needs a string on the left, so `1 in "123"` raises `TypeError`. Containers test identity before equality, so a not-a-number float (`nan`, chapter 4) is found in a list only if it is the very same object: `nan in [nan]` is `True`, but `float("nan") in [float("nan")]` is `False`. Prefer `x in (1, 2, 3)` over `x == 1 or x == 2 or x == 3`, which also avoids the `or` trap shown below.

> [!IMPORTANT]
> Interview note: `in` on a list is `O(n)` (the time grows with the length), on a set or dict it is `O(1)` on average (the time barely depends on the size), so build a `set` once when you test membership many times. The language reference defines `x in y` for built-in containers as `any(x is e or x == e for e in y)`.

### Truthiness and the falsy values

When Python needs a yes-or-no answer from a value, for example in `if`, `while`, `not`, `and`, `or`, `any` and `all`, it asks the object for its **truth value**, the result of `bool(obj)`. A value that answers `True` is **truthy**, one that answers `False` is **falsy**. The rule of thumb: "nothing there" is falsy, "something there" is truthy. An empty cup and a zero balance are falsy, a cup with a drop in it is truthy.

| Group | Falsy values |
| --- | --- |
| Constants | `None`, `False` |
| Numeric zero | `0`, `0.0`, `0j`, `Decimal(0)`, `Fraction(0, 1)` |
| Empty sequences | `""`, `b""`, `()`, `[]`, `range(0)`, `bytearray()` |
| Empty collections | `{}`, `set()`, `frozenset()` |
| Your own objects | instances whose `__bool__()` returns `False`, or whose `__len__()` returns `0` |

Everything else is truthy, including values that look "false" to a human. The official list is in the [truth value testing](https://docs.python.org/3/builtins/stdtypes.html#truth-value-testing) section. The first block checks the whole falsy list at once with `any`, which is `True` if at least one item is truthy (the section on short-circuiting explains it). The second block shows truthy surprises.

```python
from decimal import Decimal
from fractions import Fraction

falsy = [None, False, 0, 0.0, 0j, Decimal("0"), Fraction(0), "", b"", (), [], {}, set(), range(0)]
print(any(falsy))          # False: not one of them is truthy
```

```output
False
```

```python
surprising = ["0", "False", " ", [0], [[]], 0.1, -1, float("nan")]
print(all(surprising))     # True: every one of them is truthy

raw_debug = "0"           # environment variables and config files always deliver text
print(bool(raw_debug))                                          # True: a non-empty string
print(raw_debug.strip().lower() in ("1", "true", "yes", "on"))  # False: parse it explicitly
```

```output
True
True
False
```

**How your own classes decide.** Python calls the special method `__bool__()` if the class defines it. Otherwise it calls `__len__()` and treats `0` as false. If neither exists, the object is always truthy. These double-underscore names are **special methods**, the hooks that let a class plug into Python's syntax; tutorial 05 teaches classes properly, so here you only need to read the short classes below. Think of a guard who first asks "do you hold a ticket?" (`__bool__`) and otherwise "how many people are in your group?" (`__len__`): zero people, nobody enters.

```python
class SearchResults:
    def __init__(self, hits):
        self.hits = list(hits)

    def __len__(self):                  # empty results are falsy
        return len(self.hits)

class Switch:
    def __init__(self, on):
        self.on = on

    def __bool__(self):                 # an explicit rule wins over __len__
        return self.on

def answer(results):
    return "No documents found" if not results else "Top hit: " + results.hits[0]

print(answer(SearchResults([])), "|", answer(SearchResults(["doc-7", "doc-2"])))
print(bool(Switch(False)), bool(Switch(True)), bool(object()))
```

```output
No documents found | Top hit: doc-7
False True True
```

> [!WARNING]
> Truthiness answers "is something here?", not "is this value valid?". A balance of `0.0`, a legitimate empty answer or a `False` flag are real values, and `if not result:` cannot tell them from "no result". Use `x is None` when `None` means missing (see the section on defaults below). The same applies to your own classes: once a class defines `__len__`, `if obj:` means "obj is not empty", not "obj exists". `__bool__` must return a real `bool` and `__len__` a non-negative integer, otherwise Python raises `TypeError` or `ValueError`. NumPy arrays with more than one element raise `ValueError` on purpose, a trap that chapter 12 re-creates in miniature.

> [!IMPORTANT]
> Interview question (E5): "What values are considered falsy in Python?" Answer: `None`, `False`, numeric zero of any type, empty sequences and collections, and objects whose `__bool__` returns `False` or whose `__len__` returns `0`; everything else is truthy, including `"0"`, `"False"`, `[0]` and `float("nan")`.

### and, or and not return operands

Many languages make `and` and `or` return `true` or `false`. Python does something more useful: they return **one of their operands**. `x or y` returns `x` when `x` is truthy, otherwise `y`. `x and y` returns `x` when `x` is falsy, otherwise `y`. Only `not` always returns a real `bool`. Think of `or` as "plan B": take the first option that works. Think of `and` as a row of gates: you get stopped at the first closed gate, or you reach the last one.

| Expression | Returns |
| --- | --- |
| `x or y` | the first truthy operand, or the last operand if none is truthy |
| `x and y` | the first falsy operand, or the last operand if all are truthy |
| `not x` | `False` if `x` is truthy, otherwise `True` |

```python
print(0 or "fallback")          # fallback
print("text" or "fallback")     # text
print(repr([] and "unused"))    # []: the first falsy operand
print("a" and "b")              # b: all truthy, so the last operand
print(None or 0 or [])          # []: nothing truthy, so the last operand
print(1 and 2 and 3)            # 3
print(not [], not "text")       # True False: always real booleans
```

```output
fallback
text
[]
b
[]
3
True False
```

`or` chains are the standard way to express "the first value that was actually provided". Command-line option, then environment variable, then config file, then built-in default:

```python
def resolve_model(cli_value, env_value, file_value):
    return cli_value or env_value or file_value or "default-model"

print(resolve_model("", None, "from-file"))
print(resolve_model("from-cli", "from-env", "from-file"))
print(resolve_model("", "", ""))
```

```output
from-file
from-cli
default-model
```

> [!WARNING]
> The most common `or` bug is `if choice == "a" or "b":`. It is parsed as `(choice == "a") or "b"`, and the string `"b"` is always truthy, so the condition is always true. Write `choice in ("a", "b")`.

```python
choice = "c"
if choice == "a" or "b":
    print("always runs")
if choice in ("a", "b"):
    print("never runs for 'c'")
print(repr(choice == "a" or "b"))      # the whole expression evaluates to 'b'
```

```output
always runs
'b'
```

> [!IMPORTANT]
> Interview note: `and` and `or` return an operand, not necessarily a `bool`. So `print(0 or None or "x")` prints `x`, and `x or default` is the quick (but truthiness-based) way to supply a default.

### Short-circuit evaluation, any() and all()

Python evaluates `and` and `or` from left to right and **stops as soon as the answer is certain**. If the left side of `and` is falsy, the result cannot become truthy, so the right side is never evaluated. If the left side of `or` is truthy, the right side is skipped too. This is called **short-circuiting**, and it is a guarantee of the language, so you can rely on it. Think of a bouncer checking a list of requirements: the first missing document ends the check.

```python
def check(name, result):
    print("checking", name)
    return result

print(check("A", False) and check("B", True))   # B is skipped
print(check("C", True) or check("D", False))    # D is skipped
```

```output
checking A
False
checking C
True
```

Short-circuiting is what makes guards safe: the dangerous check comes after the one that proves it is safe. Without it, the first call below would crash on `None`.

```python
def is_confident_answer(response):
    return (
        response is not None
        and "answer" in response
        and response["answer"].strip() != ""
        and response.get("confidence", 0.0) >= 0.8
    )

responses = [None, {}, {"answer": "  "}, {"answer": "42", "confidence": 0.5}, {"answer": "42", "confidence": 0.93}]
print([is_confident_answer(r) for r in responses])   # a list comprehension, see chapter 7
```

```output
[False, False, False, False, True]
```

The built-ins `any(iterable)` and `all(iterable)` apply the same idea to a whole collection: `any` returns `True` at the first truthy item, `all` returns `False` at the first falsy item, and both stop consuming right there when given a generator expression (a lazy `(... for ... in ...)`, chapter 7 has a preview).

```python
calls = []

def positive(x):
    calls.append(x)                 # remember which items were tested
    return x > 0

numbers = [3, -1, 4, 1, -5]
print(any(positive(n) for n in numbers), calls)     # stops after the first True
calls.clear()
print(all(positive(n) for n in numbers), calls)     # stops after the first False
calls.clear()
print(any([positive(n) for n in numbers]), calls)   # brackets: the whole list is built first
print(any([]), all([]))                             # False True: the empty cases
```

```output
True [3]
False [3, -1]
True [3, -1, 4, 1, -5]
False True
```

> [!WARNING]
> Square brackets inside `any` build the whole list first, so nothing is skipped (third line above). And `all` of an empty collection is `True` ("no counter-example exists"), so a check like `all(valid(x) for x in items)` passes when `items` is empty. Guard with `if items and all(...)` when empty input is an error.

> [!IMPORTANT]
> Interview question (M4): "How does short-circuit evaluation work with `and` / `or`?" Answer: operands are evaluated left to right and evaluation stops when the result is decided; `False and f()` and `True or f()` never call `f()`, and the result is the last operand that was evaluated.

### Conditional expressions (the ternary operator)

A **conditional expression** is an `if`/`else` that produces a value: `value_if_true if condition else value_if_false`. It is Python's ternary operator, called that because it has three parts. The order feels odd at first: the condition sits in the middle and is evaluated first, then only the chosen value is evaluated. Think of the sentence "take the bus if it rains, else walk".

```python
n = 7
parity = "even" if n % 2 == 0 else "odd"
print(n, parity)

for count in (1, 3):
    print(count, "item" if count == 1 else "items")
```

```output
7 odd
1 item
3 items
```

Conditional expressions group from right to left, so a chain reads top to bottom like `if`/`elif`/`else`. This turns a model score into a label:

```python
def risk_label(score):
    return "high" if score >= 0.8 else "medium" if score >= 0.5 else "low"

for score in (0.95, 0.6, 0.1):
    print(score, risk_label(score))
```

```output
0.95 high
0.6 medium
0.1 low
```

> [!WARNING]
> Only the chosen branch is evaluated, so `compute() if ready else None` never calls `compute` while `ready` is false. Precedence can surprise: `x or y if c else z` is `(x or y) if c else z`. The old trick `condition and a or b` returns `b` whenever `a` is falsy, so it is not a safe replacement. Beyond two levels, nested conditional expressions are hard to read; use `if`/`elif`. The language reference describes [conditional expressions](https://docs.python.org/3/reference/expressions.html#conditional-expressions).

> [!IMPORTANT]
> Interview question: "Does Python have a ternary operator?" Answer: yes, `a if condition else b`; it evaluates the condition first and only the selected branch.

### Defaults: x or default versus is None

`value or default` is a compact way to say "use the default when the value is missing". But `or` tests **truthiness**, so every falsy value (`0`, `0.0`, `""`, `[]`, `False`) is replaced too. If "missing" means "`None`", test `is None`. Imagine a form where `0` typed into a field is an answer, and only an empty field means "not provided".

```python
def pick_temperature_buggy(config):
    return config.get("temperature") or 0.7

def pick_temperature(config):
    value = config.get("temperature")
    if value is None:
        value = 0.7
    return value

config = {"temperature": 0.0}                 # the user deliberately asked for 0.0
print(pick_temperature_buggy(config))         # 0.7: the choice was thrown away
print(pick_temperature(config), pick_temperature({}))
```

```output
0.7
0.0 0.7
```

> [!WARNING]
> More traps. A **seed** is the number that starts a random number generator so that a run can be repeated; `0` is a valid seed, but `seed or 1234` silently replaces it. And `tags = tags or []` is worse: an empty list passed by the caller is falsy, so the function quietly works on a new list and the caller's list never changes. Also remember that `config.get("key", default)` only helps when the key is absent, not when the key exists with the value `None`.

```python
def add_tag(tag, tags=None):
    tags = tags or []            # a caller's empty list is replaced by a new one
    tags.append(tag)
    return tags

mine = []
add_tag("x", mine)
print(mine)                      # []: the function appended to a different list
```

```output
[]
```

> [!TIP]
> `x or default` is fine when every falsy value really means "missing", for example text typed by a user. Whenever zero, an empty string or `False` can be valid input, write `default if x is None else x`.

> [!IMPORTANT]
> Interview note: "Why `if x is None` instead of `if not x`?" Because `not x` is also true for `0`, `""`, `[]` and `False`; `is None` identifies exactly the missing-value singleton.

### Operator precedence and associativity

**Precedence** decides which operator is applied first when an expression has several, like `2 + 3 * 4` (multiplication first, so `14`). **Associativity** decides the grouping when operators of the same level meet: most group left to right, so `10 - 3 - 2` is `(10 - 3) - 2`, while `**` and conditional expressions group right to left. Parentheses always win. Think of the school rule "multiplication before addition": Python applies the same idea to every operator. The table runs from level 1, which binds first, to level 18, which binds last; operators in the same row share a level.

| Level | Operators | Note |
| --- | --- | --- |
| 1 | `(...)`, `[...]`, `{...}` | grouping and displays |
| 2 | `x[i]`, `x[i:j]`, `f(args)`, `x.name` | subscription, call, attribute |
| 3 | `await x` | asynchronous code, tutorial 09 |
| 4 | `**` | right to left |
| 5 | `+x`, `-x`, `~x` | unary operators |
| 6 | `*`, `@`, `/`, `//`, `%` | |
| 7 | `+`, `-` | |
| 8 | `<<`, `>>` | |
| 9 | `&` | |
| 10 | `^` | |
| 11 | `\|` | |
| 12 | `in`, `not in`, `is`, `is not`, `<`, `<=`, `>`, `>=`, `!=`, `==` | one level, chained |
| 13 | `not x` | |
| 14 | `and` | |
| 15 | `or` | |
| 16 | `x if c else y` | right to left |
| 17 | `lambda` | tutorial 04 |
| 18 | `:=` | the walrus operator, below |

The authoritative table is the [operator precedence](https://docs.python.org/3/reference/expressions.html#operator-precedence) section of the language reference.

```python
print(2 + 3 * 4, (2 + 3) * 4)          # 14 20
print(-2 ** 2, (-2) ** 2)              # -4 4: ** binds tighter than a minus sign on its left
print(2 ** 3 ** 2, (2 ** 3) ** 2)      # 512 64: ** groups right to left
print(10 - 3 - 2, 10 - (3 - 2))        # 5 9: subtraction groups left to right
print(2 ** -1, not 1 == 2)             # 0.5 True: not (1 == 2)
print(True or False and False)         # True: and binds tighter than or
print(6 & 1 == 0)                      # True: (6 & 1) == 0, unlike in C
```

```output
14 20
-4 4
512 64
5 9
0.5 True
True
True
```

The expensive precedence bugs are logical ones. Here a row filter should accept non-empty texts in English or German, but `and` binds tighter than `or`:

```python
rows = [(0, "en"), (5, "en"), (0, "de"), (5, "fr")]    # (token count, language)

for tokens, lang in rows:
    buggy = tokens > 0 and lang == "en" or lang == "de"
    fixed = tokens > 0 and (lang == "en" or lang == "de")
    print(tokens, lang, buggy, fixed)
```

```output
0 en False False
5 en True True
0 de True False
5 fr False False
```

> [!WARNING]
> `not` has lower precedence than comparisons, so `not a == b` is `not (a == b)`, but `a == not b` is a `SyntaxError`. A unary minus binds looser than `**` on its left: `-2 ** 2` is `-4`. When two logical operators mix, or when you hesitate for even a second, add parentheses. Readers and future you will not re-derive the table.

> [!TIP]
> A formatter such as `ruff format` or `black` never changes the meaning of an expression and does not add missing parentheses for you. Add them where intent is not obvious, for example around mixed `and`/`or`.

> [!IMPORTANT]
> Interview note: `and` binds tighter than `or`, `not` tighter than `and`, comparisons tighter than `not`, `**` tighter than a unary minus on its left (`-2 ** 2 == -4`) and chains right to left (`2 ** 3 ** 2 == 512`).

### Assignment expressions: the walrus operator

The assignment expression `name := expression` assigns a value to `name` **and** produces that value, inside a larger expression. It is nicknamed the **walrus operator** because `:=` looks like a walrus's eyes and tusks. The ordinary assignment `=` is a statement: it stores a value but produces nothing you can use. The walrus (Python 3.8 and newer, PEP 572) lets you compute a value, store it, and use it in one place. Think of reading a number off a gauge and writing it in your notebook as you call it out.

```python
data = [4, 8, 15, 16, 23, 42]

n = len(data)                 # two steps: compute and store, then test
if n > 5:
    print("long list:", n)

if (n := len(data)) > 5:      # one step: compute, store and test
    print("long list:", n)
```

```output
long list: 6
long list: 6
```

Two patterns make the walrus worth knowing. The first reads a stream in chunks until it is empty; an empty string is falsy and ends the loop. The second keeps a comprehension from calling an expensive or noisy function twice, once to test and once to keep the result.

```python
import io

stream = io.StringIO("abcdefghij")      # stands in for a file or a network connection
chunks = []
while chunk := stream.read(4):
    chunks.append(chunk)
print(chunks)

def parse_score(line):
    _, _, value = line.partition("=")   # "b=oops" -> "oops"
    try:
        return float(value)
    except ValueError:
        return None

lines = ["a=0.5", "b=oops", "c=0.9", "d="]
scores = [score for line in lines if (score := parse_score(line)) is not None]
print(scores)                           # parse_score ran once per line
```

```output
['abcd', 'efgh', 'ij']
[0.5, 0.9]
```

Where are parentheses required? The language reference says: around an assignment expression used as a statement and inside slices, conditional expressions, lambdas, keyword arguments, comprehension `if` clauses, `assert`, `with` and ordinary assignments. In `if` and `while` conditions they are optional but usually clearer. This block asks the compiler directly, without running the code. The target must be a plain name.

```python
snippets = [
    "x := 5",                               # a statement on its own
    "(x := 5)",
    "if x := 5: pass",
    "f(a=x := 5)",                          # keyword argument
    "y = x := 5",                           # right side of =
    "y = (x := 5)",
    "a.b := 5",                             # only names can be targets
]
for source in snippets:
    try:
        compile(source, "<demo>", "exec")
        print("ok         ", source)
    except SyntaxError:
        print("SyntaxError", source)
```

```output
SyntaxError x := 5
ok          (x := 5)
ok          if x := 5: pass
SyntaxError f(a=x := 5)
SyntaxError y = x := 5
ok          y = (x := 5)
SyntaxError a.b := 5
```

> [!WARNING]
> The walrus has the lowest precedence of all operators, so `if n := len(data) > 5:` binds `n` to the result of the comparison (`True`), not to the length. Wrap the walrus: `if (n := len(data)) > 5:`. The target of a walrus inside a comprehension is stored in the enclosing scope, so it leaks out of the comprehension, and it may not rebind the comprehension's own loop variable. Do not use it just to save a line: `x = f()` on its own line is clearer.

```python
data = [4, 8, 15, 16, 23, 42]

if n := len(data) > 5:          # n is the bool True
    print(n)
if (n := len(data)) > 5:        # n is the length
    print(n)

doubled = [(last := v) * 2 for v in [1, 2, 3]]
print(doubled, last)            # [2, 4, 6] 3: last leaked out

try:
    compile("[i := 0 for i in range(3)]", "<demo>", "eval")
except SyntaxError as exc:
    print(exc.msg)
```

```output
True
6
[2, 4, 6] 3
assignment expression cannot rebind comprehension iteration variable 'i'
```

> [!TIP]
> Reach for `:=` when it removes a duplicated computation or lets a loop read its own condition (`while chunk := f.read(n)`, `if m := pattern.search(text)`). The syntax is described in [Assignment expressions](https://docs.python.org/3/reference/expressions.html#assignment-expressions).

> [!IMPORTANT]
> Interview question (M6): "What is the walrus operator `:=` and when is it useful?" Answer: an assignment expression that binds a name and returns the value; useful in `while` loops that read until empty, in comprehension filters that need the computed value twice, and in `if (m := re.search(...))`.

### Augmented assignment operators

An **augmented assignment** such as `x += 1` updates a name using its current value: take `x`, add `1`, store the result back in `x`. There is one for every binary operator: `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`, `@=`, `&=`, `|=`, `^=`, `<<=` and `>>=`. It is the scoreboard that adds a point to the same line instead of writing a new line.

```python
count = 10
count += 5          # 15
count *= 2          # 30
count //= 4         # 7
count **= 2         # 49
count %= 10         # 9
print(count)

flags = 0b0001
flags |= 0b0100
print(bin(flags))
```

```output
9
0b101
```

Counting is the everyday use. A dictionary key must exist before `+=` can read it, so `counts[word] += 1` raises `KeyError` for a new word, and the first sighting needs `get` (tutorial 02 shows `Counter` and `defaultdict`, which remove the check):

```python
text = "the cat saw the dog and the bird"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
```

```output
{'the': 3, 'cat': 1, 'saw': 1, 'dog': 1, 'and': 1, 'bird': 1}
```

> [!WARNING]
> `x += 1` is shorthand for `x = x + 1`, but two details differ. The target of an augmented assignment is evaluated only once, which matters for `items[next_index()] += 1`. And for mutable objects such as lists, `+=` changes the object in place instead of building a new one, so every other name for that object sees the change; [chapter 6](#6-mutability-references-and-argument-passing-intermediate) shows it. Also beware of the typo `x =+ 1`, which is valid Python and means `x = +1`.

> [!IMPORTANT]
> Interview note: "Is `x += y` the same as `x = x + y`?" For numbers and strings the result is the same value. For lists `+=` extends the existing list in place (`__iadd__`) and `x = x + y` builds a new one.

## 6. Mutability, references and argument passing (Intermediate)

[Chapter 2](#2-names-objects-and-dynamic-typing-beginner) showed that a variable is a name bound to an object, and that `==` compares values while `is` compares identity. This chapter asks what happens when the object can change. That one question explains a family of bugs (a list that changed "by itself", a default argument that remembers, a function that edits its input) and three interview questions (M1, M2 and M5).

### Mutable and immutable types

An object is **mutable** if its contents can change after it is created, and **immutable** if they cannot: any "change" to an immutable object produces a new object. Think of a whiteboard and a printed page. You can erase and rewrite the whiteboard (it is still the same board), but to "change" a printed page you have to print a new one.

| Immutable (cannot change in place) | Mutable (can change in place) |
| --- | --- |
| `int`, `float`, `complex`, `bool` | `list`, `dict`, `set` |
| `str`, `bytes` | `bytearray`, `collections.deque`, `array.array` |
| `tuple`, `frozenset`, `range` | instances of your own classes (by default) |
| `None` | |

```python
numbers = [1, 2, 3]
alias = numbers
numbers.append(4)                      # changes the list in place
print(numbers, alias is numbers)       # same object, new content

text = "cat"
before = text
text += "s"                            # builds a new string and rebinds the name
print(text, before, text is before)

try:
    before[0] = "b"
except TypeError as exc:
    print("TypeError:", exc)
```

```output
[1, 2, 3, 4] True
cats cat False
TypeError: 'str' object does not support item assignment
```

The practical consequence shows up in dictionaries. A dictionary finds a key through its **hash**, a number computed from the key's content. If the content could change after the key was stored, the dictionary could never find it again, so only hashable objects (in practice, immutable ones) may be dictionary keys or set members. Tutorial 02 explains the mechanism. A response cache keyed by the request is a typical use:

```python
cache = {}
cache[("small-model", 0.0, "Hello")] = "Hi there"      # a tuple of immutable values is a valid key
print(cache[("small-model", 0.0, "Hello")])

try:
    cache[["small-model", 0.0, "Hello"]] = "never stored"   # a list is mutable, so unhashable
except TypeError as exc:
    print("TypeError:", "unhashable" in str(exc))
```

```output
Hi there
TypeError: True
```

> [!WARNING]
> Immutability is shallow. A tuple cannot change which objects it holds, but if one of them is mutable, that object can still change. The famous puzzle: `record[0] += [4]` extends the list inside the tuple and then fails when Python tries to store the result back into the tuple, so you get an error and a modified list. A tuple that contains a list is also unhashable.

```python
record = ([1, 2], "label")
record[0].append(3)                 # allowed: the list inside is mutable
print(record)

try:
    record[0] += [4]                # extends the list, THEN fails to rebind record[0]
except TypeError as exc:
    print("TypeError:", exc)
print(record)                       # the list changed anyway

try:
    hash(record)
except TypeError:
    print("a tuple containing a list is unhashable")
```

```output
([1, 2, 3], 'label')
TypeError: 'tuple' object does not support item assignment
([1, 2, 3, 4], 'label')
a tuple containing a list is unhashable
```

> [!TIP]
> Prefer immutable values (tuples, frozensets, strings) for data that must not change by accident: constants, dictionary keys, default arguments. Choose mutable ones when you must update data in place efficiently.

> [!IMPORTANT]
> Interview question (M1): "What are mutable and immutable types? Give examples of each." Answer: mutable objects (`list`, `dict`, `set`) can change in place without changing identity; immutable ones (`int`, `float`, `str`, `tuple`, `frozenset`, `bytes`) cannot, and "changing" them creates a new object. Immutability is shallow, and only hashable objects can be dictionary keys.

### Aliasing: two names, one object

Assignment never copies an object. `b = a` binds a second name to the object that `a` already refers to. Two names for one object are **aliases**. For immutable objects aliasing is harmless; for mutable ones, a change made through one name is visible through the other. Think of two sticky notes carrying the same link to a shared document: editing through either link edits the same document.

`a is b` asks whether two names point to the same object. `id(obj)` returns an integer that identifies an object while it is alive. In CPython it is the object's memory address, but treat it as an opaque number: never print it in tests, because a deleted object's number can be reused by a new object.

```python
a = [1, 2, 3]
b = a                       # no copy: b is another name for the same list
b.append(4)
print(a)                    # the change is visible through a
print(a is b, id(a) == id(b))

c = list(a)                 # a copy: a new list with the same items
c.append(5)
print(a, c, a is c)
```

```output
[1, 2, 3, 4]
True True
[1, 2, 3, 4] [1, 2, 3, 4, 5] False
```

Aliasing is behind many "it changed by itself" bugs. Below, an experiment configuration is edited through an alias, and a two-dimensional grid is built the wrong way: `[[0] * 3] * 3` repeats the reference to one row three times.

```python
baseline = {"lr": 0.001, "layers": [64, 64]}
experiment = baseline                  # alias, not a copy
experiment["lr"] = 0.01
print(baseline["lr"])                  # the baseline changed too

grid = [[0] * 3] * 3                   # three references to ONE row
grid[0][0] = 1
print(grid)

grid = [[0] * 3 for _ in range(3)]     # three separate rows
grid[0][0] = 1
print(grid)
```

```output
0.01
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

> [!WARNING]
> The same mistake appears whenever you append one mutable object repeatedly. Building batches with a single list that you keep refilling fills the result with several references to that one list.

```python
batches = []
batch = []
for item in range(6):
    batch.append(item)
    if len(batch) == 3:
        batches.append(batch)          # appends a reference, not a snapshot
        batch.clear()                  # empties the very list that was just stored
print(batches)

batches = []
batch = []
for item in range(6):
    batch.append(item)
    if len(batch) == 3:
        batches.append(batch)
        batch = []                     # start a NEW list instead of clearing the old one
print(batches)
```

```output
[[], []]
[[0, 1, 2], [3, 4, 5]]
```

> [!TIP]
> Decide who owns each mutable object. When ownership changes hands (a function stores an argument, returns an internal list, or reads a shared configuration), copy it at that boundary; see the section on defensive copies below.

> [!IMPORTANT]
> Interview note: "What does `b = a` do when `a` is a list?" It copies nothing; both names refer to the same list, so `a is b` is `True` and a change through either name is visible through both.

### Augmented assignment on lists and integers

[Augmented assignment](#augmented-assignment-operators) looks the same on every type, but it does two different things. For an immutable object such as an `int`, `x += 1` computes a new object and rebinds `x`. For a list, `x += y` calls the list's in-place update (`__iadd__`), which extends the existing list and rebinds `x` to the same object, so every alias sees the change. `x = x + y` always builds a new list. Think of a shared whiteboard (`+=` on a list: everyone sees the edit) versus swapping your own sheet of paper for a new one (`+=` on an integer).

```python
a = [1, 2]
b = a
a += [3]                      # in place: b sees the change
print(a, b, a is b)

a = a + [4]                   # builds a new list: b keeps the old one
print(a, b, a is b)

n = 10
m = n
n += 1                        # an int cannot change: n is rebound to a new int
print(n, m)
```

```output
[1, 2, 3] [1, 2, 3] True
[1, 2, 3, 4] [1, 2, 3] False
11 10
```

The difference decides whether a function edits its caller's data. Here two helpers append a reply to a chat history; only one of them changes the caller's list.

```python
def with_reply_in_place(history, reply):
    history += [reply]                 # mutates the caller's list
    return history

def with_reply(history, reply):
    return history + [reply]           # builds a new list

chat = ["hi"]
print(with_reply(chat, "hello"), chat)
print(with_reply_in_place(chat, "hello"), chat)
```

```output
['hi', 'hello'] ['hi']
['hi', 'hello'] ['hi', 'hello']
```

> [!WARNING]
> `list += iterable` accepts any iterable, so `letters += "bc"` extends the list with the characters `"b"` and `"c"`, while `list + other` needs another list and raises `TypeError` for a string. Tuples and strings are immutable, so `+=` on them always builds a new object and leaves other names for the old one unchanged.

> [!TIP]
> In a loop, `result.append(x)` and `result += [x]` take constant time per item on average, but `result = result + [x]` copies the whole list on every pass, so the loop gets slower as the list grows.

> [!IMPORTANT]
> Interview note: for lists `x += y` mutates in place (`__iadd__`) and keeps aliases in sync, while `x = x + y` creates a new list; for ints, strings and tuples both forms rebind the name to a new object.

### Passing arguments: pass by object reference

When you call `f(x)`, the parameter becomes a new name bound to the same object as the argument, exactly as if you had written `parameter = x`. Python's model is called **pass by assignment**, **pass by object reference** or **call by sharing**. It is neither "pass by value" (nothing is copied) nor "pass by reference" in the C++ sense (the function cannot rebind the caller's variable). Two consequences follow: mutating the object through the parameter is visible to the caller, and rebinding the parameter is not. Think of handing someone the key to your storage unit: they can rearrange what is inside, but if they throw their key away and pick up another one, your key still opens your unit.

| Model | What the function gets | Can it change the caller's object? | Can it rebind the caller's variable? | Examples |
| --- | --- | --- | --- | --- |
| Pass by value | a copy of the value | no | no | C integers |
| Pass by reference | an alias of the caller's variable | yes | yes | C++ `&`, Pascal `var` |
| Pass by object reference | a new name for the same object | yes, if it is mutable | no | Python, Java objects |

```python
def mutate(items):
    items.append("added")        # changes the object the caller also holds

def rebind(items):
    items = ["brand new"]        # points the local name elsewhere; the caller is unaffected

values = ["original"]
mutate(values)
print(values)
rebind(values)
print(values)

def add_one(n):
    n += 1                       # rebinds the local name; ints cannot change
    return n

count = 5
print(add_one(count), count)

def swap(a, b):
    a, b = b, a                  # swaps the local names only

x, y = 1, 2
swap(x, y)
print(x, y)                      # still 1 2
```

```output
['original', 'added']
['original', 'added']
6 5
1 2
```

The failed `swap` is a classic. Chapter 14 shows how to swap two variables in the caller's own scope. In real code the distinction decides the design of every function that receives data. Normalizing records can either edit the caller's dictionaries or return fresh ones; the second is easier to reason about and test.

```python
def lowercase_in_place(records):
    for record in records:
        record["text"] = record["text"].lower()     # edits the caller's dictionaries

def lowercased(records):
    result = []
    for record in records:
        fresh = dict(record)                        # copy one dictionary
        fresh["text"] = fresh["text"].lower()
        result.append(fresh)
    return result                                   # the caller's data is untouched

original = [{"id": 1, "text": "Hello"}, {"id": 2, "text": "WORLD"}]
new = lowercased(original)
print(original[0]["text"], new[0]["text"])
lowercase_in_place(original)
print(original[0]["text"])
```

```output
Hello hello
hello
```

> [!WARNING]
> Default argument values are evaluated once, when the function is defined, and then shared by every call. A mutable default such as `history=[]` therefore remembers what earlier calls put into it.

```python
def add_message(message, history=[]):      # the default list is created once
    history.append(message)
    return history

print(add_message("a"))
print(add_message("b"))                    # the same default list again
```

```output
['a']
['a', 'b']
```

> [!TIP]
> Follow one convention per function: either mutate the argument and return `None` (like `list.sort`), or leave it alone and return a new object (like `sorted`, see [chapter 8](#8-sorting-basics-beginner)). Document which one it is. For an optional container use `None` as the default and create the list inside the function (`if history is None: history = []`); tutorial 04 treats default arguments in full. The official FAQ answers [how call by reference is emulated](https://docs.python.org/3/faq/programming.html#how-do-i-write-a-function-with-output-parameters-call-by-reference).

> [!IMPORTANT]
> Interview question (M2): "How does Python pass arguments: by value or by reference?" Answer: neither exactly; it passes references to objects by value ("pass by assignment" or "call by sharing"). A function can mutate a mutable argument, but rebinding its parameter never changes the caller's variable.

### Defensive copies: shallow and deep

A **copy** is a new object. A **shallow copy** makes a new container but fills it with references to the same inner objects. A **deep copy** copies the inner objects too, recursively. Picture copying a bookshelf: a shallow copy is a new shelf holding the same books, a deep copy is a new shelf holding new copies of every book. A **defensive copy** is a copy you make on purpose so that later changes by someone else cannot reach your data.

Shallow copies: `list(x)`, `x.copy()`, `x[:]`, `dict(d)`, `copy.copy(x)`. Deep copy: `copy.deepcopy(x)` from the standard `copy` module.

```python
import copy

original = {"name": "model-a", "layers": [64, 32]}
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original["layers"].append(16)       # a nested object is shared with the shallow copy
original["name"] = "model-b"        # rebinding a key in the original affects neither copy
print(shallow)
print(deep)
```

```output
{'name': 'model-a', 'layers': [64, 32, 16]}
{'name': 'model-a', 'layers': [64, 32]}
```

A class that stores a caller's settings should keep its own copy, otherwise the caller can change the object's behaviour later by editing the dictionary it passed in.

```python
import copy

class Experiment:
    def __init__(self, params):
        self.params = copy.deepcopy(params)       # defend against later edits by the caller

params = {"lr": 0.1, "schedule": [10, 20]}
experiment = Experiment(params)
params["schedule"].append(30)                     # the caller keeps editing its own dictionary
print(experiment.params["schedule"])
```

```output
[10, 20]
```

> [!WARNING]
> `copy.copy` and the shortcuts above are shallow, so a list of lists or a dictionary of lists still shares its inner lists with the copy. `copy.deepcopy` is safe but slow and memory hungry on big structures, and it copies everything it can reach, including objects you meant to share. For a grid, `[row[:] for row in grid]` copies exactly two levels and is much faster than a deep copy.

> [!TIP]
> Copy only what you will change. For large read-mostly data (model weights, datasets) share by reference on purpose and treat it as read-only. Tutorial 02 covers copying containers in detail, and the official [copy module](https://docs.python.org/3/library/copy.html#copy.deepcopy) documents `deepcopy`.

> [!IMPORTANT]
> Interview note: "What is the difference between a shallow and a deep copy?" A shallow copy shares the nested objects, a deep copy duplicates them; for a list of integers the two behave the same.

### Small-integer caching and string interning

Creating an object costs time and memory. Small integers are used constantly (loop counters, indexes, flags), so CPython creates one object for each of them when it starts and hands out the **same object** whenever that value is needed. This is **integer caching**, also called small-int interning. **String interning** is the same idea for text: CPython keeps one shared copy of certain strings, mostly identifier-like constants in your source code, so that comparing names can be fast. Think of a bakery that bakes its most popular loaves in advance instead of baking one per customer. Both are optimizations of CPython, not promises of the language.

The demonstration needs values created at runtime. Writing `a = 100` and `b = 100` in a script proves little, because the compiler can store equal literals as one constant (more on this below). `int("100")` creates the value while the program runs:

```python
a = int("100")
b = int("100")
print(a is b, a == b)         # True True: 100 is a cached small integer

c = int("100000")
d = int("100000")
print(c is d, c == d)         # False True: two separate objects with equal values
```

```output
True True
False True
```

Where does the cache end? This block finds the boundary by testing which runtime-created integers are shared:

```python
cached = [n for n in range(-20, 3000) if int(str(n)) is int(str(n))]
print(min(cached), max(cached))
```

<!-- py: <3.15 -->
```output
-5 256
```

<!-- py: 3.15+ -->
```output
-5 1024
```

> [!NOTE]
> The range of the cache is an implementation detail, and it has changed. Python 3.12, 3.13 and 3.14 share the integers from -5 to 256. [3.15+] Python 3.15 extends the range to -5 to 1024. The C API documentation of [PyLong_FromLong](https://docs.python.org/3/c-api/long.html#c.PyLong_FromLong) states the current range, and the language reference warns that [the boundary has changed in the past](https://docs.python.org/3/reference/expressions.html#literals-and-object-identity). Never write code that depends on it.

Strings behave similarly. A constant that appears twice in the same file is one object, but a string built at runtime is a new object. `sys.intern()` returns the one shared copy, which saves memory when millions of equal strings are loaded from data:

```python
import sys

a = "model"
b = "model"
c = "".join(["mo", "del"])            # built at runtime
print(a is b, c == a, c is a, sys.intern(c) is a)

labels = ["".join(["pos", "itive"]) for _ in range(5)]    # five equal strings, five objects
print(len({id(label) for label in labels}))
labels = [sys.intern(label) for label in labels]          # now they share one object
print(len({id(label) for label in labels}))
```

```output
True True False True
5
1
```

> [!WARNING]
> Never compare numbers or strings with `is`; use `==`. Compiled code makes `is` on literals look reliable when it is not: equal literals in one compilation unit share a constant, so `x is 100000` can be `True` in a script and `False` in the interactive interpreter, where every line is compiled separately. Python even warns about it at compile time with a `SyntaxWarning`. The block captures that warning through `compile()` so the noise stays out of the output, then shows the constant sharing with `exec()`.

```python
import warnings

with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    compile("x = 257\nprint(x is 257)", "<demo>", "exec")
for warning in caught:
    print(warning.category.__name__, "-", warning.message)

big = 100_000
namespace = {}
exec(f"a = {big}\nb = {big}", namespace)       # compiled together: one shared constant
print(namespace["a"] is namespace["b"])

namespace = {}
exec(f"a = {big}", namespace)
exec(f"b = {big}", namespace)                  # compiled separately, like two lines in the REPL
print(namespace["a"] is namespace["b"])
```

```output
SyntaxWarning - "is" with 'int' literal. Did you mean "=="?
True
False
```

> [!IMPORTANT]
> Interview question (M5): "What is integer caching (small int interning)?" Answer: CPython preallocates one object per small integer (-5 to 256 on 3.12 to 3.14, -5 to 1024 on 3.15) and reuses it, so `int("100") is int("100")` is `True` while `int("100000") is int("100000")` is `False`. It is an implementation detail: compare numbers with `==`.

## 7. Control flow and loops (Beginner)

**Control flow** is the order in which statements run. Until now a script ran from top to bottom. An `if` statement chooses a path, a loop repeats a path, and `break`, `continue` and `pass` fine-tune loops. Every statement in this chapter that ends with a colon starts an indented block, as [chapter 1](#1-running-python-the-repl-scripts-and-reading-tracebacks-beginner) explained.

### Conditional statements: if, elif and else

An `if` statement runs its indented block only when its condition is true. `elif` ("else if") adds more conditions and `else` catches everything that matched nothing. Python tests the branches from top to bottom and runs only the first one that matches. Conditions use truthiness ([chapter 5](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate)). Think of a phone menu: "press 1 for sales, 2 for support, otherwise stay on the line". The first option that applies wins.

```python
temperature = 22

if temperature > 30:
    print("hot")
elif temperature > 15:
    print("pleasant")
else:
    print("cold")
```

```output
pleasant
```

Order matters. The routing function below checks the strictest rule first and then relaxes it, the way review queues and alert rules are built.

```python
def route(confidence, has_citation):
    if confidence >= 0.9 and has_citation:
        return "auto-approve"
    elif confidence >= 0.6:
        return "human-review"
    elif confidence > 0:
        return "retry-with-larger-model"
    else:
        return "reject"

for confidence, has_citation in [(0.95, True), (0.95, False), (0.4, False), (0.0, False)]:
    print(confidence, has_citation, "->", route(confidence, has_citation))
```

```output
0.95 True -> auto-approve
0.95 False -> human-review
0.4 False -> retry-with-larger-model
0.0 False -> reject
```

> [!WARNING]
> Separate `if` statements are independent tests, so several of them can run: with `score = 95`, the two statements `if score >= 90` and `if score >= 80` both fire, while an `elif` chain runs at most one branch. Other classic slips: `if x = 5:` is a `SyntaxError` (you meant `==`), `if x == 1 or 2:` is always true (chapter 5), and `if flag == True:` should simply be `if flag:`.

> [!TIP]
> Flatten deep nesting with **guard clauses**: handle the bad cases first with an early `return` or `continue`, so the main path stays at one indentation level. When many branches compare one value with constants, a dictionary lookup, or `match` ([chapter 9](#9-structural-pattern-matching-intermediate-to-advanced)), is clearer than a long `elif` chain.

> [!IMPORTANT]
> Interview question: "Does Python have a `switch` statement?" Answer: not before Python 3.10; use `if`/`elif` or a dictionary of functions. Since 3.10, `match`/`case` provides structural pattern matching.

### while loops

A `while` loop repeats its block as long as its condition is true. The condition is tested before every pass, including the first, so the body may run zero times. Use `while` when you do not know in advance how many passes you need. Think of stirring a sauce until it thickens.

```python
countdown = 3
while countdown > 0:
    print(countdown)
    countdown -= 1             # something inside the loop must change the condition
print("liftoff")
```

```output
3
2
1
liftoff
```

A retry schedule shows why `while` fits: you stop at a limit, not after a fixed number of passes. This one doubles a delay (in seconds) until it reaches a cap, the **exponential backoff** used when calling busy web services.

```python
delay = 0.5
schedule = []
while delay < 10:              # how many doublings fit? the condition decides
    schedule.append(delay)
    delay *= 2
print(schedule)
```

```output
[0.5, 1.0, 2.0, 4.0, 8.0]
```

> [!WARNING]
> A condition that never becomes false makes an **infinite loop**; stop a runaway program with `Ctrl+C`. The usual causes are forgetting the update, and with floats a condition that relies on exact equality: adding `0.1` ten times does not give exactly `1.0` (chapter 4). The demo caps the number of passes so that it can finish. The fix is to count with an integer and compute the float from it (`step * 0.1`), or to compare with `math.isclose`.

```python
x = 0.0
steps = 0
while x != 1.0 and steps < 15:       # without the steps cap this would never end
    x += 0.1
    steps += 1
print(steps, x == 1.0)
```

```output
15 False
```

> [!TIP]
> Prefer `for` when you walk a collection or a known count, and `while` when you wait for a condition. Give every `while` that depends on the outside world (network, user, queue) a maximum number of passes or a deadline.

> [!IMPORTANT]
> Interview note: use `while` when the number of iterations is unknown up front. `while True:` with an explicit `break` is the standard way to say "repeat until something happens".

### for loops

`for item in iterable:` runs its block once per item of an **iterable**, anything you can loop over: a list, a string, a dictionary, a `range` and many more (tutorial 08 explains the protocol behind it). Before each pass Python binds the name to the next item, and when the items run out the loop ends. Think of a conveyor belt that delivers one item at a time.

```python
for word in ["tokens", "embeddings"]:
    print(word.upper())

scores = {"alice": 3, "bob": 5}
for name in scores:                     # a dictionary yields its keys
    print(name, scores[name])
for name, score in scores.items():      # .items() yields (key, value) pairs
    print(name, score)
```

```output
TOKENS
EMBEDDINGS
alice 3
bob 5
alice 3
bob 5
```

Most loops accumulate a result or remember the best item seen so far. This one totals the words in a list of documents and keeps the longest document:

```python
docs = ["short note", "a somewhat longer document", "tiny"]

total_words = 0
longest = ""
for doc in docs:
    total_words += len(doc.split())       # accumulate a running total
    if len(doc) > len(longest):           # remember the best item so far
        longest = doc
print(total_words, longest)
```

```output
7 a somewhat longer document
```

> [!WARNING]
> Do not add or remove items of a list while you loop over it: the loop walks positions, so removing an item shifts the next one into a position that was already visited and it is skipped. Build a new list instead (looping over a dictionary while you add or delete keys even raises `RuntimeError`). Also, the loop variable stays alive after the loop, and if the iterable was empty it was never assigned at all.

```python
numbers = [2, 4, 6, 1]
for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)            # shifts the remaining items while the loop walks them
print(numbers)                       # the 4 was skipped

odd = []
for n in [2, 4, 6, 1]:
    if n % 2 != 0:
        odd.append(n)                # build a new list instead of editing the one you walk
print(odd)
```

```output
[4, 1]
[1]
```

> [!IMPORTANT]
> Interview note: `for` works on any iterable, not only on sequences; a dictionary loop yields keys, `.items()` yields pairs, and a file yields lines.

### range(start, stop, step)

`range` produces an arithmetic sequence of integers. The three forms are `range(stop)`, `range(start, stop)` and `range(start, stop, step)`. The `stop` value is **excluded**: `range(2, 5)` gives 2, 3, 4. This half-open convention makes `len(range(a, b))` equal `b - a` and lets neighbouring ranges join without overlap. A negative `step` counts down, and a step of 0 is an error. A `range` is not a list: it is a lazy, immutable **sequence** object that stores only `start`, `stop` and `step` and computes values when asked. Think of the instruction "count by 5 from 10 to 50" instead of a printed list of every number.

```python
print(list(range(5)))                         # stop only: 0 up to 4
print(list(range(2, 5)))                      # start and stop
print(list(range(0, 10, 3)))                  # with a step
print(list(range(5, 0, -1)))                  # a negative step counts down
print(list(range(5, 5)), list(range(5, 0)))   # both empty: the default step +1 moves away from 0
```

```output
[0, 1, 2, 3, 4]
[2, 3, 4]
[0, 3, 6, 9]
[5, 4, 3, 2, 1]
[] []
```

The most common real use is processing data in batches: step through the indexes in strides of `batch_size` and slice out each batch. The last batch may be shorter, which slicing handles for you.

```python
items = list(range(10))          # stands in for ten documents
batch_size = 4

for start in range(0, len(items), batch_size):
    batch = items[start:start + batch_size]
    print(start, batch)
```

```output
0 [0, 1, 2, 3]
4 [4, 5, 6, 7]
8 [8, 9]
```

Because a `range` only stores three numbers, even a gigantic one is created instantly, and `len`, indexing, slicing and `in` work without building a list:

```python
import sys

r = range(0, 10**12, 7)                 # a trillion-wide range, created instantly
print(len(r), r[5], r[-1])              # length, indexing, negative indexing
print(700 in r, 701 in r)               # membership is computed, not searched
print(r[10:13], range(5)[::-1])         # slicing a range gives a range
print(sys.getsizeof(r) == sys.getsizeof(range(3)))   # the size does not depend on the length
```

```output
142857142858 35 999999999999
True False
range(70, 91, 7) range(4, -1, -1)
True
```

> [!WARNING]
> Off-by-one errors are the classic: `range(1, 5)` stops at 4, so use `range(1, 6)` to include 5. `range` accepts only integers (`range(1.0)` raises `TypeError`; compute floats from an integer counter, as in the `while` section), a zero step raises `ValueError`, and `len` raises `OverflowError` for ranges longer than `sys.maxsize` even though you can still index them. Use `range(len(x))` only when you must assign by position; otherwise prefer `enumerate`, and walk backwards with `reversed(range(...))` or a negative step.

> [!IMPORTANT]
> Interview question (E7): "What does `range(start, stop, step)` produce?" Answer: a lazy, immutable sequence of integers from `start` up to but not including `stop`, advancing by `step` (default 1, may be negative); `list(range(...))` materializes it, and `len`, indexing and `in` (for integers) run in constant time.

### break, continue and pass

Three statements steer a loop. `break` leaves the innermost loop at once. `continue` skips the rest of the current pass and jumps to the next one. `pass` does nothing: it is a placeholder for a block that Python requires but you have nothing to put in yet. At a conveyor belt, `break` is the emergency stop, `continue` is "skip this item and take the next", and `pass` is an empty slot with a name tag on it.

```python
for n in range(1, 8):
    if n == 3:
        continue              # skip 3 and go to the next number
    if n == 6:
        break                 # leave the loop completely
    print(n)
print("done")

def not_written_yet():
    pass                      # an empty body is a syntax error; pass says "nothing here"

print(not_written_yet())      # a function without return gives back None
```

```output
1
2
4
5
done
None
```

Scanning a log is the typical case: skip lines that carry no information, stop at the end marker.

```python
log = ["# header", "", "INFO start", "ERROR disk full", "INFO retry", "END", "ERROR after end"]

errors = []
for line in log:
    if not line or line.startswith("#"):
        continue                  # nothing to analyse on this line
    if line == "END":
        break                     # ignore everything after the end marker
    if line.startswith("ERROR"):
        errors.append(line)
print(errors)
```

```output
['ERROR disk full']
```

> [!WARNING]
> `break` leaves only the innermost loop, so it cannot end two nested loops at once. `pass` and `continue` are not interchangeable: `pass` falls through to the rest of the body, `continue` jumps over it. And a `continue` placed before the update step of a `while` loop can create an infinite loop.

```python
pairs = []
for a in range(3):
    for b in range(3):
        if b == 2:
            break                  # leaves only the inner loop
        pairs.append((a, b))
print(pairs)

after_pass, after_continue = [], []
for n in range(3):
    if n == 1:
        pass                       # does nothing: the next line still runs
    after_pass.append(n)
for n in range(3):
    if n == 1:
        continue                   # skips the rest of the body for n == 1
    after_continue.append(n)
print(after_pass, after_continue)
```

```output
[(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)]
[0, 1, 2] [0, 2]
```

> [!IMPORTANT]
> Interview question (E6): "How do `break`, `continue` and `pass` differ?" Answer: `break` exits the innermost loop, `continue` skips to the next iteration, and `pass` is a no-op placeholder that lets an empty block be syntactically valid.

### for ... else and while ... else

A loop may have an `else` clause. It runs when the loop **finishes without hitting `break`**. For a `for` loop that means the items ran out; for a `while` loop it means the condition became false. If `break` fires, the `else` block is skipped. "No break" would have been a clearer keyword. Think of searching shelves for a book: you `break` when you find it, and the `else` is "I looked on every shelf and it is not here".

```python
for numbers in ([3, 5, 7], [3, 4, 7]):
    for n in numbers:
        if n % 2 == 0:
            print("found an even number:", n)
            break
    else:
        print("no even number in", numbers)
```

```output
no even number in [3, 5, 7]
found an even number: 4
```

The `else` of a `while` loop fits retries: leave the loop with `break` on success, and let the `else` handle "all attempts used up".

```python
def service_up(attempt):
    return attempt >= 3             # pretend the service recovers on the third attempt

def call_with_retries(max_attempts):
    attempt = 0
    while attempt < max_attempts:
        attempt += 1
        if service_up(attempt):
            print("succeeded on attempt", attempt)
            break
    else:
        print("gave up after", max_attempts, "attempts")

call_with_retries(5)
call_with_retries(2)
```

```output
succeeded on attempt 3
gave up after 2 attempts
```

> [!WARNING]
> The `else` does not mean "the loop body never ran". An empty iterable skips the body and still runs the `else`, because no `break` happened. `continue` does not prevent the `else`, while `return` and an exception skip it by leaving the loop entirely. This `else` is also unrelated to the `else` of `try` statements.

```python
for item in []:
    print("never printed")
else:
    print("else runs even for an empty iterable")
```

```output
else runs even for an empty iterable
```

> [!TIP]
> A flag variable (`found = False`) does the same job and may read better to your team. If an `else` on a loop surprises readers, move the search into a function that returns early.

> [!IMPORTANT]
> Interview question (M3): "What is the difference between `for ... else` and `while ... else`?" Answer: in both, the `else` block runs only when the loop ends without `break`: after the iterable is exhausted for `for`, after the condition turns false for `while`.

### enumerate, zip and reversed

Three built-in helpers make loops clearer. `enumerate(iterable, start=0)` yields `(index, item)` pairs, `zip(a, b, ...)` walks several iterables in parallel and yields tuples, and `reversed(sequence)` walks a sequence backwards. They produce their values lazily, one per pass. `enumerate` is like numbering the pages of a notebook as you read, and `zip` is a zipper joining two rows of teeth.

```python
tokens = ["the", "cat", "sat"]

for index, token in enumerate(tokens, start=1):     # numbering starts at 1
    print(index, token)

names = ["alice", "bob", "carol"]
ages = [30, 25, 41]
for name, age in zip(names, ages):                  # walk two lists in parallel
    print(name, age)

print(dict(zip(names, ages)))
print(list(reversed(tokens)))
```

```output
1 the
2 cat
3 sat
alice 30
bob 25
carol 41
{'alice': 30, 'bob': 25, 'carol': 41}
['sat', 'cat', 'the']
```

Evaluation code pairs every prediction with its label. By default `zip` silently stops at the shorter input, which hides data-loss bugs; `strict=True` raises an error when the lengths differ.

```python
predictions = ["cat", "dog", "dog", "cat"]
labels = ["cat", "dog", "cat", "cat"]

correct = 0
for pred, gold in zip(predictions, labels, strict=True):
    if pred == gold:
        correct += 1
print("accuracy:", correct / len(labels))

try:
    for pred, gold in zip(predictions, labels[:-1], strict=True):
        pass
except ValueError as exc:
    print("ValueError:", exc)
print(len(list(zip(predictions, labels[:-1]))))     # plain zip silently drops one prediction
```

```output
accuracy: 0.75
ValueError: zip() argument 2 is shorter than argument 1
3
```

> [!WARNING]
> A `zip` object is an iterator (an object that hands out its items one at a time, see tutorial 08), so it can be consumed only once; a second pass finds it empty. The same holds for `enumerate` and `reversed`. Convert to a list when you need to reuse the pairs.

> [!TIP]
> Prefer `for i, x in enumerate(items)` to `for i in range(len(items))`. `zip(*pairs)` "unzips" a list of pairs into separate lists, and `itertools.zip_longest` pads the shorter input instead of cutting. `strict=True` needs Python 3.10 or newer.

> [!IMPORTANT]
> Interview note: "What is the difference between `range(len(x))` and `enumerate(x)`?" `enumerate` gives the item and its position together, works on any iterable and cannot go out of sync.

### Common loop patterns

Most loops are variations of a handful of patterns. Knowing their names helps you read other people's code and choose the right tool. Think of them as recipes: once you know the recipe names, a loop can be read at a glance.

| Pattern | Skeleton | Typical use |
| --- | --- | --- |
| Accumulator | `total = 0` before, `total += x` inside | sums, counts, running totals |
| Search with early exit | `if match: break` (or `return`) | find the first item that fits |
| Best so far | `if x > best: best = x` | maximum, longest, closest |
| Nested loops | a loop inside a loop | grids, all combinations |
| Sentinel loop | `while True:` and `break` on a marker | read until "stop" or end of data |
| Filter and transform | `if` inside the loop, then `append` | cleaning data (see comprehensions below) |

A model's **context window** is the number of tokens it can read at once, so a prompt has a token budget: add chunks in order and stop at the first one that does not fit. This combines an accumulator with an early exit.

```python
chunks = [("intro", 300), ("methods", 900), ("results", 700), ("appendix", 400)]
budget = 2000

used = 0
selected = []
for name, tokens in chunks:
    if used + tokens > budget:
        break                          # early exit: this chunk and the rest do not fit
    selected.append(name)
    used += tokens
print(selected, used)
```

```output
['intro', 'methods', 'results'] 1900
```

Nested loops multiply: a grid search over two hyperparameters (settings you choose before training, such as the learning rate) visits every combination. The sentinel loop reads items until a stop marker appears, the shape of an `input()` loop (chapter 10).

```python
learning_rates = [0.1, 0.01]
batch_sizes = [16, 32, 64]

combinations = []
for lr in learning_rates:              # the outer loop runs 2 times
    for batch_size in batch_sizes:     # the inner loop runs 3 times per outer pass
        combinations.append((lr, batch_size))
print(len(combinations), combinations[0], combinations[-1])

lines = ["3", "4", "stop", "100"]      # stands in for text typed by a user
position = 0
total = 0
while True:                            # "loop and a half": read first, then decide
    line = lines[position]
    position += 1
    if line == "stop":
        break
    total += int(line)
print(total)
```

```output
6 (0.1, 16) (0.01, 64)
7
```

> [!WARNING]
> Initialise the accumulator before the loop: putting `total = 0` inside the loop resets it on every pass, so the loop returns only the last item. Nested loops also multiply the work: two loops of 1,000 items mean a million passes. And every `while True` needs a `break` (or `return`) that can actually be reached.

> [!TIP]
> When a built-in does the job, use it: `sum`, `max`, `min`, `any`, `all`, `sorted` and `len` are shorter, faster and less error-prone than a hand-written loop.

> [!IMPORTANT]
> Interview note: "How do you break out of two nested loops?" Put them in a function and `return`, set a flag that the outer loop checks, or use the loop `else` clause; Python has no labelled `break`.

### Comprehensions: a first look

A **comprehension** builds a list, set or dictionary from a loop in a single expression: `[expression for item in iterable if condition]`. It is a loop plus `append` in compact form. Read it as a production line: for each item coming in, if it passes the check, transform it and put it in the box. With parentheses instead of brackets you get a **generator expression**, which produces its values lazily instead of storing them. Tutorial 02 covers comprehensions container by container, and tutorial 08 explains generators.

```python
numbers = [1, 2, 3, 4, 5, 6]

squares = [n * n for n in numbers]                 # transform every item
evens = [n for n in numbers if n % 2 == 0]         # keep the items that pass a test
print(squares, evens)

squares_loop = []                                  # the same result as a plain loop
for n in numbers:
    squares_loop.append(n * n)
print(squares_loop == squares)

print(sorted({n % 3 for n in numbers}))            # a set comprehension
print({n: n * n for n in numbers[:3]})             # a dictionary comprehension
print(sum(n * n for n in numbers))                 # a generator expression: no list is built
```

```output
[1, 4, 9, 16, 25, 36] [2, 4, 6]
True
[0, 1, 2]
{1: 1, 2: 4, 3: 9}
91
```

Cleaning text before it enters a dataset is a typical job: strip whitespace, lowercase, drop empty lines. The walrus operator ([chapter 5](#assignment-expressions-the-walrus-operator)) keeps the cleaning from running twice per line:

```python
raw_lines = ["  Hello World ", "", "TOKENS are units", "   ", "Hello World"]

cleaned = [text for line in raw_lines if (text := line.strip().lower())]
print(cleaned)
print(sorted(set(cleaned)))        # remove duplicates, then sort for a stable order
```

```output
['hello world', 'tokens are units', 'hello world']
['hello world', 'tokens are units']
```

> [!WARNING]
> A comprehension with several `for` or `if` clauses becomes hard to read: use a loop. Never use one only for its side effects (`[print(x) for x in xs]` builds a useless list of `None`). Unlike a `for` loop, a comprehension has its own scope, so its variable does not leak out.

```python
x = "outer"
squares = [x * x for x in range(3)]     # this x lives only inside the comprehension
print(x)
for x in range(3):
    pass
print(x)                                # a for loop leaks its variable
```

```output
outer
2
```

> [!TIP]
> Use a generator expression when you only iterate once (`sum(...)`, `any(...)`, `max(...)`); it avoids building a list in memory. Use a comprehension for one transformation with at most one condition, and a loop for anything more.

> [!IMPORTANT]
> Interview note: "List comprehension or `for` loop?" A comprehension is shorter and usually faster for building a list; a loop is clearer when the body has several steps or side effects.

## 8. Sorting basics (Beginner)

Sorting puts items in order: scores from best to worst, files by name, search results by relevance. Python gives you two built-in tools, `sorted()` and `list.sort()`, and one idea that makes both powerful: the **key function**. This chapter starts from the few lines in your practice file `01-basic.py` (a list of numbers, a list of dictionaries and a list of names) and grows them into multi-field sorts, stable rankings and an understanding of what sorting costs. The official companion is the [Sorting Techniques](https://docs.python.org/3/howto/sorting.html) guide.

### sorted() versus list.sort()

Think of a deck of cards. `sorted()` photocopies the deck, sorts the copy and hands it to you; your original deck is untouched. `list.sort()` rearranges the deck in your hands and hands you nothing back. Both produce the same order. The difference is what happens to the original and what comes back.

Two terms first. To work **in place** means to change the existing object instead of creating a new one. An **iterable** is anything you can loop over with `for`: a list, a tuple, a string, a set, a dictionary, a file. This block follows the opening of your practice file:

```python
numbers = [4, 5, 2, 1, 10]

ordered = sorted(numbers)     # a new list; numbers is not changed
print(numbers)
print(ordered)

numbers.sort()                # rearranges numbers itself and returns None
print(numbers)

numbers.sort(reverse=True)    # largest first
print(numbers)
```

```output
[4, 5, 2, 1, 10]
[1, 2, 4, 5, 10]
[1, 2, 4, 5, 10]
[10, 5, 4, 2, 1]
```

| | `sorted(iterable)` | `list.sort()` |
|---|---|---|
| Works on | any iterable: list, tuple, set, dict, string, generator | lists only |
| Returns | a new list | `None` |
| The original | unchanged | reordered in place |
| Extra memory | a second list of the same length | only temporary working space |
| Choose it when | you still need the old order, or the input is not a list | you own the list and do not need the old order |

Because `sorted()` accepts any iterable, it is also the standard way to give an unordered collection a predictable order. A set of strings can come out in a different order on every run, which breaks tests and makes logs hard to compare:

```python
seen_labels = {"spam", "ham", "eggs", "ham", "spam"}   # duplicates vanish in a set

print(len(seen_labels))
print(", ".join(sorted(seen_labels)))                  # the same order on every run
print(sorted({"b": 2, "a": 1}))                        # a dictionary gives its keys
```

```output
3
eggs, ham, spam
['a', 'b']
```

> [!WARNING]
> Three slips catch almost every beginner. First, `scores = scores.sort()` stores `None`, because `sort()` returns `None`. Second, `sorted("hello")` returns a list of characters, not a string. Third, `reverse()` flips the current order and does not sort anything.

```python
scores = [3, 1, 2]
scores = scores.sort()                # slip 1: sort() returns None
print(scores)

print(sorted("hello"))                # slip 2: a list of characters
print("".join(sorted("hello")))       # join them to get a string back

values = [4, 5, 2]
values.reverse()                      # slip 3: this only flips the order
print(values)
```

```output
None
['e', 'h', 'l', 'l', 'o']
ehllo
[2, 5, 4]
```

> [!TIP]
> Inside a function, prefer `sorted()`. Calling `.sort()` on a list that the caller passed in silently changes the caller's data (chapter [6](#6-mutability-references-and-argument-passing-intermediate) explains why). Use `.sort()` when you own a large list and do not need the old order: it avoids building a second list.

> [!IMPORTANT]
> Interview question: "What is the difference between `sorted()` and `list.sort()`?" Answer: `sorted()` accepts any iterable and returns a new sorted list. `list.sort()` exists only on lists, sorts in place and returns `None`. Both are stable and both accept `key` and `reverse`.

### The key function: sort by length, case or any rule

By default Python compares the items themselves: numbers by value, strings letter by letter. The `key` parameter changes what is compared without changing what is returned. You pass a **key function**: a function that takes one item and returns the value to compare. Python calls it once for every item, sorts the items by the returned values and gives you back the original items. Picture ranking people by height: you compare the heights you measured, but you still hand back the people.

A **function** is a named, reusable piece of code that you call with parentheses; tutorial 04 covers functions fully. `len` is a built-in function that returns a length, so `key=len` means "compare by length". Write `len`, not `len()`: you hand over the function itself and Python calls it for you. When no ready-made function fits, write a **lambda**, an unnamed function made of a single expression. `lambda user: user["name"]` reads "given `user`, return `user["name"]`" and is the short form of `def get_name(user): return user["name"]`.

This block repeats the last part of your practice file (names sorted by length, longest first) and adds case-insensitive sorting. `str.lower` is the lower-casing method used as a plain function:

```python
usernames = ["GH", "Aditya", "Shahbaz", "Parth"]

print(sorted(usernames, key=len))                  # shortest first
print(sorted(usernames, key=len, reverse=True))    # longest first

words = ["banana", "apple", "Cherry"]
print(sorted(words))                               # 'C' sorts before 'a'
print(sorted(words, key=str.lower))                # compare lower-case copies
```

```output
['GH', 'Parth', 'Aditya', 'Shahbaz']
['Shahbaz', 'Aditya', 'Parth', 'GH']
['Cherry', 'apple', 'banana']
['apple', 'banana', 'Cherry']
```

Real data is usually a list of records. This leaderboard ranks model runs by accuracy and finds the fastest one, using a lambda to pick the field:

```python
runs = [
    {"model": "small", "accuracy": 0.81, "latency_ms": 40},
    {"model": "large", "accuracy": 0.92, "latency_ms": 210},
    {"model": "medium", "accuracy": 0.88, "latency_ms": 95},
]

by_accuracy = sorted(runs, key=lambda run: run["accuracy"], reverse=True)
for run in by_accuracy:
    print(run["model"], run["accuracy"])

fastest = min(runs, key=lambda run: run["latency_ms"])
print("fastest:", fastest["model"])
```

```output
large 0.92
medium 0.88
small 0.81
fastest: small
```

> [!WARNING]
> `key` is keyword-only and takes a function, not the result of calling one. `sorted(words, len)` and `sorted(words, key=len())` are the two classic mistakes, and both raise `TypeError`.

```python
words = ["pear", "fig", "banana"]

for attempt in (lambda: sorted(words, len), lambda: sorted(words, key=len())):
    try:
        attempt()
    except TypeError as exc:
        print("TypeError:", exc)
```

```output
TypeError: sorted expected 1 argument, got 2
TypeError: len() takes exactly one argument (0 given)
```

> [!IMPORTANT]
> Interview question: "How does `key=` work, and why did Python 3 remove `cmp=`?" Answer: `key` maps every item once to a value, and Python sorts by those values. A comparison function would be called about $n \log n$ times, a key function exactly $n$ times. Old comparison functions still work through `functools.cmp_to_key`.

### operator.itemgetter, attrgetter and sorting dictionaries

Picking a field out of a record is so common that the standard library has ready-made functions for it in the `operator` module. `itemgetter("name")` builds a function equivalent to `lambda record: record["name"]`; it also works with positions (`itemgetter(1)`) on tuples and lists. `attrgetter("age")` does the same for **attributes**, the named values stored on an object (`user.age`). The official sorting guide notes that these helpers are simpler and faster than the lambda forms.

Here are the `users` from your practice file, sorted both ways:

```python
from operator import itemgetter

users = [
    {"name": "GH", "age": 25},
    {"name": "Aditya", "age": 18},
    {"name": "Shahbaz", "age": 30},
    {"name": "Parth", "age": 21},
]

by_name = sorted(users, key=itemgetter("name"))
print([user["name"] for user in by_name])

by_age = sorted(users, key=itemgetter("age"), reverse=True)
print([user["name"] for user in by_age])
```

```output
['Aditya', 'GH', 'Parth', 'Shahbaz']
['Shahbaz', 'GH', 'Parth', 'Aditya']
```

For objects with attributes, `attrgetter("score")` does the same job: `sorted(documents, key=attrgetter("score"), reverse=True)` ranks objects by their `score` attribute, whether they are instances of your own classes, dataclasses or `types.SimpleNamespace` objects.

A dictionary has no sort method, but `sorted()` over `dict.items()` ranks it. `items()` yields `(key, value)` pairs, so `itemgetter(1)` selects the value. This is how you rank word or token counts:

```python
from operator import itemgetter

token_counts = {"the": 120, "model": 45, "token": 45, "data": 80, "a": 120}

ranked = sorted(token_counts.items(), key=itemgetter(1), reverse=True)
print(ranked)
print(dict(ranked))     # a dict remembers insertion order, so the ranking survives
```

```output
[('the', 120), ('a', 120), ('data', 80), ('model', 45), ('token', 45)]
{'the': 120, 'a': 120, 'data': 80, 'model': 45, 'token': 45}
```

Notice that `"the"` stays ahead of `"a"` and `"model"` ahead of `"token"`: equal counts keep their original order. The next section explains that guarantee.

> [!WARNING]
> `itemgetter("score")` raises `KeyError` as soon as one record lacks that field, which is common in scraped or user-supplied data. Decide what a missing value should mean and say so in the key, for example `key=lambda row: row.get("score", 0.0)`.

> [!TIP]
> Use `itemgetter` and `attrgetter` for plain field access, and a lambda when the key needs a calculation, such as `lambda row: row["hits"] / row["total"]`.

> [!IMPORTANT]
> Interview question: "How do you sort a list of dictionaries by a field, and a dictionary by its values?" Answer: `sorted(rows, key=itemgetter("field"))` for the first and `sorted(d.items(), key=itemgetter(1))` for the second. Add `reverse=True` for descending order and `dict(...)` to turn the result back into a dictionary.

### Stability and multi-key sorts

A sort is **stable** when items that compare equal keep the order they had before. Python's sorts are guaranteed to be stable. Think of a spreadsheet with a stable sort: sort the rows by city, then sort by country. Rows from the same country stay in city order, because the second sort did not disturb ties. That is exactly the trick for sorting by several fields.

```python
records = [("red", 1), ("blue", 1), ("red", 2), ("blue", 2)]

print(sorted(records, key=lambda record: record[0]))
```

```output
[('blue', 1), ('blue', 2), ('red', 1), ('red', 2)]
```

The two `blue` records keep their order (`1` before `2`), and so do the two `red` ones. To sort by several fields at once, return a **tuple** as the key. Python compares tuples element by element: the first elements first, the second elements only when the first are equal.

```python
students = [
    {"name": "Mia", "grade": "B", "age": 15},
    {"name": "Leo", "grade": "A", "age": 16},
    {"name": "Ana", "grade": "B", "age": 14},
    {"name": "Sam", "grade": "A", "age": 15},
]

by_grade_then_age = sorted(students, key=lambda s: (s["grade"], s["age"]))
print([s["name"] for s in by_grade_then_age])
```

```output
['Sam', 'Leo', 'Ana', 'Mia']
```

For mixed directions you have two tools. Numbers can be negated, which flips their order inside a tuple key. Anything else (strings, dates) uses stability: sort by the least important key first and the most important key last.

```python
from operator import itemgetter

students = [
    {"name": "Mia", "grade": "B", "age": 15},
    {"name": "Leo", "grade": "A", "age": 16},
    {"name": "Ana", "grade": "B", "age": 14},
    {"name": "Sam", "grade": "A", "age": 15},
]

# grade descending (a string), then age ascending: two passes, least important key first
students.sort(key=itemgetter("age"))
students.sort(key=itemgetter("grade"), reverse=True)
print([s["name"] for s in students])

# grade ascending, then age descending: one pass, because age is a number and can be negated
print([s["name"] for s in sorted(students, key=lambda s: (s["grade"], -s["age"]))])
```

```output
['Ana', 'Mia', 'Sam', 'Leo']
['Leo', 'Sam', 'Mia', 'Ana']
```

Ranking search results shows why deterministic ties matter. When two documents have the same score, a fixed tie-break (here the document id) keeps your evaluation reproducible:

```python
hits = [("doc7", 0.91), ("doc2", 0.91), ("doc9", 0.55), ("doc1", 0.91)]

ranked = sorted(hits, key=lambda hit: (-hit[1], hit[0]))   # score descending, id ascending
print(ranked)
```

```output
[('doc1', 0.91), ('doc2', 0.91), ('doc7', 0.91), ('doc9', 0.55)]
```

> [!WARNING]
> `reverse=True` is not the same as reversing the sorted list. It still keeps equal items in their original order, while `[::-1]` flips them too. Also, `reverse=True` applies to the whole key, so it cannot give "ascending name, descending score" on its own.

```python
from operator import itemgetter

data = [("red", 1), ("blue", 1), ("red", 2), ("blue", 2)]

print(sorted(data, key=itemgetter(0), reverse=True))    # ties keep their input order
print(sorted(data, key=itemgetter(0))[::-1])            # ties are flipped as well
```

```output
[('red', 1), ('red', 2), ('blue', 1), ('blue', 2)]
[('red', 2), ('red', 1), ('blue', 2), ('blue', 1)]
```

> [!TIP]
> One sort with a tuple key is the simplest multi-key sort. Several passes are the right tool when the direction differs per field and the fields cannot be negated, or when a user chooses the sort column at run time (sort by the last-clicked column, keeping earlier orderings as tie-breakers).

> [!IMPORTANT]
> Interview question: "What does it mean that Python's sort is stable, and why does it matter?" Answer: items with equal keys keep their relative order, even with `reverse=True`. It makes multi-pass sorts and reproducible rankings possible.

### Sorting strings, numbers stored as text and missing values

Strings are compared character by character using each character's **code point**, the number Unicode assigns to it (`ord("A")` is 65, `ord("a")` is 97). That explains the surprises: capital letters sort before lower-case ones, digits before letters, and accented letters after `z`. Tutorial 03 explains code points in depth; here you only need the consequences. The escape `"\u00e9"` below is the letter e with an acute accent, written so that the example stays plain ASCII:

```python
words = ["banana", "apple", "Cherry", "Apple"]

print(sorted(words))                        # capitals first
print(sorted(words, key=str.casefold))      # case-insensitive; ties keep input order
print(ord("A"), ord("a"), ord("\u00e9"))    # the numbers Python really compares

names = ["zebra", "\u00e9clair", "apple"]
print(ascii(sorted(names)))                 # the accented name lands after 'zebra'
```

```output
['Apple', 'Cherry', 'apple', 'banana']
['apple', 'Apple', 'banana', 'Cherry']
65 97 233
['apple', 'zebra', '\xe9clair']
```

`str.casefold` is the aggressive form of lower-casing meant for comparisons. For human-friendly alphabetical order in a specific language, use `locale.strxfrm` as the key, which follows the operating system's rules and therefore differs between machines. For identifiers, keys and cache files you want exactly the opposite: plain code point order, the same everywhere.

Numbers stored as text sort as text. Real file names show it: training scripts write `ckpt-2.pt` and `ckpt-10.pt`, and the "latest" checkpoint is not the last one alphabetically:

```python
ids = ["10", "9", "100", "2"]
print(sorted(ids))                 # text order: "10" comes before "9"
print(sorted(ids, key=int))        # numeric order; the strings are returned

def step_of(filename):
    """Turn 'ckpt-100.pt' into the integer 100."""
    return int(filename.removeprefix("ckpt-").removesuffix(".pt"))

checkpoints = ["ckpt-10.pt", "ckpt-2.pt", "ckpt-100.pt", "ckpt-1.pt"]
print(sorted(checkpoints))
print(sorted(checkpoints, key=step_of))
print("latest:", max(checkpoints, key=step_of))
```

```output
['10', '100', '2', '9']
['2', '9', '10', '100']
['ckpt-1.pt', 'ckpt-10.pt', 'ckpt-100.pt', 'ckpt-2.pt']
['ckpt-1.pt', 'ckpt-2.pt', 'ckpt-10.pt', 'ckpt-100.pt']
latest: ckpt-100.pt
```

Missing values need a decision. `None` cannot be compared with a number, so a list with a single `None` raises `TypeError`. A two-part key solves it: the first part says "is this missing?" and pushes `None` to the end, the second part is the real value.

```python
scores = [0.7, None, 0.9, None, 0.4]

try:
    sorted(scores)
except TypeError as exc:
    print("TypeError:", exc)

print(sorted(scores, key=lambda s: (s is None, s)))     # None goes last
```

```output
TypeError: '<' not supported between instances of 'NoneType' and 'float'
[0.4, 0.7, 0.9, None, None]
```

> [!WARNING]
> Sorting only works when "less than" is consistent. Mixing types (`sorted([3, "a"])`) raises `TypeError`, but `NaN`, the float "not a number", is worse: every comparison with it is false, so no error is raised and the result is silently wrong. The exact result even depends on the input order and the Python version. Remove `NaN` values before sorting (chapter [4](#4-floating-point-numbers-and-big-integers-in-depth-advanced) covers them).

```python
nan = float("nan")
data = [3.0, nan, 1.0, 2.0]

print(sorted(data))                       # no error, but not in order
print(nan < 1.0, nan > 1.0, nan == nan)   # every comparison is False
print(sorted(x for x in data if x == x))  # x == x is False only for nan
```

```output
[3.0, nan, 1.0, 2.0]
False False False
[1.0, 2.0, 3.0]
```

> [!IMPORTANT]
> Interview question: "Why does `sorted(['b', 'A', 'a', 'B'])` put the capitals first, and how do you sort case-insensitively?" Answer: strings compare by code point and capitals have smaller code points. Use `key=str.casefold` (or `str.lower`).

### min() and max() with key

You do not need a full sort to find the best item. `min()` and `max()` read the data once, keep the best item seen so far, and accept the same `key=` as `sorted()`. They are the right tool whenever you want one winner: the longest name, the cheapest option, the most probable token. The optional `default=` value is returned for empty input instead of raising an error.

```python
usernames = ["GH", "Aditya", "Shahbaz", "Parth"]

print(min(usernames), max(usernames))           # alphabetical extremes
print(max(usernames, key=len))                  # the longest name
print(min(usernames, key=len))                  # the shortest name
print(max([], default="no data"))               # empty input, no exception
```

```output
Aditya Shahbaz
Shahbaz
GH
no data
```

Greedy decoding in a language model repeats one operation: pick the token with the highest probability, which AI engineers call **argmax** (the argument that gives the maximum). Without NumPy it is `max` over the positions with a key:

```python
vocab = ["cat", "dog", "bird", "fish"]
probabilities = [0.10, 0.55, 0.05, 0.30]

best = max(range(len(vocab)), key=lambda i: probabilities[i])
print(best, vocab[best])

top2 = sorted(range(len(vocab)), key=lambda i: probabilities[i], reverse=True)[:2]
print([vocab[i] for i in top2])
```

```output
1 dog
['dog', 'fish']
```

> [!WARNING]
> When several items tie, `min()` and `max()` return the first one they meet, and an empty input without `default=` raises `ValueError`.

```python
rows = [("a", 1), ("b", 3), ("c", 3)]

print(max(rows, key=lambda row: row[1]))    # ("b", 3), not ("c", 3)
print(min(rows, key=lambda row: row[1]))

try:
    max([])
except ValueError as exc:
    print("ValueError:", exc)
```

```output
('b', 3)
('a', 1)
ValueError: max() iterable argument is empty
```

> [!TIP]
> To get the best $k$ items out of a large collection, `heapq.nlargest(k, items, key=...)` keeps only $k$ items in memory and does far less work than sorting everything. Tutorial 12 covers `heapq`.

> [!IMPORTANT]
> Interview question: "How do you find the largest element, or the $k$ largest?" Answer: `max()` is $O(n)$ with one pass. For $k$ items use `heapq.nlargest` ($O(n \log k)$) or `sorted(...)[:k]` ($O(n \log n)$) when $k$ is large.

### How Python sorts: Timsort, cost and batching

CPython sorts with **Timsort**, designed by Tim Peters. It is a hybrid of merge sort and insertion sort that looks for stretches of data that are already ordered (**runs**) and merges them. The consequences are worth memorizing:

| | `sorted(x)` / `x.sort()` | `min(x)` / `max(x)` |
|---|---|---|
| Typical time | $O(n \log n)$ | $O(n)$ |
| Already sorted or reversed input | $O(n)$: one pass finds one run | $O(n)$ |
| Extra memory | $O(n)$ worst case (about $n/2$ working items); `sorted()` also builds a new list | $O(1)$ |
| Ties | stable: equal items keep their order | the first tied item wins |

Sorting compares items with `<` only, which is why a class that defines `__lt__` can be sorted (tutorial 05).

Run-detection makes sorted or nearly sorted data very cheap. The next block uses `timeit`, the standard-library timer: `timeit.repeat` returns several timings, and the smallest is the one least disturbed by other programs. The list copy is prepared in `setup`, outside the timed statement. Only booleans are printed, because raw timings differ from machine to machine:

```python
import random
import timeit

random.seed(0)
shuffled = [random.random() for _ in range(200_000)]
ordered = sorted(shuffled)
backwards = ordered[::-1]

def sort_time(source):
    """Best time to sort a fresh copy of source in place (copying is not timed)."""
    return min(timeit.repeat("data.sort()", setup="data = list(source)",
                             globals={"source": source}, number=1, repeat=7))

t_shuffled = sort_time(shuffled)
t_ordered = sort_time(ordered)
t_backwards = sort_time(backwards)
t_min = min(timeit.repeat(lambda: min(shuffled), number=1, repeat=7))

print("sorting ordered data is much faster:", t_ordered * 5 < t_shuffled)
print("sorting reversed data is much faster:", t_backwards * 5 < t_shuffled)
print("min() beats a full sort:", t_min * 5 < t_shuffled)
```

```output
sorting ordered data is much faster: True
sorting reversed data is much faster: True
min() beats a full sort: True
```

The same property is why the multi-pass sorts from the stability section are cheap: each pass starts from data that is already mostly in order.

Python 3 has no `cmp=` argument. Algorithms translated from other languages often use a **comparison function** instead: it takes two items and returns a negative number, zero or a positive number. `functools.cmp_to_key` turns such a function into a key. Whenever you can, compute a key directly; it is shorter and faster.

Sorting also saves real money in machine learning. A model processes a **batch** of sequences together, and every sequence in a batch is padded with filler tokens up to the longest one. Sorting the sequences by length first makes the lengths in each batch similar and wastes far less computation on padding:

```python
import random

random.seed(0)
lengths = [5 + int(random.random() * 196) for _ in range(64)]    # tokens in 64 prompts
BATCH_SIZE = 8

def padded_tokens(sequence_lengths):
    """Tokens processed when every batch is padded to its longest sequence."""
    total = 0
    for start in range(0, len(sequence_lengths), BATCH_SIZE):
        batch = sequence_lengths[start:start + BATCH_SIZE]
        total += max(batch) * len(batch)
    return total

print("real tokens:", sum(lengths))
print("padded, original order:", padded_tokens(lengths))
print("padded, sorted by length:", padded_tokens(sorted(lengths)))
```

```output
real tokens: 7474
padded, original order: 11768
padded, sorted by length: 8120
```

> [!WARNING]
> Do not sort when a cheaper operation answers the question. `sorted(x)[0]` is a slow `min(x)`, `sorted(x)[-1]` a slow `max(x)`, and sorting inside a loop repeats an $O(n \log n)$ job on every iteration. Sort once, or keep the data ordered with `bisect` (tutorial 10) or a heap (tutorial 12).

> [!IMPORTANT]
> Interview question: "Which algorithm does Python's sort use, and what are its complexities?" Answer: Timsort, a stable hybrid of merge sort and insertion sort. $O(n \log n)$ in the worst case, $O(n)$ on data that is already (nearly) sorted, and $O(n)$ extra memory in the worst case.

## 9. Structural pattern matching (Intermediate to Advanced)

A `match` statement compares one value, the **subject**, against a series of **patterns** and runs the block of the first pattern that fits. It looks like the `switch` statement of other languages, but a pattern can also look inside the subject: it can check that a list has exactly two items, that a dictionary has a given key or that an object belongs to a class, and it can pull the parts out into names while it does so. Taking a value apart like this is called **destructuring**. `match` arrived in Python 3.10, so every version this tutorial supports has it. The official reference is the [match statement](https://docs.python.org/3/reference/compound_stmts.html#the-match-statement) section of the language reference.

### The match statement: first steps

Picture a mail-sorting room. A letter (the subject) passes a row of slots (the cases) from top to bottom. The first slot whose shape fits takes the letter, and the letter goes no further. If no slot fits, the letter stays on the table.

The rules in a nutshell:

- The subject expression is evaluated once.
- The cases are tried from top to bottom and the first one that fits runs. Then the `match` statement ends: there is no fall-through and no `break`.
- `_` is the **wildcard** pattern. It fits anything, so `case _:` works as the "default" branch.
- If nothing fits and there is no wildcard, nothing happens and no error is raised.
- `match` and `case` are **soft keywords**: they are keywords only in this position, so a variable named `match` (as in `match = pattern.search(text)`) keeps working.

```python
def describe_status(code):
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Server Error"
        case _:
            return "Unknown"

for code in (200, 404, 418):
    print(code, describe_status(code))
```

```output
200 OK
404 Not Found
418 Unknown
```

Language-model APIs report why a generation stopped, and the next step of your program depends on it. A `match` on the **finish reason** reads like a table of rules:

```python
def next_step(finish_reason):
    match finish_reason:
        case "stop":
            return "show the answer"
        case "length":
            return "the answer was cut off: ask the model to continue"
        case "tool_calls":
            return "run the requested tools, then call the model again"
        case _:
            return f"unexpected finish reason: {finish_reason!r}"

for reason in ("stop", "length", "tool_calls", "content_filter"):
    print(f"{reason:>14} -> {next_step(reason)}")
```

```output
          stop -> show the answer
        length -> the answer was cut off: ask the model to continue
    tool_calls -> run the requested tools, then call the model again
content_filter -> unexpected finish reason: 'content_filter'
```

> [!WARNING]
> Without a wildcard, a value that no case fits is ignored silently. In a function, that means an implicit `return None`.

```python
def describe(code):
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"

print(describe(200))
print(describe(418))      # no case fits and there is no wildcard
```

```output
OK
None
```

> [!TIP]
> When the subject comes from outside your program (a file, an API, a user), finish with `case _:` and raise an error or log a warning. A silent no-match turns a new, unexpected value into a bug that appears much later and far away.

> [!IMPORTANT]
> Interview question: "Is `match` just a `switch` statement?" Answer: no. A `switch` compares a value with constants. `match` tests patterns, which can check type, length, keys and nested structure and bind names to the parts. It tries the cases in order, has no fall-through and is a statement, not an expression (H2).

### Literal, capture, wildcard, OR and AS patterns

The pattern after `case` decides what fits. These building blocks appear inside every larger pattern:

| Pattern | Example | Fits when | Binds a name |
|---|---|---|---|
| Literal | `case 404:`, `case "stop":`, `case None:` | the subject equals the literal (`is` is used for `None`, `True` and `False`) | no |
| Capture | `case other:` | always | yes, `other` |
| Wildcard | `case _:` | always | no |

An **OR pattern** joins alternatives with a vertical bar: `case 1 | 2 | 3:` fits when any alternative fits. An **AS pattern** gives a name to whatever the pattern before `as` matched: `case "y" | "yes" as answer:` binds `answer` to the actual text. A **capture pattern** is a bare name: it always fits and binds the subject to that name.

```python
def classify(value):
    match value:
        case 0:
            return "zero"
        case 1 | 2 | 3:
            return "small"
        case "yes" | "y" as answer:
            return f"affirmative ({answer})"
        case None:
            return "nothing"
        case other:
            return f"something else: {other!r}"

for value in (0, 2, "y", None, 3.5):
    print(classify(value))
```

```output
zero
small
affirmative (y)
nothing
something else: 3.5
```

Configuration values arrive as text, and people write booleans in many ways. Normalize the subject first, then let OR patterns list the spellings:

```python
def parse_flag(text):
    match text.strip().lower():
        case "1" | "true" | "yes" | "on":
            return True
        case "0" | "false" | "no" | "off":
            return False
        case other:
            raise ValueError(f"not a boolean flag: {other!r}")

for raw in ("YES", " off ", "1", "maybe"):
    try:
        print(repr(raw), "->", parse_flag(raw))
    except ValueError as exc:
        print(repr(raw), "->", exc)
```

```output
'YES' -> True
' off ' -> False
'1' -> True
'maybe' -> not a boolean flag: 'maybe'
```

> [!WARNING]
> Literals are compared with `==`, so `case 1:` also fits `1.0` and `True`. Only `None`, `True` and `False` are compared with `is`. Inside an OR pattern every alternative must bind the same names, and only the last alternative may be a capture or the wildcard.

```python
def literal_demo(value):
    match value:
        case True:
            return "True"       # compared with is
        case 1:
            return "one"        # compared with ==
        case _:
            return "other"

print(literal_demo(True), literal_demo(1), literal_demo(1.0))
```

```output
True one one
```

> [!TIP]
> Normalize the subject (`text.strip().lower()`) instead of listing every spelling as an alternative. The patterns stay short and the rules stay in one place.

> [!IMPORTANT]
> Interview question: "What is the difference between `_` and a capture name such as `other`?" Answer: both fit anything, so both must be the last case. `_` binds nothing, while `other` binds the subject to that name.

### Guards: adding a condition with if

A pattern checks shape. A **guard** adds a condition: `case pattern if condition:`. Python evaluates the guard only after the pattern has fitted, and the names the pattern bound are already available in it. If the guard is false, matching simply continues with the next case.

API clients decide whether to repeat a failed request from its HTTP status code. `int(code)` is a **class pattern**: it fits only integers and binds the value, so the guards never see a string. The specific case `429` comes before the general ranges, because order is meaning:

```python
def should_retry(status):
    match status:
        case 429:
            return True                       # rate limited: wait, then try again
        case int(code) if 500 <= code < 600:
            return True                       # server error: probably temporary
        case int(code) if 400 <= code < 500:
            return False                      # our request is wrong: retrying cannot help
        case _:
            return False

for status in (200, 400, 404, 429, 500, 503, "oops"):
    print(status, should_retry(status))
```

```output
200 False
400 False
404 False
429 True
500 True
503 True
oops False
```

> [!WARNING]
> A capture pattern fits every value, so a guard after it can receive any type. If the guard raises, the exception propagates. Restrict the type in the pattern before the guard looks at the value.

```python
def unsafe(value):
    match value:
        case n if n > 0:                       # n can be a string here
            return "positive"
        case _:
            return "other"

def safe(value):
    match value:
        case int() | float() as n if n > 0:    # only numbers reach the guard
            return "positive"
        case _:
            return "other"

print(safe("hello"), safe(3))
try:
    unsafe("hello")
except TypeError as exc:
    print("TypeError:", exc)
```

```output
other positive
TypeError: '>' not supported between instances of 'str' and 'int'
```

> [!TIP]
> Keep guards cheap and free of side effects. When a guard needs more than one short condition, move it into a named helper function and write `case x if is_valid(x):`.

> [!IMPORTANT]
> Interview question: "What is a guard in a `case`, and when is it evaluated?" Answer: an `if` condition after the pattern. It runs only after the pattern fits, with the pattern's names bound. If it is false, the next case is tried; if it raises, the exception propagates.

### Sequence patterns: lists and tuples

A **sequence pattern** such as `[first, second]` looks like unpacking (`first, second = pair`), but it can fail gracefully and test values. Square brackets and parentheses mean the same thing. It fits lists, tuples and other sequences, but never strings or bytes, and the length must match exactly unless the pattern contains a starred name. `*rest` collects the remaining items into a list, and `*_` ignores them. A sequence pattern may contain at most one starred name, in any position. Chat programs and command-line tools turn a typed line into a command and its arguments. After `line.split()`, each command is one sequence pattern:

```python
def handle(line):
    match line.split():
        case ["/quit"] | ["/exit"]:
            return "bye"
        case ["/model", name]:
            return f"model set to {name}"
        case ["/say", *words]:
            return "you said: " + " ".join(words)
        case [command, *_] if command.startswith("/"):
            return f"unknown command {command}"
        case []:
            return "nothing typed"
        case _:
            return "plain text: " + line

for line in ("/model large", "/say hello  there", "/exit", "/temp 0.5", "", "hi bot"):
    print(repr(line), "->", handle(line))
```

```output
'/model large' -> model set to large
'/say hello  there' -> you said: hello there
'/exit' -> bye
'/temp 0.5' -> unknown command /temp
'' -> nothing typed
'hi bot' -> plain text: hi bot
```

> [!WARNING]
> Strings are not sequences for pattern matching, even though `first, second = "ab"` unpacks them. Without this rule, `case [a, b]` would fit every two-letter string.

```python
first, second = "ab"
print(first, second)

match "ab":
    case [first, second]:
        print("a str fitted a sequence pattern")
    case _:
        print("a str is never matched by a sequence pattern")
```

```output
a b
a str is never matched by a sequence pattern
```

> [!TIP]
> Put specific patterns before general ones: `[x, y]` before `[first, *rest]`. Both would fit a two-item list, and the first one listed wins.

> [!IMPORTANT]
> Interview question: "Do sequence patterns match strings?" Answer: no. They match lists, tuples and other sequences, but `str`, `bytes` and `bytearray` are excluded on purpose, and the length must match unless there is a `*name` (H2).

### Mapping patterns: dictionaries and JSON events

A **mapping pattern** such as `{"name": name}` fits a dictionary (or any mapping) that contains the listed keys whose values fit the sub-patterns. Unlike a sequence pattern, extra keys are fine, and `**rest` collects them into a new dictionary. Keys must be literals or dotted names: you cannot write a variable as a key. Python looks keys up with `get()`, so a missing key is simply "no match" and never raises `KeyError`.

```python
def greet(user):
    match user:
        case {"name": name, "age": age}:
            return f"{name} is {age}"
        case {"name": name}:
            return f"{name} (age unknown)"
        case _:
            return "unknown user"

print(greet({"name": "Ada", "age": 36, "city": "London"}))    # the extra key is ignored
print(greet({"name": "Alan"}))
print(greet({"nickname": "x"}))
```

```output
Ada is 36
Alan (age unknown)
unknown user
```

AI applications exchange **events**: small JSON objects such as chat messages, streamed chunks, tool calls and errors. Mapping patterns turn event routing into a readable table. `str(text)` and `int(code)` are class patterns that check the type of a value and capture it:

```python
import json

def route(event):
    match event:
        case {"type": "message", "role": "user" | "assistant" as role, "content": str(text)}:
            return f"{role} says {text!r}"
        case {"type": "tool_call", "name": "search", "arguments": {"query": str(query)}}:
            return f"search for {query!r}"
        case {"type": "tool_call", "name": str(name)}:
            return f"unknown tool {name!r}"
        case {"type": "error", "code": int(code), **details}:
            return f"error {code}, extra keys: {sorted(details)}"
        case _:
            return "ignored"

lines = [
    '{"type": "message", "role": "user", "content": "hello"}',
    '{"type": "tool_call", "name": "search", "arguments": {"query": "match statement"}}',
    '{"type": "tool_call", "name": "calculator", "arguments": {}}',
    '{"type": "error", "code": 429, "message": "rate limited", "retry_after": 2}',
    '{"type": "ping"}',
    "[1, 2, 3]",
]
for line in lines:
    print(route(json.loads(line)))
```

```output
user says 'hello'
search for 'match statement'
unknown tool 'calculator'
error 429, extra keys: ['message', 'retry_after']
ignored
ignored
```

> [!WARNING]
> Because extra keys are allowed, a general pattern placed first swallows the specific ones below it. And since the pattern never raises, a typo in a key name makes every event fall through to the wildcard without an error message. Matching also leaves the subject untouched: a `defaultdict` does not create the missing key, because Python looks keys up with `get()`.

> [!TIP]
> Mapping patterns are excellent for routing and for picking out the few fields you care about. For full validation of a large schema (types, ranges, required fields with good error messages), use a validation library or `TypedDict` plus a type checker (tutorial 12), and keep `match` for the dispatch.

> [!IMPORTANT]
> Interview question: "Does a mapping pattern need to list every key?" Answer: no. The subject must contain the listed keys, and extra keys are ignored. `**rest` captures them, and it must be the last item.

### Class patterns and __match_args__

A **class pattern** looks like a constructor call, `Point(x=0, y=0)`, but it creates nothing. It checks `isinstance(subject, Point)` and then tests attributes. Keyword patterns (`x=0`) look the attribute up by name. Positional patterns (`Point(0, y)`) need a map from position to attribute name: the class attribute `__match_args__`, a tuple of attribute names. The built-in types `bool`, `int`, `float`, `str`, `bytes`, `list`, `tuple`, `dict`, `set` and a few more accept one positional sub-pattern that matches the whole value, so `str(text)` means "a string, call it `text`" and `int()` means "any integer".

```python
def kind(value):
    match value:
        case bool():
            return "bool"
        case int():
            return "int"
        case str():
            return "str"
        case [int(), *_]:
            return "a sequence that starts with an int"
        case _:
            return "something else"

for value in (True, 3, "hi", [1, "a"], None):
    print(repr(value), "->", kind(value))
```

Notice that `bool()` comes before `int()`: `bool` is a subclass of `int`, so `True` would otherwise be reported as an integer.

A **class** is a blueprint for objects, and tutorial 05 teaches how to write them; here you only need to read short definitions. The `@dataclass` line is a **decorator** that writes `__init__`, `__repr__`, `__eq__` and `__match_args__` for the class, so positional patterns work on it. Streaming APIs send many small event objects, each carrying exactly the fields it needs, and one `match` handles the whole stream. The case for `ToolCall` mixes a keyword pattern with a nested mapping pattern, and the first `Done` case adds a guard:

```python
from dataclasses import dataclass

@dataclass
class TextDelta:
    text: str

@dataclass
class ToolCall:
    name: str
    arguments: dict

@dataclass
class Done:
    total_tokens: int

def render(events):
    parts = []
    for event in events:
        match event:
            case TextDelta(text):
                parts.append(text)
            case ToolCall(name="search", arguments={"query": query}):
                parts.append(f"[searching for {query}]")
            case ToolCall(name=name):
                parts.append(f"[calling {name}]")
            case Done(total_tokens=n) if n > 100:
                parts.append(" (long answer)")
            case Done():
                parts.append(".")
    return "".join(parts)

stream = [TextDelta("Hello"), TextDelta(", world"), ToolCall("search", {"query": "pi"}),
          ToolCall("clock", {}), Done(150)]
print(render(stream))
```

```output
Hello, world[searching for pi][calling clock] (long answer)
```

> [!WARNING]
> A positional pattern on a class without `__match_args__` raises `TypeError` when the match runs, not when the code is defined. Keyword patterns always work, because they only read attributes.

```python
class Token:
    def __init__(self, kind, text):
        self.kind = kind
        self.text = text

class MatchableToken(Token):
    __match_args__ = ("kind", "text")      # position 0 is kind, position 1 is text

match Token("word", "hello"):
    case Token(kind="word", text=text):
        print("keyword pattern works:", text)

try:
    match Token("word", "hello"):
        case Token("word", text):
            print("positional pattern works")
except TypeError as exc:
    print("TypeError:", exc)

match MatchableToken("word", "hello"):
    case MatchableToken("word", text):
        print("positional pattern works:", text)
```

```output
keyword pattern works: hello
TypeError: Token() accepts 0 positional sub-patterns (2 given)
positional pattern works: hello
```

> [!TIP]
> Use dataclasses or named tuples for data-carrying classes: they define `__match_args__` for you. For your own classes, prefer keyword patterns, which do not depend on the order of the fields.

> [!IMPORTANT]
> Interview question: "How do positional class patterns work?" Answer: `Point(3, y)` is converted to keyword patterns with the class attribute `__match_args__`, a tuple of attribute names. Dataclasses and named tuples define it. The pattern never calls the class; it checks `isinstance` and reads attributes.

### Value patterns and the capture-versus-constant pitfall

A bare name in a pattern is always a capture: it binds a variable and fits anything. It is never a comparison with an existing variable. To compare with a named constant, write a **dotted name** such as `Color.RED` or `HTTPStatus.OK`. That is a **value pattern**: Python looks the name up and compares the subject with `==`. The standard `HTTPStatus` is an **enumeration**, a fixed set of named constants (tutorial 05), and its members equal the plain numbers:

```python
from http import HTTPStatus

def message_for(status):
    match status:
        case HTTPStatus.OK:
            return "fine"
        case HTTPStatus.NOT_FOUND:
            return "missing"
        case _:
            return "other"

print(message_for(200), message_for(HTTPStatus.NOT_FOUND), message_for(500))
```

```output
fine missing other
```

> [!WARNING]
> `case NOT_FOUND:` looks like a comparison with a constant called `NOT_FOUND`, but it captures. It fits every value and overwrites the variable. When more cases follow, Python refuses the code with a `SyntaxError`; when the capture is the last case, the bug is silent.

```python
source = """
NOT_FOUND = 404

def label(status):
    match status:
        case NOT_FOUND:
            return "missing"
        case 200:
            return "ok"
"""

try:
    compile(source, "<demo>", "exec")
except SyntaxError as exc:
    print("SyntaxError:", exc.msg)
```

```output
SyntaxError: name capture 'NOT_FOUND' makes remaining patterns unreachable
```

The silent version, and the two standard fixes (a dotted name, or a guard that compares explicitly):

```python
NOT_FOUND = 404

class Status:
    NOT_FOUND = 404

def broken(status):
    match status:
        case 200:
            return "ok"
        case NOT_FOUND:                  # captures anything and rebinds NOT_FOUND
            return f"'missing' for {status}"

def fixed_dotted(status):
    match status:
        case 200:
            return "ok"
        case Status.NOT_FOUND:           # a dotted name is compared with ==
            return "missing"
        case _:
            return "other"

def fixed_guard(status):
    match status:
        case 200:
            return "ok"
        case code if code == NOT_FOUND:  # an explicit comparison in a guard
            return "missing"
        case _:
            return "other"

print(broken(500))
print(fixed_dotted(500), fixed_dotted(404))
print(fixed_guard(500), fixed_guard(404))
```

```output
'missing' for 500
other missing
other missing
```

> [!TIP]
> Keep related constants in an `Enum` or a class and match them as `Name.MEMBER`. Type checkers such as mypy and pyright can then verify that every member is handled.

> [!IMPORTANT]
> Interview question: "Why does `case NOT_FOUND:` not compare with my constant?" Answer: a bare name is a capture pattern, which always fits and binds. Use a dotted name (a value pattern), or a guard such as `case code if code == NOT_FOUND`.

### How matching works, and match versus if/elif

Here is the complete procedure, which is also the answer to the interview question for this chapter:

1. Evaluate the subject expression once.
2. Take the `case` blocks from top to bottom. A pattern fits when the subject has the required structure (type, length, keys) and every literal or value inside compares equal. Names inside the pattern are bound while it is tested.
3. If the pattern fits and the optional guard is true, run that block and leave the `match` statement. Otherwise try the next case.
4. If no case is left, the statement ends and nothing happens.

Three consequences are worth remembering. Patterns are not expressions: `Point(x=0)` in a pattern creates no object and `{"a": x}` creates no dictionary. Names bound by a pattern are ordinary variables of the surrounding function and stay available after the `match`, but the language reference says not to rely on names from cases that did not run. And the cases are tested one after another, not through a lookup table, so the order of the cases is part of the meaning.

Every `match` could be written with `if` and `elif`. The next block does both for the same small command language and proves that they agree. Count the `isinstance` and `len` checks the `if` version needs:

```python
def run_if(command):
    if isinstance(command, (list, tuple)) and len(command) == 3 and command[0] == "move":
        return f"move by {command[1]}, {command[2]}"
    if isinstance(command, (list, tuple)) and len(command) == 2 and command[0] == "say":
        return f"say {command[1]}"
    if isinstance(command, (list, tuple)) and len(command) == 1 and command[0] == "quit":
        return "quit"
    return "unknown"

def run_match(command):
    match command:
        case ["move", dx, dy]:
            return f"move by {dx}, {dy}"
        case ["say", text]:
            return f"say {text}"
        case ["quit"]:
            return "quit"
        case _:
            return "unknown"

commands = [("move", 1, 2), ["say", "hi"], ("quit",), ["quit"], "quit", ("jump",), []]
print(all(run_if(c) == run_match(c) for c in commands))
print(run_match(("move", 1, 2)), "|", run_match("quit"))
```

```output
True
move by 1, 2 | unknown
```

`match` is not always the better tool:

| You want to | Use |
|---|---|
| Choose between a few conditions on one or two values | `if` and `elif` |
| Turn a value into another value | a `dict` lookup |
| Call a different function per key, in an open-ended set | a `dict` of functions (tutorial 04) |
| Dispatch on the shape or type of structured data (JSON, events, syntax trees, commands) | `match` |

Python does not check at run time that a `match` is exhaustive, but static type checkers can. `typing.assert_never` marks a branch that must be unreachable. With the type hint `mode: Mode` (chapter [11](#11-production-grade-practices-production) introduces hints and the checkers), mypy and pyright report the call as soon as a member of the enumeration is not handled above it. At run time the call raises `AssertionError`:

```python
from enum import Enum
from typing import assert_never

class Mode(Enum):
    TRAIN = "train"
    EVAL = "eval"
    SERVE = "serve"

def describe(mode: Mode) -> str:
    match mode:
        case Mode.TRAIN:
            return "updating weights"
        case Mode.EVAL:
            return "measuring quality"
        case _:
            assert_never(mode)

print(describe(Mode.TRAIN))
try:
    describe(Mode.SERVE)               # a member that nobody handled
except AssertionError as exc:
    print(type(exc).__name__)
```

```output
updating weights
AssertionError
```

All pattern kinds at a glance:

```text
literal    case 404:                        equals the literal (is for None, True, False)
capture    case n:                          always fits, binds n
wildcard   case _:                          always fits, binds nothing
value      case Color.RED:                  equals the dotted name
OR         case "y" | "yes":                any alternative fits
AS         case [x, y] as pair:             the inner pattern fits, then bind the whole subject
sequence   case [first, *rest]:             list, tuple or other sequence (not str or bytes)
mapping    case {"type": "ping", **rest}:   mapping with these keys; extra keys are fine
class      case Point(x=0, y=y):            isinstance check, then attribute patterns
guard      case n if n > 0:                 extra condition, evaluated after the pattern fits
```

> [!WARNING]
> Do not use `match` for what a dictionary does better, and do not replace two plain `if` statements with it. The statement needs Python 3.10 or newer, so a library that must support older versions cannot use it.

> [!IMPORTANT]
> Interview question: "Explain how `match` / `case` structural pattern matching works." Answer: Python evaluates the subject once and tests the cases in order. A case fits when its pattern (literal, capture, sequence, mapping, class, value, OR, AS) matches the subject's structure and values, binding names on the way, and the optional guard is true. The first case that fits runs and the statement ends. If none fits, nothing happens (H2).

## 10. Scripts, input and the command line (Beginner to Intermediate)

Chapter [1](#1-running-python-the-repl-scripts-and-reading-tracebacks-beginner) showed how to run a script and how `sys.argv` collects its arguments. This chapter turns one-off scripts into small command-line programs: they print results clearly, read from people and from other programs, accept arguments and settings, tell the shell whether they succeeded, and can be imported as well as run. Programs built this way fit together like building blocks, which is how most data and machine-learning pipelines are glued.

### print() in depth: sep, end, file and flush

`print()` writes text to **standard output** (stdout), the stream where a program puts its normal results. A second stream, **standard error** (stderr), exists for diagnostics such as warnings. In a terminal you see both, but the shell can send them to different places, so a program's results can be saved or handed to another program without the warnings mixed in. Imagine two pipes leaving the program: one for the product, one for the complaints.

The full signature is `print(*objects, sep=" ", end="\n", file=None, flush=False)`. Everything after the objects must be passed by keyword.

```python
print("a", "b", "c")                    # words are separated by a space
print("a", "b", "c", sep="-")           # choose the separator
print("loading", end="...")             # end replaces the final newline
print("done")
print(1, 2, 3, sep=", ", end=".\n")     # both together
```

```output
a b c
a-b-c
loading...done
1, 2, 3.
```

The `file` argument chooses the stream. The next block runs a tiny program in a child process and captures its two streams separately, the way a shell or a CI system sees them:

```python
import subprocess
import sys

script = """
import sys
print("result: 42")
print("warning: cache is cold", file=sys.stderr)
"""
run = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, encoding="utf-8")
print("stdout:", run.stdout.strip())
print("stderr:", run.stderr.strip())
```

```output
stdout: result: 42
stderr: warning: cache is cold
```

On the command line, `>` saves standard output to a file and `2>` saves standard error. The same syntax works in bash, zsh, PowerShell and `cmd`; only the "discard" target differs (`/dev/null`, `$null` or `nul`):

```bash
python report.py > results.txt                  # only the results are saved
python report.py > results.txt 2> errors.txt    # warnings go to a second file
python report.py 2> /dev/null                   # discard the warnings
```

Python collects output in a **buffer**, a block of memory, and writes it in chunks. A terminal receives a line as soon as it is complete. A file or a pipe, which is where logs go in CI systems and containers, can receive the text late, and the last lines are lost when the process is killed. `flush=True` writes immediately; `python -u` or the environment variable `PYTHONUNBUFFERED=1` does it for the whole program. Streaming a model's answer token by token is the typical use:

```python
import time

for token in ["Streaming", " tokens", " feel", " alive"]:
    time.sleep(0.05)                    # pretend the model is still thinking
    print(token, end="", flush=True)    # show each piece immediately
print()                                 # finish the line
```

```output
Streaming tokens feel alive
```

> [!NOTE]
> Redirected text and encodings. Windows PowerShell 5.1 re-encodes everything that `>` saves as UTF-16, while PowerShell 6 and later write UTF-8 without a byte order mark (`cmd` saves the bytes unchanged). On Windows, Python before 3.15 encodes redirected output with the system's ANSI code page, for example cp1252, unless UTF-8 mode is on (`PYTHONUTF8=1` or `python -X utf8`). [3.15+] UTF-8 mode is the default. When you need a file back, write it from Python with `encoding="utf-8"` instead of relying on shell redirection.

> [!WARNING]
> `print()` joins its arguments, but `+` does not join text and numbers: `print("count: " + 3)` raises `TypeError`. Pass several arguments, `print("count:", 3)`, or use an f-string (the next section).

> [!TIP]
> Print results to stdout and warnings or errors to stderr (`file=sys.stderr`). For programs that run unattended, use the `logging` module from chapter [11](#11-production-grade-practices-production): it writes to stderr, adds levels and timestamps and can be switched off.

> [!IMPORTANT]
> Interview question: "What is the difference between `print()` and `sys.stdout.write()`?" Answer: `print()` converts each argument with `str()`, joins them with `sep`, appends `end` and can write to any file or flush. `sys.stdout.write()` takes exactly one string, adds nothing and returns the number of characters written.

### f-strings: formatting values for output

An **f-string** is a string literal with an `f` in front. Python evaluates every `{expression}` inside it and inserts the result into the text. After a colon comes a **format specification** that controls how the value looks: decimals, width, alignment, separators. Tutorial 03 covers formatting completely; these are the forms you will use every day.

```python
name = "Ada"
score = 0.923456
count = 1234567

print(f"{name} scored {score:.2f}")             # two decimals
print(f"{score:.1%}")                           # as a percentage
print(f"{count:,}")                             # thousands separator
print(f"[{name:>6}] [{name:<6}] [{name:^6}]")   # right, left, centered in 6 columns
print(f"{score=}")                              # name and value: handy for debugging
print(f"{name!r} {len(name) * 2}")              # !r shows repr(); any expression works
```

```output
Ada scored 0.92
92.3%
1,234,567
[   Ada] [Ada   ] [ Ada  ]
score=0.923456
'Ada' 6
```

Reports and CLI tools often print aligned tables. A width in the format specification does the layout work:

```python
rows = [("small", 0.8123, 40), ("medium", 0.8841, 95), ("large", 0.9204, 210)]

print(f"{'model':<8}{'accuracy':>10}{'latency':>10}")
for model, accuracy, latency_ms in rows:
    print(f"{model:<8}{accuracy:>10.1%}{latency_ms:>7} ms")
print("-" * 28)
print(f"{'mean':<8}{sum(row[1] for row in rows) / len(rows):>10.1%}")
```

```output
model     accuracy   latency
small        81.2%     40 ms
medium       88.4%     95 ms
large        92.0%    210 ms
----------------------------
mean         87.2%
```

> [!WARNING]
> The specification must fit the type: `.2f` means "float with two decimals" and raises `ValueError` for a string. And a specification changes only the displayed text, never the stored number: `f"{2.675:.2f}"` shows `2.67` because the stored binary float is slightly below 2.675 (chapter [4](#4-floating-point-numbers-and-big-integers-in-depth-advanced) explains why).

> [!CAUTION]
> An f-string only builds text. Never assemble a SQL query, a shell command or HTML from untrusted input with an f-string; use parameterized queries and argument lists instead (tutorials 03 and 12).

> [!IMPORTANT]
> Interview question: "How do you print a float with two decimals?" Answer: `f"{x:.2f}"`, or `format(x, ".2f")`. It changes only the text, not the number.

### input() and validation loops

`input(prompt)` prints the prompt without a newline, waits until the user presses Enter and returns what was typed as a **string** without the trailing newline. At the end of the input (Ctrl-D on macOS and Linux, Ctrl-Z then Enter on Windows, or a closed pipe) it raises `EOFError`.

The examples below have no keyboard, so they replace `sys.stdin`, the stream `input()` reads from, with prepared text. You would not do this in a real program, but it is exactly how tests feed answers to interactive code:

```python
import io
import sys

sys.stdin = io.StringIO("Ada\n")       # stands in for the keyboard in this demo
name = input("Your name: ")
print(f"Hello, {name}!")
print(type(name).__name__)
```

```output
Your name: Hello, Ada!
str
```

Without a terminal the typed text is not echoed, so the greeting continues on the prompt's line. A **validation loop** repeats the question until the answer is usable. Passing the reader in as a parameter (`read=input`) keeps the function testable: normal use calls the real `input`, and a test supplies scripted answers:

```python
def ask_int(prompt, low, high, read=input):
    """Ask until the user types a whole number from low to high."""
    while True:
        text = read(prompt)
        try:
            value = int(text)
        except ValueError:
            print(f"  {text!r} is not a whole number")
            continue
        if low <= value <= high:
            return value
        print(f"  please enter a number from {low} to {high}")

answers = iter(["abc", "42", "7"])         # what the "user" will type

def scripted_input(prompt):
    answer = next(answers)
    print(prompt + answer)                 # echo the answer like a terminal does
    return answer

batch_size = ask_int("batch size (1-16): ", 1, 16, read=scripted_input)
print("using batch size", batch_size)
```

```output
batch size (1-16): abc
  'abc' is not a whole number
batch size (1-16): 42
  please enter a number from 1 to 16
batch size (1-16): 7
using batch size 7
```

> [!WARNING]
> `input()` always returns text, so `"3" + "4"` is `"34"`: convert with `int()` or `float()`. And a script that calls `input()` fails with `EOFError` when nobody is typing: in CI, in a scheduled job, or with `< /dev/null`.

> [!TIP]
> Prompt only when a person is there. Give automated runs another way in: an argument, an environment variable or a `--yes` flag. For passwords and API keys use `getpass.getpass()`, which does not echo what is typed.

> [!IMPORTANT]
> Interview question: "What does `input()` return, and how do you read a number?" Answer: a `str`, always. Convert it with `int()` or `float()` and handle `ValueError`. At end of input it raises `EOFError`.

### Reading standard input and working with pipes

Besides the keyboard, **standard input** (stdin) can come from a file or from another program. A **pipe** (`|`) connects the output of the program on its left to the input of the program on its right, and `<` feeds a file into stdin. Programs that read stdin and write stdout, called **filters**, combine like building blocks; `grep`, `sort` and `wc` work that way.

```bash
printf 'INFO start\nERROR disk full\n' | python mygrep.py ERROR    # a pipe
python mygrep.py ERROR < app.log                                    # a file into stdin
```

```powershell
"INFO start", "ERROR disk full" | python mygrep.py ERROR            # a pipe
Get-Content app.log | python mygrep.py ERROR                        # PowerShell has no < operator
```

In `cmd`, `<` works as in bash. Python offers three ways to read stdin: `input()` for one prompt-and-answer line, `sys.stdin.read()` for everything at once, and a `for` loop over `sys.stdin` that yields one line at a time. The loop never holds more than one line in memory, so it works for files of any size. Each line keeps its trailing newline, so use `line.rstrip("\n")` (or `line.strip()`) when you need the text alone.

A real filter combines stdin, an argument, both output streams and an exit code. This `mygrep.py` prints the lines that contain a word, reports how many it found on stderr, and exits with 0 only when something matched (exactly like `grep`):

<!-- file: mygrep.py -->
```python
import sys

term = sys.argv[1]
matches = 0
for line in sys.stdin:
    if term in line:
        print(line, end="")                 # the line already ends with a newline
        matches += 1
print(f"{matches} matching line(s)", file=sys.stderr)
sys.exit(0 if matches else 1)
```

Run it twice from Python, feeding the "log" through `input=`, the programmatic equivalent of a pipe:

```python
import subprocess
import sys

log = "INFO start\nERROR disk full\nINFO retry\nERROR timeout\n"

def grep(term):
    return subprocess.run([sys.executable, "mygrep.py", term], input=log,
                          capture_output=True, text=True, encoding="utf-8")

found = grep("ERROR")
print(found.stdout, end="")
print("diagnostics:", found.stderr.strip())
print("exit code:", found.returncode)
print("exit code without a match:", grep("FATAL").returncode)
```

```output
ERROR disk full
ERROR timeout
diagnostics: 2 matching line(s)
exit code: 0
exit code without a match: 1
```

> [!WARNING]
> A script that reads stdin and is started without a pipe waits for you to type, which looks like a hang. End the input with Ctrl-D (macOS, Linux) or Ctrl-Z and Enter (Windows). Also remember that `sys.stdin.read()` loads everything into memory, and that the standard streams use the encoding described in the note of the `print()` section: on Windows before Python 3.15, non-ASCII text from a pipe can be decoded wrongly unless UTF-8 mode is on.

> [!TIP]
> `sys.stdin.isatty()` is true when a person is typing and false when input comes from a pipe or a file. Use it to print prompts and progress messages only for people.

> [!IMPORTANT]
> Interview question: "How do you read a large input efficiently?" Answer: iterate over the stream (`for line in sys.stdin`, or over an open file) so only one line is in memory at a time. `read()` is for small inputs, and `input()` is for interactive prompts.

### From sys.argv to argparse

Chapter 1 used `sys.argv`, the raw list of words typed after the script name. Real tools need more: numbers converted from text, default values, flags such as `--verbose`, clear errors for bad input and a `--help` page. The standard-library module `argparse` provides all of it from a short declaration. Tutorial 12 covers it fully; this section is what you need to write a first tool.

Three terms. A **positional argument** is required and identified by its position (`notes.txt`). An **option** has a name, usually starts with `--` and is usually optional (`--top 5`). A **flag** is an option without a value that switches something on (`--lower`). Parsing returns a `Namespace`, an object whose attributes are the values.

```python
import argparse

parser = argparse.ArgumentParser(prog="wordtop", description="Show the most common words in a file.")
parser.add_argument("path", help="text file to read")
parser.add_argument("--top", type=int, default=3, help="how many words to show")
parser.add_argument("--lower", action="store_true", help="ignore case")

args = parser.parse_args(["notes.txt", "--top", "5", "--lower"])
print(args.path, args.top, args.lower)
print(args)
```

```output
notes.txt 5 True
Namespace(path='notes.txt', top=5, lower=True)
```

Real scripts call `parser.parse_args()` without a list, and argparse reads `sys.argv[1:]` itself. Passing a list, as above, is how you test a parser. `argparse` also writes the `--help` page and rejects bad input with a usage message on stderr and exit status 2. The following block uses the parser above:

```python
import argparse

parser = argparse.ArgumentParser(prog="wordtop", description="Show the most common words in a file.")
parser.add_argument("path", help="text file to read")
parser.add_argument("--top", type=int, default=3, help="how many words to show")
parser.add_argument("--lower", action="store_true", help="ignore case")

parser.print_help()
print()
try:
    parser.parse_args(["notes.txt", "--top", "many"])
except SystemExit as exc:
    print("exit code:", exc.code)
```

```output
usage: wordtop [-h] [--top TOP] [--lower] path

Show the most common words in a file.

positional arguments:
  path        text file to read

options:
  -h, --help  show this help message and exit
  --top TOP   how many words to show
  --lower     ignore case

usage: wordtop [-h] [--top TOP] [--lower] path
wordtop: error: argument --top: invalid int value: 'many'
exit code: 2
```

The parameters of `add_argument` that you will use most:

| Parameter | Effect | Example |
|---|---|---|
| `type` | converts the text | `type=int`, `type=float` |
| `default` | value when the argument is absent | `default=3` |
| `choices` | restricts the allowed values | `choices=["fast", "slow"]` |
| `nargs` | how many values are taken | `nargs="+"` (one or more), `nargs="?"` (optional) |
| `required` | makes an option mandatory | `required=True` |
| `action` | what to do with the argument | `"store_true"`, `"append"`, `"count"` |
| `help` | text for `--help` | `help="how many words"` |

An option named `--top-k` becomes the attribute `args.top_k`. [3.15+] An invalid `choices` value now gets a hint such as `maybe you meant 'fast'?` (the `suggest_on_error` parameter of `ArgumentParser`).

> [!WARNING]
> `type=bool` is a trap: the type is called with the text, and `bool("False")` is `True` because any non-empty string is truthy. Use `action="store_true"` for flags.

```python
import argparse

parser = argparse.ArgumentParser(prog="demo")
parser.add_argument("--verbose", type=bool, default=False)     # the trap
parser.add_argument("--quiet", action="store_true")            # the right way

print(parser.parse_args(["--verbose", "False"]))
print(parser.parse_args(["--quiet"]))
print(parser.parse_args([]))
```

```output
Namespace(verbose=True, quiet=False)
Namespace(verbose=False, quiet=True)
Namespace(verbose=False, quiet=False)
```

> [!TIP]
> Even a ten-line script benefits: `--help` documents it, types are checked, and the next person (including you) does not have to read the code to learn the options. The last section of this chapter builds a complete tool around such a parser.

> [!IMPORTANT]
> Interview question: "How do you read command-line arguments in Python?" Answer: `sys.argv` holds the raw strings (index 0 is the script name). For real tools use `argparse`: it converts types, supports defaults, flags and subcommands, generates `--help` and exits with status 2 on bad usage.

### Exit codes and sys.exit()

Every program ends with an **exit code** (also called exit status), a small integer that it hands to the shell. Zero means success and anything else means failure. Schedulers, build systems and CI pipelines read it to decide what happens next, so a script that fails must say so. `sys.exit(code)` ends the program with that code. `sys.exit()` means 0, and `sys.exit("message")` prints the message to stderr and exits with 1. An unhandled exception also exits with 1. By convention, 2 means "command-line usage error" (argparse uses it), and small values are the portable choice because most systems only support 0 to 127.

```python
import subprocess
import sys

def run(source):
    done = subprocess.run([sys.executable, "-c", source], capture_output=True, text=True, encoding="utf-8")
    last_error_line = done.stderr.strip().splitlines()[-1] if done.stderr.strip() else ""
    return done.returncode, last_error_line

print(run("import sys; sys.exit()"))                    # success
print(run("import sys; sys.exit(3)"))                   # your own code
print(run("import sys; sys.exit('bad input')"))         # text goes to stderr, code 1
print(run("raise ValueError('boom')"))                  # unhandled exception: code 1
```

```output
(0, '')
(3, '')
(1, 'bad input')
(1, 'ValueError: boom')
```

To read the code of the last command in your shell:

| Shell | Command |
|---|---|
| bash, zsh | `echo $?` |
| fish | `echo $status` |
| PowerShell | `$LASTEXITCODE` |
| cmd | `echo %ERRORLEVEL%` |

Exit codes turn scripts into gates. This validator exits with 1 when a data file contains something that is not a number, and with 2 when it is used incorrectly. A pipeline can then refuse to start training on bad data:

<!-- file: validate.py -->
```python
import sys

def main(path):
    bad_lines = []
    with open(path, encoding="utf-8") as handle:
        for number, line in enumerate(handle, start=1):
            text = line.strip()
            if text:
                try:
                    float(text)
                except ValueError:
                    bad_lines.append(number)
    if bad_lines:
        print(f"{path}: invalid numbers on lines {bad_lines}", file=sys.stderr)
        return 1
    print(f"{path}: all numbers are valid")
    return 0

if len(sys.argv) != 2:
    print("usage: validate.py FILE", file=sys.stderr)
    sys.exit(2)
sys.exit(main(sys.argv[1]))
```

<!-- file: good.txt -->
```text
0.5
1.25

3
```

<!-- file: bad.txt -->
```text
0.5
abc
7
1,5
```

<!-- run: python validate.py good.txt -->
```output
good.txt: all numbers are valid
```

<!-- run: python validate.py bad.txt -->
<!-- exit: 1 -->
```output
bad.txt: invalid numbers on lines [2, 4]
```

<!-- run: python validate.py -->
<!-- exit: 2 -->
```output
usage: validate.py FILE
```

In bash the gate is `python validate.py data.txt && python train.py`: the second command runs only when the first exits with 0. In PowerShell write `python validate.py data.txt; if ($LASTEXITCODE -eq 0) { python train.py }`.

> [!WARNING]
> `sys.exit()` works by raising `SystemExit`, which is an exception but not an `Exception`. `except Exception` does not catch it, while a bare `except:` and `except BaseException` do, and swallowing it makes a program that cannot be stopped. `finally` blocks still run on the way out.

```python
import sys

print(issubclass(SystemExit, Exception), issubclass(SystemExit, BaseException))

try:
    sys.exit(5)
except SystemExit as exc:
    print("intercepted exit with code", exc.code)
```

```output
False True
intercepted exit with code 5
```

> [!TIP]
> Return an integer from `main()` and call `sys.exit(main())` once, at the bottom of the file. `os._exit()` also ends the process, but immediately and without running cleanup code; it is for special cases such as child processes after a fork. The functions `exit()` and `quit()` exist for the interactive prompt and do not belong in scripts.

> [!IMPORTANT]
> Interview question: "What is an exit code, and how do you set it?" Answer: the integer a process returns to the shell: 0 for success, non-zero for failure. Set it with `sys.exit(code)`; an unhandled exception gives 1. `sys.exit("text")` prints the text to stderr and exits with 1.

### Environment variables with os.environ

An **environment variable** is a named text setting that the operating system hands to every program it starts, and that every program passes on to the programs it starts. They are the standard place for configuration that changes between machines (model name, service address, log level) and for secrets such as API keys, because they stay out of the source code. In Python they live in `os.environ`, which behaves like a dictionary of strings.

```python
import os

os.environ["APP_MODEL"] = "small"             # visible to this process and its children
print(os.environ["APP_MODEL"])
print(os.environ.get("APP_TIMEOUT", "30"))    # a default when the variable is missing
print(os.getenv("APP_TIMEOUT"))               # None when it is missing
print("APP_MODEL" in os.environ)
```

```output
small
30
None
True
```

How you set a variable depends on the shell. These commands apply to the current terminal session and to every program started from it:

```bash
export LLM_MODEL=small           # bash, zsh: for the session
LLM_MODEL=large python app.py    # bash, zsh: for this one command only
```

```powershell
$env:LLM_MODEL = "small"         # PowerShell: for the session
Remove-Item Env:LLM_MODEL        # remove it again
```

(In `cmd` the command is `set LLM_MODEL=small`.) The change reaches only programs that start afterwards from that terminal; it never travels backwards. A child process receives a copy of the parent's environment, and nothing it does to its copy affects the parent:

```python
import os
import subprocess
import sys

env = dict(os.environ, GREETING="hello from the parent")    # a copy with one addition
child = subprocess.run([sys.executable, "-c", "import os; print(os.environ['GREETING'])"],
                       env=env, capture_output=True, text=True, encoding="utf-8")
print(child.stdout.strip())
print("GREETING" in os.environ)          # the parent itself is unchanged
```

```output
hello from the parent
False
```

> [!WARNING]
> Environment values are always strings, so `bool(os.environ["DEBUG"])` is `True` even when `DEBUG` is `"0"`. Compare explicitly, or use the `parse_flag` function from chapter [9](#9-structural-pattern-matching-intermediate-to-advanced). A missing variable raises `KeyError` with `os.environ[...]`, so choose `.get()` when a default makes sense and let the `KeyError` happen when the variable is mandatory.

```python
import os

os.environ["DEBUG"] = "0"
print(bool(os.environ["DEBUG"]))               # any non-empty text is truthy
print(os.environ["DEBUG"] == "1")              # compare the text explicitly

try:
    os.environ["NO_SUCH_VARIABLE"]
except KeyError as exc:
    print("KeyError:", exc)
```

```output
True
False
KeyError: 'NO_SUCH_VARIABLE'
```

> [!CAUTION]
> Never print `os.environ` or an API key to logs, and do not pass secrets as command-line arguments: other programs and users on the machine can see command lines (in `ps` output, for example), and CI logs keep them. Chapter [11](#11-production-grade-practices-production) covers secrets in detail.

> [!NOTE]
> On Windows the names are case-insensitive (Python converts the keys in `os.environ` to upper case), while on macOS and Linux `Path` and `PATH` are different variables.

> [!IMPORTANT]
> Interview question: "How do you read configuration or secrets in a Python program, and why use environment variables?" Answer: `os.environ["NAME"]` (raises `KeyError` if missing) or `os.environ.get("NAME", default)`. Values are strings. Environment variables keep settings and secrets out of the code, differ per deployment and are inherited by child processes.

### The main() pattern and if __name__ == "__main__"

Every Python file is a **module**. When you run a file as a script, Python sets its built-in variable `__name__` to the string `"__main__"`. When another file imports it, `__name__` is the module's name instead. The guard `if __name__ == "__main__":` therefore means "only when this file is run directly". It lets one file be both a program and a library whose functions other code can import, test and reuse without side effects. Think of a recipe card: you can cook from it, or just read one step from another recipe.

<!-- file: greeter.py -->
```python
def greet(name):
    return f"Hello, {name}!"

print("module name is", __name__)

if __name__ == "__main__":
    print(greet("script"))
```

```bash
python greeter.py
python -c "import greeter; print(greeter.greet('import'))"
```

<!-- run: python greeter.py -->
```output
module name is __main__
Hello, script!
```

<!-- run: python -c "import greeter; print(greeter.greet('import'))" -->
```output
module name is greeter
Hello, import!
```

The second run shows the guard at work: importing `greeter` did not run the greeting, but the unguarded `print` still ran. The recommended shape for a script is a `main()` function that returns the exit code, called from the guard. Giving `main` an `argv` parameter lets tests call it with their own arguments. This is the complete word-frequency tool that the previous sections prepared for. `Counter` comes from the standard library: it counts how often each item occurs, and `most_common(n)` returns the `n` most frequent items with their counts (ties keep the order of first appearance):

<!-- file: wordtop.py -->
```python
import argparse
import sys
from collections import Counter

def top_words(text, top, lower):
    if lower:
        text = text.lower()
    return Counter(text.split()).most_common(top)

def main(argv=None):
    parser = argparse.ArgumentParser(description="Show the most common words in a file.")
    parser.add_argument("path", help="text file to read")
    parser.add_argument("--top", type=int, default=3, help="how many words to show")
    parser.add_argument("--lower", action="store_true", help="ignore case")
    args = parser.parse_args(argv)

    try:
        with open(args.path, encoding="utf-8") as handle:
            text = handle.read()
    except FileNotFoundError:
        print(f"wordtop: cannot read {args.path!r}", file=sys.stderr)
        return 1

    for word, count in top_words(text, args.top, args.lower):
        print(f"{count:>3}  {word}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

<!-- file: notes.txt -->
```text
The cat and the dog and The bird
```

<!-- run: python wordtop.py notes.txt --top 2 --lower -->
```output
  3  the
  2  and
```

<!-- run: python wordtop.py missing.txt -->
<!-- exit: 1 -->
```output
wordtop: cannot read 'missing.txt'
```

Because the work happens in `main()` and the file is guarded, other code can import the tool and call it in-process, which is how you test it (tutorial 11):

```python
import wordtop

print("exit code:", wordtop.main(["notes.txt", "--top", "1", "--lower"]))
print("exit code:", wordtop.main(["nothing.txt"]))
```

```output
  3  the
exit code: 0
wordtop: cannot read 'nothing.txt'
exit code: 1
```

> [!WARNING]
> Code outside the guard runs on every import: the unguarded `print` above is harmless, but a network call, a model download or an `input()` there would run whenever anyone imports the file. Variables created under the guard are module-level globals that every function can see, which hides dependencies; keep them inside `main()`. And programs that start worker processes with `multiprocessing` on Windows and macOS must have the guard, because each worker re-imports the main file (tutorial 09).

> [!TIP]
> Keep `main()` short: parse arguments, call functions that do the work, turn problems into messages and an exit code. Put the real logic in small functions that take plain values and return plain values, so tests do not need files, a terminal or a network.

> [!IMPORTANT]
> Interview question: "What does `if __name__ == "__main__":` do?" Answer: `__name__` is `"__main__"` when the file is run as a script (or with `python -m`) and the module's own name when it is imported. The guard runs code only in the first case, so a file can be both a program and an importable module.

## 11. Production-grade practices (Production)

Code that works on your laptop is where the job starts. Production code is code that other people and other machines depend on: it runs unattended, meets inputs you never tested, is read by colleagues months later and touches data and credentials that matter. This chapter collects the habits that make Python code dependable. None of them is difficult, and each is cheaper on day one than as a retrofit. Later tutorials deepen the big topics: testing and debugging (tutorial 11), packaging and environments (tutorial 07), performance and internals (tutorial 13).

| Habit | Tool or technique | What it prevents |
|---|---|---|
| Consistent style and clear names | PEP 8, a formatter, a linter | style arguments, unreadable code |
| Documented and typed interfaces | docstrings, type hints, mypy or Pyright | misused functions, silent type bugs |
| Visible behavior | the `logging` module | "what happened?" mysteries |
| Honest error handling | validation with exceptions, not `assert` | silently accepted bad input |
| Repeatable runs | seeds, pinned versions, run manifests | "it worked yesterday" |
| Safe configuration | environment variables, no secrets in code | leaked credentials |
| Tidy projects | `.gitignore`, one environment per project | junk and conflicts in the repository |

Most examples take their dependencies as parameters (`read=input`, `environ=os.environ`, `argv=None`), the same trick as in chapter [10](#10-scripts-input-and-the-command-line-beginner-to-intermediate). Code written this way is easy to test, which is the testing hook every production habit relies on.

### Naming and style: PEP 8 and PEP 20 in practice

A **style guide** is a set of agreed conventions. Like traffic rules, its value comes from everyone following the same ones, not from the rules being perfect. Python's style guide is PEP 8, and PEP 20, the Zen of Python, is the philosophy behind it. Chapter 1 gave a first look at both ([PEP 8](#pep-8-a-first-look-at-python-style), [The Zen of Python](#the-zen-of-python)). These are the conventions that come up in every code review:

| Kind of name | Convention | Examples |
|---|---|---|
| Variables, functions, methods, modules | `snake_case` | `token_count`, `load_config()` |
| Classes | `PascalCase` | `ChatClient` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_RETRIES` |
| Internal helpers | leading underscore | `_normalize()` |
| Names to avoid | built-in names and one-letter names such as `l`, `O`, `I` | `list`, `id`, `type`, `input`, `max` |

- Say what a thing is, with its unit when it has one: `timeout_s`, `size_mb`, `n_tokens`.
- Functions are verbs (`load_config`), values are nouns, and booleans read like questions (`is_valid`, `has_header`).
- Compare with `None` using `is`, and never write `== True`.
- Imports sit at the top, one per line, in three groups separated by blank lines: standard library, third-party packages, your own modules. Never use `from module import *`.
- A function does one job, and returning early beats deep nesting.
- PEP 8 limits lines to 79 characters; teams often choose 88 to 100. Pick one number and let a formatter apply it.

The two functions below compute the same number. Only one of them can be reviewed:

```python
def cs(a, b, l=[]):
    d = 0
    for i in range(len(a)):
        d = d + a[i] * b[i]
    n1 = sum([x * x for x in a]) ** 0.5
    n2 = sum([x * x for x in b]) ** 0.5
    return d / (n1 * n2)

def cosine_similarity(vec_a, vec_b):
    dot = sum(x * y for x, y in zip(vec_a, vec_b))
    norm_a = sum(x * x for x in vec_a) ** 0.5
    norm_b = sum(y * y for y in vec_b) ** 0.5
    return dot / (norm_a * norm_b)

print(round(cs([1, 2, 3], [4, 5, 6]), 6))
print(round(cosine_similarity([1, 2, 3], [4, 5, 6]), 6))
```

> [!WARNING]
> Never give a variable the name of a built-in. The new name hides the built-in for the rest of the module, and the failure appears far from its cause.

```python
list = [1, 2, 3]          # from here on, "list" means this list

try:
    list("abc")           # the built-in function is no longer reachable
except TypeError as exc:
    print("TypeError:", exc)

del list                  # removing the name brings the built-in back
print(list("abc"))
```

> [!TIP]
> Do not rely on memory for the mechanical rules. A formatter and a linter (two sections below) enforce them automatically, and code review can then talk about design.

> [!IMPORTANT]
> Interview question: "What is PEP 8, and what are Python's naming conventions?" Answer: PEP 8 is the official style guide. Variables, functions and modules use `snake_case`, classes use `PascalCase`, constants use `UPPER_SNAKE_CASE`, and a leading underscore marks an internal name. Imports are grouped at the top, and lines are kept short.

### Docstrings and doctest

A **docstring** is a string literal placed first in a module, function or class. Python stores it in `__doc__`, and `help()`, editors and documentation generators display it (chapter 1 introduced [comments and docstrings](#comments-and-docstrings)). Start with a one-sentence summary in the imperative mood ("Return the cosine similarity of two vectors"), leave a blank line, then add what a caller needs and the signature does not say: units, ranges, shapes, and what is raised and when. Teams follow one layout (Google, NumPy or reStructuredText style); the Google style below is the easiest to read. A comment explains why the code does something. A docstring explains what a function does and how to call it.

The most reliable documentation is documentation that is tested. A **doctest** is an example inside a docstring, written like an interactive session. The standard-library module `doctest` runs it and compares the printed result:

<!-- file: similarity.py -->
```text
def cosine_similarity(vec_a, vec_b):
    """Return the cosine similarity of two vectors of equal length.

    The result is 1.0 for vectors that point the same way, 0.0 for
    perpendicular vectors and -1.0 for opposite vectors.

    Args:
        vec_a: A list of floats.
        vec_b: A list of floats with the same length as vec_a.

    Raises:
        ValueError: If the vectors have different lengths.

    >>> cosine_similarity([1.0, 0.0], [1.0, 0.0])
    1.0
    >>> cosine_similarity([1.0, 0.0], [0.0, 1.0])
    0.0
    >>> cosine_similarity([1.0], [1.0, 2.0])
    Traceback (most recent call last):
        ...
    ValueError: vectors differ in length: 1 != 2
    """
    if len(vec_a) != len(vec_b):
        raise ValueError(f"vectors differ in length: {len(vec_a)} != {len(vec_b)}")
    dot = sum(x * y for x, y in zip(vec_a, vec_b))
    norm_a = sum(x * x for x in vec_a) ** 0.5
    norm_b = sum(y * y for y in vec_b) ** 0.5
    return dot / (norm_a * norm_b)
```

```bash
python -m doctest similarity.py          # silent when every example passes
python -m doctest -v similarity.py       # lists every example it ran
```

<!-- run: python -c "import doctest, similarity; print(similarity.cosine_similarity.__doc__.splitlines()[0]); print(doctest.testmod(similarity))" -->
```output
Return the cosine similarity of two vectors of equal length.
TestResults(failed=0, attempted=3)
```

> [!WARNING]
> A docstring that disagrees with the code is worse than none. Document behavior, not implementation, keep the text short enough to maintain, and let doctests or tests catch the drift.

> [!TIP]
> Doctests suit small, stable examples. Run them in CI with `python -m doctest` or `pytest --doctest-modules`, and use a real test suite (tutorial 11) for everything else.

> [!IMPORTANT]
> Interview question: "What is a docstring, and how does it differ from a comment?" Answer: a docstring is a string literal that becomes the object's `__doc__` and is shown by `help()` and editors; it says what the code does and how to use it. A comment is ignored by Python and explains why the code is written the way it is.

### Type hints, mypy and pyright

Chapter [2](#2-names-objects-and-dynamic-typing-beginner) introduced **type hints**: annotations such as `count: int` and `-> str` that say what a function expects and returns. Python ignores them at run time. A **static type checker** reads them without running the program and reports calls that cannot be right. The two common ones are **mypy** and **Pyright**; Pylance, the VS Code extension, builds on Pyright, so you see its findings as you type. Think of labels on warehouse boxes: nothing forces you to pack the right goods, but an inspector with a clipboard checks before anything ships.

The modern spellings (Python 3.12 baseline) are `list[int]`, `dict[str, float]`, `tuple[int, str]`, `tuple[int, ...]` for any length, `int | None` for "an int or nothing", `Callable[[int], str]` (from `collections.abc`) for functions, and `Any` (from `typing`) for "do not check this".

```python
def total_tokens(counts: list[int], limit: int | None = None) -> int:
    total = sum(counts)
    return total if limit is None else min(total, limit)

print(total_tokens([3, 4, 5]), total_tokens([3, 4, 5], limit=10))
print(total_tokens.__annotations__)

try:
    total_tokens(5)             # wrong type: Python does not check it up front
except TypeError as exc:
    print("TypeError:", exc)
```

The wrong call fails only when `sum(5)` finally runs. A checker finds it without running anything. This file contains two wrong calls, on lines 6 and 7:

<!-- file: tokens.py -->
```python
def total_tokens(counts: list[int], limit: int | None = None) -> int:
    total = sum(counts)
    return total if limit is None else min(total, limit)


total_tokens(5)
total_tokens([1, 2], limit="ten")
```

```bash
python -m pip install mypy
python -m mypy tokens.py
```

```text
tokens.py:6: error: Argument 1 to "total_tokens" has incompatible type "int"; expected "list[int]"  [arg-type]
tokens.py:7: error: Argument "limit" to "total_tokens" has incompatible type "str"; expected "int | None"  [arg-type]
Found 2 errors in 1 file (checked 1 source file)
```

The wording of checker messages varies with the tool and its version. Real code mixes both worlds: annotate the signatures, and let the checker verify what it can:

```python
def top_k(scores: dict[str, float], k: int = 3) -> list[tuple[str, float]]:
    """Return the k best (name, score) pairs, best first, ties by name."""
    ranked = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:k]

print(top_k({"b": 0.5, "a": 0.9, "c": 0.9, "d": 0.1}, k=2))
```

> [!NOTE]
> [3.14+] Annotations are evaluated lazily, so a class can name itself in its own hints without quotes. On Python 3.12 and 3.13, write such names as strings (`"Node"`) or start the file with `from __future__ import annotations`.

> [!WARNING]
> Hints are promises that only a checker verifies. Data from outside the program (JSON, user input, a model's reply) must still be checked by your code at the boundary. Overusing `Any` or `# type: ignore` switches the checking off exactly where bugs hide.

> [!TIP]
> Adopt hints gradually: annotate public function signatures first, run the checker in CI, and turn on stricter settings (`strict = true` in the `[tool.mypy]` section of `pyproject.toml`) for new code.

> [!IMPORTANT]
> Interview question: "Does Python enforce type hints?" (E3) Answer: no. They are annotations that Python stores and ignores. Static checkers such as mypy and Pyright use them to find errors before the program runs, and some libraries read them at run time for validation or serialization.

### Formatting and linting with ruff (or black)

A **formatter** rewrites the layout of your code (spaces, quotes, line breaks) into one standard form, so nobody argues about style again. A **linter** inspects code without running it and reports likely bugs and bad practice: unused imports, undefined names, mutable default arguments, shadowed built-ins, outdated syntax. A formatter is the automatic typesetter; a linter is the spell-checker. **Ruff** does both and is the common choice today; `black` is the long-established formatter, and `flake8` and `pylint` are older linters. Choose one formatter and one linter, and commit their settings.

```bash
python -m pip install ruff         # or: uv tool install ruff    or: pipx install ruff
ruff format .                      # rewrite files in the standard layout
ruff format --check .              # for CI: exit status 1 if any file would change
ruff check .                       # report problems
ruff check --fix .                 # apply the safe automatic fixes
```

Settings live in `pyproject.toml`, the standard project file (tutorial 07). Each letter group selects a family of rules: `E` style errors, `F` Pyflakes (unused imports, undefined names), `I` import order, `B` bugbear (likely bugs), `UP` modernization, `A` shadowed built-ins:

```toml
[tool.ruff]
line-length = 88
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "A"]
```

Run on a small file that has the four classic problems (two unused imports, a mutable default, a comparison with `None` and a variable called `list`), the compact output format lists one finding per line:

```text
demo.py:1:8: F401 [*] `os` imported but unused
demo.py:2:8: F401 [*] `sys` imported but unused
demo.py:5:23: B006 Do not use mutable data structures for argument defaults
demo.py:11:17: E711 Comparison to `None` should be `cond is None`
demo.py:13:5: A001 Variable `list` is shadowing a Python builtin
Found 5 errors.
```

The findings are real bugs, not matters of taste. The block shows what rule `B006` protects you from:

```python
def add_tag(tag, tags=[]):          # linters flag this default list
    tags.append(tag)
    return tags

def add_tag_fixed(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags

print(add_tag("a"))
print(add_tag("b"))                 # the default list is shared by every call
print(add_tag_fixed("a"), add_tag_fixed("b"))
```

> [!WARNING]
> A linter gives advice, and some automatic fixes are marked unsafe because they can change behavior. Review the diff before you commit. Do not silence rules wholesale with `# noqa`; fix the code or change the configuration once, in one visible place. The set of rules that are on by default and the wording of messages change between ruff versions, so pin the version and list the rules you want.

> [!TIP]
> Run `ruff format --check .` and `ruff check .` in CI, and run them before every commit with a Git hook (the `pre-commit` tool manages them). Turn on "format on save" in your editor, and the CI step will almost never fail.

> [!IMPORTANT]
> Interview question: "What is the difference between a formatter and a linter?" Answer: a formatter changes layout only, so the program means the same, while a linter analyses code for likely bugs and bad practice and reports (and sometimes fixes) them. Black and `ruff format` are formatters; flake8, pylint and `ruff check` are linters.

### Logging instead of print

The `print()` function is for the output of your program: the results a user or another program asked for. **Logging** records what the program is doing: events with a severity, a source and, if you want, a timestamp. The standard-library `logging` module adds what `print()` cannot: levels (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`) that you can filter, one place to change the format and the destination (console, file, a log service), and the same mechanism for your code and every library. The official [Logging HOWTO](https://docs.python.org/3/howto/logging.html#when-to-use-logging) has a table of when to use which. Think of a ship's log book next to the captain's announcements.

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                    format="%(levelname)s %(name)s: %(message)s")
log = logging.getLogger("trainer")

log.debug("hidden: below the INFO level")
log.info("starting epoch %d", 1)
log.warning("learning rate %.2f is high", 0.5)
log.error("loss is %s", "nan")
```

Note the `%d` and `%s` placeholders: you pass the values as arguments, and the module formats the message only if it is actually emitted. A retry loop around a flaky API call shows the levels at work: failed attempts are warnings, a success is information, giving up is an error:

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                    format="%(levelname)s %(name)s: %(message)s")
log = logging.getLogger("llm_client")

def call_model(outcomes):
    """Try the 'API' until it succeeds; outcomes simulates its replies."""
    for attempt, outcome in enumerate(outcomes, start=1):
        if outcome == "ok":
            log.info("attempt %d succeeded", attempt)
            return "answer"
        log.warning("attempt %d failed: %s", attempt, outcome)
    log.error("giving up after %d attempts", len(outcomes))
    return None

call_model(["timeout", "rate limited", "ok"])
call_model(["timeout", "timeout"])
```

> [!WARNING]
> Without configuration, only warnings and above are shown, in a bare format, on stderr. `basicConfig()` does nothing when the root logger already has handlers, so call it once, at start-up, from `main()` and never from a library.

```python
import subprocess
import sys

code = """
import logging
logging.info("info is hidden by default")
logging.warning("warnings are shown")
"""
run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8")
print("stdout:", repr(run.stdout))
print("stderr:", repr(run.stderr))
```

> [!TIP]
> Create one logger per module with `log = logging.getLogger(__name__)`, configure handlers once in the program's entry point, and read the level from an environment variable such as `LOG_LEVEL`. Never log secrets or personal data, and use `log.exception("...")` inside an `except` block to record the traceback. Tutorial 11 covers handlers, structured JSON logs and testing with `caplog`.

> [!IMPORTANT]
> Interview question: "Why use `logging` instead of `print`?" Answer: levels you can filter, configurable format and destination, timestamps and source names, one mechanism shared with libraries, and no code changes to turn verbosity up or down. `print` stays right for the program's actual output.

### assert versus real validation

An **assertion** states something that must be true if the program is correct: `assert total > 0, "total must be positive"`. When the condition is false, Python raises `AssertionError`. The crucial detail: when Python runs with the `-O` option (or `PYTHONOPTIMIZE` is set), `assert` statements are not executed at all. So an assertion is a tool for finding your own bugs (and the language of tests), never a gate for input. **Validation** checks data that comes from outside the code: users, files, networks, models, callers of a public function. It must always run, so it uses `if` and `raise`. Asserts are the engineer's private sanity checks; validation is the security gate for visitors.

```python
import subprocess
import sys

code = "assert 1 + 1 == 3, 'arithmetic is broken'\nprint('the assertion was skipped')"

normal = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8")
optimized = subprocess.run([sys.executable, "-O", "-c", code], capture_output=True, text=True, encoding="utf-8")

print("normal:", normal.returncode, normal.stderr.strip().splitlines()[-1])
print("with -O:", optimized.returncode, optimized.stdout.strip())
```

A model-API client validates its parameters with exceptions, because callers can pass anything, and uses an assertion for an internal invariant that only a bug could break:

```python
import math

def set_temperature(value):
    if not isinstance(value, (int, float)) or not 0 <= value <= 2:
        raise ValueError(f"temperature must be a number from 0 to 2, got {value!r}")
    return float(value)

def normalize(weights):
    total = sum(weights)
    result = [w / total for w in weights]
    assert math.isclose(sum(result), 1.0), "normalized weights must sum to 1"
    return result

print(set_temperature(0.7))
try:
    set_temperature(7)
except ValueError as exc:
    print("ValueError:", exc)
print(normalize([1, 1, 2]))
```

> [!WARNING]
> `assert (condition, "message")` with parentheses asserts a non-empty tuple, which is always true, so the check never fires. Python warns about it at compile time. Also never put code with side effects into an assertion: under `-O` it disappears.

```python
import warnings

source = "x = 5\nassert (x > 10, 'x must be greater than 10')\n"

with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    compile(source, "<demo>", "exec")

print(caught[0].category.__name__, "-", caught[0].message)
```

> [!TIP]
> Validate once, at the edges of the program (command-line arguments, files, API payloads), with exceptions that say what was expected and what was received. Inside, trust your own functions and use assertions for invariants. `pytest` rewrites `assert` to explain failures, which is why tests use it freely.

> [!IMPORTANT]
> Interview question: "When should you use `assert`, and when an exception?" Answer: `assert` for conditions that can only fail because of a bug (internal invariants, tests); it can be disabled with `-O`. Exceptions such as `ValueError` for anything that comes from outside the program, because they always run.

### Reproducibility: seeds, pinned versions and run manifests

A result is **reproducible** when the same code, the same input and the same environment give the same output. Debugging, experiments and audits all depend on it. Four things break it: random numbers, the order of unordered collections, library and Python versions, and unrecorded settings. Each has a standard remedy.

**Random numbers.** Seeding a pseudo-random generator makes its sequence repeatable. Seeding the global generator (`random.seed`) affects every piece of code that uses it, including libraries; a private `random.Random(seed)` object is isolated. NumPy and PyTorch have their own generators and their own seeds (`numpy.random.default_rng(seed)`, `torch.manual_seed(seed)`): seed each library you use.

```python
import random

random.seed(0)
first = [random.random() for _ in range(3)]
random.seed(0)
second = [random.random() for _ in range(3)]
print(first == second)

private = random.Random(42)                    # a generator that only your code uses
print(private.random() == random.Random(42).random())
```

> [!WARNING]
> A seed repeats results only on the same Python version. The documentation guarantees the sequence of `random()` for a given seed across versions, but the algorithms behind `shuffle`, `sample`, `randint` and the seeding of other types may change between releases. Record the Python version with the seed.

**Unordered collections.** The hash of a string changes from one run of Python to the next, on purpose, as a defense against attacks on hash tables. As a consequence, the iteration order of a set of strings differs between runs. The environment variable `PYTHONHASHSEED` fixes the hash seed (useful for debugging), but the real remedy is never to depend on set order: sort before printing, saving or comparing.

```python
import os
import subprocess
import sys

def set_order(hash_seed):
    code = "print(list({'alpha', 'beta', 'gamma', 'delta', 'omega', 'sigma'}))"
    env = dict(os.environ, PYTHONHASHSEED=str(hash_seed))
    run = subprocess.run([sys.executable, "-c", code], env=env,
                         capture_output=True, text=True, encoding="utf-8")
    return run.stdout.strip()

print("same hash seed, same order:", set_order(1) == set_order(1))
print("different hash seeds, different orders:", len({set_order(1), set_order(2), set_order(3)}) > 1)
```

**Versions.** Record the exact versions you used and install the same ones elsewhere. `python -m pip freeze > requirements.txt` writes every installed package with its exact version, and `python -m pip install -r requirements.txt` recreates the set. Lock files and hashes (tutorial 07) are the stricter version of the same idea, and the Python version itself belongs in the record too.

**Settings.** The cheapest habit is a **run manifest**: a small record of everything that defines a run, written next to its results.

```python
import platform
import sys
from importlib import metadata

def package_version(name):
    try:
        return metadata.version(name)
    except metadata.PackageNotFoundError:
        return None

def run_manifest(seed, packages=("pip",)):
    return {
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "platform": sys.platform,
        "seed": seed,
        "packages": {name: package_version(name) for name in packages},
    }

manifest = run_manifest(seed=7)
print(sorted(manifest))                        # the keys; the values depend on the machine
print(manifest["seed"])
```

> [!TIP]
> Make the seed a command-line argument with a default, log it at start-up, and save the manifest with the results. When a result looks wrong, the first question "what exactly produced this?" then has an answer.

> [!IMPORTANT]
> Interview question: "How do you make a Python experiment reproducible?" Answer: seed every random generator you use (and log the seed), avoid depending on set or filesystem order (sort first), pin Python and library versions, and record the configuration of each run. Note that GPU computations can still be non-deterministic unless the framework is told otherwise.

### Configuration and secrets hygiene

**Configuration** is everything that changes between machines or deployments without changing the code: a model name, a service address, a timeout, a log level. A **secret** is a credential: an API key, a token, a password. The rules are short. Keep both out of the source code. Read them from the environment when the program starts. Fail immediately, with a clear message, when something required is missing or invalid, instead of failing hours later. Never print or log a secret.

```python
import os

def load_settings(environ=os.environ):
    api_key = environ.get("LLM_API_KEY")
    if not api_key:
        raise RuntimeError("LLM_API_KEY is not set; export it before starting")
    return {
        "api_key": api_key,
        "model": environ.get("LLM_MODEL", "small-1"),
        "timeout_s": float(environ.get("LLM_TIMEOUT_S", "30")),
    }

def describe(settings):
    """A copy that is safe to log: only the last four characters of the key."""
    return {**settings, "api_key": "***" + settings["api_key"][-4:]}

fake_environment = {"LLM_API_KEY": "sk-test-0000-demo-1234", "LLM_TIMEOUT_S": "10"}
print(describe(load_settings(fake_environment)))

try:
    load_settings({})
except RuntimeError as exc:
    print("start-up error:", exc)
```

The key above is a clearly fake placeholder. `load_settings` takes the environment as a parameter, so a test can pass a plain dictionary. Real programs often layer sources, where later ones win: defaults in code, then a settings file, then environment variables, then command-line options. Dictionary merging expresses that precedence in one line:

```python
defaults = {"model": "small-1", "temperature": 0.2}
from_file = {"temperature": 0.7}
from_environment = {"model": "large-2"}
from_command_line = {}

print({**defaults, **from_file, **from_environment, **from_command_line})
```

A `.env` file (one `NAME=value` per line) is a convenient way to keep variables for local work. It holds real secrets, so it must never be committed. Commit a `.env.example` with placeholder values instead, so that others know which variables exist:

```text
# .env.example: copy to .env and fill in real values; .env is listed in .gitignore
LLM_API_KEY=replace-me
LLM_MODEL=small-1
LLM_TIMEOUT_S=30
```

> [!CAUTION]
> A secret committed to Git stays in the history even after you delete the file, and public repositories are scanned for keys within minutes. If a key was ever committed, printed in a log or pasted in a chat, treat it as leaked: revoke it, create a new one, and only then clean up. Keep secrets out of command-line arguments, out of exception messages, out of notebooks that you share, and out of container images.

> [!WARNING]
> Convenience hides leaks: `print(settings)`, `repr()` of a configuration object, `logging` of a request with its headers, and error messages that include the failing URL with its key. Redact before you log, as `describe()` does.

> [!TIP]
> Interactive tools can ask for a secret with `getpass.getpass()`, which does not echo it. Servers and CI use their platform's secret store (an environment variable injected at run time), and rotate keys on a schedule. Give each key the fewest permissions that work.

> [!IMPORTANT]
> Interview question: "How do you manage configuration and secrets in a Python application?" Answer: environment variables or a secret manager, read once at start-up into a validated settings object; never hard-coded or committed; a `.env.example` for documentation; redacted in logs; keys rotated and revoked when exposed.

### Project hygiene: .gitignore, one environment per project and a minimal layout

Every project gets its own folder, its own virtual environment (chapter [1](#virtual-environments-a-quick-start) hmm

## 12. AI engineer's lens

Production AI code is mostly ordinary Python around a model: parsing messages, estimating tokens, batching requests, splitting data and comparing metrics. The six examples below apply this tutorial to those jobs. They use only the standard library and fake data, so they run offline and print the same output every time.

### Float accumulation, softmax and test tolerances

A model produces **logits**, raw scores that the **softmax** function turns into probabilities that add up to 1. Probabilities and metrics are floats, so the rounding behaviour from chapter [4](#4-floating-point-numbers-and-big-integers-in-depth-advanced) appears in real code. Three habits help: add with `math.fsum`, keep `exp()` in range, and compare with a tolerance instead of `==`.

```python
import math

running = 0.0  # a running total in a loop, as in a training loop, loses a little each step
for p in [0.1] * 10:
    running += p
print(running, running == 1.0)
print(math.fsum([0.1] * 10) == 1.0, math.isclose(running, 1.0))


def softmax(logits):
    top = max(logits)  # subtracting the maximum leaves the result unchanged
    exps = [math.exp(x - top) for x in logits]  # and keeps exp() in range
    total = math.fsum(exps)
    return [e / total for e in exps]


try:
    math.exp(1000.0)  # what a naive softmax computes for a logit of 1000
except OverflowError as exc:
    print("naive softmax:", type(exc).__name__)
print([round(p, 4) for p in softmax([1000.0, 1001.0, 1002.0])])
uniform = softmax([0.0, 0.0, 0.0, 0.0])
assert all(math.isclose(p, 0.25) for p in uniform)
assert math.isclose(math.fsum(uniform), 1.0)
```

```output
0.9999999999999999 False
True True
naive softmax: OverflowError
[0.09, 0.2447, 0.6652]
```

> [!NOTE]
> [3.12+] The built-in `sum()` switched to a more accurate algorithm for floats (the documentation says "on most builds"), so `sum([0.1] * 10)` is already `1.0` here. A hand-written `+=` loop has no such protection. Prefer `math.fsum` when the total matters.

Subtracting `top` is the core of the **log-sum-exp** trick: `log(sum(exp(v)))` is computed as `top + log(sum(exp(v - top)))`, which is how libraries add log-probabilities without overflow.

> [!IMPORTANT]
> Interview question: "How do you compare floats in a test?" Answer: `math.isclose` with a relative tolerance, plus `abs_tol` when the expected value is `0`; never `==` on computed values.

### The truthiness trap with array-like objects

Chapter [5](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate) showed that an object is falsy when `__bool__` returns `False` or `__len__` returns `0`. Array libraries break the habit "empty means falsy" on purpose: NumPy raises `ValueError` when you ask for the truth value of an array with more than one element, because "is this array true?" has no single answer. The classes below reproduce both behaviours without installing anything.

```python
class Embedding:
    """Array-like container: with only __len__ defined, truthy means "not empty"."""

    def __init__(self, values):
        self.values = list(values)

    def __len__(self):
        return len(self.values)


class AmbiguousArray(Embedding):
    """Mimics NumPy: one truth value for many numbers is an error."""

    def __bool__(self):
        raise ValueError("truth value is ambiguous, use .any() or .all()")


def describe(vector):
    if vector is None:  # "missing" and "empty" are different situations
        return "missing"
    return "empty" if len(vector) == 0 else f"{len(vector)} values"


print(bool(Embedding([])), bool(Embedding([0.0, 0.0])))  # length decides, not the values
print([describe(v) for v in (None, Embedding([]), Embedding([0.0, 0.0]))])
try:
    if AmbiguousArray([1.0, 2.0]):
        print("never reached")
except ValueError as exc:
    print("ValueError:", exc)
```

```output
False True
['missing', 'empty', '2 values']
ValueError: truth value is ambiguous, use .any() or .all()
```

> [!WARNING]
> `vector = vector or default_vector` and `if not vector:` look harmless but fail or misfire with array-like objects: the first raises for arrays, the second treats a missing vector and an empty one alike. Test `is None` for "missing" and `len()` for "empty".

### Routing messages and tool calls with match

A chat or agent loop receives dictionaries: user messages, **tool calls** (structured requests from the model to run one of your functions) and API errors. Structural pattern matching (chapter [9](#9-structural-pattern-matching-intermediate-to-advanced)) routes them without a ladder of `if` statements and `.get()` calls.

```python
def route(event):
    match event:
        case {"type": "message", "role": "user", "content": str(text)}:
            return f"answer the user: {text!r}"
        case {"type": "tool_call", "name": "search", "arguments": {"query": str(query)}}:
            return f"run search for {query!r}"
        case {"type": "tool_call", "name": "search"}:
            return "reject: search needs a query"
        case {"type": "tool_call", "name": str(name)}:
            return f"reject unknown tool {name!r}"
        case {"type": "error", "status": 429 | 503 as status}:
            return f"retry later (status {status})"
        case {"type": "error", "status": int(status)}:
            return f"give up (status {status})"
        case _:
            return "ignore malformed event"


events = [
    {"type": "message", "role": "user", "content": "hello"},
    {"type": "tool_call", "name": "search", "arguments": {"query": "python match"}},
    {"type": "tool_call", "name": "search", "arguments": {}},
    {"type": "tool_call", "name": "delete_files", "arguments": {}},
    {"type": "error", "status": 429},
    {"type": "error", "status": 400},
    {"type": "message", "role": "user"},
]
for event in events:
    print(route(event))
```

```output
answer the user: 'hello'
run search for 'python match'
reject: search needs a query
reject unknown tool 'delete_files'
retry later (status 429)
give up (status 400)
ignore malformed event
```

A mapping pattern checks that the keys exist and the values have the right type, and it ignores extra keys, so adding a field to an event does not break old cases. Cases are tried from top to bottom, so the specific `search` patterns come before the generic tool case.

### Token estimates and batch arithmetic with divmod

Models read **tokens** (pieces of text) and every request has a context limit. You often need a cheap estimate before sending text, and `divmod` (chapter [3](#3-numbers-and-the-built-in-types-beginner-to-intermediate)) splits work into batches.

```python
def estimate_tokens(text):
    """Rough guard: about 4 characters per token for English prose."""
    return -(-len(text) // 4)  # negate, floor-divide, negate: rounds up


def fits_budget(prompt, context_limit=4096, reserved_output=512, margin=0.9):
    return estimate_tokens(prompt) <= (context_limit - reserved_output) * margin


def batch_sizes(n_items, batch_size):
    full, rest = divmod(n_items, batch_size)
    return [batch_size] * full + ([rest] if rest else [])


def split_evenly(n_items, n_workers):
    base, extra = divmod(n_items, n_workers)  # the first `extra` workers get one more item
    return [base + 1] * extra + [base] * (n_workers - extra)


prompt = "Summarize the following support ticket in two sentences. " * 3
print(len(prompt), estimate_tokens(prompt), fits_budget(prompt), fits_budget(prompt * 100))
print(batch_sizes(1050, 256), split_evenly(10, 4))
assert sum(batch_sizes(1050, 256)) == 1050 and sum(split_evenly(10, 4)) == 10
```

```output
171 43 True False
[256, 256, 256, 256, 26] [3, 3, 2, 2]
```

> [!WARNING]
> The four-characters rule is a heuristic for English prose. A real tokenizer learns a vocabulary of sub-word pieces, so the true count depends on the model, the language and the content: code, numbers and non-English text often need more tokens per character. Use the model's own tokenizer when exact counts matter, and keep a safety margin when you only estimate.

### Stable bucket ids with hashlib instead of hash()

Sharding data, assigning users to experiment groups and making train and validation splits need the same key to land in the same bucket on every run and every machine. The built-in `hash()` of a `str` is salted per process, so it cannot do that. A digest from `hashlib` is stable, and because Python integers have no size limit (chapter [4](#4-floating-point-numbers-and-big-integers-in-depth-advanced)), you can turn the whole 256-bit digest into an `int` and take the remainder.

```python
import hashlib
import os
import subprocess
import sys


def bucket(key, n_buckets):
    digest = hashlib.sha256(key.encode("utf-8")).digest()  # 32 bytes, identical everywhere
    return int.from_bytes(digest, "big") % n_buckets  # a 256-bit int: no overflow


def builtin_hash_in_new_process(seed):
    env = {**os.environ, "PYTHONHASHSEED": str(seed)}
    run = subprocess.run(
        [sys.executable, "-c", "print(hash('user-42'))"],
        env=env, capture_output=True, text=True, check=True,
    )
    return int(run.stdout)


counts = [0] * 4
for i in range(1000):
    counts[bucket(f"user-{i}", 4)] += 1
print(counts, sum(counts))
print(len({builtin_hash_in_new_process(seed) for seed in (1, 2, 3)}), "different hash() values")
```

```output
[255, 243, 259, 243] 1000
3 different hash() values
```

> [!IMPORTANT]
> Interview question: "Why can't you use `hash()` to shard keys across machines?" Answer: for `str` and `bytes` it is salted per process (see `PYTHONHASHSEED`), so two runs disagree. Use a digest such as `hashlib.sha256`.

### Typed configuration and reproducible splits

Experiments must be repeatable and configurable without editing code. Chapter [11](#11-production-grade-practices-production) explains seeds and environment-variable settings; this example only combines them: one function turns settings into typed values with defaults and a clear error, and the data split depends on nothing except the seed.

```python
import random


def load_config(environ):
    """Typed settings from a mapping; pass os.environ in real code."""
    fields = {
        "EVAL_SEED": ("seed", int, 0),
        "VAL_FRACTION": ("val_fraction", float, 0.2),
    }
    config = {}
    for var, (name, cast, default) in fields.items():
        raw = environ.get(var)
        try:
            config[name] = default if raw is None else cast(raw)
        except ValueError:
            raise ValueError(f"{var}={raw!r} is not a valid {name}") from None  # hide the low-level error
    return config


def split_dataset(items, val_fraction, seed):
    rng = random.Random(seed)  # a private generator: other code cannot disturb its sequence
    shuffled = list(items)
    rng.shuffle(shuffled)
    cut = round(len(shuffled) * val_fraction)
    return shuffled[cut:], shuffled[:cut]


config = load_config({"EVAL_SEED": "7"})
print(config)
train, val = split_dataset(range(10), config["val_fraction"], config["seed"])
print(sorted(val), len(train))
assert split_dataset(range(10), 0.2, 7) == (train, val)  # same seed, same split
print(sorted(split_dataset(range(10), 0.2, 8)[1]))  # another seed, another split
try:
    load_config({"VAL_FRACTION": "twenty percent"})
except ValueError as exc:
    print(exc)
```

```output
{'seed': 7, 'val_fraction': 0.2}
[3, 8] 8
[2, 8]
VAL_FRACTION='twenty percent' is not a valid val_fraction
```

## 13. Capstone project

You will build a **dataset quality report**: a small command-line program that reads rows of `id,label,score` text (for example model confidence scores for labelled examples), rejects bad rows and prints how clean the data is. It uses `match` to classify rows (chapter [9](#9-structural-pattern-matching-intermediate-to-advanced)), `math.fsum` and `Decimal` for the numbers (chapter [4](#4-floating-point-numbers-and-big-integers-in-depth-advanced)), formatted output (chapter [10](#10-scripts-input-and-the-command-line-beginner-to-intermediate)) and `assert` for tests (chapter [11](#11-production-grade-practices-production)).

Each input row has the form `id,label,score`, for example `1,cat,0.91`, and the first line is a header. A row is either fine or fails in one of four ways: the score is empty (`missing`), is not a number (`not_a_number`), lies outside 0 to 1 (`out_of_range`), or the row has the wrong number of fields (`wrong_shape`).

### Step 1: classify one line

`classify` splits a line into fields and matches the list. The first case has three items and an empty last one: `_` ignores the id and `""` is a literal pattern for the empty string. The second case captures the score text, converts it and checks the range. The wildcard `case _` catches every other shape. The chained comparison `0.0 <= score <= 1.0` is `False` for `nan`, so `nan` is rejected as out of range without a special case.

```python
def classify(line):
    """Return (kind, label, score). kind is "ok" or the reason the row is rejected."""
    match [field.strip() for field in line.split(",")]:
        case [_, label, ""]:
            return ("missing", label, None)
        case [_, label, text]:
            try:
                score = float(text)
            except ValueError:
                return ("not_a_number", label, None)
            if 0.0 <= score <= 1.0:  # False for nan, so nan is rejected too
                return ("ok", label, score)
            return ("out_of_range", label, score)
        case _:
            return ("wrong_shape", None, None)


for line in ["1,cat,0.91", "4,bird,", "5,dog,1.7", "6,cat,abc", "8,dog", "11,dog,nan", "12,cat, 0.5 "]:
    print(f"{line!r:<16} -> {classify(line)}")
```

```output
'1,cat,0.91'     -> ('ok', 'cat', 0.91)
'4,bird,'        -> ('missing', 'bird', None)
'5,dog,1.7'      -> ('out_of_range', 'dog', 1.7)
'6,cat,abc'      -> ('not_a_number', 'cat', None)
'8,dog'          -> ('wrong_shape', None, None)
'11,dog,nan'     -> ('out_of_range', 'dog', nan)
'12,cat, 0.5 '   -> ('ok', 'cat', 0.5)
```

### Step 2: summarize with fsum and Decimal

`summarize` takes the classified rows, counts every kind, groups the valid scores by label and computes the statistics. `math.fsum` adds the scores accurately, so the mean does not depend on the order of the rows. The share of valid rows uses `Decimal` with an explicit rounding rule: `quantize` rounds half up, as a business report expects, while `round(6.25, 1)` rounds half to even and gives `6.2`.

```python
import math
from decimal import ROUND_HALF_UP, Decimal


def percent(part, whole):
    """Exact decimal percentage rounded half up."""
    if whole == 0:
        return Decimal("0.0")
    return (Decimal(part) * 100 / Decimal(whole)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def summarize(rows):
    counts, scores_by_label = {}, {}
    for kind, label, score in rows:
        counts[kind] = counts.get(kind, 0) + 1
        if kind == "ok":
            scores_by_label.setdefault(label, []).append(score)
    scores = [s for group in scores_by_label.values() for s in group]
    return {
        "total": len(rows),
        "counts": counts,
        "valid_pct": percent(counts.get("ok", 0), len(rows)),
        "mean": math.fsum(scores) / len(scores) if scores else None,
        "low": min(scores, default=None),
        "high": max(scores, default=None),
        "labels": {label: (len(g), math.fsum(g) / len(g)) for label, g in sorted(scores_by_label.items())},
    }


rows = [("ok", "cat", 0.91), ("ok", "dog", 0.88), ("missing", "bird", None), ("ok", "cat", 0.35), ("out_of_range", "dog", 1.7)]
summary = summarize(rows)
print(summary["counts"], summary["valid_pct"], round(summary["mean"], 3))
print({label: (n, round(mean, 3)) for label, (n, mean) in summary["labels"].items()})
print(percent(1, 16), round(6.25, 1))
```

```output
{'ok': 3, 'missing': 1, 'out_of_range': 1} 60.0 0.713
{'cat': (2, 0.63), 'dog': (1, 0.88)}
6.3 6.2
```

### Step 3: format the report

`render` turns a summary into text with format specifications from chapter [10](#10-scripts-input-and-the-command-line-beginner-to-intermediate): `:<13` pads on the right, `:>3` aligns right and `:.3f` fixes three decimals. The summary below is typed in by hand and has the shape `summarize` returns.

```python
from decimal import Decimal


def render(summary):
    ok = summary["counts"].get("ok", 0)
    lines = [f"rows: {summary['total']}  valid: {ok} ({summary['valid_pct']}%)"]
    for kind in ("missing", "not_a_number", "out_of_range", "wrong_shape"):
        if kind in summary["counts"]:
            lines.append(f"  rejected {kind:<13}{summary['counts'][kind]:>3}")
    if summary["mean"] is not None:
        lines.append(f"score mean {summary['mean']:.3f}  min {summary['low']:.2f}  max {summary['high']:.2f}")
        for label, (n, mean) in summary["labels"].items():
            lines.append(f"  {label:<6} n={n:<3} mean={mean:.3f}")
    return "\n".join(lines)


summary = {"total": 5, "counts": {"ok": 3, "missing": 1, "out_of_range": 1}, "valid_pct": Decimal("60.0"),
           "mean": 0.7133333333333334, "low": 0.35, "high": 0.91, "labels": {"cat": (2, 0.63), "dog": (1, 0.88)}}
print(render(summary))
```

```output
rows: 5  valid: 3 (60.0%)
  rejected missing        1
  rejected out_of_range   1
score mean 0.713  min 0.35  max 0.91
  cat    n=2   mean=0.630
  dog    n=1   mean=0.880
```

### The complete program with tests

The program joins the three steps. `main` reads the rows from standard input when data is piped in and falls back to a built-in sample otherwise, so it also runs when you start it from an editor. `run_tests` holds plain `assert` statements: one per rejection reason, the rounding rule, row-order independence and the empty-input edge case.

```bash
python report.py < scores.csv
```

```powershell
Get-Content scores.csv | python report.py
```

```python
"""Dataset quality report: python report.py < scores.csv (no input falls back to the sample)."""
import contextlib
import io
import math
import sys
from decimal import ROUND_HALF_UP, Decimal

SAMPLE = """id,label,score
1,cat,0.91
2,dog,0.88
3,cat,0.35
4,bird,
5,dog,1.7
6,cat,abc
7,bird,0.62
8,dog
9,cat,0.78
10,bird,0.99
11,dog,nan
"""
KINDS = ("missing", "not_a_number", "out_of_range", "wrong_shape")


def classify(line):
    """Return (kind, label, score). kind is "ok" or the reason the row is rejected."""
    match [field.strip() for field in line.split(",")]:
        case [_, label, ""]:
            return ("missing", label, None)
        case [_, label, text]:
            try:
                score = float(text)
            except ValueError:
                return ("not_a_number", label, None)
            if 0.0 <= score <= 1.0:  # False for nan, so nan is rejected too
                return ("ok", label, score)
            return ("out_of_range", label, score)
        case _:
            return ("wrong_shape", None, None)


def percent(part, whole):
    """Exact decimal percentage rounded half up."""
    if whole == 0:
        return Decimal("0.0")
    return (Decimal(part) * 100 / Decimal(whole)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def summarize(lines):
    rows = [classify(line) for line in lines[1:] if line.strip()]  # lines[0] is the header
    counts, scores_by_label = {}, {}
    for kind, label, score in rows:
        counts[kind] = counts.get(kind, 0) + 1
        if kind == "ok":
            scores_by_label.setdefault(label, []).append(score)
    scores = [s for group in scores_by_label.values() for s in group]
    return {
        "total": len(rows),
        "counts": counts,
        "valid_pct": percent(counts.get("ok", 0), len(rows)),
        "mean": math.fsum(scores) / len(scores) if scores else None,
        "low": min(scores, default=None),
        "high": max(scores, default=None),
        "labels": {label: (len(g), math.fsum(g) / len(g)) for label, g in sorted(scores_by_label.items())},
    }


def render(summary):
    ok = summary["counts"].get("ok", 0)
    lines = [f"rows: {summary['total']}  valid: {ok} ({summary['valid_pct']}%)"]
    for kind in KINDS:
        if kind in summary["counts"]:
            lines.append(f"  rejected {kind:<13}{summary['counts'][kind]:>3}")
    if summary["mean"] is not None:
        lines.append(f"score mean {summary['mean']:.3f}  min {summary['low']:.2f}  max {summary['high']:.2f}")
        for label, (n, mean) in summary["labels"].items():
            lines.append(f"  {label:<6} n={n:<3} mean={mean:.3f}")
    return "\n".join(lines)


def main(stdin=None):
    stream = sys.stdin if stdin is None else stdin
    lines = [] if stream.isatty() else stream.read().splitlines()
    print(render(summarize(lines or SAMPLE.splitlines())))


def run_tests():
    assert classify("1,cat,0.5") == ("ok", "cat", 0.5)
    assert classify("2,cat,") == ("missing", "cat", None)
    assert classify("3,cat,abc")[0] == "not_a_number"
    assert classify("4,cat,1.5") == ("out_of_range", "cat", 1.5)
    assert classify("5,cat,nan")[0] == "out_of_range"
    assert classify("6,cat")[0] == "wrong_shape" and classify("7,cat,0.5,extra")[0] == "wrong_shape"
    assert percent(1, 16) == Decimal("6.3") and round(6.25, 1) == 6.2  # half up versus half to even
    lines = SAMPLE.splitlines()
    summary = summarize(lines)
    assert summary["total"] == 11 and summary["counts"]["ok"] == 6 and summary["valid_pct"] == Decimal("54.5")
    assert math.isclose(summary["mean"], 4.53 / 6)
    assert summarize([lines[0]] + lines[:0:-1])["mean"] == summary["mean"]  # fsum: row order does not matter
    assert summarize(lines[:1])["mean"] is None  # header only: no division by zero
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        main(io.StringIO("id,label,score\n1,cat,1.0\n2,cat,0.0\n"))
    assert "rows: 2  valid: 2 (100.0%)" in buffer.getvalue()
    print("all tests passed")


if __name__ == "__main__":
    run_tests()
    main()
```

```output
all tests passed
rows: 11  valid: 6 (54.5%)
  rejected missing        1
  rejected not_a_number   1
  rejected out_of_range   2
  rejected wrong_shape    1
score mean 0.755  min 0.35  max 0.99
  bird   n=2   mean=0.805
  cat    n=3   mean=0.680
  dog    n=1   mean=0.880
```

## 14. Solving this section's programming problems

Every problem follows the same routine: read the task, open the hints one at a time, write down the edge cases, estimate the complexity, and only then open the reference solution. Each solution ends with `assert` statements that mirror the README examples, so a run that prints nothing unexpected means the tests passed.

### 1. FizzBuzz

Given an integer `n`, return the numbers from 1 to `n` separated by spaces, with `Fizz` for multiples of 3, `Buzz` for multiples of 5 and `FizzBuzz` for multiples of both. For `n = 15` the result is `1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz`.

#### Hints

1. Concept: `i` is a multiple of `k` exactly when `i % k == 0` (chapter [3](#3-numbers-and-the-built-in-types-beginner-to-intermediate)).
2. Technique: build the word by concatenation. Start with an empty string, add `Fizz` when `i % 3 == 0`, add `Buzz` when `i % 5 == 0`; an empty word means "use the number". That needs no separate branch for 15 and never repeats a check.
3. Outline: `for i in range(1, n + 1)`, append `word or str(i)` to a list, return `" ".join(parts)`.

#### Edge cases to test

`n = 0` and negative `n` (empty result), `n = 1`, `n = 3` (ends with `Fizz`), `n = 5` (ends with `Buzz`) and `n = 15` (the README example).

#### Complexity

Time O(n); space O(n) for the joined string (O(1) extra if you print each item as you go).

<details>
<summary>Reference solution</summary>

```python
def fizzbuzz(n):
    parts = []
    for i in range(1, n + 1):
        word = ""
        if i % 3 == 0:
            word += "Fizz"
        if i % 5 == 0:
            word += "Buzz"
        parts.append(word or str(i))  # an empty word is falsy, so the number is used
    return " ".join(parts)


def fizzbuzz_match(n):
    """Same result with pattern matching on the two remainders."""
    parts = []
    for i in range(1, n + 1):
        match (i % 3, i % 5):
            case (0, 0):
                parts.append("FizzBuzz")
            case (0, _):
                parts.append("Fizz")
            case (_, 0):
                parts.append("Buzz")
            case _:
                parts.append(str(i))
    return " ".join(parts)


expected = "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz"
assert fizzbuzz(15) == expected
assert fizzbuzz_match(15) == expected
assert fizzbuzz(0) == "" and fizzbuzz(1) == "1" and fizzbuzz(-3) == ""
assert fizzbuzz(5).endswith("Buzz") and fizzbuzz(3).endswith("Fizz")
print(fizzbuzz(15))
```

```output
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz
```

</details>

### 2. Leap Year Check

Given an integer `year`, return `True` if it is a leap year, otherwise `False`. A year is a leap year if it is divisible by 4, except years divisible by 100, which count only when they are also divisible by 400. For `2024`, `1900` and `2000` the answers are `True`, `False` and `True`.

#### Hints

1. Concept: three divisibility tests with `%`. The rules are nested exceptions: 4 is the rule, 100 is the exception, 400 is the exception to the exception.
2. Technique: one boolean expression using `and` and `or` (short-circuit, chapter [5](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate)), or an `if` chain that tests the most specific rule first.
3. Outline: `year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)`. Return the expression itself instead of `if ...: return True` followed by `else: return False`.

#### Edge cases to test

1900 and 2100 (divisible by 100, not by 400: `False`), 2000 and 2400 (`True`), 2024 (`True`), 2023 (`False`), 1, 4 and 100. Years `<= 0` follow the same arithmetic (the proleptic Gregorian calendar), so decide whether to reject them.

#### Complexity

O(1) time and space.

<details>
<summary>Reference solution</summary>

```python
import calendar


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def is_leap_year_chain(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


cases = {2024: True, 1900: False, 2000: True, 2100: False, 2400: True, 2023: False, 4: True, 100: False}
assert all(is_leap_year(y) is r and is_leap_year_chain(y) is r for y, r in cases.items())
assert all(is_leap_year(y) == is_leap_year_chain(y) == calendar.isleap(y) for y in range(1, 5001))
print([is_leap_year(y) for y in (2024, 1900, 2000)])
```

```output
[True, False, True]
```

</details>

### 3. Sum of Digits

Given a non-negative integer `n`, return the sum of its decimal digits without converting the number to a string. For `n = 12345` the answer is `15`.

#### Hints

1. Concept: in base 10, `n % 10` is the last digit and `n // 10` is the number without its last digit (chapter [3](#3-numbers-and-the-built-in-types-beginner-to-intermediate)).
2. Technique: repeat "take the last digit, then drop it" until the number reaches 0. `divmod(n, 10)` returns both parts in one call.
3. Outline: `total = 0`; `while n:` unpack `n, digit = divmod(n, 10)` and add `digit`; return `total`. Reject negative input explicitly and write the policy down.

#### Edge cases to test

`0` (the loop never runs and the answer is 0), single digits, zeros inside the number (`1001` gives 2), a huge value such as `10**30` (big integers need no change, chapter [4](#4-floating-point-numbers-and-big-integers-in-depth-advanced)) and a negative input (`ValueError` here).

#### Complexity

O(d) loop steps for d digits, and d is about log10(n). For huge integers each step costs O(d) as well, so the real cost grows like d squared.

<details>
<summary>Reference solution</summary>

```python
def digit_sum(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    total = 0
    while n:
        n, digit = divmod(n, 10)
        total += digit
    return total


assert digit_sum(12345) == 15
assert digit_sum(0) == 0 and digit_sum(7) == 7 and digit_sum(1001) == 2
assert digit_sum(10**30) == 1 and digit_sum(10**18 - 1) == 9 * 18
assert all(digit_sum(n) == sum(map(int, str(n))) for n in range(5000))  # str only in the test oracle
try:
    digit_sum(-5)
except ValueError as exc:
    print("negative input:", exc)
print(digit_sum(12345))
```

```output
negative input: n must be non-negative
15
```

</details>

### 4. Swap Without Temp Variable

Given two variables `a` and `b`, swap their values without a third variable and print them. For `a = 3, b = 7` the output is `a = 7, b = 3`.

#### Hints

1. Concept: Python evaluates the whole right-hand side of an assignment before it binds any name on the left (chapter [2](#2-names-objects-and-dynamic-typing-beginner)).
2. Technique: pack the right side into a tuple and unpack it into the left side, `a, b = b, a`. The classic tricks (arithmetic and XOR) also avoid a temp, but they only work for numbers.
3. Outline: swap in the scope that owns the names. A function cannot swap its caller's variables, because rebinding its parameters changes only its own local names (chapter [6](#6-mutability-references-and-argument-passing-intermediate)); return the swapped pair and let the caller rebind.

#### Edge cases to test

Equal values, values of other types (strings, lists), swapping two elements of one list in place, and swapping inside a function (it must not affect the caller).

#### Complexity

O(1) time and space.

<details>
<summary>Reference solution</summary>

```python
a, b = 3, 7
a, b = b, a
print(f"a = {a}, b = {b}")
assert (a, b) == (7, 3)
first, second = "left", "right"  # any types work
first, second = second, first
assert (first, second) == ("right", "left")
items = [10, 20, 30]
items[0], items[2] = items[2], items[0]  # two elements of one list, in place
assert items == [30, 20, 10]


def broken_swap(x, y):
    x, y = y, x  # rebinds the local names only


def swapped(x, y):
    return y, x


p, q = 3, 7
broken_swap(p, q)
assert (p, q) == (3, 7)  # the caller is unaffected
p, q = swapped(p, q)
assert (p, q) == (7, 3)


def swap_arithmetic(x, y):
    x = x + y
    y = x - y
    x = x - y
    return x, y


def swap_xor(x, y):
    x ^= y
    y ^= x
    x ^= y
    return x, y


assert swap_arithmetic(3, 7) == (7, 3) and swap_xor(3, 7) == (7, 3)
print(swap_arithmetic(1e16, 1.0))  # float precision: the 1.0 is lost
try:
    swap_xor(1.5, 2.5)
except TypeError as exc:
    print("xor swap on floats:", type(exc).__name__)
data = [5, 9, 7]
for i, j in ((0, 2), (1, 1)):  # the second pair names the same slot twice
    data[i] ^= data[j]
    data[j] ^= data[i]
    data[i] ^= data[j]
assert data == [7, 0, 5]  # the 9 was destroyed
```

```output
a = 7, b = 3
(0.0, 1e+16)
xor swap on floats: TypeError
```

</details>

> [!WARNING]
> The arithmetic swap loses precision with floats, the XOR swap raises `TypeError` for anything but integers, and XOR on the same slot twice zeroes the value. Neither is faster or safer in Python, so `a, b = b, a` is the answer to give.

### Practice tasks from the README

The README lists four practice tasks. Two of them repeat problems above; each task below has an outline and a small tested skeleton that you can extend.

#### FizzBuzz with a rules table

Outline: replace the hard-coded 3 and 5 with a list of `(divisor, word)` pairs, join the words of every rule that matches, and fall back to the number. A new rule becomes data instead of a new `if` branch.

```python
def fizzbuzz_rules(n, rules):
    parts = []
    for i in range(1, n + 1):
        word = "".join(text for divisor, text in rules if i % divisor == 0)
        parts.append(word or str(i))
    return " ".join(parts)


rules = [(3, "Fizz"), (5, "Buzz"), (7, "Bazz")]
assert fizzbuzz_rules(15, rules[:2]).endswith("14 FizzBuzz")
assert fizzbuzz_rules(21, rules).endswith("FizzBazz")
assert fizzbuzz_rules(105, rules).endswith("FizzBuzzBazz")
print(fizzbuzz_rules(10, rules))
```

```output
1 2 Fizz 4 Buzz Fizz Bazz 8 Fizz Buzz
```

#### Swap two variables without a temp

Outline: practise the tuple swap on three names (`a, b, c = b, c, a`) and on list elements, then use it to reverse a list in place with two index pointers that move towards each other.

```python
def reverse_in_place(items):
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left, right = left + 1, right - 1
    return items


a, b, c = 1, 2, 3
a, b, c = b, c, a
assert (a, b, c) == (2, 3, 1)
assert reverse_in_place([1, 2, 3, 4]) == [4, 3, 2, 1]
assert reverse_in_place([]) == [] and reverse_in_place([7]) == [7]
print(a, b, c, reverse_in_place(list("abc")))
```

```output
2 3 1 ['c', 'b', 'a']
```

#### Check for leap year

Outline: count leap years in a range without a loop. The number of leap years up to year `y` is `y // 4 - y // 100 + y // 400`, so the count between two years is a difference of two such values. Check it against `calendar.leapdays`, which counts the leap years in a half-open range.

```python
import calendar


def leaps_up_to(year):
    return year // 4 - year // 100 + year // 400


def count_leap_years(first, last):
    return leaps_up_to(last) - leaps_up_to(first - 1)


assert count_leap_years(1900, 2000) == 25
assert count_leap_years(2024, 2024) == 1 and count_leap_years(1900, 1900) == 0
assert all(count_leap_years(a, a + 50) == calendar.leapdays(a, a + 51) for a in range(1, 400))
print(count_leap_years(2001, 2100))
```

```output
24
```

#### Count digits of an integer

Outline: use the loop from problem 3, but count the steps. Zero has one digit, a negative number is counted through `abs`, and the check compares with `len(str(n))`. Avoid `math.log10`: a float cannot always tell `10**15 - 1` from `10**15`.

```python
import math


def count_digits(n):
    n = abs(n)
    count = 1  # zero has one digit
    while n >= 10:
        n //= 10
        count += 1
    return count


assert [count_digits(n) for n in (0, 7, 10, 12345, -999)] == [1, 1, 2, 5, 3]
assert all(count_digits(n) == len(str(n)) for n in range(10_000))
assert count_digits(10**100) == 101
n = 10**15 - 1  # fifteen nines
print(count_digits(n), int(math.log10(n)) + 1)  # log10 returns exactly 15.0: off by one
```

```output
15 16
```

## 15. Interview Q&A

Every question from the section README appears below in README order, grouped by difficulty. Each answer has three parts: a short answer you can say aloud in an interview, a link to the chapter that teaches the topic from scratch, and one follow-up question that interviewers often ask next. If you cannot explain a detail from the short answer, follow the link before you move on.

### Easy

#### What are Python's built-in primitive types?

**Short answer.** Python has no separate "primitive" category: every value is an object. The built-in scalar types are `int` (no size limit), `float` (IEEE-754 double), `complex`, `bool` (a subclass of `int` with the values `True` and `False`), `str` (immutable Unicode text), `bytes` (immutable bytes) and `NoneType` (the single value `None`).
`list`, `tuple`, `dict` and `set` are built-in containers, not primitives.

- **Go deeper:** [Chapter 3: Numbers and the built-in types](#3-numbers-and-the-built-in-types-beginner-to-intermediate).
- **Follow-up:** "Is `bool` really an `int`?" Yes: `isinstance(True, int)` is `True` and `True + True` is `2`.

#### What is the difference between `is` and `==`?

**Short answer.** `==` asks whether two objects have equal values (it calls `__eq__`). `is` asks whether two names refer to the very same object, which is the same as comparing their `id()` values.
Two equal lists are usually two different objects. Use `==` for values and `is` only for singletons such as `None`.

- **Go deeper:** [Chapter 2: Names, objects and dynamic typing](#2-names-objects-and-dynamic-typing-beginner).
- **Follow-up:** "Why write `x is None` instead of `x == None`?" A class can override `__eq__` and answer `True` for anything, but nothing can override `is`.

#### What is dynamic typing? How does it differ from static typing?

**Short answer.** In Python a name has no declared type: the type belongs to the object the name currently refers to and is checked when an operation runs (`x = 1` then `x = "a"` is legal, `1 + "a"` raises `TypeError` at run time).
Statically typed languages such as Java or Rust fix the type of each variable at compile time and reject mismatches before the program starts. Python is dynamically but strongly typed: it does not silently convert `"1" + 1`.
Type hints are optional and are checked by tools such as mypy or pyright, not by the interpreter.

- **Go deeper:** [Chapter 2: Names, objects and dynamic typing](#2-names-objects-and-dynamic-typing-beginner).
- **Follow-up:** "What is duck typing?" Code works with any object that has the methods it calls; the class name does not matter.

#### What is the difference between `/`, `//` and `%`?

**Short answer.** `/` is true division and always returns a `float` (`7 / 2` is `3.5`). `//` is floor division: it rounds toward negative infinity (`7 // 2` is `3`, `-7 // 2` is `-4`).
`%` is the remainder that pairs with `//`, so `a == (a // b) * b + a % b`, and its result has the sign of the divisor (`-7 % 2` is `1`). `divmod(a, b)` returns both values.

- **Go deeper:** [Chapter 3: Numbers and the built-in types](#3-numbers-and-the-built-in-types-beginner-to-intermediate).
- **Follow-up:** "What do `//` and `%` do with floats?" They work too and return floats: `7.5 // 2` is `3.0` and `7.5 % 2` is `1.5`.

#### What values are considered falsy in Python?

**Short answer.** `None`, `False`, zero of every numeric type (`0`, `0.0`, `0j`, `Decimal(0)`, `Fraction(0, 1)`) and empty sequences and containers (`""`, `b""`, `()`, `[]`, `{}`, `set()`, `range(0)`).
A user-defined object is truthy unless its class defines `__bool__` returning `False` or `__len__` returning `0` (`__bool__` is tried first).

- **Go deeper:** [Chapter 5: Operators, truthiness and short-circuiting](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate).
- **Follow-up:** "Why is `if count:` a bug when `0` is a valid count?" It treats `0` like "missing"; write `if count is not None:`.

#### How do `break`, `continue` and `pass` differ?

**Short answer.** `break` leaves the innermost loop at once and skips its `else` block. `continue` abandons the current iteration and jumps to the next one.
`pass` does nothing: it is a placeholder where the syntax needs a statement, such as an empty function or class body.

- **Go deeper:** [Chapter 7: Control flow and loops](#7-control-flow-and-loops-beginner).
- **Follow-up:** "How do you leave two nested loops at once?" `break` exits only the innermost loop; move the loops into a function and `return`, or use a flag.

#### What does `range(start, stop, step)` produce?

**Short answer.** An immutable, lazy sequence of integers that starts at `start`, advances by `step` and stops before `stop` (`stop` is excluded; `step` defaults to 1 and may be negative but never 0).
It stores only the three numbers, so `range(10**9)` costs almost no memory, and it supports `len()`, indexing, slicing, `reversed()` and constant-time membership tests for integers.

- **Go deeper:** [Chapter 7: Control flow and loops](#7-control-flow-and-loops-beginner).
- **Follow-up:** "Is a `range` an iterator?" No, it is a sequence that you can loop over many times; `next(range(3))` raises `TypeError`, while `iter(range(3))` returns an iterator.

### Medium

#### What are mutable and immutable types? Give examples of each.

**Short answer.** An immutable object cannot change after it is created: `int`, `float`, `complex`, `bool`, `str`, `bytes`, `tuple`, `frozenset` and `None`. Operations on them build new objects.
A mutable object can change in place: `list`, `dict`, `set`, `bytearray` and most instances of user-defined classes. Immutability is shallow: a tuple that contains a list can still see that list change.

- **Go deeper:** [Chapter 6: Mutability, references and argument passing](#6-mutability-references-and-argument-passing-intermediate).
- **Follow-up:** "What does `t[0] += [3]` do when `t = ([1], 2)`?" The list is extended in place first, then storing the result back into the tuple raises `TypeError`: you get an error and a changed list.

#### How does Python pass arguments: by value or by reference?

**Short answer.** Neither exactly: Python passes object references by assignment ("call by object reference"). The parameter name is bound to the same object as the argument.
Mutating that object, for example `items.append(1)`, is visible to the caller; rebinding the parameter, for example `items = []`, only changes the local name.

- **Go deeper:** [Chapter 6: Mutability, references and argument passing](#6-mutability-references-and-argument-passing-intermediate).
- **Follow-up:** "How do you keep a function from changing the caller's list?" Work on a copy (`list(items)`, `items.copy()`, `copy.deepcopy` for nested data) or accept an immutable type such as a tuple.

#### What is the difference between `for ... else` and `while ... else`?

**Short answer.** They behave the same way: the `else` block runs when the loop finishes without hitting `break`, that is when the iterable is exhausted (`for`) or the condition becomes false (`while`).
A `break` skips it, and so does leaving the loop through `return` or an exception. The classic use is a search: `else` means "nothing was found".

- **Go deeper:** [Chapter 7: Control flow and loops](#7-control-flow-and-loops-beginner).
- **Follow-up:** "Does `else` run if the loop body never executes?" Yes: an empty iterable or a false first condition counts as finishing normally, so `else` runs.

#### How does short-circuit evaluation work with `and` / `or`?

**Short answer.** `a and b` evaluates `a` and returns it if it is falsy, without evaluating `b`; otherwise it returns `b`. `a or b` returns `a` if it is truthy, without evaluating `b`; otherwise it returns `b`. Both return one of the operands, not necessarily a `bool`.
This enables guards such as `node is not None and node.value` and defaults such as `name or "anonymous"`, whose pitfall is that valid falsy values like `0` and `""` are replaced.

- **Go deeper:** [Chapter 5: Operators, truthiness and short-circuiting](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate).
- **Follow-up:** "What do `0 or []`, `[] or 0` and `1 and 2` return?" `[]`, `0` and `2`.

#### What is integer caching (small int interning)?

**Short answer.** CPython keeps one shared object for each small integer (-5 to 256 on Python 3.12 to 3.14; the upper bound grew to 1024 on 3.15), so two such values created at run time are the same object: `int("100") is int("100")` is `True`, while `int("5000") is int("5000")` is `False`.
It is an implementation detail and an optimization. Compare numbers with `==`, never with `is`.

- **Go deeper:** [Chapter 6: Mutability, references and argument passing](#6-mutability-references-and-argument-passing-intermediate).
- **Follow-up:** "Why does Python warn about `x is 256`?" `is` with a literal tests an interpreter detail, so the compiler emits a `SyntaxWarning`; literals inside one code block may also share an object, which makes such tests misleading.

#### What is the walrus operator `:=` and when is it useful?

**Short answer.** `name := expression` is an assignment expression (Python 3.8 and later): it binds the value and also returns it, so you can use it in a condition, a comprehension or a `while` header without computing the value twice.
Typical uses are `while chunk := file.read(8192):`, `if (n := len(items)) > 10:` and `[y for x in data if (y := f(x)) is not None]`. It has the lowest precedence, so it usually needs parentheses.

- **Go deeper:** [Chapter 5: Operators, truthiness and short-circuiting](#5-operators-truthiness-and-short-circuiting-beginner-to-intermediate).
- **Follow-up:** "Where is `:=` not allowed or surprising?" A bare `x := 5` statement is a `SyntaxError` (write `x = 5` or `(x := 5)`), and inside a comprehension the name is bound in the enclosing scope.

### Hard

#### Why does `0.1 + 0.2 != 0.3`? How do you compare floats safely?

**Short answer.** Floats are IEEE-754 binary64 numbers with 53 significant bits. `0.1`, `0.2` and `0.3` have no finite binary expansion, so each is stored as the nearest representable double, and the sum rounds to `0.30000000000000004`, a different double from the one stored for `0.3`.
Compare with a tolerance (`math.isclose(a, b)`, adding `abs_tol` when one side can be `0`), and use `decimal.Decimal` or `fractions.Fraction` when you need exact decimal or rational results, such as money.

- **Go deeper:** [Chapter 4: Floating-point numbers and big integers in depth](#4-floating-point-numbers-and-big-integers-in-depth-advanced).
- **Follow-up:** "Why does `math.isclose(1e-10, 0.0)` return `False`?" The default tolerance is relative (`rel_tol=1e-9`) and scales with the larger value, so against `0` only `abs_tol` helps.

#### Explain how `match` / `case` structural pattern matching works.

**Short answer.** `match subject:` evaluates the subject once and tries each `case` from top to bottom; the first pattern that matches (and whose optional `if` guard is true) runs, and no other case runs. Patterns describe a shape and bind names while matching.
They include literals, capture names, the wildcard `_`, `|` alternatives, sequences such as `[first, *rest]`, mappings such as `{"type": "tool_call"}` (extra keys are allowed) and class patterns such as `Point(x=0, y=y)`. It was added in Python 3.10.

- **Go deeper:** [Chapter 9: Structural pattern matching](#9-structural-pattern-matching-intermediate-to-advanced).
- **Follow-up:** "Why does `case RED:` match everything?" A bare name is a capture pattern, not a comparison, so it always matches and rebinds `RED`; use a dotted name such as `Color.RED` for a constant. If more cases follow, Python raises `SyntaxError` because the remaining patterns are unreachable.

#### How does Python handle arbitrarily large integers internally?

**Short answer.** CPython's `int` is a variable-length object: a sign plus an array of 30-bit "digits" on typical 64-bit builds (see `sys.int_info`). It allocates as many digits as the value needs, so the only limit is memory. Addition costs time linear in the number of digits; multiplication and division cost more than linear.
Since Python 3.11, converting a huge `int` to or from a decimal `str` is limited to 4300 digits by default (`sys.set_int_max_str_digits` changes it) to prevent denial-of-service attacks; hexadecimal, octal and binary conversions are not limited.

- **Go deeper:** [Chapter 4: Floating-point numbers and big integers in depth](#4-floating-point-numbers-and-big-integers-in-depth-advanced).
- **Follow-up:** "How does that differ from NumPy `int64` or a C `int`?" Fixed-width integers wrap around on overflow; Python's `int` never overflows but uses more memory and time per operation.

## 16. Cheat sheet, common mistakes and further reading

### Numbers and operators

| Expression | Result | Remember |
| --- | --- | --- |
| `7 / 2` | `3.5` | `/` always returns a `float` |
| `7 // 2` and `-7 // 2` | `3` and `-4` | `//` floors: it rounds toward negative infinity |
| `7 % 3` and `-7 % 2` | `1` and `1` | `%` takes the sign of the divisor; `a == (a // b) * b + a % b` |
| `divmod(-7, 2)` | `(-4, 1)` | quotient and remainder in one call |
| `2 ** 10` and `2 ** -1` | `1024` and `0.5` | a negative exponent gives a `float` |
| `round(2.5)` and `round(3.5)` | `2` and `4` | a tie rounds to the even neighbour |
| `0.1 + 0.2` | `0.30000000000000004` | binary floats; compare with `math.isclose` |
| `a and b`, `a or b` | one of the operands | short-circuit; the result is not always a `bool` |
| `a < b < c` | `a < b and b < c` | chained comparison; `b` is evaluated once |
| `x is None` | `True` or `False` | identity test; use `==` to compare values |

### Types at a glance

| Type | Mutable | Hashable | Falsy value | Notes |
| --- | --- | --- | --- | --- |
| `int`, `float`, `complex` | no | yes | `0`, `0.0`, `0j` | `int` has no size limit; `float` is IEEE-754 binary64 |
| `bool` | no | yes | `False` | subclass of `int` |
| `str` | no | yes | `""` | Unicode text |
| `bytes` | no | yes | `b""` | raw bytes |
| `tuple` | no | only if every item is | `()` | a one-item tuple needs a comma: `(1,)` |
| `list` | yes | no | `[]` | ordered, any items |
| `dict` | yes | no | `{}` | keys must be hashable |
| `set` | yes | no | `set()` | unique hashable items; `{}` is an empty dict |
| `frozenset` | no | yes | `frozenset()` | immutable set |
| `range` | no | yes | `range(0)` | lazy integer sequence |
| `NoneType` | no | yes | `None` | the single value `None` |

### Control flow and built-in helpers

| Tool | Use it for | Remember |
| --- | --- | --- |
| `for x in items` | looping over any iterable | `enumerate(items, start=1)` adds a counter |
| `while condition` | repeating until the condition is false | change something the condition depends on |
| `break`, `continue`, `pass` | leave the loop, skip to the next item, do nothing | `break` leaves only the innermost loop |
| `for ... else`, `while ... else` | search loops | `else` runs only when no `break` happened |
| `range(start, stop, step)` | lazy integer sequence | `stop` is excluded; `range(n)` is `0` to `n - 1` |
| `zip(a, b, strict=True)` | walking lists in parallel | without `strict=True` it stops at the shortest input (`strict` needs 3.10+) |
| `sorted(items, key=..., reverse=...)` | a new sorted list | stable; `items.sort()` sorts in place and returns `None` |
| `min(items, key=...)`, `max(items, key=...)` | smallest or largest item | `default=` avoids an error on empty input |
| `any(...)`, `all(...)` | testing many conditions | stop at the first decisive item |
| `x if condition else y` | a one-line choice | the condition comes first in evaluation |
| `match subject:` | structural patterns | Python 3.10 and later; a bare name captures |
| `name := expression` | assigning inside an expression | Python 3.8 and later; usually parenthesized |

Run this block to confirm the numeric and type facts used in the three tables.

```python
import math


def hashable(value):
    try:
        hash(value)
    except TypeError:
        return False
    return True


print(7 / 2, 7 // 2, -7 // 2, 7 % 3, -7 % 2, divmod(-7, 2))
print(2 ** 10, 2 ** -1, round(2.5), round(3.5), 0.1 + 0.2, math.isclose(0.1 + 0.2, 0.3))
print(any((0, 0.0, 0j, "", b"", (), [], {}, set(), frozenset(), range(0), None)))
samples = [1, 1.5, "a", b"a", (1, 2), ([1], 2), frozenset({1}), range(3), None, [1], {"a": 1}, {1}]
print([type(v).__name__ for v in samples if not hashable(v)])
print(1 < 2 < 3, 3 > 2 > 5, True + True, isinstance(True, int))
```

```output
3.5 3 -4 1 1 (-4, 1)
1024 0.5 2 4 0.30000000000000004 True
False
['tuple', 'list', 'dict', 'set']
True False 2 True
```

### Common mistakes

| Mistake | What goes wrong | Fix |
| --- | --- | --- |
| `if x is 5:` or `x is "a"` | `is` tests identity; with a literal Python warns (`SyntaxWarning`) and the result depends on interpreter internals such as the small-int cache | Use `==`; keep `is` for `None`, `True` and `False` |
| `if not x:` or `x == None` to test "missing" | `not x` is also true for `0`, `""` and `[]`; a class can override `==` | `if x is None:` or `if x is not None:` |
| `value = value or default` | replaces valid falsy inputs such as `0`, `""` and `[]` | `value = default if value is None else value` |
| Comparing computed floats with `==` | binary rounding: `0.1 + 0.2 != 0.3` | `math.isclose(a, b, abs_tol=...)`; `Decimal` for exact decimal values |
| Storing money in `float` | cents drift and surprising rounding | `Decimal` with an explicit rounding mode, or integer cents |
| Expecting `//` and `%` to truncate toward zero | `-7 // 2` is `-4` and `-7 % 2` is `1` | Decide which rule you need; `math.trunc(a / b)` and `math.fmod` truncate |
| Expecting `round(2.5)` to be `3` | a tie rounds to the even neighbour, so it is `2` | `Decimal.quantize` with `ROUND_HALF_UP` when you need half-up |
| `b = a` to copy a list | both names refer to one list, so a change shows through both | `b = a.copy()`, `list(a)` or `copy.deepcopy(a)` for nested data |
| `result = items.sort()` | `list.sort()` sorts in place and returns `None` | call `items.sort()` alone, or use `result = sorted(items)` |
| `range(1, n)` when `n` must be included | `stop` is excluded, so the last value is `n - 1` | `range(1, n + 1)` |
| Removing items from a list while looping over it | indexes shift and elements are skipped | build a new list with a comprehension, or loop over a copy |
| `case RED:` in a `match` statement | a bare name is a capture pattern that always matches | `case Color.RED:` (a dotted name) or a literal |
| Using `input()` text as a number | `input()` returns `str`: `"5" + 1` raises `TypeError` and `"5" * 2` quietly gives `"55"` | convert with `int()` or `float()` and handle `ValueError` |
| Naming a variable `list`, `sum`, `max` or `input` | it shadows the built-in, so a later `list(...)` call raises `TypeError: 'list' object is not callable` | pick other names such as `items` and `total` |
| No `if __name__ == "__main__":` guard | importing the file runs the script | put the work in `main()` and call it under the guard |
| Turning a huge `int` into a decimal `str` | more than 4300 digits raises `ValueError` | avoid the conversion, use hex, or raise the limit on purpose with `sys.set_int_max_str_digits` |

### Further reading

All links point to the Python 3 documentation on docs.python.org.

- [Floating-Point Arithmetic: Issues and Limitations](https://docs.python.org/3/tutorial/floatingpoint.html): the official explanation of `0.1 + 0.2`, `repr`, `math.isclose`, `Decimal` and `math.fsum`.
- [More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html): `if`, `for`, `range()`, `break`, `continue`, loop `else`, `pass` and `match`.
- [Sorting Techniques](https://docs.python.org/3/howto/sorting.html): `sorted()`, `list.sort()`, key functions and sort stability.
- [Built-in Types: truth value testing](https://docs.python.org/3/builtins/stdtypes.html#truth-value-testing): exactly which values are falsy.
- [Built-in Types: numeric types](https://docs.python.org/3/builtins/stdtypes.html#numeric-types-int-float-complex): `int`, `float`, `complex`, the operators and their precedence rules.
- [Integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#int-max-str-digits): the 4300-digit limit and how to configure it.
- [Data model: objects, values and types](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types): identity, type and value of every object.
- [The match statement](https://docs.python.org/3/reference/compound_stmts.html#the-match-statement): the language reference for pattern matching.

### Related sections

- 02-data-structures: lists, tuples, sets and dictionaries, copying and complexity.
- 03-strings: text, formatting, bytes and Unicode.
- 04-functions: parameters, scope, closures and `lambda`.
- 05-oop: classes and the special methods behind `==`, `bool()` and `len()`.
- 06-error-handling-and-files: exceptions and file input and output.
- 07-modules-and-packages: imports, virtual environments and packaging.
- 10-algorithms-and-problem-solving: practice with the basics from this section.
- 11-testing-and-debugging: `assert`, pytest and logging.
- 12-standard-library: `argparse`, `random`, `statistics` and `decimal` in context.
- 13-advanced-python-internals: how CPython stores integers, caches small ints and counts references.
