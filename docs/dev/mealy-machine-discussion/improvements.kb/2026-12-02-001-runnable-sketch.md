---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - improvements.kb/CLAUDE.md
  - CLAUDE.md
  - MealyKernel.lean
  - docs/background.md#running-example-detect-two-consecutive-ones
  - docs/laws.md
---

# `MealyKernel.lean`: make the sketch run

**Parent:** <../improvements.md> (wave 1)

## Problem Statement

The sketch type-checks only after hand-stripping `import Plausible` (line 13)
and section 9, and no machine in it can be evaluated, because the `DecidableEq`,
`Repr` and `Inhabited` instances for `Ty.denote` (lines 51-53) are `sorry`. A
reader therefore cannot see one machine take one step. The goal:
`lean MealyKernel.lean` exits 0 on a bare toolchain and prints the trace of the
running example. The reader is the user, reviewing the diff; keep it small.

Do:

1. Move section 9 (property testing) and the `import Plausible` line into a new
   sibling file `MealyKernelTest.lean` that imports `MealyKernel` and
   `Plausible`. It stays an unchecked sketch (it cannot be checked without
   Lake); say so in its header comment. Leave a one-line pointer where section 9
   was. Keep the section numbering of the rest stable.
2. Give the three `Ty.denote` instances real definitions, by recursion on the
   code. Known Lean friction from earlier work here: pattern-matching a pair
   whose type is a `stateTy`/`denote` application fails, so use projections;
   `show` and root `decEq` clash with names in this file.
3. Add the detector from `docs/background.md` as a term (a short section, or
   under the derived forms), built with `M.mealy` and `Fn.ofFun` or directly
   from the `Fn` basis, whichever reads better. Add `#eval` of its `run` on the
   doc's input and an `example ... := by decide` (or `rfl`/`native_decide` only
   if `decide` fails; say which) pinning the doc's output `0 0 1 0 0 1 1`. If
   the doc's trace is wrong, fix the doc, not the test.
4. Fill any other _definition_ that the example's evaluation depends on. Leave
   every theorem `sorry`, and leave `decEq`, `stepFn`, the passes, and the
   exporters alone.
5. Update the homes of the facts you changed: `CLAUDE.md` sections "Current
   state" and "Known issues in the skeleton" (delete issues that no longer hold;
   delete the heading if none remain) and "Where to look"; the header paragraph
   of `docs/laws.md` that describes how the file was checked. A law's status
   does not change: nothing is tested or proved by this unit.

Leave the wip branch alone; do not copy proofs from it. You may read
`git show wip/mealy-lake-project:docs/dev/mealy-machine-discussion/Mealy/Ty.lean`
for how the instances were written there.

**Scope (only these files):** `MealyKernel.lean`, `MealyKernelTest.lean` (new),
`CLAUDE.md` (the three sections named above), `docs/laws.md` (header paragraphs
only), `docs/background.md` (the running-example section only, and only if its
trace is wrong), this file.

## Steps

## Decisions

## Open Questions

## Final report
