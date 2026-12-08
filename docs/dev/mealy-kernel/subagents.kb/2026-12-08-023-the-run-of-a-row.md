---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Try to break `Run_row` by `#eval` (`/trash/023k/Break.lean`)
- [x] Prove `Run_row` (`Tea/RowRunLaws.lean`)
- [x] Import in `Tea.lean`; `lake build`; `#print axioms`

## Decisions

- `Run_row` moved, its statement unchanged, from `Tea/RowRun.lean` to the end of
  `Tea/RowRunLaws.lean`: the lemmas need `RowRun`'s definitions, so they cannot
  sit in a file `RowRun.lean` imports. A comment in `RowRun.lean` points there.
  The name is still `Tea.Run_row`.
- The helpers are in the namespace `Tea.RowRun`, so they cannot collide with
  names other units add to `Tea` (`Tea/RowLaws.lean` landed `Tea.upd_same` and
  `Tea.upd_ne` meanwhile, which say what `RowRun.upd_self` and
  `RowRun.upd_other` say).
- The scratch rows give each part one signature (causes and views as their
  `repr`), so outputs compare by `decide`. Placed events are one deep, as the
  brief asks.

## Open Questions

None blocking. `claims.md` and `docs/tea.md` do not yet name PAR_RUN; neither is
in this unit's scope.

## Final report

- Step 1, `/trash/023k/Break.lean` (Lean 4.36.0): three rows (firstDoubled and
  timesPokesOnceTicked; untilPoked and twice; witness, firstDoubled and
  timeAtTickFromAReading) on 12 event lists each: no place, each index, past the
  row, many in one list. All 36 agree on causes, subscriptions and views. With
  the parts swapped on the right (`/trash/023k/Mutant.lean`), 9 of the 12 lists
  differ, so the comparison sees what it compares.
- Step 2: `Run_row` proved in `Tea/RowRunLaws.lean`, by `Related` and
  `Mealy.Machine.Bisim.sound`, along the brief's shape. The row's offers at an
  event are each part's offers at its index, in order (`offers_row`); the row's
  turns over part `i`'s offers are part `i`'s run's (`foldl_turn_row`); a part's
  share keeps the invariant `Inv` (`share_inv`, `fold_inv`). No definition in
  `Tea/RowRun.lean` or `Tea/Run.lean` was changed.
- `lake build` passes (70 jobs) and `lake test`'s laws all agree, Lean 4.36.0,
  2026-12-08. `#print axioms Tea.Run_row` (`/trash/023k/Axioms.lean`):
  `[propext, Classical.choice, Quot.sound]`; no `sorryAx`.
