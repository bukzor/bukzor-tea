---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Move section 9 and `import Plausible` to `MealyKernelTest.lean`
- [x] Define the three `Ty.denote` instances
- [x] Add the detector, its `#eval`, and a pinning `example`
- [x] `lean MealyKernel.lean` exits 0
- [x] Update `CLAUDE.md` and the `docs/laws.md` header
- [x] Commit

## Decisions

- The example (`M.twoOnes`, helper `M.bits`) is a `###` subsection at the end of
  section 4, since `#eval` needs `run`; section numbers are unchanged.
- The step is `Fn.ofFun` over projections: it reads as the doc's prose ("output
  is input AND state, next state is input"); a hand-built `Fn` term would not.
- `Repr` goes through a new `Ty.render` (bits print `0`/`1`), and `Inhabited`
  through a new `Ty.default`. For a concrete code such as `Ty.bit`, instance
  search finds `Sum`'s own `Repr` first, so the `#eval` calls `Ty.render`
  explicitly to print the doc's format.
- `decide` succeeds; neither `rfl` nor `native_decide` was needed.

## Open Questions

- `CLAUDE.md` "Next steps" (step 2, "so that `run` executes") and "Commands" are
  now partly stale; they were outside this brief's scope.
- The `Repr t.denote` instance only fires for a generic `t`; whether to keep it
  or rely on `Ty.render` alone is the user's call.

## Final report

- `lean MealyKernel.lean` on Lean 4.36.0: exit 0, only `sorry` warnings, prints
  `"0 0 1 0 0 1 1"`. A mutated expected output (last bit `0`) makes `decide`
  report the proposition false, so the `example` pins the trace.
- `docs/background.md` trace is correct (hand-checked and by `decide`); not
  edited.
- `MealyKernelTest.lean` was not checked (needs Lake), as its header says.
- Results: `MealyKernel.lean`, `MealyKernelTest.lean`, `CLAUDE.md` (Current
  state, Where to look; Known issues removed, none remaining held),
  `docs/laws.md` header. No deviations from the brief.
