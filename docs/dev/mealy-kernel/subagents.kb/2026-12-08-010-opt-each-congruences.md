---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - /docs/dev/formalization.md # the account the library states; read the claims the brief names
  - Mealy/Machine.lean # `TraceEq`, `Bisim.sound`, `TraceEq.of_map`, `bisim_iff_traceEq`
  - Mealy/Each.lean # yours
  - docs/tea-thinning.SkipCheck.lean # `run_filter`, proved there: move the proof in
  - docs/laws.md # where a law's status is recorded
---

# Prove the laws of `opt` and `each`

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Mealy/Each.lean` states four theorems with `sorry`: `opt_congr`, `each_congr`,
`run_each` and `run_filter`. Prove them. `run_filter` is proved in the scratch
file named above, under other names for its arguments.

Then add the four to `docs/laws.md`, in its form, as proved, with the date and
toolchain. They are laws of the record, not of `Term`, so `MealyTest.lean` has
no generator for them: say so there, and do not add a test.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change a definition or a theorem's statement. If one is false or cannot
  be proved as stated, stop and say so in Open Questions, with the
  counterexample or the obstacle: that is the finding worth most.
- Helper lemmas may be added in the file. Each one's statement reads as a true
  sentence about the thing (`CLAUDE.md`, working rules 10 and 11): prefer more,
  simpler lemmas to one dense proof.
- Check with `lake build`. End with no `sorry` in the file, and report the
  output of `#print axioms` for each theorem named (run it in a scratch file
  under the repo-root `trash/`, not in the library).
- Other units are proving other files of `Tea/` at the same time: touch no file
  but yours.

**Scope (only these files):** `Mealy/Each.lean`, `docs/laws.md`; this file's
sections below.

## Steps

## Decisions

## Open Questions

## Final report
