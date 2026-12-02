---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - convergence.kb/2026-12-02-004-normalize-passes.md
required-reading:
  - convergence.kb/CLAUDE.md
  - CLAUDE.md
  - docs/project-factorization.md
---

# Lake project around the single file

**Parent:** <../convergence.md>

## Problem Statement

Put a Lake project around `MealyKernel.lean` without moving any code out of it,
in separate commits:

1. `lean-toolchain` as on the branch, a `lakefile.toml` with one library whose
   only module is `MealyKernel`, and a `.gitignore` for `.lake/`. No dependency
   yet: Plausible arrives with the test library, a later unit.
2. Rename the namespace `MealyKernel` to `Mealy`, as on the branch.

`MealyKernelTest.lean` stays outside the build; fix only its namespace
references.

**Check:** `lake build` passes, and `lake env lean MealyKernel.lean` still
prints `"0 0 1 0 0 1 1"` twice. Record both in `docs/laws.md` where it names the
command that checks the laws.

**Scope (only these files):** `lean-toolchain`, `lakefile.toml`, `.gitignore`,
`lake-manifest.json`, `MealyKernel.lean`, `MealyKernelTest.lean`,
`docs/laws.md`, this file.

## Steps

## Decisions

## Open Questions

## Final report
