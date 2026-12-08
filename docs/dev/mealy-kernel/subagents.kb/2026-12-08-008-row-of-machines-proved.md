---
managed-by: Skill(llm-subtask)
status: done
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
- [x] `row_one`, by `TraceEq.of_map`
- [x] `row_congr`, by induction on `n`
- [x] `#print axioms` for the three; commit

## Decisions

- `row_succ` goes through three helper lemmas stated for any state, not one long
  `simp`: the row's subscriptions (`row_subs_succ`), view (`row_view_succ`) and
  step on a message (`row_update_succ`) are the pair's, renamed. The message
  case then needs no case split on the index; only `row_update_succ` splits it
  with `Fin.cases`. Reason: the subscriptions and view after a step are the same
  facts at the next state, so each is proved once.
- `upd` gets four lemmas (`upd_same`, `upd_ne`, `upd_zero_rest`,
  `upd_succ_rest`): setting index 0 or `i + 1` of a row, seen from the pair.
- `row_one` keeps its two facts, the subscriptions and the view of a row of one,
  as local `have`s, since nothing else uses them.

## Open Questions

None.

## Final report

All three theorems are proved in `machine-parallel.RowCheck.lean`; no definition
or statement changed (the diff from the brief's commit removes only the three
`sorry`s). Run on Lean 4.36.0, 2026-12-08,
`lake env lean machine-parallel.RowCheck.lean` prints no warning or error, and
the `#print axioms` at the file's end give:

    'row_succ' depends on axioms: [propext, Quot.sound]
    'row_one' depends on axioms: [propext, Quot.sound]
    'row_congr' depends on axioms: [propext, Quot.sound]

- `row_succ`: `TraceEq.of_map` with the brief's map; `List.finRange_succ`
  unfolds the subscriptions.
- `row_one`: `TraceEq.of_map` with `s ↦ (((), s 0), ())`; `Fin.cases` with
  `Fin.elim0` for the absent successors.
- `row_congr`: induction on `n`. For `n = 0`, `TraceEq.of_map` with the empty
  function: no message exists and both outputs are empty lists with a view over
  `Fin 0`. For `n + 1`, `row_succ` on each side, `tea_par_congr` on the first
  part and the induction hypothesis, under two `seq_congr`s.

No deviation from the brief. `lake build` was not run: the file is outside the
build. `../claims.md` is not touched.
