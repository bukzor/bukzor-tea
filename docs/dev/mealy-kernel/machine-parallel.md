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

The singular is `Machine`, so the names are `MachinePair` and `MachineParallel`.
The last ruling is tentative, in the owner's own words.

> [!DRAFT] what follows is agent-authored 2026-12-08, vetoable.

## What it asks of whom

- The Python's session: rename `Par` in `python/` and `spec/`. No trace names
  it. Its unit 060 edits `par.py` now, so the rename follows that unit.
- The kernel session, once the code has the names: its own notes
  (`docs/tea-*.md`), and the plan below.
- The coordinator: the ledger and the handoff files.

## Plan for `MachineParallel`

1. One class of place, an index: a value placed is `At(index, value)`, and
   `First` and `Second` go. `MachinePair(a, b)` is `MachineParallel(a, b)`.
   Every trace of a pair changes on the wire.
2. The law to prove, in Lean on the kernel's record: `MachineParallel` of
   `n + 1` parts is equivalent to `MachinePair` of the first part and
   `MachineParallel` of the rest, with a pure renaming of places before and
   after (index 0 to the first, index `i + 1` to index `i` within the second).
   By induction, any flat row equals any tree of pairs over the same parts in
   order, and the congruence of a row is inherited from `par_congr`.
3. A probe in Python first: what the type checker can still say. A pair's
   message type is exact today, `First[M1] | Second[M2]`. For N parts Python has
   no type for "index i with the i-th part's message", so a row's types are
   looser than a pair's unless each arity is written out. Not checked.
