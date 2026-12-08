---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `git rm` the library, `Tea.lean`, `TeaTrace.lean`, `tea.jsonschema.yaml`,
      `docs/tea.md`
- [x] `lakefile.toml`: `Mealy` library and `MealyTest` as test driver
- [x] `MealyTest.lean`, `Mealy.lean`: nothing names the removed code
- [x] docs: `CLAUDE.md`, `claims.md`, `docs/laws.md`, `docs/principles.md`,
      `docs/project-factorization.md`
- [x] `lake build`, `lake test`, the four scratch checks

## Decisions

- `tea.jsonschema.yaml`: nothing else in the repository names it (grep over the
  whole tree), so it is removed.
- Test driver: `testDriver = "MealyTest"`, the library itself. Each law is an
  `#eval` that throws on disagreement, so building the library is the test.
- `docs/decisions.md` needed no edit: D-012 lists `Mealy` and `MealyTest` only,
  and D-019 already states the consequence for `lake test`.
- `CLAUDE.md` working rules 10 and 13 name `Tea/` as the library to come; left.

## Open Questions

None.

## Final report

- Removal commit `9dbc131` (the files and `lakefile.toml`); the docs are a
  second commit. The last commit holding the old library is `6751a4c`, cited in
  `claims.md` TEA_PROGRAM.
- Lean 4.36.0, 2026-12-08: `lake build` passes (32 jobs, example trace printed);
  `lake test` passes (exit 0, all 19 laws agree on 200 cases x 4 inputs).
- A failing law: with `seq_id`'s right side changed in `MealyTest.lean` to
  `m ⟫ delay b v` (reverted, no diff left), `lake test` exited 1 with
  `error: MealyTest.lean:116:0: seq_id failed on trial 0`, the input and both
  traces, then `error: build failed`.
- `lake env lean FILE` exits 0 for `docs/tea-run.RunCheck.lean`,
  `docs/tea-thinning.SkipCheck.lean`, `docs/tea-view-inputs.Check.lean` and
  `machine-parallel.RowCheck.lean`.
- `MealyTest.lean` and `Mealy.lean` needed no change. `docs/decisions.md` was
  not edited.
