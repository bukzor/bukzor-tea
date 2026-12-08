---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - Checks/ViewInputs.lean # the law of a pair; add beneath it, change nothing above
  - docs/tea-view-inputs.md # section 2
  - docs/decisions.md # D-020: why this is in `Checks/` and not `Tea/`
---

# A click in a part's view, of a row of any length

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Checks/ViewInputs.lean` proves `click_first` of two machines whose views name
their inputs: a click in the first's view steps the first as it would alone and
leaves the second. State and prove the same of a row, beneath it in the same
file:

1. `TeaV.row`: `n` such machines side by side, places as indexes. Its message is
   `Σ i, M i`, its state each part's at its index, and its view at index `i` is
   part `i`'s with each input it names placed at `i`
   (`(fun m => ⟨i, m⟩) <$> view`). The docstring says, as `TeaV.par`'s does,
   that leaving the renaming out is a type error.
2. `click_at`: **a click in the view of part `i` steps part `i` as it would
   alone, and leaves every other part where it was.** One theorem, or two
   (`click_at`, `click_other`) if that reads more simply. Its one premise is
   `Clicker.natural`, as `click_first`'s.

`lake build` passes, no `sorry`, and the file's `#print axioms` lines report the
new theorems too.

**Scope (only these files):** `Checks/ViewInputs.lean`; this file's sections
below.

## Steps

- [x] `TeaV.row` and its `TeaV.upd`
- [x] `click_at`, `click_other`
- [x] `lake build`, `#print axioms`

## Decisions

- Two theorems, `click_at` and `click_other`: each says one thing.
- Parts' views are a family `V : Fin n -> Type -> Type` with
  `[forall i, Functor (V i)]`, as the messages are a family. The row's view
  needs no `Functor` instance.
- `TeaV.upd` is a local copy of `Tea.upd`: `Checks` imports nothing.

## Open Questions

None.

## Final report

- `lake build` passes (Lean 4.36.0, 2026-12-08), no `sorry`.
- `#print axioms`: `click_at` and `click_other` depend on `propext` only
  (`click_first` on none).
- Where: `Checks/ViewInputs.lean`, beneath `click_first`. `claims.md` does not
  mention this file; no claim touched.
