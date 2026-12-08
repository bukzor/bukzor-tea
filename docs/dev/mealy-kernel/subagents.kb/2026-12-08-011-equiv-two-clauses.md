---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - /docs/dev/formalization.md # the account the library states; read the claims the brief names
  - Mealy/Machine.lean # `TraceEq`, `Bisim.sound`, `TraceEq.of_map`, `bisim_iff_traceEq`
  - Tea/Machine.lean # yours
  - /spec/README.md # "Composition": the paragraph that defines `≈`
---

# Prove that the spec's two clauses say `≈`

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/Machine.lean` states `Tea.Machine.equiv_iff` with `sorry`: the account's
EQUIV. Prove it.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change a definition or a theorem's statement. If one is false or cannot
  be proved as stated, stop and say so in Open Questions, with the
  counterexample or the obstacle: that is the finding worth most.
- Helper lemmas may be added in the file. Each one's statement reads as a true
  sentence about the thing (`CLAUDE.md`, working rules 10 and 11): prefer more,
  simpler lemmas to one dense proof.
- Check with `lake build`. End with no `sorry` in the file, and report the
  output of `#print axioms` for each theorem named (run it in a scratch file
  under the repo-root `trash/`, not in the library).
- Other units are proving other files of `Tea/` at the same time: touch no file
  but yours.

**Scope (only these files):** `Tea/Machine.lean`; this file's sections below.

## Steps

- [x] Prove `equiv_iff`: forward by running `[none]` and `ms.map some`; backward
      by a bisimulation on "shows the same, and calls the same from here".
- [x] `#print axioms` in `trash/`; commit.

## Decisions

- Backward direction by `Mealy.Machine.Bisim.sound`, not a replay function: the
  relation "the two states show and hold the same, and call the same at every
  list" is exactly the theorem's right side, at any state, so no new definition
  is needed.

## Open Questions

- `../claims.md` TEA_PROGRAM still says the kernel has no `Tea` library, which
  is false since `c12eed5`. Not touched here: other units are landing `Tea/`
  files in parallel, and the claim is the coordinator's to restate once.

## Final report

- `Tea.Machine.equiv_iff` is proved; `Tea/Machine.lean` holds no `sorry`.
  Statements and definitions unchanged.
- Helper lemmas added, in `Tea/Machine.lean`: `shown_step`, `calls_cons`,
  `runFrom_obs_none`, `runFrom_obs_some`, `obs_step_agree`.
- `lake build` (Lean 4.36.0, 2026-12-08): completed successfully, 51 jobs; the
  only `sorry` warnings are in `Tea/Thinning.lean`, `Tea/RunLaws.lean`,
  `Tea/RunTerm.lean`, other units' files.
- `#print axioms` (`/trash/011-axioms.lean`, Lean 4.36.0, 2026-12-08):
  - `Tea.Machine.equiv_iff` depends on axioms: [propext]
  - `Tea.Machine.obs_step_agree` depends on axioms: [propext]
  - `Tea.Machine.runFrom_obs_some` does not depend on any axioms
- `lake test` not run: no law of `MealyTest.lean` depends on this file.
- No deviations from the brief.
