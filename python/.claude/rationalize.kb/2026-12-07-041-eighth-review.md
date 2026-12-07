---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the criteria, the owner's rulings (2026-12-07 especially), "For the owner", "Done when"
  - python/README.md
  - python/ # every .py file, tests included
  - spec/ # all of it
  - python/.claude/rationalize.kb/2026-12-07-037-seventh-review.md # the form and the bar
  - python/.claude/rationalize.kb/2026-12-07-038-a-pump-that-failed-says-so.md # after your own reading
  - python/.claude/rationalize.kb/2026-12-07-039-what-the-types-can-carry.md # after your own reading
---

# An eighth review: is it done?

**Parent:** [the plan](../rationalize.md) (forty-first)

## Problem Statement

The seventh review found one fault; unit 038 fixed it (a pump that failed
says so) and unit 039 followed from the owner's ruling on assertions (what
the types can carry, they carry), and changed how a host is given its
modules: performers are added, `p + q`, and a host takes one performer. The
coordinator then put back, by hand, a run-time error for a cause no module
performs (`0fb0667`). Nobody has read any of that cold. Read the whole and
say whether the plan's "done when" is met. Change nothing but this file.

The bar is the seventh review's: a finding is worth a unit if a reader would
be misled, a statement is false, a behaviour is a fault, or a piece does
nothing useful. A preference is not a finding. Do not manufacture findings,
and do not withhold one.

Cover the usual (the reading test; the spec against the Python, statement by
statement; each acceptance criterion; the README against a newcomer), and
these:

- `tea/host.py` as a host's author reads it: `Performer` is now both one
  module and a sum of modules; `_performer` builds a sum past the
  constructor; `NOBODY`; `SyncPerformer` beside them. Is this the simplest
  true statement of "modules, added"? If a plainer one exists that keeps the
  checker's refusal, probe it in `trash/041/` far enough to say what it
  costs.
- The checker's gap (a host without a performer of `Hold` or `Show` passes
  where pyright infers the host's types). Reduce it to a clean, minimal file
  in `trash/041/` that has no other errors, and say whether it is a fault of
  pyright or of how the host is typed. If of the typing, say what typing
  closes it.
- The failure rule: the owner's three kinds (an assertion of a bound the
  types cannot carry; one they could; any other exception) against every
  `assert` and `raise` outside the tests, and the spec's wording.
- The refusal test, which runs pyright on a copied file: is it sound, and
  what does it cost the suite?
- Whether anything the two units added does nothing useful.

Report: findings worth a unit, if any, most serious first with file and
line; then what is small enough for the coordinator to fix by hand; then the
verdict in one sentence. At most 80 lines.

**Scope (only these files):** this file; `trash/041/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
