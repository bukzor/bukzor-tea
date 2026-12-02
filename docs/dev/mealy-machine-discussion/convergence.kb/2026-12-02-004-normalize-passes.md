---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - convergence.kb/2026-12-02-003-laws.md
required-reading:
  - convergence.kb/CLAUDE.md
  - CLAUDE.md
  - MealyKernel.lean
  - docs/laws.md
---

# Normal form and passes: sections 7 and 8

**Parent:** <../convergence.md>

## Problem Statement

Port from the branch into sections 7 and 8 (`normalize`, `Pass`, the passes) of
`MealyKernel.lean`, by the method in this directory's `CLAUDE.md` ("How every
unit here ports"). Branch sources: `Mealy/Normalize.lean`, `Mealy/Opt.lean`.

Done when sections 7 and 8 hold no `sorry` that the branch has closed. Add an
`#eval` or `example` showing `normalize` of `Machine.twoOnes` gives the same
trace as `twoOnes` on the running input.

**Scope (only these files):** `MealyKernel.lean`, `docs/laws.md`, this file.

## Steps

- [x] Section 7: `stepFn`, `stepFn_eval`, `normalize_correct`, plus the
      `twoOnes` normal-form example
- [x] Section 8: `Pass.andThen.sound`, `fuseArr` (with `seqFuse`, `parFuse`,
      `fuse`, and their equivalence lemmas)
- [x] `docs/laws.md` statuses; final report; commit

## Decisions

- Not ported: the branch's `Pass.checked` and `CostModel`. Both are design
  beyond this file's skeleton, and `checked` would rest on `decEq_correct`,
  which is still `sorry` in section 5.
- `stepFn_eval` is proved by `simp [stepFn, Fn.eval_ofFun]` rather than the
  branch's term `Fn.eval_ofFun _ _`, because this file states `eval_ofFun` as a
  function equality, not pointwise.
- The fuse lemmas went into a new section H, "Pass soundness", of
  `docs/laws.md`, since that doc catalogs every theorem in the file.

## Open Questions

- Should `Pass.checked` and a parameterized `CostModel` (the section 8 cost
  docstring already calls for one) join the skeleton? That is the coordinator's
  call.

## Final report

- Check: `lean MealyKernel.lean` exits 0 on Lean 4.36.0 and prints
  `"0 0 1 0 0 1 1"` twice: once for `twoOnes`, once for `twoOnes.normalize`. An
  `example` checks by `decide` that the two traces are equal.
- `grep -c sorry MealyKernel.lean`: 11 before, 6 after.
- Closed: `stepFn`, `stepFn_eval`, `normalize_correct`, `Pass.andThen.sound`,
  `fuseArr`.
- Left `sorry`, because the branch has no implementation: `dropDeadReg`,
  `minimize`. Outside this unit: `decEq_correct` (section 5) and the section 10
  exporters, which are in a comment.
- Results: `MealyKernel.lean` sections 7 and 8; `docs/laws.md` sections G and H.
