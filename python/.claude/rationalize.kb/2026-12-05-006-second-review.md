---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md # the standard and the minimality rule: your two tests
  - python/.claude/rationalize.md # the acceptance criteria
  - python/README.md # the reading order; read every file it names, whole
  - ~/.claude/must-read.kb/when/asked-to-review-work.md
  - python/.claude/rationalize.kb/2026-12-05-004-review-by-the-reading-test.md # the first review: its Problem Statement states the two tests and the report's form; its Open Questions and findings 6 and 16 are settled or with the owner
  - python/.claude/rationalize.kb/2026-12-05-005-layout-then-names.md # what was done with those findings, and its Open Questions
---

# Review `python/` again, by the same two tests

**Parent:** [the plan](../rationalize.md) (sixth)

## Problem Statement

The first review's findings have been applied (unit 005). Read `python/` cold
again and apply the same two tests, as unit 004's Problem Statement states
them, with its report form. You change no code. The plan ends when a review
finds nothing worth a unit, so the most useful thing you can report is the
truth about whether this is that review.

Do not raise again what is with the owner: the one assumed narrowing in `step`,
the two type parameters of `Reply` and `Event`, `Response` beside `Reply`, the
checker-only aliases, `Watch` and held commands, `World`, the `start`/`step`
split, and `is_mapping`.

Where the first review looked least, look hardest:

- `replay.py` is now the largest file, about 250 lines for criterion 4. For
  each function, name what a replay needs it for. It took in the old `wire.py`:
  does it read as one thing?
- `tea/pump.py` and `pump_test.py`: for each attribute, parameter and test,
  which criterion needs it?
- The tests: does each test's name state a fact about the thing, and does its
  body test that fact and nothing else?
- `canvas.py`, the longest program: its parts, their states and views.
- Names that 005 chose under time pressure: `gives(origin, value)`,
  `is_message_by_assumption`, `OutputName`, `last_applied`, `parse_edge_in`.

Rank at most 15 findings. For each, also say whether it is worth doing at all:
a rename that trades one adequate name for another is not.

**Scope (only these files):** this file. Read anything.

## Steps

## Decisions

## Open Questions

## Final report
