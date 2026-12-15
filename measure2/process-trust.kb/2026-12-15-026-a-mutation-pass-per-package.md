# Unit 026: a mutation pass per package

Protocol: `../driver-script.kb/CLAUDE.md`. One agent per package, each
told which is its own: `box`, `record`, `carry` or `drive` under
`packages/`. Work in the main tree, `measure2/`. Three other agents are
doing the same in the other packages at once: change only files under
your own package's `tests/` (add tests; never weaken one), and your own
report file; commit by explicit path; push. Never read under `measure/`
nor under repo-root `trash/process-trust/`.

## Why

A deliverable is marked delivered, and after that changes only with a
failing case first. That rule is worth what the tests' power to notice a
regression is worth. Measured on 2026-12-15 (`seeds-2.md`): the tests as
they stood noticed none of 13 planted defects. You are in charge of your
package's tests until they would.

## What to do

Load `Skill(mutation-testing)` and follow it, with these bounds:

1. Read your package's source and the claims it carries
   (`problem-solving-process.kb/design.kb/architecture.kb/the-cut-into-deliverables.md`
   names them; `process-trust.claims.md` states them). List, in your
   report file before you mutate anything, the behaviours a claim rests
   on: these are where a surviving mutant matters most.
2. Mutate in a clone of your own (`git clone` the repository to
   repo-root `trash/copies/unit-026-PACKAGE`), never in the main tree.
   At least 30 mutants for `box`, 50 each for `record` and `carry`, 80
   for `drive`, spread over every source file by size, and weighted to
   the behaviours of step 1: a condition flipped, a guard removed, a
   bound off by one, a name from a set dropped, a comparison weakened, an
   early return, an error swallowed, an argument order swapped. For
   `box`, mutants of `bin/boxed` itself (a bind widened from read-only
   to writable, a path added, a variable passed through) are the ones
   that matter; run them through the probe and the box tests.
   Run only your package's tests plus any other package's tests that
   import yours; note which killed each mutant.
3. For each survivor: an equivalent mutant (no behaviour differs) is
   set aside with one line of why. Any other is a hole: write the test
   that kills it, as a test of the behaviour and not of the line, in
   your package's `tests/` in the main tree. Rerun until every
   non-equivalent mutant dies.
4. `uv run pytest packages -q` in the main tree passes with no new
   expected failures before each commit.

No model calls; $0. Start no sub-agents. Keep any single command under
five minutes.

## Report

Your own file, `mutation-PACKAGE.md` in this directory: mutants made,
killed at once, survived, equivalent, killed after new tests; the
survivors that touched a claim, one line each; tests added; anything in
the source you now think is wrong (do not fix it; say it).
