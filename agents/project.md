# Project

When to use: What this product is, who it is for, and the stack.

**Owner:** human. Agents may propose edits. Apply them only as
[Changing the guide](plans/README.md#changing-the-guide) says.

**This is the only file you must fill out after `agent-handbook init`.**

## What this is

Inkscape extension and shared solvers for weed cuts on vinyl (and similar) designs.

How it is built: [`architecture/facts.md`](./architecture/facts.md). Words:
[`glossary.md`](./glossary.md). Product checks:
[`acceptance.md`](./acceptance.md). Bugs:
[`issues.md`](./issues.md).

## Stack

- An Inkscape extension.
- Python.
- A Qt binding, one of PyQt5, PyQt6, or PySide6.
- Optional `pyclipper` for island-hop.
- pytest in the dev extra.

## Conventions

`WEEDLINES_LOG` unset or `0` is quiet, and `WEEDLINES_LOG=1` logs decisions. `./install` installs the editable package and the Inkscape extension. `weedlines install` symlinks into `~/.config/inkscape/extensions`.
