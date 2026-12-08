---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
