---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
