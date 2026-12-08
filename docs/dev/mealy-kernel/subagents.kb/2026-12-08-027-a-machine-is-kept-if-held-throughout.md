---
status: open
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

## Decisions

## Open Questions

## Final report
