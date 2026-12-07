---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - measure/.claude/good-enough.kb/CLAUDE.md
  - measure/README.md
  - measure/scorer/columns.py
  - measure/.claude/good-enough.kb/2026-12-07-006-weights-per-path.md
---

# `columns`: a comprehension counts as the loop it abbreviates

**Parent:** <https:../good-enough.md> (wave 3, calibration)

## Problem Statement

006's Open Question: a comprehension counts as one path, the equivalent
`for` loop with an `if` as three, so rewriting one as the other moves the
score (033: `Pump.take`'s generator `given` became a nested `for`). Code with
the same behaviours must score the same.

Count each comprehension in a statement's own expressions as its loops: per
generator, its body taken or not; per filter, two arms, one of which skips
the element. The statement's paths multiply by the comprehension's count, as
an `IfExp` doubles them now (`_statement`'s header factor). A comprehension
nested in another's element counts within it. Not into lambdas or nested
functions, as now.

The test that matters: a `for` loop and the comprehension it is equivalent
to score the same paths, for a filter and for two generators. Then
`calibrate` before and after, and the property tests unedited. Keep the
change unless it breaks a property test; report the count either way.

**Scope (only these files):** `measure/scorer/columns.py`,
`measure/scorer/columns_test.py`.

## Steps

- [x] Baseline: `calibrate`, `score ../python/tea`
- [x] Tests first: a loop and its comprehension score alike
- [x] Count a header's expressions: comprehensions as their loops
- [x] Calibrate after; checks clean

## Decisions

- A header's factor is now the product of the paths through its expressions
  (`_expression`), recursing into comprehensions but not lambdas; an `IfExp`
  still doubles, its arms not counted apart, as before.
- A filter's or a later generator's iterable multiplies at its own place in
  the nest, as a loop's header does; an `IfExp` in a comprehension, uncounted
  before (comprehensions are scopes to `scope_nodes`), now counts within it.
- The lambda test passed on first run (guards "as now"); observed red by
  mutating the `Lambda` case.

## Open Questions

- `score` falls 3 -> 2 of 5: 031-edges-only flips (400 -> 527). Its after
  merged `Reference.update` into `Pump.take` (f8188b4), whose four
  comprehensions and two loops are one component, so their taken-or-not
  cases multiply: `take` 29 -> 200. The `for`-loop form would score the
  same; what bites is the README's loop rule (a loop in sequence doubles
  every path), now applied to comprehensions. A loop over a collection
  whose emptiness tells nothing apart is not a case to the reader: a unit
  to weigh that, if wanted.

## Final report

Checks clean: basedpyright, ruff, format, 107 tests. Property tests
unedited and passing. Kept per the brief (no property test broke).
`calibrate`, right of 5 (`paths self_writes branches objects self_reads
names score heaviest`):

    before:  2 1 4 2 3 4 3 2
    after:   2 0 4 2 3 4 2 1   (score: 031 now wrong; right: 012, 019)

`score ../python/tea` (python at HEAD): total 387 -> 656; `Pump.take`
44 -> 296 (paths 12 -> 96, self_writes 24 -> 192: the final write is on
every path). Eight other parts gain 1 or 2 paths each.

Deviation: none. Results: `measure/scorer/columns.py` (`_statement`,
`_expression`, `_comprehension`), `measure/scorer/columns_test.py`.
