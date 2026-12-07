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
  - measure/README.md # read only; run the scorer, do not edit it
  - python/.claude/rationalize.kb/2026-12-07-041-eighth-review.md # the form and the bar
---

# A thirteenth review: is it done?

**Parent:** [the plan](../rationalize.md) (fifty-fourth)

## Problem Statement

Four reviews in a row each found one thing an author could write that the
checker passed and the code could not take. One agent then swept that whole
class over every parameter an author touches (unit 053) and mended what it
found. Read the whole cold and say whether the plan's "done when" is met,
by the owner's two sentences of 2026-12-07: "formalism is rigorous and
simple, implementation is useful and usable." Change nothing but this file.
Do not open the earlier handoff files other than the one named above until
your findings are written.

The bar: a finding is worth a unit if a reader would be misled, a statement
is false, a behaviour is a fault, or a piece does nothing useful. A
preference is not a finding. Do not manufacture findings, and do not
withhold one.

That class has been swept, so spend little there (one spot-check of your
own choosing, to say whether the sweep can be trusted) and look where the
recent reviews did not:

- **Simple.** Today the library grew a run, a `Changes`, a `Par`, two
  performers, an `Event` type and some ten assertions. Read `tea/` as one
  thing: is each piece still the plainest true statement of what it does,
  now that the others exist? Name anything two pieces say twice, anything
  one piece exists only to serve another's typing, and any assertion whose
  message an author could not act on. Run the scorer and compare against
  `34c6fe3` (this morning): for the growth, say what the reader got.
- **Usable.** Write, in `trash/054/`, the program a newcomer would write
  first after reading only `python/README.md` and `ask.py`: a counter that
  fetches a number when asked (a cause with a result), run on a host of
  their own with two modules. Record every place you had to open another
  file to proceed, every error you met and whether its message sent you to
  the fix, and how many lines were ceremony. Then two of them side by side.
- **Rigorous.** Each law in "What the formalization is owed" against the
  kernel's four notes, word for word; and each sentence the spec says
  "nothing checks" of: is it stated where the author who must keep it will
  read it?
- The standing parts: the reading test where a line fails it; each
  acceptance criterion against the code.

Report: findings worth a unit, most serious first with file and line; then
what the coordinator can fix by hand; then the verdict in one sentence. At
most 90 lines.

**Scope (only these files):** this file; `trash/054/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
