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

## Report (unit 021)

Changed:
- `run.jsonschema.yaml`: new field `uncosted: true` (cost not readable; the
  limit charges the told budget). Documented there.
- `drive.py`: `bill_of` returns `(bill, costed)`; `Turn.tokens_left` added.
  A launch ended by a signal (exit < 0 or >= 128) with no output and no
  transcript is now recorded, not a `launch` stop. A run or resume with no
  readable cost is marked `uncosted`; under a dollars limit it is charged its
  cap (as before), under a tokens limit all that was left (`tokens` over the
  sum of `billed`).
- `derive.py`: `spend.uncosted` also counts records marked `uncosted`.
- `conftest.py`: both `TEST_BREAKS` marks removed.
- Tests: three added in `test_bound.py` (killed with no output; costed run
  unmarked; tokens-limit resume without result). Two existing tests changed
  to the new rule: `test_bound` tokens-limit no-bill run now charges 1_000_000
  (was 0); `test_stall` failing runs now carry a result line, since an
  uncosted crash under a tokens limit now ends the limit in one turn.

Results: `uv run pytest packages` 287 passed, 18 xfailed (the unrelated
RESTATED/BREAKS marks), 0 failed; black clean; basedpyright 0 errors;
`uv run cases machinery` pass (284 passed, 18 xfailed).

Decision: a launch whose box failed to start (small exit status, no output, no
transcript, no run) stays a `launch` stop with no record, since
nothing ran; telling it from a crash needs a signal as the proxy.

Remaining paths to an unrecorded launch:
1. The `launch` stop above: exit 1..127, no output, no transcript. A claude
   that dies by its own error exit before printing anything, having spent,
   is unrecorded.
2. `OSError` on starting the box: nothing launched.
3. A crash of `ratchet drive` itself between launch and record write.
