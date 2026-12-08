---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - machine-parallel.RowCheck.lean # the statements; yours to prove
  - Mealy/Machine.lean # `TraceEq`, `TraceEq.of_map`, `Bisim.sound`, `seq_congr`, `par_congr`
  - docs/tea-run.RunCheck.lean # a scratch proof of the same kind, for its style
---

# Prove that a row of machines is a pair of its first and the rest

**Parent:** [the kernel session's sub-agent units](../subagents.md)

## Problem Statement

`machine-parallel.RowCheck.lean` is a scratch file outside the build. It defines
a row of `n` tea machines placed by index (`row`), and states three theorems
with `sorry`: `row_succ`, `row_one`, `row_congr`. Prove them. Check with
`lake env lean machine-parallel.RowCheck.lean` from this directory; `lake build`
is not affected and need not be rerun for each step.

- `row_succ` and `row_one`: `TraceEq.of_map` with the evident map of states is
  the expected route (for `row_succ`, a row's state `s` to
  `(((), (s 0, fun i => s i.succ)), ())`). Expect to need `funext`, `Fin.cases`,
  and how `List.finRange (n + 1)` unfolds to `0` and the successors.
- `row_congr`: by induction on `n`, from `row_succ`, `tea_par_congr`,
  `seq_congr` and the induction hypothesis. `n = 0` needs its own argument.
- Do not change a definition or a statement. If one is false or cannot be proved
  as stated, stop and say so in Open Questions, with the counterexample or the
  obstacle; helper lemmas may be added freely.
- No axiom beyond what `#print axioms` shows for Lean's own (`propext`,
  `Quot.sound`, `Classical.choice` only if a core lemma brings it). End the file
  with `#print axioms` for each of the three, and report the output.

Do not open any file under `/python/.claude/` numbered above 060, or `/trash/`
directories of other sessions.

**Scope (only these files):** `machine-parallel.RowCheck.lean`; this file's
sections below. Commit both, by path.

## Steps

- [x] `row_succ`, by `TraceEq.of_map`
- [~] `row_one`, by `TraceEq.of_map`
- [ ] `row_congr`, by induction on `n`
- [ ] `#print axioms` for the three; commit

## Decisions

## Open Questions

## Final report
