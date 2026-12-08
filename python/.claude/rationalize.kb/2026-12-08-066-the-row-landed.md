---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "Vetoable, not waiting", items 11, 12, 20, 22
  - python/.claude/rationalize.kb/2026-12-08-061-a-row-of-machines-probed.md # its record; its trees are trash/061/{base,row}
  - docs/dev/mealy-kernel/machine-parallel.md # the kernel session's blind answer: the same form, and the law as flattening; read only
  - python/docs/dev/claims.kb/design/architecture/a-composite-is-a-machine.md
  - python/README.md
  - spec/README.md # "Composition"
---

# The row landed: `MachinePair` and `MachineParallel`, places as indexes

**Parent:** [the plan](../rationalize.md) (sixty-sixth)

## Problem Statement

Unit 061 probed it and the kernel session answered blind; both take the
same form: a place is an index, `Placed(i, value)`; `MachineParallel(p0,
..., pn)` is a row; `MachinePair` is the row of two. Land 061's `row/` in
the real tree, in two steps a reviewer reads apart:

1. The rename alone (`trash/061/base`): `Par` becomes `MachinePair`
   everywhere in `python/` and `spec/`. No trace changes. One commit.
2. The row (`trash/061/row`): places as indexes, the row, the pair as the
   row of two, the wire and the regenerated traces, the spec's
   "Composition". Commits as small as read well.

The trees were built on `121de42`; `python/` and `spec/` code has not
changed since, but check, and port by hand anything that has. Decided, do
not reopen:

- `MachinePair` stays, as the owner's word for the row of two.
- No aliases for places: an author writes `tea.Placed[Literal[0], M]`.
- The law in the spec is the kernel's flattening, stated once: a row that
  holds a row at index `k` is the row of all the parts, `Placed(k,
  Placed(i, x))` becoming `Placed(k + i, x)` and each later index moving up
  by the inner row's length less one. Say what the Python shows of it (the
  test of a row of three beside a pair of pairs) and what is the Lean's
  (`row_succ`, `row_one`, `row_congr`, scratch, in the kernel's file).
- An event the world gives at a place past the row's end is held by no
  part and dropped, as any event no subscription gives. Add it to the
  unchecked rules listed in
  `python/docs/dev/claims.kb/design/architecture/every-premise-is-checked.md`.

Then make true again what names the old form: `python/README.md`, the
ledger claim `a-composite-is-a-machine.md` (its body says `Par`, `First`,
`Second`; keep its label and `why:`), the plan's acceptance criteria 3 and
4, and `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
(an item for what the Lean, the ledger and the TypeScript now owe: the
names, the indexes, the changed trace lines by file). Do not rewrite the
plan's history or done handoff files.

One thing to examine and report, not just carry over: the row's body is
typed by a protocol of `Callable[..., ...]` members and its exactness lives
in overloads of `__new__`. Say plainly what a wrong overload would let
through, and name the test that would catch it; if a plainly typed body for
the two-part case costs under twenty lines, build it and say what it cost.

**Scope (only these files):** this file; `python/**` except `.claude/rationalize.md`'s
sections other than "Acceptance criteria"; `spec/**`.

## Steps

## Decisions

## Open Questions

## Final report
