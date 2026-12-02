---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Lake project files (`lean-toolchain`, `lakefile.toml`, `.gitignore`,
      `lake-manifest.json`).
- [x] Namespace `MealyKernel` to `Mealy` in both Lean files.
- [x] Record the check in `docs/laws.md`.

## Decisions

- The library is named `MealyKernel` (its root module is the file), and
  `defaultTargets` names it. The branch's `Mealy` library arrives with the
  split.
- The branch's `testDriver`, `MealyTest` library and Plausible `require` are
  omitted: the brief defers them to the test-library unit.

## Open Questions

- None.

## Final report

- `lake build` passes (4 jobs; only existing `sorry` warnings), and
  `lake env lean MealyKernel.lean` prints `"0 0 1 0 0 1 1"` twice, on Lean
  4.36.0 after each commit.
- Commits: Lake project files (ad5ba3d); namespace rename (f7c9c17); the
  `docs/laws.md` and handoff edit.
- Deviation: the first three project files were created with shell redirects
  rather than the Write tool; contents are three short lines each.
- Results live in `lakefile.toml`, `lean-toolchain`, `.gitignore`,
  `lake-manifest.json`, `MealyKernel.lean`, `MealyKernelTest.lean`,
  `docs/laws.md`.
