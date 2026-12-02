---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
