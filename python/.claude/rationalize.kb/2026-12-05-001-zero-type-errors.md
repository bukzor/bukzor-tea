---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `@override` on the 20 Machine methods and `Divergence.__str__`
- [x] `@final` on `Pump`
- [x] the four `Any` sources typed
- [x] checks, commit

## Decisions

- `Pump` is `@final`: nothing subclasses it, and it holds one program's wiring,
  so "a Pump is never extended" is true; annotating five attributes that
  `__init__` already types would say less.
- `Any` from `getattr` and `json.loads` is typed away at module-level
  annotated aliases (`get_field` in `tea/wire.py`, `load_json` in `replay.py`).
  Pyright narrows a local annotated assignment back to `Any`, and rejects a
  `match` capture, but takes a module-level declared callable type.
- `replay_test.py`: the parametrize `ids` lambda became a list built by a
  named `trace_id(path: Path)`; ids are unchanged.

## Open Questions

None.

## Final report

`uv run pyright`: 0 errors; ruff check and format: clean; pytest: 10 failed,
6 passed, the baseline ten. No behavior, name or wire change. No suppressions.
