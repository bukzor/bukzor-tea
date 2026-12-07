---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Tests first (`columns_test.py`): writes per path, `continue`/`break`
- [x] Flow algebra: (count, write-sum) pairs; a third kind, leaving the body
- [x] Calibrate before, after change 1 alone, after both; README formula line
- [x] Checks clean

## Decisions

- One `_Flow` of three `(count, writes)` pairs: going, exiting, leaving.
  Sequence is `(a, x)·(b, y) = (ab, ay + xb)`, alternatives add. A loop turns
  its body's leaving paths into going ones; `break` thus also runs the
  loop's rare `else`, as the brief says.
- Writes are counted per statement (distinct attributes within it), summed
  along the path: an attribute written by two statements on one path counts
  twice. Deduplicating per path needs a set per path, not a sum: not cheap.
- `self_writes` becomes the per-path sum, so the composite is the sum of its
  shown columns (`paths + self_writes + names`), checkable by eye.
- Writes inside a nested function or lambda no longer count (the old column
  walked into them); as with paths, its body is its own.
- `calibrate` is now 5 pairs: the coordinator dropped 031-over-021 (43d1d52)
  mid-unit. Baseline re-run on 5 pairs.

## Open Questions

- The brief expected change 1 to lift the end write of `Pump.take` off its
  paths. It does not, by the formula it gives: a write at the end is on every
  path. 033's remaining rise (`take` 16 -> 39) is mostly that 033 replaced a
  generator expression (`given`, one path) with an equivalent nested `for`
  (three): comprehensions count as one path, loops as taken-or-not. A new
  unit, if wanted: count a comprehension's `for`/`if` like a loop's.

## Final report

Checks clean: basedpyright, ruff, format, 102 tests. Property tests unedited.
`calibrate`, right of 5 (`paths self_writes branches objects self_reads
names score heaviest`):

    before:          2 1 4 2 3 4 3 2
    change 1 alone:  2 1 4 2 3 4 3 2   (033: 321 -> 343, heaviest 22 -> 51)
    both changes:    2 1 4 2 3 4 3 2   (033: 320 -> 330, heaviest 22 -> 39)

`score` holds at 3 of 5 (right: 012, 031, 019-over-016; wrong: 033, 022).
`score ../python/tea` (python at 29981b0): total 416 -> 406 -> 387; top 10:

    score  paths  self_writes  branches  objects  self_reads  names  part
       44     12           24         1        0           6      8  pump.Pump.take
       30      6            9         0        1           2     15  pump.Pump.__init__
       19     10            0         5        0           0      9  trace.replay
       17      5            6         3        0           5      6  pump.Pump.drain
       15      3            2         0        0           2     10  host.Host.__init__
       14      4            4         2        0           3      6  pump.Pump.apply
       10      2            0         0        0           0      8  fixtures.Witness.subscriptions
       10      3            2         2        1           0      5  host.Performer.__init__
       10      1            0         2        0           0      9  testing.given
        9      1            0         0        0           0      8  fixtures.Twice.subscriptions

Deviation: none from the brief's scope. Results: `measure/scorer/columns.py`,
`measure/scorer/columns_test.py`, `measure/README.md` (formula line).
