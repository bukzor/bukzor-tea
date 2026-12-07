---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the criteria, the owner's rulings, "For the owner", "Done when"
  - python/README.md
  - python/ # every .py file, tests included
  - spec/ # all of it
  - python/.claude/rationalize.kb/2026-12-06-035-sixth-review.md # the form; its folds, all rated "leave": do not reopen one without new evidence
  - python/.claude/rationalize.kb/2026-12-07-036-the-host-owns-the-turn-and-its-modules.md # its Open Questions, after your own reading
---

# A seventh review: is it done?

**Parent:** [the plan](../rationalize.md) (thirty-seventh)

## Problem Statement

The sixth review found five faults at one boundary and nothing else worth a
unit; unit 036 fixed them. The plan is done when a review by the owner's
standard finds nothing worth a unit. Read the whole cold and say whether it
is. Change nothing but this file.

Hold the bar where the owner set it, neither lower nor higher: a finding is
worth a unit if a reader would be misled, a statement is false, a behaviour
is a fault, or a piece does nothing useful. A preference is not a finding.
Do not manufacture findings to have a report, and do not withhold one to
have a verdict.

Cover:

- The reading test, line by line where a line fails it.
- The spec against the Python, statement by statement, and "What the
  formalization is owed" against what is tested.
- Each acceptance criterion against the code.
- Unit 036's changes especially, since nobody has read them cold: `give`
  drains and a drain inside a drain does nothing; every performer of a cause
  performs it; the first `Hold` and `Show` at the first drain; the thinning's
  new wording and its test.
- 036's open points: every host needs a `Hold` and a `Show` performer even to
  ignore them (after "a host with no dense source needs no `Read`", is that
  consistent?); its remark that `SyncPerformer` could go.
- The plan's "For the owner" list: is each item still true of the code, and
  is anything missing that the owner would want to veto?
- The README: would a newcomer who reads only it and `ask.py` be told
  anything false?

Probes go in the repository's `trash/037/`. Report: findings worth a unit,
if any, most serious first with file and line; then what is small enough for
the coordinator to fix by hand, as a list; then the verdict in one sentence:
done, or not, and why. At most 80 lines in all.

**Scope (only these files):** this file; `trash/037/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
