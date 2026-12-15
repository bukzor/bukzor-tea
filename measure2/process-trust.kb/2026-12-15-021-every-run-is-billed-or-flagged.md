# Unit 021: every run is billed, or flagged as not costed

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`. Other agents are adding files here at once: change only
`packages/ratchet/src/ratchet/drive.py`, the tests you add, and the marks
in `packages/ratchet/tests/conftest.py` for the two tests below; commit
by explicit path; push.

## The two breaks (found by unit 015, which built nothing)

Read unit 015's report in
`2026-12-15-015-attacks-restated-as-claims.md`. Two restated attacks on
the claim "every party that spends is counted" still fail, and are
marked strict expected failures in `TEST_BREAKS` in `conftest.py`:

1. A run killed with no output and no transcript gets no run record, and
   nothing says its cost is unknown.
2. A resume that prints no result, under a limit set in tokens, adds
   nothing to its run's bill.

(The line numbers 015 gave are from before a merge; find the code by
reading.)

## What to do

Make both tests pass by fixing the driver, not the tests. The rule, the
sitting's draft: every launch leaves a run record; where the cost cannot
be read (no result line, no transcript), the record says so in a field
the schema allows, `ratchet spend` counts such runs and shows the count,
and the limit treats an uncosted run as having spent its told budget
(the safe side). If the schema needs a field, add it and say so.

Then remove the two marks from `TEST_BREAKS`. Add tests of your own for
anything the two do not pin. `uv run pytest packages`: all pass, no new
expected failures. `uv run cases machinery` passes. No model calls; $0.

Do not read under `measure/`.

## Report

Append below: what changed, the test counts, and any other path by which
a launch could still leave no record.
