---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/Run.lean
  - Tea/Row.lean
  - Tea/RowRun.lean # the statement; its definitions are not yours to change
  - Tea/RunTerm.lean # how a fold of `turn` was reasoned about before
  - Tea/RunExamples.lean # programs and a subscription type to make examples of
  - /trash/aabeb8b/python/tea/par_test.py # `side_by_side`, `it_is_its_parts_runs_side_by_side`; read only
---

# The run of a row is its parts' runs, side by side

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/RowRun.lean` states `Run_row` with `sorry`:
`Run (row σ p) ≈ sideBySide σ p`. The Python tests its like on 300 random
streams for each of several rows. Prove it.

1. **First, try to break it**, before any proof. In a scratch file under
   `/trash/023k/`, make a row of two and a row of three of the programs of
   `Tea/RunExamples.lean` (give its events a `Places` instance: an event type
   with a constructor `at (i : Nat) (e : Ev)`, as the Python's `Placed`), and
   compare `(Run (row σ p)).run es` with `(sideBySide σ p).run es` by `#eval` on
   a dozen event lists: events in no place, at each index, at an index past the
   row, and several in one list. Compare each output's causes, subscriptions and
   views. Include a part that changes what it holds, a part that is given two
   messages at one event, and two parts given the same event. If any differs,
   stop: report the smallest case in Open Questions and leave the `sorry`.
2. Then prove `Run_row`, in `Tea/RowRun.lean` beneath the definitions, or in a
   new file `Tea/RowRunLaws.lean` if the lemmas are many. A relation of the two
   states and `Mealy.Machine.Bisim.sound` is the expected shape: the row's state
   at `i` is part `i`'s run's; the row holds `⟨i, u⟩` when part `i`'s run holds
   `u`, in the parts' order; what `⟨i, u⟩`'s machine has reached is what `u`'s
   has (behind `placing`'s unit states); and each part's latest is what its
   state shows and holds. Each helper has a one-sentence docstring.
3. If it will not close, `subagents.kb/CLAUDE.md` says what to leave: the
   helpers that closed, the `sorry`, and the obstacle. If a definition of
   `Tea/RowRun.lean` or `Tea/Run.lean` is what stands in the way, say which and
   what change would mend it; do not change it.

Add the import to `Tea.lean` (your line alone; retry if the file changed under
you). `lake build` passes. Report `#print axioms Tea.Run_row`.

**Scope (only these files):** `Tea/RowRun.lean` beneath its definitions,
`Tea/RowRunLaws.lean`, `Tea.lean`, `/trash/023k/`; this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
