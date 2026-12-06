---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Restore `tea/tea.py`, complete: 17 names, each used outside `tea/`
- [x] Point `ask.py`, `canvas.py`, `replay.py`, both tests at it
- [x] Decide `browser`; read `ask.py` and `canvas.py` as a first reader
- [x] Keep `README.md` true; run the checks; commit

## Decisions

- `browser` stays apart: `from tea import browser`. In `canvas.py`,
  `browser.Key` and `tea.Event[browser.KeyDowns, browser.Key]` tell a reader
  which names are the core's and which a browser host's; `tea.KeyDowns` would
  claim every host has key-downs. Tests use it the same way.
- Left out, because no outside code names them: `Sent`, `Output`, `LoopState`
  (the old file held them), `gives`, `is_of`. `Instant`, `Now`, `Watch`, `Data`
  went in: programs and the harness name them.

## Open Questions

Reading `ask.py` and `canvas.py` as `tea.X`; not renamed here:

- `tea.Next[ClockState]` reads "the tea next of a state": vague. `Next` says
  neither what it is (a state and the commands sent) nor whose.
- `tea.step(...)` in `replay.py` reads "tea steps", not "advance the loop one
  call"; `tea.Respond` and `tea.Refresh` likewise name nothing alone.
- `ask.Command` (the asker's union) beside `tea.Command` (the base) reads
  well only because of the prefix; the bare word means two things in one file.
- `tea.Data`: fine in the harness, but its docstring says a program never sees
  it; it is the harness's name, perhaps better under a `wire` of its own.
- The rest read true: `tea.Machine[...]`, `tea.Event[...]`, `tea.Instant`,
  `tea.Watch(tea.Now())`.

## Final report

Checks: pyright, ruff, format clean; pytest "10 failed, 8 passed", the same
ten replay traces as the baseline. Deviations: none. The wire is unchanged.
