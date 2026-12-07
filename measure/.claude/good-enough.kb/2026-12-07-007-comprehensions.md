---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
