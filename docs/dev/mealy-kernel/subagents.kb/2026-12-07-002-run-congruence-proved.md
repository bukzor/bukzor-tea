---
status: open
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

## Decisions

## Open Questions

## Final report
