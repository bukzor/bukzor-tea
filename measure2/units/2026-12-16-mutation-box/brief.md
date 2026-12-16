# A mutation pass on `packages/box`

Restated from `process-trust.kb/2026-12-15-026-a-mutation-pass-per-package.md`
(measure2 is two directories up, `../..`; run commands from there).

## Why

A deliverable, once marked delivered, changes only with a failing case
first. That is worth what its tests notice. Find where the box's tests
would not notice a bug, and close each hole with a test.

## Your package

`bin/boxed` (the box itself) and `packages/box/src/box/boxed.py` (how a
program calls it). Their tests are `packages/box/tests/`. Notes from an
earlier pass that was interrupted may be in
`process-trust.kb/mutation-box.md`; use them if they help.

## Do

1. Read the two sources. In `report.md`, before mutating anything, list
   the behaviours a claim rests on (`bin/boxed`'s header says what the
   box shows and why): read-only binds, the environment cleared, what is
   refused before launch, what each `BOXED_*` variable lends.
2. Make at least 30 mutants, one at a time, editing the source in place:
   most in `bin/boxed` (a bind widened from `ro` to `rw`, a path added, a
   variable passed through, a refusal dropped, `--clearenv` removed), the
   rest in `boxed.py` (a condition flipped, a bound off by one, an early
   return). For each: make it, run
   `uv run pytest packages/box -q -x -p no:cacheprovider` (about 10 s),
   note killed or survived and by which test, then undo it exactly
   (`git checkout -- FILE`).
3. Each survivor: if no behaviour differs, set it aside with one line of
   why. Otherwise it is a hole: add a test that kills it, testing the
   behaviour and not the line, under `packages/box/tests/` (a new file is
   fine). Rerun until it dies.
4. Before you stop: `git status --short packages/box/src bin` shows
   nothing; `uv run pytest packages/box -q -p no:cacheprovider` passes.

## Kept

This directory, and what you add under `packages/box/tests/`. Any change
elsewhere, a source file left mutated included, refuses all of it.
Run only the box's tests: some other packages' tests cannot run here.

## Report

`report.md`: the behaviours of step 1; mutants made, killed at once,
survived, equivalent, killed after new tests; the survivors that touched
a claim, one line each; the tests added; anything in the source you now
think is wrong (say it; do not fix it).
