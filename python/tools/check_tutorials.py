#!/usr/bin/env python3
"""Run and lint the code blocks in python/*/tutorial.md.

Usage:
    python python/tools/check_tutorials.py [PATH ...] [options]

PATH is a tutorial file or a section folder (default: python/*/tutorial.md).

Options:
    --python EXE      interpreter that runs the blocks (repeatable; default: this one);
                      a version such as 3.12 or 3.15t is resolved with `uv python find`
    --ft-python EXE   free-threaded interpreter (e.g. 3.15t), used only by blocks marked "py: ft"
    --network         also run blocks that need network access or "requires:" packages
    --lint-only       parse and lint, execute nothing
    --fragment        draft mode: skip structure, TOC and link lint (README coverage still
                      runs for the Q&A / problems chapters present in the file)
    --readme PATH     README to take questions from (default: README.md next to the file)
    --slug TEXT       print the GitHub anchor for a heading text and exit
    --lines A:B       only execute blocks that start between lines A and B
    --jobs N          parallel block runs (default 4)
    --timeout N       default per-block timeout in seconds (default 30)
    --show-output     print the real output of every executed block
    --fill-outputs    insert an output block after each executed python block that has
                      none (real output of the first interpreter; review for timings/paths)
    --keep-tmp        keep the temporary work directories

Fences:
    ```python    runs as a script in a fresh temp directory and must exit 0
    ```pycon     REPL transcript, verified with doctest (ELLIPSIS enabled)
    ```output    expected output of the nearest preceding python block, or of the
                 command in a "run:" marker placed directly before this fence
    any other    never executed (bash, powershell, toml, text, ...)

Markers (one HTML comment per line, directly before a fence):
    <!-- skip: reason -->          do not execute (reason required)
    <!-- py: 3.14+ <3.16 ft -->    only on matching interpreters; "ft" = free-threaded only
    <!-- posix-only -->  <!-- windows-only -->
    <!-- network -->               only with --network
    <!-- requires: pkg1 pkg2 -->   only with --network; runs in a venv with the packages
    <!-- no-compare -->            execute but do not compare output
    <!-- exit: N -->               expected exit code (default 0)
    <!-- timeout: N -->            timeout in seconds for this block
    <!-- file: rel/path -->        save the block as a file for later blocks in the same H2/H3 scope
    <!-- run: command -->          before an output fence: run the command and compare its output
Output blocks may carry "py:" markers to give per-version expected output.
In expected output, a line "..." matches any lines and "..." inside a line matches any text.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import dataclasses
import difflib
import hashlib
import io
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PY_DIR = Path(__file__).resolve().parent.parent
REPO_DIR = PY_DIR.parent
CALLOUTS = {"NOTE", "TIP", "IMPORTANT", "WARNING", "CAUTION"}
MARKERS = {"skip", "py", "posix-only", "windows-only", "network", "requires",
           "no-compare", "exit", "timeout", "file", "run"}
MODULE_COMMANDS = {"pytest", "pip", "coverage",
                   "mypy", "ruff", "black", "build", "twine"}
REQUIRED_H2 = ["setup", "production", "ai engineer", "capstone",
               "programming problems", "interview q&a", "cheat sheet"]
DROP_ENV = {"PYTHONHASHSEED", "PYTHONPATH", "PYTHONSTARTUP", "PYTHONWARNINGS", "PYTHONDEVMODE",
            "PYTHON_GIL", "VIRTUAL_ENV", "FORCE_COLOR", "PYTHONOPTIMIZE", "PYTHONBREAKPOINT"}
DOCTEST_RUNNER = (
    "import doctest, sys; "
    "r = doctest.testfile(sys.argv[1], module_relative=False, encoding='utf-8', "
    "optionflags=doctest.ELLIPSIS); sys.exit(1 if r.failed else 0)"
)

FENCE_RE = re.compile(
    r"^(?P<indent> {0,8})(?P<fence>`{3,}|~{3,})(?P<info>.*)$")
HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$")
MARKER_RE = re.compile(
    r"^\s*<!--\s*([A-Za-z][A-Za-z-]*)\s*(?::\s*(.*?))?\s*-->\s*$")
LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CODE_SPAN_RE = re.compile(r"`[^`\n]*`")
ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF\u2705\u274C\u274E\u26A0\u2757\u2753\u2728\u2B50\u2B55\uFE0F]")
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|FIXME|TBD)\b|(?i:lorem ipsum)")
LANG_ALIASES = {"py": "python", "python3": "python", "console": "text", "ps1": "powershell",
                "pwsh": "powershell", "sh": "bash", "zsh": "bash", "shell": "bash"}


@dataclasses.dataclass
class Marker:
    name: str
    value: str
    line: int


@dataclasses.dataclass
class Heading:
    level: int
    text: str
    line: int
    slug: str


@dataclasses.dataclass
class Fence:
    start: int
    end: int
    lang: str
    code: str
    markers: list
    scope: int
    heading: str
    outputs: list = dataclasses.field(default_factory=list)

    def marker(self, name):
        return next((m for m in self.markers if m.name == name), None)

    def has(self, name):
        return self.marker(name) is not None

    def py(self):
        m = self.marker("py")
        return parse_preds(m.value) if m else ([], False)


@dataclasses.dataclass
class Doc:
    path: Path
    lines: list
    fences: list = dataclasses.field(default_factory=list)
    headings: list = dataclasses.field(default_factory=list)
    prose: list = dataclasses.field(default_factory=list)
    errors: list = dataclasses.field(default_factory=list)
    warnings: list = dataclasses.field(default_factory=list)


@dataclasses.dataclass
class Interp:
    exe: str
    version: tuple
    ft: bool

    @property
    def label(self):
        return f"{self.version[0]}.{self.version[1]}.{self.version[2]}{'t' if self.ft else ''}"


def parse_preds(value):
    preds, ft = [], False
    for tok in value.split():
        if tok == "ft":
            ft = True
            continue
        m = re.fullmatch(r"(<=|<|>=|>)?(\d+)\.(\d+)(\+)?", tok)
        if not m:
            raise ValueError(f"bad py: token {tok!r}")
        op, major, minor, plus = m.groups()
        preds.append((">=" if plus else (op or "=="),
                     (int(major), int(minor))))
    return preds, ft


def preds_ok(interp, preds):
    v = interp.version[:2]
    for op, ver in preds:
        ok = {"==": v == ver, ">=": v >= ver, ">": v >
              ver, "<": v < ver, "<=": v <= ver}[op]
        if not ok:
            return False
    return True


def slugify(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("`", "").replace("*", "").lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def norm_lang(info):
    word = info.split()[0].lower() if info.strip() else ""
    return LANG_ALIASES.get(word, word)


def parse(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    doc = Doc(path, lines)
    slug_counts = {}
    pending = []
    scope, heading, last_exec = 0, "", None
    i = 0
    while i < len(lines):
        line, n = lines[i], i + 1
        fm = FENCE_RE.match(line)
        if fm and not (fm.group("fence")[0] == "`" and "`" in fm.group("info")):
            indent, fence, info = len(fm.group("indent")), fm.group(
                "fence"), fm.group("info")
            close = re.compile(
                r"^ {0,8}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}[ \t]*$")
            j = i + 1
            while j < len(lines) and not close.match(lines[j]):
                j += 1
            if j >= len(lines):
                doc.errors.append((n, "unclosed code fence"))
                break
            body = [re.sub(r"^ {0,%d}" % indent, "", ln)
                    for ln in lines[i + 1:j]]
            f = Fence(n, j + 1, norm_lang(info),
                      "\n".join(body), pending, scope, heading)
            pending = []
            doc.fences.append(f)
            if f.lang == "python" and not f.has("file"):
                last_exec = f
            elif f.lang == "output":
                if f.has("run"):
                    last_exec = None
                elif last_exec is not None:
                    last_exec.outputs.append(f)
                else:
                    doc.errors.append(
                        (n, "output block without a preceding python block or run: marker"))
            else:
                last_exec = None
            i = j + 1
            continue
        doc.prose.append((n, line))
        mm = MARKER_RE.match(line)
        hm = HEADING_RE.match(line)
        if mm:
            name = mm.group(1).lower()
            if name in MARKERS:
                pending.append(Marker(name, mm.group(2) or "", n))
            elif name not in ("toc", "next-part"):
                doc.errors.append((n, f"unknown marker <!-- {name} -->"))
        elif hm:
            level, text = len(hm.group(1)), hm.group(2).strip()
            slug = slugify(text)
            seen = slug_counts.get(slug, 0)
            slug_counts[slug] = seen + 1
            doc.headings.append(
                Heading(level, text, n, slug if seen == 0 else f"{slug}-{seen}"))
            if level in (2, 3):
                scope += 1
                heading = text
            last_exec = None
            pending = []
        elif line.strip():
            pending = []
        i += 1
    for m in pending:
        doc.warnings.append(
            (m.line, f"marker <!-- {m.name} --> is not followed by a code fence"))
    return doc


def validate_fences(doc, check_syntax):
    for f in doc.fences:
        def err(msg, line=None):
            doc.errors.append((line or f.start, msg))
        for m in f.markers:
            v = m.value
            if m.name == "skip" and not v:
                err("skip needs a reason", m.line)
            elif m.name in ("exit", "timeout") and not re.fullmatch(r"\d+", v):
                err(f"{m.name} needs an integer", m.line)
            elif m.name == "py":
                try:
                    parse_preds(v)
                except ValueError as exc:
                    err(str(exc), m.line)
            elif m.name == "requires" and not v.strip():
                err("requires needs package names", m.line)
            elif m.name == "file":
                p = Path(v)
                if not v or p.is_absolute() or ".." in p.parts or v.startswith(("/", "\\")):
                    err("file needs a safe relative path", m.line)
            elif m.name == "run" and not v:
                err("run needs a command", m.line)
        if f.has("run") and f.lang != "output":
            err("run marker must be placed before an output block")
        if f.has("file") and f.lang == "output":
            err("file marker cannot be placed on an output block")
        if f.lang == "python" and re.search(r"^\s*>>> ", f.code, re.M):
            err("python block contains REPL prompts; use a pycon block")
        if f.lang == "pycon" and not re.search(r"^\s*>>> ", f.code, re.M):
            err("pycon block without >>> prompts")
        if f.lang == "python" and f.code.count("\n") >= 150:
            doc.warnings.append(
                (f.start, "python block longer than 150 lines"))
        if len([o for o in f.outputs if not o.has("py")]) > 1:
            err("more than one unconditional output block for the same python block")
        if check_syntax and f.lang == "python" and not f.has("file") and not f.has("py") and not f.has("skip"):
            try:
                compile(f.code, f"{doc.path.name}:{f.start}", "exec")
            except SyntaxError as exc:
                err(f"syntax error: {exc.msg} (block line {exc.lineno})")


def strip_code(text):
    return CODE_SPAN_RE.sub("", text)


def norm_text(text):
    return re.sub(r"\s+", " ", text.replace("*", "")).strip()


def parse_readme(path):
    interview, problems, section = [], [], None
    if not path.exists():
        return interview, problems
    for line in path.read_text(encoding="utf-8").splitlines():
        h = re.match(r"^##\s+(.*?)\s*$", line)
        if h:
            title = h.group(1)
            section = title if title in ("Easy", "Medium", "Hard") else (
                "prog" if title.startswith("Programming") else None)
            continue
        if section in ("Easy", "Medium", "Hard"):
            m = re.match(r"^(\d+)\.\s+(.*\S)\s*$", line)
            if m:
                interview.append((section, int(m.group(1)), m.group(2)))
        elif section == "prog":
            m = re.match(r"^###\s+(\d+)\.\s+(.*\S)\s*$", line)
            if m:
                problems.append((int(m.group(1)), m.group(2)))
    return interview, problems


def chapter_range(doc, h2):
    nxt = next((h.line for h in doc.headings if h.level <=
               2 and h.line > h2.line), len(doc.lines) + 1)
    return h2.line, nxt


def lint_doc(doc, fragment, readme):
    err = doc.errors.append
    text = "\n".join(doc.lines)
    for n, line in doc.prose:
        m = re.match(r"^\s*>\s*\[!([A-Za-z]+)\]", line)
        if m and m.group(1) not in CALLOUTS:
            err((
                n, f"unknown callout [!{m.group(1)}]; allowed: {', '.join(sorted(CALLOUTS))}"))
        if MARKER_RE.match(line):
            continue
        bare = strip_code(line)
        if EMOJI_RE.search(bare):
            err((n, "emoji in prose"))
        if PLACEHOLDER_RE.search(bare):
            err((n, "placeholder text (TODO/FIXME/TBD/lorem)"))
    opens = sum(len(re.findall(r"<details\b", ln)) for _, ln in doc.prose)
    closes = sum(ln.count("</details>") for _, ln in doc.prose)
    if opens != closes:
        err((1, f"unbalanced <details> ({opens} open, {closes} close)"))
    lint_concepts(doc)
    h2s = [h for h in doc.headings if h.level == 2]
    if fragment:
        return lint_coverage(doc, h2s, readme)
    if "NEXT-PART" in text or re.search(r"<!--\s*TOC\s*-->", text):
        err((1, "draft sentinel left in file (NEXT-PART or TOC placeholder)"))
    h1s = [h for h in doc.headings if h.level == 1]
    if len(h1s) != 1:
        err((1, f"expected exactly one H1, found {len(h1s)}"))
    pos = 0
    for key in REQUIRED_H2:
        idx = next((k for k in range(pos, len(h2s))
                   if key in h2s[k].text.lower()), None)
        if idx is None:
            err((1, f"missing or misordered H2 chapter containing '{key}'"))
        else:
            pos = idx + 1
    slugs = {h.slug for h in doc.headings}
    toc = next((h for h in h2s if "table of contents" in h.text.lower()), None)
    if toc is None:
        err((1, "missing 'Table of contents' H2"))
    else:
        a, b = chapter_range(doc, toc)
        anchors = set(re.findall(
            r"\]\(#([^)\s]+)\)", "\n".join(doc.lines[a:b - 1])))
        for h in h2s:
            if h is not toc and h.slug not in anchors:
                err((
                    toc.line, f"TOC does not link to chapter '{h.text}' (#{h.slug})"))
    cache = {}
    for n, line in doc.prose:
        for _, href in LINK_RE.findall(strip_code(line)):
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            target, _, frag = href.partition("#")
            if not target:
                if frag and frag not in slugs:
                    err((n, f"broken anchor #{frag}"))
                continue
            p = (doc.path.parent / target).resolve()
            if not p.exists():
                err((n, f"broken link {href}"))
            elif frag and p.suffix == ".md":
                if p not in cache:
                    cache[p] = {h.slug for h in parse(p).headings}
                if frag not in cache[p]:
                    err((n, f"broken anchor {href}"))
    setup = next((h for h in h2s if "setup" in h.text.lower()), None)
    if setup:
        a, b = chapter_range(doc, setup)
        langs = {f.lang for f in doc.fences if a < f.start < b}
        for need in ("powershell", "bash"):
            if need not in langs:
                err((setup.line, f"setup chapter needs a {need} block"))
    return lint_coverage(doc, h2s, readme)


def lint_concepts(doc):
    level_tag = re.compile(r"\((?:Beginner|Intermediate|Advanced|Production)")
    in_concepts = False
    for k, h in enumerate(doc.headings):
        if h.level <= 2:
            in_concepts = h.level == 2 and bool(level_tag.search(h.text))
        elif h.level == 3 and in_concepts:
            end = next(
                (x.line for x in doc.headings[k + 1:] if x.level <= 3), len(doc.lines) + 1)
            if not any(f.lang in ("python", "pycon") and h.line < f.start < end for f in doc.fences):
                doc.warnings.append(
                    (h.line, f"concept section without a runnable example: {h.text}"))


def lint_coverage(doc, h2s, readme):
    interview, problems = parse_readme(readme)
    stats = {"interview": (0, len(interview)), "problems": (0, len(problems))}
    qa = next((h for h in h2s if "interview q&a" in h.text.lower()), None)
    if qa and interview:
        a, b = chapter_range(doc, qa)
        body = norm_text("\n".join(doc.lines[a:b - 1]))
        found = 0
        for level, num, q in interview:
            if norm_text(q) in body:
                found += 1
            else:
                doc.errors.append(
                    (qa.line, f"Q&A is missing {level} #{num}: {q}"))
        stats["interview"] = (found, len(interview))
    pr = next((h for h in h2s if "programming problems" in h.text.lower()), None)
    if pr and problems:
        a, b = chapter_range(doc, pr)
        h3s = [h for h in doc.headings if h.level == 3 and a < h.line < b]
        found = 0
        for num, title in problems:
            h = next((x for x in h3s if norm_text(title).lower()
                     in norm_text(x.text).lower()), None)
            if h is None:
                doc.errors.append(
                    (pr.line, f"no H3 for programming problem {num}: {title}"))
                continue
            end = next((x.line for x in doc.headings if x.level <=
                       3 and x.line > h.line), b)
            det = next((n for n, ln in doc.prose if h.line <
                       n < end and "<details" in ln), None)
            if det is None or not any(f.lang == "python" and det < f.start < end for f in doc.fences):
                doc.errors.append(
                    (h.line, f"problem {num} needs a <details> block with a python solution"))
            else:
                found += 1
        stats["problems"] = (found, len(problems))
    return stats


def seeds_by_scope(doc):
    seeds = {}
    for f in doc.fences:
        m = f.marker("file")
        if m and m.value:
            try:
                preds, _ = f.py()
            except ValueError:
                preds = []
            seeds.setdefault(f.scope, []).append(
                (f.start, m.value, f.code, preds))
    return seeds


def clean_output(raw):
    text = ANSI_RE.sub("", raw.replace("\r\n", "\n").replace("\r", "\n"))
    lines = [ln.rstrip() for ln in text.split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def output_matches(expected, actual):
    pats = []
    for e in expected:
        if e.strip() == "...":
            pats.append(None)
        else:
            pats.append(re.compile(".*".join(re.escape(p)
                        for p in e.split("...")), re.S))
    rows, cols = len(pats), len(actual)
    dp = [[False] * (cols + 1) for _ in range(rows + 1)]
    dp[rows][cols] = True
    for i in range(rows - 1, -1, -1):
        for j in range(cols, -1, -1):
            if pats[i] is None:
                dp[i][j] = dp[i + 1][j] or (j < cols and dp[i][j + 1])
            else:
                dp[i][j] = j < cols and pats[i].fullmatch(
                    actual[j]) is not None and dp[i + 1][j + 1]
    return dp[0][0]


def child_env(offline):
    env = {k: v for k, v in os.environ.items() if k.upper() not in DROP_ENV}
    env.update(PYTHONUTF8="1", PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1",
               NO_COLOR="1", PYTHON_COLORS="0", TERM="dumb")
    if offline:
        for k in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
            env[k] = "http://127.0.0.1:9"
        env["NO_PROXY"] = env["no_proxy"] = "127.0.0.1,localhost,::1"
    return env


def kill_tree(proc):
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            os.killpg(proc.pid, 9)
    except Exception:
        proc.kill()


def run_cmd(cmd, cwd, env, timeout):
    proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, start_new_session=True)
    try:
        out, _ = proc.communicate(timeout=timeout)
        code = proc.returncode
    except subprocess.TimeoutExpired:
        kill_tree(proc)
        out, _ = proc.communicate()
        code = None
    return code, clean_output(out.decode("utf-8", errors="replace"))


class VenvCache:
    def __init__(self, root):
        self.root = root

    def python_for(self, interp, pkgs):
        key = hashlib.sha1(
            f"{interp.exe}|{interp.label}|{' '.join(sorted(pkgs))}".encode()).hexdigest()[:12]
        venv, lock = self.root / key, self.root / f"{key}.lock"
        exe = venv / ("Scripts/python.exe" if os.name ==
                      "nt" else "bin/python")
        deadline = time.time() + 900
        while True:
            if (venv / ".ok").exists():
                return str(exe)
            try:
                os.mkdir(lock)
                break
            except FileExistsError:
                if time.time() > deadline or time.time() - lock.stat().st_mtime > 900:
                    shutil.rmtree(lock, ignore_errors=True)
                time.sleep(1)
        try:
            if (venv / ".ok").exists():
                return str(exe)
            shutil.rmtree(venv, ignore_errors=True)
            env = child_env(offline=False)
            for cmd in ([interp.exe, "-m", "venv", str(venv)],
                        [str(exe), "-m", "pip", "install", "-q", "--disable-pip-version-check", *sorted(pkgs)]):
                code, out = run_cmd(cmd, str(self.root), env, 600)
                if code != 0:
                    raise RuntimeError(
                        "venv setup failed: " + " ".join(out[-5:]))
            (venv / ".ok").write_text("ok")
            return str(exe)
        finally:
            shutil.rmtree(lock, ignore_errors=True)


def probe(exe):
    if re.fullmatch(r"\d+\.\d+t?", exe):
        code, out = run_cmd(["uv", "python", "find", exe],
                            None, child_env(False), 60)
        if code != 0 or not out:
            raise SystemExit(
                f"uv could not find Python {exe}: {' '.join(out)}")
        exe = out[0].strip()
    code, out = run_cmd([exe, "-c", "import sys,sysconfig;print(*sys.version_info[:3]);"
                         "print(int(bool(sysconfig.get_config_var('Py_GIL_DISABLED'))))"],
                        None, child_env(False), 30)
    if code != 0 or len(out) < 2:
        raise SystemExit(f"cannot run interpreter: {exe}")
    return Interp(exe, tuple(int(x) for x in out[0].split()), out[1] == "1")


def plan_block(f, interps, args):
    skip = f.marker("skip")
    if skip:
        return [(None, f"skip: {skip.value}")]
    if f.has("posix-only") and os.name == "nt":
        return [(None, "posix-only")]
    if f.has("windows-only") and os.name != "nt":
        return [(None, "windows-only")]
    if (f.has("network") or f.has("requires")) and not args.network:
        return [(None, "needs --network")]
    preds, wants_ft = f.py()
    targets = [i for i in interps if i.ft == wants_ft and preds_ok(i, preds)]
    if not targets:
        return [(None, "needs --ft-python" if wants_ft and not any(i.ft for i in interps)
                 else "no selected interpreter matches py: filter")]
    return [(i, None) for i in targets]


def pick_output(outputs, interp):
    for o in outputs:
        preds, wants_ft = o.py()
        if preds_ok(interp, preds) and (interp.ft or not wants_ft):
            return o
    return None


def command_for(cmdline, exe):
    argv = shlex.split(cmdline)
    if not argv:
        raise ValueError("empty run: command")
    if argv[0] in ("python", "python3", "py"):
        return [exe] + argv[1:]
    if argv[0] in MODULE_COMMANDS:
        return [exe, "-m"] + argv
    return argv


def execute(doc, f, interp, args, seeds, tmp_root, venvs):
    is_run = f.lang == "output"
    try:
        timeout = int(f.marker("timeout").value) if f.has(
            "timeout") else args.timeout
        exe = interp.exe
        if f.has("requires"):
            exe = venvs.python_for(interp, f.marker("requires").value.split())
        workdir = tmp_root / f"L{f.start}-{interp.label}"
        workdir.mkdir(parents=True, exist_ok=True)
        for line, rel, content, preds in seeds.get(f.scope, []):
            if line < f.start and preds_ok(interp, preds):
                dest = workdir / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(content + "\n", encoding="utf-8", newline="\n")
        env = child_env(offline=not (f.has("network") or f.has("requires")))
        if is_run:
            cmd = command_for(f.marker("run").value, exe)
        elif f.lang == "pycon":
            (workdir / "block.txt").write_text(f.code +
                                               "\n", encoding="utf-8", newline="\n")
            cmd = [exe, "-c", DOCTEST_RUNNER, "block.txt"]
        else:
            (workdir / "snippet.py").write_text(f.code +
                                                "\n", encoding="utf-8", newline="\n")
            cmd = [exe, "-u", "snippet.py"]
        code, out = run_cmd(cmd, str(workdir), env, timeout)
    except Exception as exc:
        return {"status": "fail", "msg": f"could not run: {exc}", "out": [], "fence": f, "interp": interp}
    res = {"status": "pass", "msg": "",
           "out": out, "fence": f, "interp": interp}
    want = int(f.marker("exit").value) if f.has("exit") else 0
    if code is None:
        res.update(status="fail", msg=f"timed out after {timeout}s")
    elif code != want:
        res.update(status="fail", msg=f"exit code {code}, expected {want}")
    elif not f.has("no-compare") and f.lang != "pycon":
        target = f if is_run else (pick_output(
            f.outputs, interp) if f.outputs else None)
        if target is None and f.outputs:
            res.update(status="fail",
                       msg="no output block applies to this interpreter")
        elif target is not None:
            expected = clean_output(target.code)
            if not output_matches(expected, out):
                shown = "\n".join(difflib.unified_diff(
                    expected, out, "expected", "actual", lineterm=""))
                res.update(status="fail", msg="output differs:\n" + shown)
    if res["status"] == "fail" and not res["msg"].startswith("output differs"):
        res["msg"] += "\n" + "\n".join(out[-25:])
    return res


def rel(path):
    try:
        return path.resolve().relative_to(REPO_DIR).as_posix()
    except ValueError:
        return path.as_posix()


def check_file(path, interps, args, tmp_root, venvs, pool):
    doc = parse(path)
    validate_fences(doc, check_syntax=args.lint_only)
    stats = lint_doc(doc, args.fragment, Path(args.readme)
                     if args.readme else path.parent / "README.md")
    report = {"path": rel(path), "run": 0, "skipped": [], "failed": [], "stats": stats,
              "errors": sorted(doc.errors), "warnings": sorted(doc.warnings), "per": {}}
    if args.lint_only:
        return report
    lo, hi = (int(x) for x in args.lines.split(
        ":")) if args.lines else (0, 10 ** 9)
    seeds = seeds_by_scope(doc)
    futures, fills = [], {}
    file_tmp = tmp_root / re.sub(r"\W+", "_", rel(path))
    for f in doc.fences:
        executable = (f.lang in ("python", "pycon") and not f.has(
            "file")) or (f.lang == "output" and f.has("run"))
        if not executable or not (lo <= f.start <= hi):
            continue
        for interp, reason in plan_block(f, interps, args):
            if interp is None:
                report["skipped"].append((f.start, reason))
            else:
                futures.append(pool.submit(execute, doc, f,
                               interp, args, seeds, file_tmp, venvs))
    for fut in futures:
        r = fut.result()
        report["run"] += 1
        label = r["interp"].label
        report["per"][label] = report["per"].get(label, 0) + 1
        if args.show_output:
            print(
                f"--- {report['path']}:{r['fence'].start} [{label}] {r['status']}")
            print("\n".join(r["out"]))
        if r["status"] == "fail":
            report["failed"].append(
                (r["fence"].start, label, r["fence"].heading, r["msg"]))
        elif args.fill_outputs and r["fence"].lang == "python" and not r["fence"].outputs and r["out"]:
            fills.setdefault(r["fence"].start, (r["fence"], r["out"]))
    report["failed"].sort(key=lambda x: (x[0], x[1]))
    if fills:
        lines = list(doc.lines)
        for start in sorted(fills, reverse=True):
            fence, out = fills[start]
            lines[fence.end:fence.end] = ["", "```output", *out, "```"]
        path.write_text("\n".join(lines) + "\n",
                        encoding="utf-8", newline="\n")
        print(f"     filled {len(fills)} output block(s) in {report['path']}")
    return report


def print_report(r):
    ok = not r["failed"] and not r["errors"]
    per = ", ".join(f"py {k}: {v}" for k, v in sorted(
        r["per"].items())) or "nothing executed"
    print(
        f"{'PASS' if ok else 'FAIL'} {r['path']}  runs: {r['run']} ({per}); skipped: {len(r['skipped'])}")
    for key, (found, total) in r["stats"].items():
        if total:
            print(f"     coverage {key}: {found}/{total}")
    for line, msg in r["errors"]:
        print(f"  lint error  {r['path']}:{line}: {msg}")
    for line, msg in r["warnings"]:
        print(f"  lint warn   {r['path']}:{line}: {msg}")
    for line, label, heading, msg in r["failed"]:
        print(f"  FAILED {r['path']}:{line} [py {label}] in '{heading}'")
        for ln in msg.splitlines()[:40]:
            print(f"      {ln}")


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Run and lint tutorial code blocks.")
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--python", action="append", default=[])
    ap.add_argument("--ft-python")
    ap.add_argument("--network", action="store_true")
    ap.add_argument("--lint-only", action="store_true")
    ap.add_argument("--fragment", action="store_true")
    ap.add_argument("--readme")
    ap.add_argument("--slug")
    ap.add_argument("--lines")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--show-output", action="store_true")
    ap.add_argument("--fill-outputs", action="store_true")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)
    if args.slug is not None:
        print(slugify(args.slug))
        return 0
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    paths = []
    for p in args.paths or [str(x) for x in sorted(PY_DIR.glob("*/tutorial.md"))]:
        pp = Path(p)
        paths.append(pp / "tutorial.md" if pp.is_dir() else pp)
    interps = [] if args.lint_only else [
        probe(e) for e in (args.python or [sys.executable])]
    if args.ft_python and not args.lint_only:
        interps.append(probe(args.ft_python))
    tmp_root = Path(tempfile.mkdtemp(prefix="check_tutorials_"))
    venvs = VenvCache(Path(tempfile.gettempdir()) / "check_tutorials_venvs")
    venvs.root.mkdir(parents=True, exist_ok=True)
    failed, reasons = False, {}
    try:
        with cf.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            for path in paths:
                if not path.exists():
                    print(f"FAIL {path}: file not found")
                    failed = True
                    continue
                r = check_file(path, interps, args, tmp_root, venvs, pool)
                print_report(r)
                failed |= bool(r["failed"] or r["errors"])
                for line, why in r["skipped"]:
                    reasons.setdefault(why, []).append(f"{r['path']}:{line}")
    finally:
        if args.keep_tmp:
            print(f"temp files kept in {tmp_root}")
        else:
            shutil.rmtree(tmp_root, ignore_errors=True)
    if reasons:
        print("not executed in this run:")
        for why, where in sorted(reasons.items()):
            print(
                f"  {why}: {len(where)} block(s), e.g. {', '.join(where[:3])}")
    print("RESULT:", "FAIL" if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
