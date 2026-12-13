---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - driver-script.kb/CLAUDE.md
  - driver-script.kb/2026-12-13-000-ratchet-drive.md
  - packages/ratchet/src/ratchet/drive.py
  - packages/ratchet/tests/test_drive.py
---

# A young `since` must not stop the turn

**Parent:** [the plan](../driver-script.md)

## Problem Statement

The first pass driven by `ratchet drive` stopped on its second turn, 47
seconds after the first launch, with `stop: allowance`:

    no reading recorded at or after '2026-12-13T12:39:11-06:00' in this
    window; readings are logged to
    ~/.local/state/claude-usage-rate/samples.jsonl on each run.

The cause is in `drive.allowance`. Turn 1 ran plain `claude-usage-rate`,
which answered from its cache (a reading 3 minutes old) and so logged no
sample at the `since` that turn printed. Turn 2 ran
`claude-usage-rate --since SINCE`, which had no baseline, exited non-zero,
and the non-zero exit was made a stop before the check that `SINCE` is
under 30 minutes old. The rule the command implements says nothing is gated
while `SINCE` is that young; a reading that cannot be taken is part of
"nothing".

Decided for this unit:

- While `SINCE` is under 30 minutes old the allowance step stops for
  nothing: not for a projection, and not for `claude-usage-rate` failing.
  It still runs the command, so a sample is logged for later turns to
  measure from. The run line's `allowance` stays `young`.
- Once `SINCE` is 30 minutes old, a failing `claude-usage-rate` stops, as
  now.
- A test reproduces the stop first: a stand-in `claude-usage-rate` that
  exits non-zero under `--since`, with a young `SINCE`, and the turn
  launches.

To settle and report: whether a turn 30 minutes on can still lack a
baseline when turn 1's reading came from the cache, given what
`choose_baseline` in `~/bin/claude-usage-rate` accepts (read it; do not
edit it). If it can, say so in Open Questions; do not build around it.

The real tree is mid-pass. Its next turn is the caller's to take, not
yours.

**Scope (only these files):** `packages/ratchet/src/ratchet/drive.py`,
`packages/ratchet/tests/test_drive.py`, and this file.

## Steps

- [x] Test: young `SINCE`, stand-in `claude-usage-rate` exits 1 under `--since`, turn launches (old code stopped: non-zero exit was checked first).
- [x] Test: same stand-in with `SINCE` 60 min old stops `allowance`.
- [x] Fix `drive.allowance`: compute `young` first; run the command; if young return `young` regardless of exit or `OSError`.

## Decisions

- An `OSError` (command missing) is also "nothing" while young, by the same reading as a non-zero exit.

## Open Questions

- None built around. A turn 30 min on lacks a baseline only if every young turn's fetch failed (HTTP 429 or expired token) and the cache reading is over 6 min before `SINCE`: see the report.

## Final report

Checks from `measure2/`: `uv run pytest packages` 74 passed; `black --check` clean; `basedpyright` 0 errors (128 warnings, pre-existing style).
No deviations. Changes: `packages/ratchet/src/ratchet/drive.py` (`allowance`), `packages/ratchet/tests/test_drive.py` (two tests).

Baseline question: `choose_baseline` accepts a reading in the window with `since - 0.2*(now - since) <= at < now`. Turn 1's cached reading (3 min before `SINCE`) fails at 47 s (leak allowance 9 s) but passes at 30 min (6 min). Independently, turn 2's `--since` run fetches and appends a fresh sample before it exits non-zero, so it serves as baseline for later turns. So a turn at 30 min can lack a baseline only if the young turns' fetches all failed and the cache is over 6 min older than `SINCE`.
