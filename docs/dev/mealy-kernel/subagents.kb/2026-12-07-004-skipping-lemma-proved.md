---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - Mealy/Machine.lean # `run`, `runFrom`
  - /trash/016/SkipCheck.lean # the statement; repo-root scratch, untracked
---

# Prove the skipping lemma, in scratch Lean

**Parent:** [the kernel session's sub-agent units](../subagents.md)

## Problem Statement

`/trash/016/SkipCheck.lean` (repo root) states one theorem, `run_filter`, with
`sorry` for its proof: a machine that gives nothing and keeps its state at every
event outside a set gives the same messages when stepped at the events inside it
alone. Close the `sorry`.

Run it from this directory: `lake env lean ../../../trash/016/SkipCheck.lean`.
The route that should work: generalize from `run` to `runFrom` at any state,
then induction on the list, splitting on `P x`.

Do not change the statement. If it is false, stop and give the counterexample in
Open Questions. You may add lemmas. No axioms, and no `sorry` left.

**Checks:** the file compiles with no error and no warning; add
`#print axioms run_filter` as its last line and report what it prints.

**Scope (only these files):** `/trash/016/SkipCheck.lean`; this file's sections
below. `../claims.md` is not in scope, and nothing is committed but this file.

## Steps

- [x] Generalize to `runFrom` at any state (a `suffices` inside the proof).
- [x] Induction on the list, splitting on `P x`; `simp` closes both cases.
- [x] Add `#print axioms run_filter` and run the check.

## Decisions

- The `runFrom` generalization is inline, not a separate lemma: it has no other
  use yet.

## Open Questions

None.

## Final report

- `lake env lean ../../../trash/016/SkipCheck.lean`, Lean 4.36.0, 2026-12-07: no
  error, no warning. Its one output line:
  `'run_filter' depends on axioms: [propext]`.
- The statement is unchanged; no `sorry`, no added axiom.
- Proof lives in `/trash/016/SkipCheck.lean` (repo root, untracked).
