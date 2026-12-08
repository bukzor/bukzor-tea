---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - Tea/Machine.lean
  - Tea/Row.lean # the definitions; not yours to change
  - machine-parallel.RowCheck.lean # the proofs to port; read only
  - Mealy/Machine.lean # `arr`, `seq`, `par`, `seq_congr`, `par_congr`, `TraceEq.of_map`
---

# The row's laws, in the build

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`machine-parallel.RowCheck.lean` proves three laws of a row on a scratch record
`TeaM`, with the pair's places a sum. `Tea/Row.lean` now defines the row on the
library's `Tea.Machine`, and the pair as the row of two (`pair`, `Sig.two`).
Port the laws to it, in a new file `Tea/RowLaws.lean`, namespace `Tea`. Each
theorem's docstring is the sentence below; each statement uses `≈` (of tea
machines, or of their `obs` where a renaming stands before and after), and the
kernel's `arr`, `seq` and `par` and no other machine.

1. `row_update_at`, `row_update_other`: a message at `i` leaves part `i` in the
   state its own `update` gives, and every other part where it was.
2. `pair_term`: the pair is the kernel's `par` of its two parts, between two
   pure functions.
   `(pair a b).obs ≈ ((arr route).seq (a.obs.par b.obs)).seq (arr merge)`:
   `route` hands each part its message or nothing, `merge` places and joins what
   they caused and hold, and shows both views. Define `route` and `merge` with
   docstrings.
3. `pair_congr`: if `a ≈ a'` and `b ≈ b'` then `pair a b ≈ pair a' b'`. From 2,
   `seq_congr` and `par_congr`, in a few lines.
4. `row_succ`: a row of `n + 1` parts is the pair of its first part and the row
   of the rest, behind a pure renaming of places before and after.
5. `row_one`: a row of one part is that part, behind a pure renaming.
6. `row_congr`: if `p i ≈ q i` for each `i`, then `row σ p ≈ row σ q`. From 3
   and 4, by induction, as the scratch file does.

Helpers are welcome, each with a one-sentence docstring. If a statement cannot
be written as asked (the types of `pair` as a row of two may fight `row_succ`),
say what you wrote in its place and why, in Decisions; do not change
`Tea/Row.lean`, but say what change to it would have made the statement simpler.

Add `import Tea.RowLaws` to `Tea.lean`. `lake build` passes with no `sorry` (or
as `subagents.kb/CLAUDE.md` says of a proof that will not close). Report
`#print axioms` of the eight theorems.

**Scope (only these files):** `Tea/RowLaws.lean`, `Tea.lean`; this file's
sections below.

## Steps

- [x] `row_update_at`, `row_update_other`
- [x] `route`, `merge`, `pair_term`, `pair_congr`; `import Tea.RowLaws`
- [~] `row_succ`, `row_one`
- [ ] `row_congr`; axioms checked

## Decisions

## Open Questions

## Final report
