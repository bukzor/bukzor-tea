---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - Mealy/Machine.lean # `TraceEq`, `Bisim`, `bisim_iff_traceEq`, `Bisim.sound`; `par_congr` is a model proof
  - /trash/015/RunCheck.lean # the statement; repo-root scratch, untracked
---

# Prove the run's congruence, in scratch Lean

**Parent:** [the kernel session's sub-agent units](../subagents.md)

## Problem Statement

`/trash/015/RunCheck.lean` (repo root) states one theorem, `runOf_congr`, with
`sorry` for its proof: two equivalent tea machines have equivalent runs. Close
the `sorry`. Nothing under this directory changes; the file is scratch, and the
kernel session copies the finished proof into its own note.

Run it from this directory: `lake env lean ../../../trash/015/RunCheck.lean`.

The route that should work: get a bisimulation `Rel` between `a.lift` and
`a'.lift` from `bisim_iff_traceEq`, and prove `runOf D a ≈ runOf D a'` by
`Bisim.sound` with the relation "`Rel` on the program states, and equal `R`".
You will need:

- from `Rel s s'` and the `none` input: `a.subs s = a'.subs s'`, so the two
  first registers are equal;
- a lemma on `List.foldl (give _)`, by induction on the list of offers,
  generalizing the accumulator: from related states and equal `held` and `outs`,
  the results have related states and equal `held` and `outs`.

Do not change any definition or the statement of `runOf_congr`. If the statement
is false, stop and give the counterexample in Open Questions. You may add
lemmas. No axioms, and no `sorry` left.

**Checks:** the file compiles with no error and no warning; add
`#print axioms runOf_congr` as its last line and report what it prints (no
`sorryAx`).

**Scope (only these files):** `/trash/015/RunCheck.lean`; this file's sections
below. `../claims.md` is not in scope for this unit, and nothing is committed
but this file.

## Steps

- [x] Lemma on `List.foldl (give _)` over related states
- [x] `runOf_congr` by `Bisim.sound`
- [x] Compile clean; `#print axioms runOf_congr`

## Decisions

- The one-message step is its own lemma, `give_rel`, and the fold lemma
  `foldl_give_rel` inducts on the offers using it. Both take the bisimulation
  `Rel` and its step property as arguments, so they hold for any relation that
  is a bisimulation between the two lifts.

## Open Questions

None.

## Final report

- The route of the brief closed as written. The statement and every definition
  are unchanged; the added lemmas are `give_rel` and `foldl_give_rel`, both in
  `/trash/015/RunCheck.lean`.
- `lake env lean ../../../trash/015/RunCheck.lean`, run from
  `docs/dev/mealy-kernel/` on Lean 4.36.0, 2026-12-07: no error, no warning. Its
  last line prints `'runOf_congr' depends on axioms: [propext]`; no `sorryAx`.
