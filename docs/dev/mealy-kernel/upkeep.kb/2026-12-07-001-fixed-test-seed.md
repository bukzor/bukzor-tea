---
status: open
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

## Decisions

## Open Questions

## Final report
