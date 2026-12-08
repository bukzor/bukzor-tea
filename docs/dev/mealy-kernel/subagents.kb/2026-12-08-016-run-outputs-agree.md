---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - docs/tea.md # what the library is, and what differs from the Python on purpose
  - Tea/RunExamples.lean # yours
  - Tea/Run.lean # read only
  - /python/tea/run_test.py
  - /python/tea/run.py
  - /python/tea/fixtures.py
---

# Check each output of `Run` against the Python's, whole

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/RunExamples.lean` checks, for ten cases of `/python/tea/run_test.py`, the
messages a program is given. It does not check what a run gives: at each event,
the list of outputs, each with what the call caused, the subscriptions then held
and the view.

For each case already there, add an example that pins the whole of
`(Run P).run events`: every output's `caused`, `subscriptions` and `view`. Take
the expected values from the Python, not from the Lean: write a script under the
repo-root `trash/016/` that runs the same program and events through
`tea.run.begin` and `Run.step` and prints each output, run it with
`/python/.venv/bin/python` from `/python/`, and transcribe. Report the script's
path and its output. The programs in the Lean file are transcriptions of the
fixtures; where one's view or causes were simplified so that only messages show,
restore what the fixture has, or say why it cannot be.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change a definition or a statement outside your file list. If the Lean
  gives otherwise than the Python, do not mend it: stop and report the case,
  with both results. That is the finding worth most.
- Check with `lake build`. No `sorry` in your files at the end.
- Other units work on other files at the same time: touch no file but yours.

**Scope (only these files):** `Tea/RunExamples.lean`; this file's sections
below.

## Steps

- [x] Script `trash/016/outputs.py` (cases in `trash/016/outputs_cases.py`):
      `begin` and `Run.step` over each case; output `trash/016/outputs.txt`.
- [x] Script `trash/016/transcribe.py`: the same, as Lean text
      (`trash/016/expected.lean.txt`), pasted into `Tea/RunExamples.lean`.
- [x] `Tea/RunExamples.lean`: `whole`, `runs`, and per case an example for
      `begin` (`whole P.first`) and one for `runs P events`.
- [x] `lake build`; a deliberately wrong value is refused by `decide`.

## Decisions

- Eight programs, not ten: the cases of `run_test.py` that pin a run are eight
  programs, and each program's run is pinned once; two of unit 014's examples
  are checks of `witness` that are not about a run's outputs.
- The expected values are printed by a script from the Python and pasted
  unedited (line wrapping aside), not typed from the Lean programs.
- `Output` has no `DecidableEq` (`Tea/Machine.lean`, not mine), so `whole`
  compares an output as the triple (caused, subscriptions, view).
- `FirstDoubled` caused a bare `Nat`; the fixture's cause is `Double(n)`, so
  `Double` is a structure here now (`firstDoubled`'s cause type changed; the
  unit-014 example is unaffected).

## Open Questions

- None: no case differs between the Lean and the Python.

## Final report

- Result: every output of `(Run P).run events` (caused, subscriptions, view),
  and `P.first`, equals the Python's for all eight programs of
  `/python/tea/run_test.py`, including the events that give nothing and the one
  that gives two outputs (`timesPokesOnceTicked`, at its first poke after the
  reading). `lake build` passes on Lean 4.36.0 (2026-12-08); no `sorry`; the new
  examples are `decide` and `whole` reports no axioms. A wrong expected value is
  refused by `decide` (checked in `trash/016/check.lean`).
- Script: `trash/016/outputs.py`, run as
  `cd python && .venv/bin/python ../trash/016/outputs.py`; output
  `trash/016/outputs.txt`.
- Not touched: `claims.md` (its sentence "gives what run.py gives on the ten
  cases" stays true, and the file has another unit's uncommitted edits) and
  `docs/tea.md`, "Checked against the Python", which says "messages" and could
  now say "each output, whole".
