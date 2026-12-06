# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

Interview-prep content, not an application. There is no build system, package manifest or CI. Two independent trees:

- `python/NN-topic/` (13 sections): `README.md` (conceptual + programming questions) and `tutorial.md`.
- `sql/NN-topic/` (sections 00-14, PostgreSQL): `README.md`, `tutorial.md`, and in some sections `solutions.sql`. Section 00 holds the shared dataset ([schema.sql](sql/00-setup-and-sample-database/schema.sql)); every SQL example in every tutorial runs against it, and re-running it drops and recreates all tables.

[prompt.txt](prompt.txt) is a reusable prompt template for generating a `tutorial.md` for every section of a new technology (plan first, then verify examples, fan out to parallel agents, cross-link). It defines the tutorial template: one H1 `# NN - Title: Complete Tutorial`, a NOTE callout, TOC linking every H2, `0. Setup`, concept chapters tagged Beginner/Intermediate/Advanced (analogy, explanation, runnable example with real output, common mistake, "Your turn" with `<details>` answer), problem walkthroughs, Interview Q&A answering every README question verbatim, cheat sheet and a "Next:" link. Follow it when adding or editing tutorials. Only NOTE/TIP/IMPORTANT/WARNING/CAUTION callouts, no emojis, relative links only.

## Conventions

- Each section README has a tutorial pointer under its H1; the `python/README.md` and `sql/README.md` index tables have a Tutorial column. Keep these in sync when adding a section.
- A tutorial's Q&A and problem chapters must cover every question/problem in the section README. Do not edit README expected outputs to match a tutorial; report discrepancies instead.
- Keep tutorial output blocks real (copy from actual execution), including intentional errors.

## Verifying Python tutorials

[python/tools/check_tutorials.py](python/tools/check_tutorials.py) (stdlib only) lints structure/TOC/links and executes every ```python block, comparing it with the following ```output block (or ```pycon via doctest). Behavior is controlled by HTML-comment markers placed directly before a fence (`<!-- skip: reason -->`, `<!-- py: 3.14+ -->`, `<!-- requires: pkg -->`, `<!-- exit: N -->`, `<!-- file: path -->`, etc.). Run `--help` or read the module docstring for the full list.

```bash
python python/tools/check_tutorials.py python/05-oop/tutorial.md                 # one tutorial
python python/tools/check_tutorials.py python/05-oop/tutorial.md --python 3.12 --python 3.15
python python/tools/check_tutorials.py --lint-only                               # all, no execution
python python/tools/check_tutorials.py FILE --lines 120:200 --show-output        # subset of blocks
python python/tools/check_tutorials.py FILE --fill-outputs                       # insert missing output blocks
python python/tools/check_tutorials.py FILE --fragment                           # draft mode
python python/tools/check_tutorials.py --network                                 # also run pip-installing blocks
```

Free-threaded blocks need `--ft-python 3.15t`; version specifiers are resolved with `uv python find`. There is no equivalent checker for SQL tutorials: verify them by running against PostgreSQL 16+ loaded with `schema.sql`.
