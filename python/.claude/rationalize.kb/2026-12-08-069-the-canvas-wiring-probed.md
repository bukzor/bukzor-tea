---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `HEAD` (`bf4b76e`) to `trash/069/base/`; `N/`, `C/`, `B/` beside it pass every check
- [x] broken (`breaks/run.py`, `breaks/*-two/`); scored, `measure/` read only (`score/`)

## Decisions

- N's `Never` is for rows of two or three only: an overload of `*parts` gives
  `test_par_refused.py`'s four-part call two errors, against one per call.
- C is `HEAD` plus `Parent` (`tea/core/parent.py`) alone; N's changes compose with it.
- B: the design has it: an event in no place reaches every part that holds it. The
  action is the parent's value, no event, and a row's `update` takes only
  `Placed(i, m)`; one message to every part needs a type both take,
  `Sample[Time, Action] & Action`, which Python cannot say. So B moves the keymap
  into each part (clock `Sample[Time, KeyDown]`, help `KeyDown`); no library change.

## Open Questions

- B makes `spec/README.md` lines 29, 282-285 and 293 false; not edited.
- C's premise, unchecked: an own subscription giving a placed message reaches the parts.

## Final report

| Break (none is refused at run time) | `HEAD` | N | C | B |
| --- | --- | --- | --- | --- |
| third part | checker (12), then not handed the action: silent | checker (11), then silent | checker (1, at `parts`), then silent | checker (7); it holds keys itself |
| a part causes | checker (2) | checker (2) | checker (1) | checker (1) |
| forgets a view | silent (`reportUnusedVariable` only; `_` passes) | same | same | same |
| forgets subscriptions | silent | silent | cannot be written | silent |
| two helps; place 1 handed twice | silent: the second never opens | silent | silent, in `handed` | nothing handed: both open |

| | `HEAD` | N | C | B |
| --- | --- | --- | --- | --- |
| wiring lines / canvas lines | 69 / 213 | 70 / 214 | 61 / 205 | 48 / 204 |
| `tea/` lines, core/record/host/top (no tests) | 783/385/487/41 | 824/=/=/= | 849/=/=/42 | = |
| score: `Canvas.*` / canvas / `tea` | 39 / 99 / 497 | 40 / 100 / 504 | 27 / 87 / 524 | 28 / 107 / 497 |
| trace lines changed, of 40 | | 0 | 0 | 14: one key is two calls |
| spec | | a sentence of typing | a kind, `Parent`, of three clauses; no law | none; three sentences owed |

Read into English: `HEAD`'s `update` is a procedure ("...the parts update at 0,
then at 1, and what both caused is caused"), its 0 and 1 wanting a table;
`Caused` is true and empty. N: "the clock's place is 0"; it causes nothing by
saying nothing; `update` unchanged. C: `handed` ("of a key's time, the parts are
handed the action with the time at 0 and alone at 1, or nothing"),
`own_subscriptions` and `view_of` are statements; its header, "a parent of six
types", is the worst line of any tree. B: three true, empty pass-throughs; the
clock "takes, at a key, the action its bindings give it": true, but it knows keys.

I would land C. Usable: three functions that read as statements, types checked
in one place (one error at `parts`, twelve at `HEAD`); and it eliminates
(PRESENTATION) a hand parent's unchecked duty to hold and hand what its parts
hold, closing PARENT_COMBINATOR with no trace changed. Simple: one kind, the
row's `update` folded over a list, the shape RUN_TERM needs. Not N's `Never`: 41
lines of unchecked overloads for one line, where `HEAD` already refuses a
causing part; nor its names, which the types still spell `Literal[0]`. Not B: it
moves the keymap into each part (score +8), makes a key two calls, and solves
the case: the next parent with messages of its own is hand-written. Against C,
at its strongest: a kind more for one user (MINIMAL), six type parameters, an
unchecked premise; and B shows the canvas needs no messages of its own at all.
