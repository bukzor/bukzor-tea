---
managed-by: Skill(llm-subtask)
status: done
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
- [x] `row_succ`, `row_one`
- [x] `row_congr`; axioms checked

## Decisions

- The rest of a row is a part of type `Sig.row (Sig.rest σ)`, both defined in
  `Tea/RowLaws.lean` as `abbrev`s, and `pair` is given that type by name
  (`pair (τ := Sig.row (Sig.rest σ))`, in `firstAndRest`): `row`'s type names no
  `Sig`, so `τ` cannot be inferred. Typing `row`'s result as `Part (Sig.row σ)`
  in `Tea/Row.lean` would drop the explicit `τ`.
- The renaming of `row_succ` is `splitPlace` before and `joinOutput` after, with
  a separate `joinCause` and `joinSubscription`: `(Sig.two σ τ j).C` is stuck on
  `j`, so one join over a family of types cannot serve both fields. A `Sig.two`
  whose fields were one family each (`Fin.cons σ.C (fun _ => τ.C)`, and so on)
  would let one `join` serve both.
- The lemmas take a row's state as `∀ i, (p i).State`, not `(row σ p).State`:
  `rw` and `simp` fail on the latter, the goal ill-typed at reducible
  transparency. Two steps use `erw` for the same reason.
- The brief asks for the axioms of eight theorems and names seven:
  `row_update_at`, `row_update_other`, `pair_term`, `pair_congr`, `row_succ`,
  `row_one`, `row_congr`. All seven are reported, with the four lemmas behind
  them.

## Open Questions

None.

## Final report

All six laws are in `Tea/RowLaws.lean` (namespace `Tea`), imported by
`Tea.lean`, with no `sorry`. Each statement is as the brief gives it; none was
weakened. Run 2026-12-08 on Lean 4.36.0: `lake build` passes, and `lake test`
passes with every law agreeing.

`#print axioms` (scratch file `/trash/RowLawsAxioms.lean`):

- `row_update_at`, `row_update_other`: `propext`
- `pair_term`, `pair_congr`, `row_succ`, `row_one`, `row_congr`: `propext`,
  `Quot.sound`
- the lemmas `row_shown_succ`, `row_update_succ`, `row_shown_one`,
  `splitState_init`: `propext`, `Quot.sound`

Helpers, each with a docstring: `upd_same`, `upd_ne`, `route`, `merge`,
`pairState`, `Sig.row`, `Sig.rest`, `splitPlace`, `joinCause`,
`joinSubscription`, `joinOutput`, `firstAndRest`, `splitState`, `unplaceOne`,
`placeOne`. `claims.md`, TEA_PROGRAM, names the laws. `docs/laws.md`,
`docs/tea.md` and `tea-port.md` do not yet list them; they are outside this
unit's scope.
