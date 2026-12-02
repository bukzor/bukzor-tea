---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - improvements.kb/CLAUDE.md
  - CLAUDE.md
  - docs/decisions.md
  - docs/tooling.md
  - docs/project-factorization.md
  - docs/background.md
  - /home/bukzor/.claude/must-read.kb/before/editing-documentation.md
---

# Reference docs: audit against D-014 and the goal ruling

**Parent:** <../improvements.md> (wave 1)

## Problem Statement

`docs/tooling.md`, `docs/project-factorization.md` and `docs/background.md` were
written while the kernel was built on `bit` and `nand` and aimed at circuits.
Since then the user ruled that hardware is the extreme case, not the goal
(`CLAUDE.md`, the `[!@bukzor]` note), and D-014 replaced bits with sums. The
three docs received only spot fixes. The goal: each of the three agrees with
`docs/decisions.md` and the ruling, and reads as reference, not as a chat reply.
The reader is the user, reviewing the diff: prefer deleting to rewriting, and do
not restructure.

Known defects, to fix:

- `project-factorization.md` is a saved chat turn: "I shortened the name", "I
  would adopt it", "your toolchain". State the content impersonally.
- Its `lakefile.toml` declares a `MealyExport` library that has no files in the
  layout's first stage, and D-013 defers all exporters.
- Its layout comments name things D-014 removed or renamed (check each against
  `MealyKernel.lean`, which is the source of truth for names).
- `tooling.md` has a "Pipeline position" section (or similarly named) that
  speculates about a tool chain nobody decided on. Cut it down to what
  `decisions.md` D-001 and D-013 support, or delete it.
- `tooling.md` ranks tools by usefulness for gate-level circuits. Where a
  ranking or "trigger" assumes the target is hardware, restate it for the
  general goal, or mark the hardware assumption in the entry.

Then find the rest: read each doc against `decisions.md` and `MealyKernel.lean`
and fix what contradicts them. Hardware content that is plainly labelled as the
hardware case may stay; `background.md` is textbook material and mostly should.

Do not touch `decisions.md`. If you find it wrong, or find that a fix needs a
decision nobody made, write it in Open Questions and leave the text.

A sibling agent is editing `MealyKernel.lean`, `CLAUDE.md`, `docs/laws.md`, and
the "Running example" section of `docs/background.md` right now. Read them; do
not edit them. A later unit renames `M` to `Machine` everywhere, so leave that
name as it is.

**Scope (only these files):** `docs/tooling.md`,
`docs/project-factorization.md`, `docs/background.md` (except its "Running
example" section), this file.

## Steps

## Decisions

## Open Questions

## Final report
