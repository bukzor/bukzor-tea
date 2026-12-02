---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - improvements.kb/2026-12-02-001-runnable-sketch.md
  - improvements.kb/2026-12-02-002-reference-docs-audit.md
required-reading:
  - improvements.kb/CLAUDE.md
  - CLAUDE.md
  - MealyKernel.lean
---

# Rename `M` to `Machine`

**Parent:** <../improvements.md> (wave 2)

## Problem Statement

The kernel's central type is named `M`. Rename it to `Machine` in the Lean
sketches and in every doc, so the name says what it is. This is a pure rename:
no statement, definition, or sentence changes meaning.

- Lean: the inductive type `M`, the namespace `M` (`M.mealy`, `M.run`, `M.arr`,
  ...), and names built on it (`genM`, `SomeM`): choose `genMachine`,
  `SomeMachine`. The namespace `MealyKernel` and the file names stay. Lines that
  grow past 100 columns get re-wrapped.
- Docs: every `M` that means the type, in `CLAUDE.md` and `docs/*.md`, including
  `M.mealy`-style references and the sentences in `CLAUDE.md` and `docs/laws.md`
  that say the wip branch uses "other names (`Machine` for `M`)": after the
  rename the branch differs only in namespace and layout, so say that, or drop
  the parenthetical. `docs/user-prompts.md` is the user's own words: do not edit
  it.
- Variables named `m`, and `M` inside words, are not the type.

Check: `lean MealyKernel.lean` exits 0 and prints the same `#eval` output as
before the rename (capture it first);
`grep -nw 'M' MealyKernel.lean MealyKernelTest.lean CLAUDE.md docs/*.md` shows
only `docs/user-prompts.md` hits or none; prettier passes.

**Scope (only these files):** `MealyKernel.lean`, `MealyKernelTest.lean`,
`CLAUDE.md`, `docs/background.md`, `docs/decisions.md`, `docs/laws.md`,
`docs/project-factorization.md`, `docs/tooling.md`, this file.

## Steps

- [x] Capture baseline: `lean MealyKernel.lean` exit 0, prints `"0 0 1 0 0 1 1"`
- [x] Lean: `M` to `Machine` in `MealyKernel.lean` and `MealyKernelTest.lean`
      (`genM` to `genMachine`, `SomeM` to `SomeMachine`); lines re-wrapped
- [x] Docs: `CLAUDE.md`, `docs/background.md`, `docs/decisions.md`,
      `docs/laws.md`, `docs/project-factorization.md`; prettier run
- [x] Recheck: `lean` exit 0, same output; no bare `M` left in scope
- [x] Commit

## Decisions

- The Lean rename ran as one `sed` over `MealyKernel.lean`, not Edit calls. It
  is a mechanical rename; `lean` and the grep check verify it. The re-wraps, the
  constructor alignment, and the test file went through Edit.
- The two wip-branch sentences (`CLAUDE.md`, `docs/laws.md`) now say "a
  different namespace and file layout". Checked: the branch has
  `inductive Machine` under `namespace Mealy.Machine` in `Mealy/`.
- `docs/user-prompts.md` untouched. The remaining bare `M` in
  `docs/background.md` is the author initial "M. Musuvathi", not the type.

## Open Questions

- `MealyKernelTest.lean` is not checked: it needs Plausible and a Lake project.
  Its rename is by hand; `grep` finds no `M` or `genM` or `SomeM` left.

## Final report

- `lean MealyKernel.lean` on Lean 4.36.0: exit 0, only `sorry` warnings, prints
  `"0 0 1 0 0 1 1"`, same as before the rename
  (`trash/rename-machine-before.out`, `trash/rename-machine-after.out`).
- `grep -nw M` over scope: only `docs/background.md` author initial remains. No
  line over 100 columns in either `.lean` file.
- prettier 3.9.6 ran on the five edited `.md` files.
- Results: `MealyKernel.lean`, `MealyKernelTest.lean`, `CLAUDE.md`,
  `docs/background.md`, `docs/decisions.md`, `docs/laws.md`,
  `docs/project-factorization.md`. No deviations from the brief beyond the `sed`
  noted in Decisions.
