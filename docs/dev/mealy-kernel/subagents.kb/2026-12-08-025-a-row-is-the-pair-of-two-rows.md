---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/Row.lean # not yours to change
  - Tea/RowLaws.lean # `row_succ` and its helpers: the case of one part before the rest
  - /trash/aabeb8b/spec/README.md # "Composition", the paragraph "The law of rows is flattening"; read only
---

# A row is the pair of two rows: flattening

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

The spec's law of rows is flattening: a row that holds a row at index `k` is the
row of all the parts, its places renamed. `Tea/RowLaws.lean` proves the case
where the inner row is everything after the first part (`row_succ`). Prove the
law that gives flattening at any index, in a new file `Tea/RowAppend.lean`,
namespace `Tea`:

1. `row_append`: **a row of `n + m` parts is the pair of the row of its first
   `n` and the row of its last `m`, behind a pure renaming of places before and
   after.** The same shape as `row_succ`: `(row σ p).obs ≈` an `arr` that
   renames a message's place, then the `obs` of that `pair`, then an `arr` that
   renames an output's places. `σ : Fin (n + m) → Sig`; the first `n` are
   `fun i => σ (Fin.castAdd m i)` and the last `m` are
   `fun i => σ (Fin.natAdd n i)`. Each renaming is a definition with a
   docstring: index `i < n` is `0·i`, index `n + i` is `1·i`.
2. If, and only if, 1 closes with time to spare: `row_flatten`, the spec's
   sentence itself, for a row of `n + (m + k)` parts against the row of
   `n + 1 + k` whose part at index `n` is the row of the middle `m`. State it in
   Decisions first. If its statement would not read as one sentence, do not
   build it: say in the Final report how it follows from 1, `pair_congr` and the
   kernel's `par_assoc`, and stop.

Induction on `n` from `row_succ` is one way; a direct `TraceEq.of_map`, as
`row_succ` is proved, is the other. Helpers each have a one-sentence docstring.
Add `import Tea.RowAppend` to `Tea.lean` (your line alone). `lake build` passes.
Report `#print axioms`.

**Scope (only these files):** `Tea/RowAppend.lean`, `Tea.lean`; this file's
sections below.

## Steps

- [x] `row_append`, by a direct `TraceEq.of_map` as `row_succ` is proved
- [x] `import Tea.RowAppend` in `Tea.lean`; `lake build`; `#print axioms`
- [x] `row_flatten`: not built (Decisions)

## Decisions

- Direct `TraceEq.of_map`, not induction from `row_succ`: the proof is
  `row_succ`'s, case for case, with `Fin.addCases` for `Fin.cases`. Induction
  would carry the renamings of each step through `par` by hand.
- Core Lean 4.36.0 has no lemma that `finRange (n + m)` is the first `n`'s, then
  the last `m`'s, and none that `castAdd`, `natAdd` are injective and disjoint.
  They are proved in the file (`finRange_add`, `castAdd_ne_natAdd`,
  `castAdd_ne_castAdd`, `natAdd_ne_natAdd`).
- `row_flatten` is not built. Its statement would be, for
  `σ : Fin (n + (m + k)) → Sig`: `(row σ p).obs ≈` a renaming, then the `obs` of
  the row of `n + 1 + k` whose types and parts are `σ`'s and `p`'s first `n`,
  then `Sig.row` and `row` of the middle `m`, then the last `k`, then a
  renaming. That outer row's types are a `Fin.addCases` of three, and
  `Fin.addCases` at `castAdd i` for a variable `i` reduces only by
  `Fin.addCases_left`, a rewrite, so each of its parts needs a cast to have its
  type. The statement would not read as one sentence (rule 10 of
  `../CLAUDE.md`).

## Open Questions

None.

## Final report

- `row_append` is proved in `Tea/RowAppend.lean`, namespace `Tea`, as briefed:
  `(row σ p).obs ≈ ((arr (Option.map (splitPlaceAppend σ))).seq (frontAndBack σ p).obs).seq (arr (joinOutputAppend σ))`.
  The renamings are `splitPlaceAppend`, `joinCauseAppend`,
  `joinSubscriptionAppend`, `joinOutputAppend`; the pair is `frontAndBack`, its
  types `Sig.front`, `Sig.back`, `Sig.halves`. Each has a docstring.
- `Tea.lean` imports `Tea.RowAppend`. `lake build` passes (Lean 4.36.0,
  2026-12-08), no warnings from the file. `lake test`: every law agrees.
- `#print axioms Tea.row_append`: `[propext, Quot.sound]`; the same for
  `Tea.finRange_add`. No `sorry`.
- `../claims.md`: the row claim names `row_append`.
- Flattening from 1, unbuilt: split the flat row of `n + (m + k)` by
  `row_append` at `n`, then its second row at `m`; split the outer row of
  `n + 1 + k` at `n`, then its second row at `1`, and its row of one by
  `row_one`. By `pair_term` each side is then the kernel's `par` of the same
  three `obs` (the rows of the first `n`, the middle `m`, the last `k`), nested
  alike as `a ∥ (b ∥ c)`, so `par_assoc` is not needed; nor is `pair_congr`,
  since `row_one`'s renaming is on the `obs`, not on a part. `exchange`,
  `arr_par_arr`, `arr_seq_arr` and `seq_assoc` move each inner renaming out
  through `par`, `par_congr` and `seq_congr` carry the steps under context, and
  what is left is that the two composite renamings agree pointwise (`arr_ext`),
  an index computation on `castAdd` and `natAdd`.
