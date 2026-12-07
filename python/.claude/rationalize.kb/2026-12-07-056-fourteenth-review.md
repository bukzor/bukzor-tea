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
  - docs/dev/mealy-kernel/docs/ # tea-par.md, tea-run.md, tea-thinning.md, tea-places.md; read only
  - python/.claude/rationalize.kb/2026-12-07-041-eighth-review.md # the form and the bar
---

# A fourteenth review: is it done?

**Parent:** [the plan](../rationalize.md) (fifty-sixth)

## Problem Statement

The thirteenth review wrote a newcomer's first program and found a host
that passed the checker with a cause unperformed; unit 055 mended it. Read
the whole cold and say whether the plan's "done when" is met, by the
owner's two sentences of 2026-12-07: "formalism is rigorous and simple,
implementation is useful and usable." Change nothing but this file. Do not
open the earlier handoff files other than the one named above until your
findings are written.

The bar: a finding is worth a unit if a reader would be misled, a statement
is false, a behaviour is a fault, or a piece does nothing useful. A
preference is not a finding. Do not manufacture findings, and do not
withhold one. "Done" is an acceptable verdict and so is "not done"; say
which is true.

Do the work a user would, in `trash/056/`, before you read `tea/`'s
internals, with only `python/README.md`, `ask.py` and `canvas.py` open:

- A program of your own that is not a counter and not an asker: a
  stopwatch with laps, say, that reads the time when a key goes down and
  when a lap is asked for, saves each lap by a cause whose result it hears
  of, and shows its laps. A host for it of your own modules, one of them a
  dense source. Run it on a script of events. Record every file you had to
  open beyond those three, every error and whether its message sent you to
  the fix, and anything that was silently wrong.
- Then that program beside a second instance, and beside a different
  program, by `Par`. Then monitor it, write its trace, read it back and
  replay it.
- Then try to misuse it the way a hurried author would, five ways of your
  own choosing, and record for each whether the checker, an assertion with
  a usable message, or nothing caught it.

Only then read `tea/` and the spec, and do the standing parts: the reading
test where a line fails it; the spec against the Python, statement by
statement; each acceptance criterion against the code; each law in "What
the formalization is owed" against the kernel's notes.

Report: findings worth a unit, most serious first with file and line; then
what the coordinator can fix by hand; then the verdict in one sentence. At
most 90 lines.

**Scope (only these files):** this file; `trash/056/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
