---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/pyproject.toml # the checker's settings, which are the owner's and stay
---

# The type checker passes

**Parent:** [the plan](../rationalize.md) (first)

## Problem Statement

`uv run pyright` reports 28 errors under the owner's settings
(`typeCheckingMode = "all"`). Bring it to zero, so that every later unit has a
check to keep. The settings do not change, and nothing is suppressed.

What the errors are, so you can judge rather than patch:

- 20 are `reportImplicitOverride`, on the methods of each class that
  implements `tea.Machine` (`ask.py`, `canvas.py`) and one `__str__`
  (`replay.py`). `@override` is the plain answer.
- 5 are `reportUnannotatedClassAttribute` on `Pump` (`tea/pump.py:37-41`).
  Choose between `@final` and annotations by which statement is true of `Pump`.
- The rest are `reportAny` (`tea/wire.py:54,66`, `replay.py:98`,
  `replay_test.py:79`). Fix each at its source: give the value its real type,
  narrowing with a check where it comes from outside. Do not widen a parameter
  to accept `Any`.

Change no behavior and no name. If a fix seems to need either, stop and put it
in Open Questions.

**Scope (only these files):** `python/*.py`, `python/tea/**/*.py`, this file.

## Steps

## Decisions

## Open Questions

## Final report
