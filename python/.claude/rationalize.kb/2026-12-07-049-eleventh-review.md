---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the criteria; the owner's rulings, 2026-12-07 especially; "Done when"
  - python/README.md
  - python/ # every .py file, tests included
  - spec/ # all of it
  - docs/dev/mealy-kernel/docs/ # tea-par.md, tea-run.md, tea-thinning.md; read only
  - measure/README.md # read only; run the scorer, do not edit it
  - python/.claude/rationalize.kb/2026-12-07-041-eighth-review.md # the form and the bar
---

# An eleventh review: is it done?

**Parent:** [the plan](../rationalize.md) (forty-ninth)

## Problem Statement

The tenth review found three faults at the boundary, and the kernel session
five sentences; unit 048 mended them. Read the whole cold and say whether
the plan's "done when" is met, by the owner's two sentences of 2026-12-07:
"formalism is rigorous and simple, implementation is useful and usable."
Change nothing but this file. Do not open the earlier handoff files other
than the one named above until your findings are written.

The bar: a finding is worth a unit if a reader would be misled, a statement
is false, a behaviour is a fault, or a piece does nothing useful. A
preference is not a finding. Do not manufacture findings, and do not
withhold one. Each of the last three reviews found something by attacking
a boundary nobody had tried; so attack, in `trash/049/`:

- Every sentence in the spec that says "every", "each", "any", "never",
  "only" or "nothing": try one case it did not have in mind (an empty
  thing, the same thing twice, a thing inside a place, a thing that
  raises, a thing given during a drain).
- Every `assert` and `raise` outside the tests, against the owner's three
  kinds: reach each one from outside, and say whether its message would
  tell an author what they did.
- A program or a host an author might plausibly write that type-checks and
  then misbehaves silently.

And the standing parts: the reading test where a line fails it; each
acceptance criterion against the code; the README against a newcomer who
reads only it and `ask.py`; each law in "What the formalization is owed"
against the kernel's three notes, word for word.

Run the scorer on `python/tea` and name the three heaviest parts; for each,
say whether a reader would agree it is the hardest thing to hold in mind,
and whether anything plainer is true.

Report: findings worth a unit, most serious first with file and line; then
what the coordinator can fix by hand; then the verdict in one sentence. At
most 80 lines.

**Scope (only these files):** this file; `trash/049/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
