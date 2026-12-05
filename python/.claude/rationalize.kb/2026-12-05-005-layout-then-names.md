---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the acceptance criteria
  - python/.claude/rationalize.kb/2026-12-05-004-review-by-the-reading-test.md # its Final report: the findings, by number
---

# The review's findings: layout, then names

**Parent:** [the plan](../rationalize.md) (fifth)

## Problem Statement

Unit 004 read `python/` cold and numbered what did not make sense. Apply its
findings as the coordinator has ruled them below. Each finding gives a place, a
reason and a change; the reason is what binds you, and where the suggested name
does not read true when you see it in its lines, choose a better one and say so
in Decisions. Behavior and the trace's JSON do not change.

In this order, a commit for each part:

1. **Layout** (findings 1, 3, 4). `tea/tea.py` goes. `tea/sources/` becomes
   `tea/host.py` and `tea/browser.py`. What only `replay.py` uses leaves
   `tea/wire.py` for `replay.py`. Whatever is left of `wire.py` should live
   where it reads best; if that leaves `wire.py` with too little to be a
   module, it goes too. `README.md`'s reading order follows.
2. **Names and docstrings** (findings 2, 5, 7 to 15).

Not to be done, because each touches something the owner has ruled or has
open: 6 (`Watch` and held commands), 16 (`World`; the owner keeps it), and the
`start`/`step` split in 004's Open Questions.

Kept as they are, by 004's own verdict: `is_message`, the two type parameters
of `Reply` and `Event`, the checker-only aliases, and `Response` beside `Reply`.
One exception: 004 suggests `is_message` be renamed so that it reads as the
assumption it is. Do that.

When you finish, read every file once more by the standard, as 004 did. Fix
what is trivial and in the spirit of the findings; list anything larger in
Open Questions.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

- [x] Layout (e85d1d8): `tea/tea.py` deleted; `tea/sources/` is `tea/host.py` and `tea/browser.py`; `wire.py` deleted, its replay-only half (`equal`, `is_sequence`, `is_mapping`, `encode`, `encode_kind`, `as_data`, `get_field`) now in `replay.py`, `Data` and `is_of` in `host.py`; README order follows
- [x] Names and docstrings (9c7d7fb): findings 2, 5, 7 to 15, and `is_message`
- [x] Re-read every file by the standard; trivial fixes made (see Decisions)

## Decisions

- `Data` and `is_of` went to `host.py`: `Data` is what a host's events and responses carry, and `is_of` serves only `gives`. That left `wire.py` nothing, so it went.
- Programs import `Machine` and `Next` from `tea.machine`, not through a re-export.
- `fits` is `gives(origin, value)`, as 004 had it; the parameter is `origin` since a command is not a "source". `is_message` is `is_message_by_assumption`.
- `arrival()` in replay is `parse_edge_in(data, ...)`; the loop's `arrival` parameter is `edge_in`. `Arrival` stays, for what the host gives; its docstring says the edge-input is that or a `Refresh`.
- 14: `shader()` is `canvas_view()`, not `view()`, which `line()`'s `view` parameter would shadow.
- 11: an `OutputName` alias, since the tuples that replay builds need the same type.
- Beyond the findings: `Pump.in_place` is `last_applied`; docstrings that said "the wire" in the library now say "a trace".

## Open Questions

- 10 not done as asked: pyright (strict, no `cast`) cannot read a `dict`'s keys, so `is_mapping` cannot check them. It stays an assumption, now said in its docstring (true of `json.loads`'s output only).
- `Canvas` reads its keymap from `self.help.bindings` (13): true, but "the canvas's keymap is its help's bindings" is an odd statement. Owner's ear.
- Not done, as briefed: 6 (`Watch` and held commands), 16 (`World`), the `start`/`step` split.
- Commit e85d1d8 lacks the Co-Authored-By trailer; later ones have it.
- Spec owes (004): its `Reply(tag)` is our `Response`; `ask.py:1`, `loop.py:1`, `pump.py:1` cite sections written in the `Dispatch` design.

## Final report

Checks: pyright 0 errors; ruff check and format clean; pytest "10 failed, 8 passed", the same ten stale-trace replays as the baseline. The wire (the trace's JSON) did not change. Deviation: finding 10 (above). Docs changed: `python/README.md` reading order. Spec and ledger owe nothing beyond 004's list.
