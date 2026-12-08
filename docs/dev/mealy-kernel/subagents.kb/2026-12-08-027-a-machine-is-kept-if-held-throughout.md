---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - /trash/7876410/python/tea/core/run.py # the Python to follow: `Run.step`, rule 5, `held_throughout`; read only
  - /trash/7876410/python/tea/core/run_test.py # its new cases, of `HeldAgainWithinAnEvent`
  - /trash/7876410/python/tea/core/fixtures.py
  - Tea/Run.lean
  - Tea/RunTerm.lean
  - Tea/RunLaws.lean
  - Tea/RowRun.lean
  - Tea/RowRunLaws.lean
  - Tea/RunExamples.lean
---

# A subscription's machine is kept only if held at every call of the event

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea.Run` follows `run.py` as it was at `aabeb8b`. The Python changed rule 5
(`/trash/7876410/python/tea/core/run.py`): at the end of an event, the machine
of a subscription then held is kept as stepped only if the subscription was held
before the event **and at every call of the event** (`held_throughout`); any
other then held starts at its first state. Before, one held before the event and
at its end was kept, though dropped and taken up again between.

1. Change `Tea.Run`'s step in `Tea/Run.lean` to say so. The outputs of the
   event's calls are already there (`after.2.2`), and each says what was held
   after its call, so `turn` need not change: a subscription then held is kept
   as stepped if it is in `K.subscriptions` and in the `subscriptions` of each
   output, else it starts at its first state; one not then held keeps
   `K.reached u`, as now. Update the docstrings of the file to the rule.
2. Mend what the change breaks, changing no theorem's statement except where it
   restates rule 5: `Run_eq_runTerm` (`keep` in `Tea/RunTerm.lean` says rule 5
   too), `Run_step_unheld`, `Run_row` (`Tea/RowRunLaws.lean`: in a row, part
   `i`'s subscription is held throughout the row's event iff throughout part
   `i`'s; the other parts' outputs hold it at each call). `sideBySide` should
   need no change, being built of the parts' `Run`s.
3. Add to `Tea/RunExamples.lean` the program `HeldAgainWithinAnEvent` and the
   two new cases of `run_test.py`, each output whole, with the expected values
   printed by a script from the Python at `/trash/7876410/python/` (as unit 016
   did: `subagents.kb/2026-12-08-016-run-outputs-agree.md`; run from
   `/trash/7876410/python/` with `/python/.venv/bin/python`). Rerun the old
   expected values of that file and of `Tea/RowExamples.lean` against the new
   Python: say which, if any, changed. Check on scratch that the first new case
   fails against the old `Run` (so the example tells the two apart).
4. `lake build` and `lake test` pass, no `sorry`. Report `#print axioms` of
   `Run_eq_runTerm`, `Run_congr`, `Run_step_unheld`, `Run_row`.

If `Run_row` will not close in fair time, leave it `sorry` with what closed, and
say what stands in the way; the rest still lands.

**Scope (only these files):** `Tea/Run.lean`, `Tea/RunTerm.lean`,
`Tea/RunLaws.lean`, `Tea/SubscriptionLaws.lean`, `Tea/RowRunLaws.lean`,
`Tea/RunExamples.lean`, `Tea/RowExamples.lean`, `/trash/027k/`; this file's
sections below.

## Steps

- [x] `Run`'s step follows rule 5, its docstrings too (`Tea/Run.lean`)
- [x] `keep` and `Run_eq_runTerm`; `Run_step_unheld` (`Tea/RunTerm.lean`,
      `Tea/RunLaws.lean`)
- [x] `Run_row` (`Tea/RowRunLaws.lean`)
- [x] `HeldAgainWithinAnEvent` and its two cases (`Tea/RunExamples.lean`); old
      expected values rerun against the Python at `7876410`; the first new case
      fails against the old `Run`
- [x] `lake build`, `lake test`, `#print axioms`

## Decisions

- Rule 5 is written as the brief words it: kept iff
  `u ∈ K.subscriptions ∧ ∀ o ∈ after.2.2, u ∈ o.subscriptions`; `keep` says the
  same of `results.filterMap (·.1)`, the gate's outputs. `turn` is unchanged.
- Statements changed only where they restate rule 5: `Run_step_reached`
  (`Tea/RowRunLaws.lean`) and the definition `keep`. `Run_eq_runTerm`,
  `Run_step_unheld`, `Run_row` keep their statements.
- `Run_row`: new `mem_beside_subscriptions`, `partOutputs`, `shareOf_outputs`
  and `fold_thru` (a subscription of part `j`, held before and after, is held by
  each output of the row's shares exactly when by each of part `j`'s run's). The
  bisimulation `Related` is unchanged.
- Examples: `Ev.position`, `Cls.position` and `position` added for the fixture.
  The two cases share one program and one pair of `Subs` names, which the script
  prints per case.
- The scripts of units 016 and 024 are copied to `/trash/027k/`, their imports
  moved to `tea.core`; the two file headers name them and `7876410`.

## Open Questions

- None.

## Final report

- `lake build` passes on Lean 4.36.0 (2026-12-08), no `sorry` in the scope's
  files. `lake test` passes (the 19 laws agree; the uncommitted replay of unit
  028 then also agreed on both `held-again` traces).
- `#print axioms` (`/trash/027k/Axioms.lean`, output `Axioms.out`):
  `Run_eq_runTerm`, `Run_congr`, `Run_step_unheld`: `[propext, Quot.sound]`;
  `Run_row`: `[propext, Classical.choice, Quot.sound]`. Unchanged from
  `docs/tea.md`.
- Old expected values against the Python at `7876410`: none changed. The eight
  run programs (`/trash/027k/run_transcribe.py`, output `run_expected.lean.txt`)
  differ from the Lean only in line wrapping; the thirteen row cases
  (`row_transcribe.py`, `row_expected.lean.txt`) match verbatim, whitespace
  aside. Run from `/trash/7876410/python/` with `/python/.venv/bin/python`.
- The first new case tells the rules apart: the old `Run`
  (`/trash/027k/OldRun.lean`, output `OldRun.out`) gives the poke a third
  message, `.sample (.tick 1) .poke`; the second case does not tell them apart.
- `claims.md`: rule 5 stated; nine programs; the Python at `7876410`.
- Not mine, now stale: `docs/tea.md` says "eight programs" (line 260) and cites
  `python/tea/run.py`.
