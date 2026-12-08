---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - docs/decisions.md # D-019, the decision this unit carries out
  - lakefile.toml
  - claims.md # its header's rules, and TEA_PROGRAM
---

# Remove the `Tea` library of the 2026-12-04 design

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

Carry out `docs/decisions.md`, D-019. Everything here is in
`docs/dev/mealy-kernel/`.

1. `git rm`: `Tea/`, `Tea.lean`, `TeaTrace.lean`, `tea.jsonschema.yaml` if
   nothing else uses it (say what did), and `docs/tea.md`. Leave `tea.md` and
   `tea.kb/`: they are the closed plan's record, and the owner removes them.
2. `lakefile.toml`: no `Tea` library and no `TeaTrace`. `lake test` must still
   run every law test of `MealyTest.lean` and fail when one disagrees: give it
   the smallest test driver that does that, and say in the Final report how a
   failing law shows (try one: break a law's statement in a scratch copy, or
   show the code path).
3. `MealyTest.lean`, `Mealy.lean` and anything else in the build: remove what
   names the removed code.
4. Docs. State the current truth, with no trace of what was there:
   - `CLAUDE.md`: "Current state" (the `Tea` entry goes; `MealyTest.lean`'s
     status and the `lake test` command say what now runs and when it was run),
     "Where to look" (`docs/tea.md` goes; add `tea-port.md`: the plan by which
     `Tea/` is written anew).
   - `claims.md`: TEA_PROGRAM keeps its label and is rewritten, short: the
     library of that design was removed on 2026-12-08 (D-019), the commit that
     holds it last, and that a new `Tea/` follows `/docs/dev/formalization.md`
     by `tea-port.md`. Any other claim that cites `Tea/` or the trace check
     (KERNEL_TESTED among them): correct it the same way.
   - `docs/project-factorization.md`, `docs/laws.md`, `docs/decisions.md` (D-012
     if it lists the libraries), `docs/principles.md` ("Nothing kept without a
     use": its question is answered by D-019): what names the removed code.
   - Do not touch `docs/tea-*.md`, `machine-parallel.md`, or the scratch `.lean`
     files beside them: they import `Mealy` alone. Check that each of the four
     still passes `lake env lean FILE`.
5. `lake build` and `lake test` pass. Report both runs.

One commit for the removal and what must change with it to keep the build
passing; the docs may be a second.

**Scope (only these files):** those named above, in `docs/dev/mealy-kernel/`;
this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report
