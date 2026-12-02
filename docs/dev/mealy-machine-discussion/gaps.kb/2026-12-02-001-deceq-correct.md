---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - gaps.kb/CLAUDE.md
  - CLAUDE.md
  - docs/laws.md
  - Mealy/Equiv.lean
  - Mealy/Semantics.lean
---

# Prove `decEq_correct`

**Parent:** <../gaps.md>

## Problem Statement

`Machine.decEq_correct` in `Mealy/Equiv.lean` is `sorry`:
`decEq m n = true ↔ m ≈ n`. `Pass.checked` in `Mealy/Opt.lean` rests on it.
Prove it.

`decEq` explores the reachable pairs of states of the two machines. The proof
needs that the exploration terminates having visited every reachable pair (the
state types are finite: `Ty.elems`, `Ty.elems_complete`), and that agreement on
every reachable pair is a bisimulation (`Bisim.sound`, `bisim_iff_traceEq` are
proved). If `decEq`'s definition makes the proof needlessly hard (fuel, an
awkward worklist), restate the definition first, in its own commit, keeping its
behaviour.

Work in small commits: soundness (`= true → ≈`) and completeness (`≈ → = true`)
are separate results and either alone is worth committing, as a named lemma,
with `decEq_correct` assembled last. Soundness is the half `Pass.checked` needs.

When done, update the note at `Pass.checked` and the statuses in `docs/laws.md`.

**Check:** `lake build` and `lake test` pass;
`#print axioms Mealy.Machine.decEq_correct` shows no `sorryAx`.

**Scope (only these files):** `Mealy/Equiv.lean`, `Mealy/Opt.lean` (the
`Pass.checked` note only), `docs/laws.md`, this file.

## Steps

- [x] Completeness: `decEq_complete` (`m ≈ n → decEq m n = true`)
- [x] Counting helpers: `Ty.elems_length`, a strict-growth lemma for the measure
      of `seen`
- [x] Soundness: `decEq_sound` (`decEq m n = true → m ≈ n`)
- [ ] Assemble `decEq_correct`; update the `Pass.checked` note and
      `docs/laws.md`

## Decisions

- `decEq` keeps its definition. Fuel exhaustion is unreachable (each round adds
  a new pair to `seen`), so the fuel costs one counting argument, which only
  soundness needs; any restatement would need the same argument.
- `Ty.elems_length` is declared in `Mealy/Equiv.lean` (as
  `_root_.Mealy.Ty.elems_length`), because `Mealy/Ty.lean` is outside this
  unit's scope. It belongs in `Mealy/Ty.lean`, beside `Ty.elems_complete`.
- The measure of `seen` is how many entries of the pair type's `elems` it
  contains (`countP`), not its length, so no proof that `seen` is free of
  duplicates is needed.

## Open Questions

## Final report
