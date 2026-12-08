---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/postbox/from/typescript-port/2026-12-08-the-canvas-wiring-by-position.md
  - python/canvas.py # the wiring: from "# The wiring" to the end
  - python/canvas_test.py
  - python/docs/dev/claims.kb/design/architecture/a-parent-is-written-with-a-combinator.md
  - python/docs/dev/claims.kb/design/architecture/a-composite-is-a-machine.md
  - python/docs/dev/claims.kb/design/architecture/a-row-shows-each-view-in-its-place.md
  - python/docs/dev/claims.kb/design/architecture/every-premise-is-checked.md
  - python/docs/dev/claims.kb/design/principles/the-program-is-the-reader.md
  - python/docs/dev/claims.kb/design/principles/a-rule-is-removed-by-a-change-of-presentation.md
  - python/docs/dev/claims.kb/design/principles/types-carry-the-bounds.md
  - python/.claude/rationalize.md # "Vetoable, not waiting", items 20, 22, 25; the owner's rulings on MachinePair and MachineParallel
  - python/tea/core/par.py
  - spec/README.md # "Composition"
---

# The canvas's wiring, probed

**Parent:** [the plan](../rationalize.md) (sixty-ninth)

## Problem Statement

The canvas's parts are each simple, and the wiring that composes them is
where a reader stumbles: the note from the TypeScript's port, relayed at
the owner's request, names three things. Parts are addressed by position
(`Placed(0, ...)`, and again in `Message`). `update` hands an action to
each part by hand and joins what they caused. `Caused` is a line that
says nothing. The canvas is the only parent written by hand, and the
ledger already holds the question open (PARENT_COMBINATOR).

The owner's criterion: "formalism is rigorous and simple, implementation
is useful and usable." And their standard: a line of a program reads into
English as a true statement, by someone who knows nothing of the
library's insides.

This is a probe: nothing in the real tree changes but this file. Build
full copies of `python/` and `spec/` at `HEAD` under `trash/069/`, each
passing every check in `python/README.md`, and each replaying the
canvas's two traces unchanged or saying exactly which lines change and
why. Build at least these, and any better form you find:

- `N/`: the least change. Names for the two places in the canvas's own
  code, and whatever `tea` can do to make `Caused` say `Never`, or need
  not be said, where the parts cause nothing. No new kind in the library.
- `C/`: a combinator in the library for a parent of a row: the author
  writes the three functions the claim names (its own message into
  placed messages for the parts; its own subscriptions; its view from
  the parts' views), and the library keeps the rest. `update` no longer
  steps the row twice by hand.
- `B/`: one message given to every part. Say first whether the design
  already has it (an event in no place reaches every part that holds it)
  and what stops the canvas's action from being one: the clock wants the
  action with the time, the help the action alone.

For each tree show the canvas's wiring whole in your report's scratch
(`trash/069/<tree>/python/canvas.py`), and judge it as its reader: read
each line of the wiring into English. Try to break each: a third part
added; a part that causes; a parent that forgets a part's view; a parent
that forgets a part's subscriptions; two parts of one class. Say for each
what the checker refuses, what is refused at run time, and what is
silently wrong, with `HEAD` as a column.

Places stay indexes on the wire and in the spec: the owner's ruling
stands, and a name for a place is the program's own. Do not change the
spec's laws; if a tree needs a new one, state it and count it against
the tree.

Report, at most 60 lines: the table; for each tree the wiring's lines,
the lines of `tea/` by layer, the scorer (`measure/`, read only), and
trace lines changed; which you would land, by the owner's two sentences
and the principles named above, and the strongest case against. Commit
this file only; do not push.

**Scope (only these files):** this file; `trash/069/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
