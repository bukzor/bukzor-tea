---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
