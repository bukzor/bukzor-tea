---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - measure/.claude/good-enough.kb/CLAUDE.md
  - measure/README.md
  - measure/scorer/columns.py
  - measure/scorer/properties_test.py
  - measure/.claude/good-enough.kb/2026-12-07-005-commands.md
---

# `columns`: what each path gives, and loops' early exits

**Parent:** <https:../good-enough.md> (wave 3, calibration)

## Problem Statement

Two places where `columns.py` departs from the README's model, both found by
`calibrate` (005's Final report, "Likely mis-reads"):

1. **Writes weigh every path.** The README: a component's score is the sum,
   over its cases, of what each case gives. The code multiplies all paths by
   all the attributes the component writes, so one write at the end of
   `Pump.take` charges all fifteen paths (033: `Pump.take` 17 -> 54). Make
   the composite `Σ over paths of (1 + attributes of self assigned on that
   path)`: extend the flow algebra to carry, beside each count, the sum of
   writes over those paths (counts and weight-sums compose like a semiring;
   sequence multiplies counts and cross-adds weights). A path that writes one
   attribute twice counts it once if that is cheap; else say so. The column
   `self_writes` may stay as shown, or become the per-path sum: choose, and
   say why. Update the README's formula line to match the code, nothing else
   in it.
2. **`continue` and `break` continue.** Inside a loop body they end the
   iteration: in the body's count they add like an exit, and after the loop
   they continue. A third kind of path in the flow (leaving the body), which
   the loop turns into continuing.

Acceptance: the property tests pass unedited; `calibrate`'s `score` count
does not fall from 3 of 6. Report `calibrate`'s summary before and after
each of the two changes, and the new top 10 of `score ../python/tea`. If a
change lowers the count, keep it only if the README's model requires it, and
say which pair fell and why.

**Scope (only these files):** `measure/scorer/columns.py`,
`measure/scorer/columns_test.py`, `measure/README.md` (the formula line).

## Steps

## Decisions

## Open Questions

## Final report
