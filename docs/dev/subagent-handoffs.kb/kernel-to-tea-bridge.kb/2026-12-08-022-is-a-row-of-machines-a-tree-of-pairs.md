---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/mealy-kernel/machine-parallel.md # yours: the owner's words, and your plan
  - docs/dev/claims.kb/generalized-mvc.md # PAIR_AND_PARALLEL, PLACES_AS_INDEXES, VIEWS_PLACED
  - python/tea/par.py # as it stands since 483190f: views in their places
  - spec/README.md # "Composition"; "What the formalization is owed", 5 and 6
---

# Is a row of machines a tree of pairs?

**Parent:** [the bridge plan][plan]

## Problem Statement

For the kernel session. The owner's words to you on 2026-12-08 are filed as the
ledger's PAIR_AND_PARALLEL and PLACES_AS_INDEXES, and the Python's session has
the rename. This unit is step 2 of your own plan, in scratch Lean outside the
build, as `tea-run.RunCheck.lean` was. Build nothing in the library.

1. Define `MachineParallel` of n parts on the kernel's record, and prove the law
   of your plan: a row is equivalent to a tree of pairs over the same parts in
   order. State it in the spec's words, for a Python reader, with what is
   inherited from `par_congr` and what is new.
2. The owner's third sentence is tentative: "places become indexes, i think. it
   might simplify to make MachinePair match that in that aspect?" Give it its
   evidence. State the law twice: with the pair's places as they are (`First`,
   `Second`) and a renaming between a tree's places and a row's; and with the
   pair's places as indexes, so that a pair is the row of two. Say what each
   statement costs a reader, and which is simpler.
3. Say what a row's view and subscriptions must be for the pair's laws to carry:
   the congruence, "what follows a part's output is given in its place"
   (VIEWS_PLACED), the run of a row as its parts' runs side by side, and
   thinning. For each, one sentence: inherited through the tree, or owed.

The Python's session probes at the same time what the type checker can still say
of a row's messages, and what the wire becomes (your plan's step 3). Neither of
you reads the other's answer until both are committed: do not open a handoff
file of the Python plan numbered above 060, or its scratch.

**Checks:** each answer names the Lean definition or theorem it rests on, by
file and name; the scratch file passes `lake env lean`, and the note says with
which axioms. `lake build` is untouched.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/` (your
`machine-parallel.md`, or one under `docs/`), with its scratch Lean beside it;
this file's sections below.

## Steps

- [x] The row defined and three theorems stated in scratch Lean, by the kernel
      session; proved by its sub-agent
      (`docs/dev/mealy-kernel/subagents.kb/2026-12-08-008-row-of-machines-proved.md`)
      and rerun.
- [x] The note written, blind: nothing of the Python plan above 060 was opened.

## Decisions

- The law is stated one part at a time (`row_succ`: a row is the pair of its
  first part and the row of the rest), with `row_one` to end it. A tree is that
  applied down the row.
- The second statement, with the pair's places as indexes, is given in words and
  a table, and is not a separate theorem: it is `row_succ` at two parts with
  `row_one`, composed by hand.

## Open Questions

1. For the owner, PLACES_AS_INDEXES: recommended yes. With indexes the law a
   reader meets is one rule for any tree, flattening, and the pair needs no
   definition of its own. A renaming remains either way.
2. Whether to prove flattening and the other tree shapes in Lean, or leave them
   by hand from `row_succ` and the kernel's `par_assoc`. Recommended: prove
   flattening when the row is ported, not before.

## Final report

The answer is `docs/dev/mealy-kernel/machine-parallel.md`; its Lean is
`machine-parallel.RowCheck.lean` beside it (Lean 4.36.0, `lake env lean`, no
error; `row_succ`, `row_one` and `row_congr` each on `propext` and `Quot.sound`
alone). `lake build` is untouched.

1. `row` is a flat row of n parts placed by index. `row_succ`: it is equivalent
   to the pair of its first part and the row of the rest, behind a pure renaming
   of places before and after. Inherited: the congruence (`row_congr`, from
   `tea_par_congr` by induction). New: only the renaming. Not proved: trees that
   lean another way.
2. Stated twice, with a table each. As the places are: two vocabularies and a
   law for trees of pairs only. As indexes: one vocabulary and one rule for any
   tree. Indexes are simpler; neither removes the renaming.
3. The congruence is inherited through the tree. The placing rule is not a
   matter of the tree, and its premise is owed as before. The run of a row as
   its parts' runs is owed, and needs a lemma nobody has: a run commutes with a
   renaming of places. Thinning's status is unchanged.

[plan]: ../kernel-to-tea-bridge.md
