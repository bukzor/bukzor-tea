# `MachinePair` and `MachineParallel`

The owner's words to the kernel session, 2026-12-08, on the Python's `Par`
(`/python/tea/par.py`). They reach beyond this directory, so they are quoted
here for the coordinator to file. Nothing is built.

> [!@bukzor] 2026-12-08: "let's rename it to RunPair (intent, the prefix maches
> the "run one" function) and plan a RunParallel that extends it to N arguments,
> with a proof comparing it to a tree of pairs"

> [!@bukzor] 2026-12-08: "what's the name of the singular form of Par? Machine?
> If so, the suggested names would be MachinePair, MachineParallel"

> [!@bukzor] 2026-12-08: "places become indexes, i think. it might simplify to
> make MachinePair match that in that aspect?"

> [!@bukzor] 2026-12-08, on what Python's types can say of a row: "we have no
> dependent types in python, so some looseness is a bit unavoidable. As long as
> we can assert such things at runtime, and the formal proofs are simple and
> rational then it's good enough."

The singular is `Machine`, so the names are `MachinePair` and `MachineParallel`.
The last ruling is tentative, in the owner's own words.

> [!DRAFT] what follows is agent-authored 2026-12-08, vetoable.

## What it asks of whom

- The Python's session: rename `Par` in `python/` and `spec/`. No trace names
  it. Its unit 060 edits `par.py` now, so the rename follows that unit.
- The kernel session, once the code has the names: its own notes
  (`docs/tea-*.md`), and the plan below.
- The coordinator: the ledger and the handoff files.

## Is a row of machines a tree of pairs?

An answer to
`/docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-08-022-is-a-row-of-machines-a-tree-of-pairs.md`.
Read: `/python/` and `/spec/` at `32573d3`, blind to the Python's session's
probe (nothing of its plan above 060 was opened). The Lean is
`machine-parallel.RowCheck.lean`, beside this file and outside the build. Its
three theorems, `row_succ`, `row_one` and `row_congr`, were proved by a
sub-agent (`subagents.kb/2026-12-08-008-row-of-machines-proved.md`) and rerun by
the kernel session: Lean 4.36.0, no error, axioms `propext` and `Quot.sound`
alone.

### 1. The row, and the law

`MachineParallel(p0, ..., pn)`, a row, in the spec's words:

- A value placed is `At(i, value)`: of or for the part at index `i`.
- Its state holds each part's state, at its index; `init()` is each part's.
- `update(states, At(i, m))` is part `i`'s `update` of its own state and `m`,
  each cause `At(i, c)`. No other part's state changes.
- It shows each part's view at its index: `(At(0, v0), ..., At(n, vn))`.
- It holds each of part 0's subscriptions `s` as `InPlace(0, s)`, then each of
  part 1's, and so on in the parts' order.

In Lean this is `row`. It is flat: one tuple of states and one index, not pairs
within pairs.

**The law (`row_succ`).** A row of a first part and `n` more is equivalent to
the pair of the first part and the row of the rest, once places are renamed:
index 0 is the pair's first place, and index `i + 1` is index `i` within the
pair's second. The renaming is a pure function on what goes in and one on what
comes out, so in the kernel's words the row is
`arr rename ⟫ pair(p0, row(rest)) ⟫ arr rename back`, the same shape
`tea-par.md` gives the pair itself. `row_one` closes the induction: a row of one
part is that part, with `At(0, x)` for `x`. Applied down the row, they give the
tree: a row of three is `pair(p0, pair(p1, p2))` with places renamed.

What is inherited and what is new:

- **Inherited: the congruence (`row_congr`).** If each part is replaced by an
  equivalent one, the row is equivalent. It follows from the pair's
  (`tea_par_congr`, which rests on `par_congr` and `seq_congr` in
  `Mealy/Machine.lean`) by induction on the row's length.
- **New: nothing but the renaming.** The law needs no premise about the parts,
  the host or the order of events.
- **Not proved here: trees of other shapes.** `pair(pair(p0, p1), p2)` equals
  the right-leaning tree by the kernel's `par_assoc` (`Mealy/MachineLaws.lean`),
  carried to tea machines by hand, not by Lean.

### 2. The law stated twice

**With the pair's places as they are.** Two vocabularies, and a table between
them. For three parts:

| In the row | In the tree `Pair(a, Pair(b, c))` |
| ---------- | --------------------------------- |
| `At(0, x)` | `First(x)`                        |
| `At(1, x)` | `Second(First(x))`                |
| `At(2, x)` | `Second(Second(x))`               |

This is what `row_succ` and `row_one` prove as written: Lean's pair places by a
sum (`First`, `Second`) and its row by an index.

**With the pair's places as indexes.** `MachinePair(a, b)` is
`MachineParallel(a, b)`, by definition, and there is one vocabulary:

| In the row | In the tree `Row(a, Row(b, c))` |
| ---------- | ------------------------------- |
| `At(0, x)` | `At(0, x)`                      |
| `At(1, x)` | `At(1, At(0, x))`               |
| `At(2, x)` | `At(1, At(1, x))`               |

The table is then one rule, and it covers every shape of tree at once:
**flattening**. A row that holds a row at index `k` is the row of all the parts,
where `At(k, At(i, x))` becomes `At(k + i, x)` and every later index moves up by
the inner row's length less one. Not proved in this form: it is `row_succ` at
two parts with `row_one`, composed by hand.

**What each costs a reader:**

- A renaming remains either way. A row's places and a tree's differ, whatever
  they are made of, so no choice of places makes the two equal outright.
- As they are: two kinds of place, a table that mixes them, a separate rule for
  the last part, and a law only for trees of pairs.
- As indexes: one kind of place, one rule, any tree. The pair needs no
  definition and no law of its own in the spec.

Indexes are simpler, for the reader and in the spec. The formalization keeps a
two-part form either way, internally: the kernel's `par` is of two, so the
bridge to it is still `par_is_par`.

### 3. What a row's view and subscriptions must be

A row's view is each part's view in its place, and nothing else of the parts.
Its subscriptions are each part's, placed, in the parts' order: the order
matters, as `≈` compares them as sequences. `row` is defined so. Then:

- **The congruence:** inherited through the tree (`row_congr`).
- **"What follows a part's output is given in its place":** not a matter of the
  tree. It is one rule on whoever performs or shows (`Placed.within`), and it
  reads `At(i, ...)` as it reads `First(...)`. Its premise, that an arena gives
  through `within`, is owed as before and no more.
- **The run of a row is its parts' runs side by side:** owed. The pair's own is
  tested and not proved, and carrying it through the tree needs one more lemma
  nobody has: that a run commutes with a renaming of places.
- **Thinning:** neither inherited nor newly owed. It is a statement about one
  placed subscription's machine, and `InPlace(i, s)` has the shape
  `InPlace(First, s)` has; its status stays as it is, tested and derived by
  hand.

### Recommendation

Make places indexes, and the pair the row of two. The law a reader meets is then
one sentence, flattening. What it costs is on the Python's side: every trace of
a pair changes on the wire, and what the checker can say of a row, which its
session is probing. The kernel session's bias is toward the form that states
simply in Lean, and here that is the same form.
