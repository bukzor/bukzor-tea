---
status: open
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

## Decisions

## Open Questions

## Final report
