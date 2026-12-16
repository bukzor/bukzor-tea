# A mutation pass on `packages/record`

Restated from `process-trust.kb/2026-12-15-026-a-mutation-pass-per-package.md`
(measure2 is two directories up, `../..`; run commands from there).

## Why

A deliverable, once marked delivered, changes only with a failing case
first. That is worth what its tests notice. Find where the record's tests
would not notice a bug, and close each hole with a test.

## Your package

`packages/record/src/record/` (the tree of questions and answers, its
schemas, lint, derive, and the read-only commands). Its tests are
`packages/record/tests/`. Notes from an earlier pass that was interrupted
may be in `process-trust.kb/mutation-record.md`; use them if they help.

## Do

1. Read the sources. In `report.md`, before mutating anything, list the
   behaviours a claim rests on: what lint refuses, how state is derived
   (`derive.py`), what the schemas forbid, what is read from `HEAD` and
   never from the working tree.
2. Make at least 50 mutants, one at a time, editing the source in place,
   spread over the files by size and weighted to step 1: a condition
   flipped, a guard removed, a bound off by one, a name dropped from a
   set, a comparison weakened, an early return, an error swallowed. For
   each: make it, run
   `uv run pytest packages/record -q -x -p no:cacheprovider` (about 10 s),
   note killed or survived and by which test, then undo it exactly
   (`git checkout -- FILE`).
3. Each survivor: if no behaviour differs, set it aside with one line of
   why. Otherwise it is a hole: add a test that kills it, testing the
   behaviour and not the line, under `packages/record/tests/` (a new file
   is fine). Rerun until it dies.
4. Before you stop: `git status --short packages/record/src` shows
   nothing; `uv run pytest packages/record -q -p no:cacheprovider` passes.

## Kept

This directory, and what you add under `packages/record/tests/`. Any
change elsewhere, a source file left mutated included, refuses all of it.
Run only the record's tests: some other packages' tests cannot run here.

## Report

`report.md`: the behaviours of step 1; mutants made, killed at once,
survived, equivalent, killed after new tests; the survivors that touched
a claim, one line each; the tests added; anything in the source you now
think is wrong (say it; do not fix it).
