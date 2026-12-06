---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md # "The program is the reader": the ruling this unit carries out
  - python/README.md
---

# `tea/tea.py` is the public interface, whole

**Parent:** [the plan](../rationalize.md) (eighth)

## Problem Statement

Unit 005 deleted `tea/tea.py` (`git show e85d1d8`), on a review's finding that
it was not what it claimed: programs reached only `Machine` and `Next` through
it and had to import the rest from inside the package. The owner has ruled the
other way, and their words are in this directory's `CLAUDE.md`: the file is
their pattern for a package's public interface, so that callers need no
knowledge of its internals, and `tea.Machine` is how user code should read.
The review's evidence shows the old file was incomplete, so restore it
complete.

- `tea/tea.py` does nothing but re-export, each name defined in the module it
  is imported from. It holds every name that code outside `tea/` uses: what a
  program names (`tea.Machine`, `tea.Next`, `tea.Command`, `tea.Reply`,
  `tea.Subscription`, `tea.Event`, and the like) and what a host or harness
  names (`tea.step`, `tea.Pump`, and the like). Nothing that no outside code
  uses.
- Every file outside `tea/` (`ask.py`, `canvas.py`, `replay.py`, the tests)
  reads `from tea import tea` and names the library only as `tea.X`. Inside
  `tea/`, modules import each other directly, never through `tea.py`.
- `tea/browser.py` is a host's offering, not the core's, by the owner's earlier
  ruling. Decide whether a program reaches it as `from tea import browser` or
  through `tea.py`, by how `canvas.py` then reads, and say which in Decisions.
- Then read `ask.py` and `canvas.py` top to bottom as their first reader would.
  Where a line reads worse as `tea.X` than it did, the name `X` is what is
  wrong: say so in Open Questions, and do not rename here.
- `README.md` says how the package is used: keep it true.

Behavior and the trace's JSON do not change.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

## Decisions

## Open Questions

## Final report
