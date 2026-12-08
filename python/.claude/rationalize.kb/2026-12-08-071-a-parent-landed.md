---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-08-069-the-canvas-wiring-probed.md # trees C and N, under trash/069/, copies of bf4b76e
  - python/.claude/postbox/from/typescript-port/2026-12-08-the-canvas-wiring-by-position.md
  - python/docs/dev/claims.kb/design/architecture/a-parent-is-written-with-a-combinator.md
  - python/docs/dev/claims.kb/design/architecture/every-premise-is-checked.md
  - python/docs/dev/claims.kb/design/architecture/a-composite-is-a-machine.md
  - python/canvas.py
  - python/tea/core/par.py
  - spec/README.md # "Composition"
---

# A parent of a row, landed as tentative

**Parent:** [the plan](../rationalize.md) (seventy-first)

## Problem Statement

> [!@bukzor] 2026-12-08, of `tea.Parent`, shown the probe's canvas and its
> price: "i think add it, but mark it as tentative due to no second use yet"

Land 069's tree `C` in the real tree, at `HEAD` (which has moved since
`bf4b76e`: the run's equality is now `key`, unit 070): `tea.Parent`
(`tea/core/parent.py`, its test beside it, the facades and `tea/tea.py`),
and the canvas written with it. With it, from tree `N`, only the names for
the canvas's two places in the canvas's own code (`CLOCK`, `HELP` and
their types); not N's overloads.

Mark it tentative wherever a reader meets it, in one sentence each, with
the reason (one user so far): `Parent`'s docstring, the spec's sentence
that introduces the kind, and `python/README.md` if it names it. A second
parent that it serves, or fails to, settles it.

Before landing, improve what the probe left rough, where you can do so
without a new kind:

- its header, "a parent of six types", was the worst line of any tree:
  fewer type parameters if the checker can still type the three
  functions exactly; say what you tried;
- its unchecked premise (an own subscription that gives a placed message
  reaches the parts): refuse it, or say why it cannot be, and add it to
  the unchecked rules the ledger lists.

Tests, each seen failing: a parent hands a message to each part it names
and joins what they cause; it holds what its parts hold; a message of a
part's passes through. The break table of 069 again, for the tree as
landed. No trace may change; if one does, stop and report.

Then: the spec's "Composition" gains the kind (three clauses, no law; the
row's `update` folded over what is handed), `python/README.md`, the
plan's acceptance criteria if they name the canvas's wiring, and an item
on `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
saying exactly what `tea/core/` gained, for the ports, and that it is
tentative.

**Scope (only these files):** this file; `python/**` except
`python/docs/**` and `.claude/rationalize.md`'s sections other than
"Acceptance criteria"; `spec/**`.

## Steps

- [x] `tea.Parent`: its tests seen failing (each assertion; the view's by mutation), then the kind
- [x] its header and its premise, improved where they can be
- [x] the canvas written with it, `CLOCK` and `HELP` from N; no trace changes
- [x] marked tentative; the spec, `python/README.md`, the plan's criteria, the todo
- [x] the break table, for the tree as landed (`/trash/071-landed/breaks.py`, `.out`)

## Decisions

- Header, six to five. What the parts cause is typed unplaced: `parts` is a
  `Machine[State, PartMessage, Views, Placed[int, Caused]]`, `Caused = Never`.
  So the canvas says nothing of causes and its `Caused` line goes; what is
  lost is which place causes what, which nothing reads. Tried, not taken: a
  constructor `tea.Parent(parts, handed=..., ...)` that infers all six, since
  a program would then not be a frozen dataclass implementing an interface
  (the sibling unit `071-a-parent-as-a-constructor` builds it); `view_of` given
  the state, which drops `Views` but lets a view read more than its parts'
  views; reading the types off `parts`, which Python's types cannot do.
- The premise cannot be refused without a new kind: `update` is given a message
  alone, a place is the only tell, and no type says "not placed". Refusing it
  needs a subscription that wraps the parent's own (a kind) or its own messages
  at a place of their own (which changes what the run is given, and so the
  traces). Stated in `Parent`'s docstring and the spec. A placed one past the
  row's end is refused by the row already.
- `init`, `update`, `subscriptions` and `view` are `@final`: the probe's "cannot
  be written" for a parent that forgets its parts' subscriptions held only for
  `own_subscriptions`; an override of `subscriptions` passed the checker.
- `canvas.Message` and `canvas.Caused` go: only tests read them, and the tests
  spell them out (`canvas_test.py`, `traces_test.py`).

## Open Questions

- Owed in `python/docs/` (out of scope): EVERY_PREMISE_CHECKED gains "a
  `Parent`'s own messages are in no place; a placed one is handed to the row";
  PARENT_COMBINATOR is landed, tentative, and its "six type parameters" is five.
- `ruff format --check .` fails at `HEAD` on another session's note,
  `python/.claude/postbox/from/python-reader/001-moves-examples-for-the-scorer.md`;
  every check passes without `.claude/`.

## Final report

Checks: basedpyright 0, ruff clean, pytest 158 passed, `layering.py` as
before (no new edge), `traces.py` leaves `spec/` unchanged. Wire: unchanged.
Canvas: wiring 61 lines of 205 (`HEAD` 69 of 213).

| Break, as landed | checker | run time |
| --- | --- | --- |
| third part | 1, at `parts` | `view_of`'s unpacking raises; typed in full, silent |
| a part causes | 1, at `parts` | the performer refuses it, named |
| forgets a view | `reportUnusedVariable` only | silent |
| forgets subscriptions | 1, final `subscriptions` | (cannot pass the checker) |
| two helps; place 1 handed twice | 0 | silent: the second never opens |

Deviations: the header's `Caused` and the `@final`s, above; the spec's
canvas page says the canvas is a `Parent`. The sibling unit
`071-a-parent-as-a-constructor`, briefed after this one, may replace it.
