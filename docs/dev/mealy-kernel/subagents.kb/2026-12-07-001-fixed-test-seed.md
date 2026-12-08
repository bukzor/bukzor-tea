---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - upkeep.kb/CLAUDE.md
  - MealyTest.lean # `checkLaw`
---

# Fix the random seed of the law tests

**Parent:** [upkeep](../upkeep.md)

## Problem Statement

A law that fails `lake test` should fail the same way on rerun. `checkLaw` in
`MealyTest.lean` draws its cases from Lean's global random generator, which was
seeded from the clock.

The code change is already in the working tree, uncommitted: `checkLaw` takes
`seed : Nat := 0` and calls `IO.setRandSeed seed` first. `lake build MealyTest`
passed with it, all 19 laws agreeing. What is not yet shown is that the seed
governs what Plausible's `Gen.run` draws. Finish the unit:

1. Show it. In a scratch file under the repo-root `trash/`, run with
   `lake env lean FILE` from this directory, seed, draw a large random `Nat`
   with `Gen.run`, seed again with the same number, draw again, and print both;
   also draw twice unseeded. The seeded pair must be equal across two runs of
   the file. If it is not, `Gen.run` reads another generator: find which in
   `.lake/packages/plausible/`, make `checkLaw` deterministic by it, and say
   what you did in Decisions.
2. Run `lake build MealyTest` after touching `MealyTest.lean`: 19 laws agree.
3. Update what the docs say of the seed, each to the current truth, with the
   date and toolchain of your run: `CLAUDE.md` ("Current state", the
   `MealyTest.lean` entry; and delete item 3 of "Next steps", renumbering the
   rest), `claims.md` (KERNEL_TESTED).
4. Commit `MealyTest.lean` and the two docs as one commit.

**Checks:** `lake build` passes; the seeded draws repeat;
`grep -n -i seed CLAUDE.md claims.md` shows no statement that the seed is not
fixed.

**Scope (only these files):** `MealyTest.lean`, `CLAUDE.md`, `claims.md`, this
file's sections below. For this unit `CLAUDE.md` is in scope, for the two edits
named.

## Steps

- [x] 1. Show the seed governs `Gen.run`: scratch probes in
      `trash/seed-probe/probe.lean` and `trash/seed-probe/fresh.lean`.
- [x] 2. `lake build MealyTest`: 19 laws agree.
- [x] 3. Docs: `CLAUDE.md` (Current state date, `MealyTest.lean` entry, Next
      steps item deleted and renumbered), `claims.md` (KERNEL_TESTED).
- [x] 4. Committed `MealyTest.lean`, `CLAUDE.md`, `claims.md` as one commit,
      subject "checkLaw seeds the generator, so a failing law reproduces; the
      docs say so".

## Decisions

- No change to `checkLaw` beyond the working-tree change. `Gen.run` calls
  Plausible's `runRand`, which reads and writes Lean's global `IO.stdGenRef`
  (`.lake/packages/plausible/Plausible/Random.lean`, `runRand`).
  `IO.setRandSeed` sets that same ref, so no other generator needed binding.
- Premise confirmed: `IO.stdGenRef` is `initialize`d from `IO.getRandomBytes`
  (`~/.elan/toolchains/leanprover--lean4---v4.36.0/src/lean/Init/Data/Random.lean`
  line 124). Fresh-process unseeded draws differ across runs.
- Plausible's `runRand` docstring says `stdGenRef` "will therefore be
  deterministic". That is stale for Lean 4.36.0, which seeds it from entropy.
  Not edited: it is upstream's text.
- `CLAUDE.md` "Current state" header date set to 2026-12-07, since that section
  was edited. Its `lake test` "fails since 2026-12-06" line was left: still
  true.

## Open Questions

- None blocking. The upstream docstring above may merit an upstream report
  (`upstream-reporting`); the coordinator decides.

## Final report

- Probe, seeded: two runs of the file gave `577583491360 270447190182` both
  times, and the reseeded pair equals the first pair. Unseeded fresh-process
  draws `763823089200 883255225207` and `548899445443 530327788948` differ. (An
  earlier unseeded draw was taken after seeding, so it was discarded.)
- `lake build`: passes. `lake build MealyTest`: 19 laws agree, Lean 4.36.0,
  2026-12-07.
- `lake test`, 2026-12-07, Lean 4.36.0: 19 laws agree, then the trace check
  fails on 8 missing `/spec/*/traces/` files (exit 1), as `CLAUDE.md` states.
- `prettier --prose-wrap always --check CLAUDE.md claims.md` passes.
  `grep -n -i seed CLAUDE.md claims.md` shows no "not fixed" statement.
- Commit `81692f9` (subject as in Steps 4). Not pushed.
