---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - driver-script.kb/CLAUDE.md
  - driver-script.md
  - problem-solving-process.kb/design.kb/architecture.kb/the-driver-is-a-program.md
  - problem-solving-process.kb/design.kb/architecture.kb/spend-counts-every-party.md
  - .claude/must-read.kb/when/driving-the-questions-tree.md
  - packages/ratchet/src/ratchet/cli.py
  - packages/ratchet/src/ratchet/git.py
  - packages/ratchet/src/ratchet/schema/run.jsonschema.yaml
  - packages/ratchet/tests/test_cli.py
---

# `ratchet drive`: one turn of the driver's loop, as a command

**Parent:** [the plan](../driver-script.md) (its only unit)

## Problem Statement

A session drove the first pass by hand, through the eight steps of the
driving occasion. None of the steps needs judgment, and the session cost
more than every run it launched while leaving no record of what it spent.
Build the command that takes its place: `ratchet drive` does one turn, for
one ready action, and exits. Whoever calls it (a sitting, or the owner at a
shell) reads its exit status and its output and never does a step by hand.

The occasion file is the specification of the turn: the gates, their order,
what is recorded, what is committed, and that every surprise is reported and
never acted on. Where the session used the Agent tool, the command launches
the headless run described in the plan under "What was tested first", with
the same one-line prompt. Read `trash/headless-launch-test.json` at the
repository root for the real shape of the output.

Decided for this unit:

- One launch per call. No loop, no timeout, no ordering beyond taking the
  first line of `next`.
- The run's identity in its record is the result's `session_id`.
- A run record gains what the run was billed: the four token counts and the
  cost in dollars, as the result reports them. `tokens` becomes their sum
  for a run launched this way. The three records of the first pass stay as
  they are and must still validate.
- The limit is in dollars (the owner, 2026-12-13: "dollars is good"). A row
  of `spend-limit.yaml` carries either `tokens` or `dollars`, and the last
  row is in force in its own unit. `ratchet spend` reports both sums and
  gates on the unit in force. Under a dollar limit a record with no cost
  counts as zero dollars; that is the three records of the first pass, and
  the output says how many records were counted so. The owner appends the
  dollar row; until then the token row gates as before.
- A stop is an exit status and a JSON line on stdout that names the reason
  and carries the output that raised it. Four reasons stop before a launch:
  the limit is spent, the allowance is projected over, nothing is ready, the
  launch could not be made. Three are found after one: the run failed
  (`is_error`, a non-zero exit, or any `permission_denials`), lint has an
  error, a tripwire fired. After a launch the turn is still finished first,
  so the run is recorded and committed whatever it left; then the command
  reports. Nothing is repaired, retried or reverted.
- No state of the command's own. What it needs from earlier calls it derives
  from the run records.

To settle and report:

- The allowance gate measures pace since the driving session's first launch,
  and a command has no session. Decide what `--since` it passes to
  `claude-usage-rate`, derived from run records or given by the caller, so
  that the 30-minute rule in the occasion still holds.
- Whether a headless run started from a shell inherits a permission mode
  that lets it write. Find out without launching on `questions/`.

Test with a stand-in `claude` on `PATH`; no test launches a real run.

Leave alone: the occasion file and `questions/tripwires.yaml`, which the
coordinator rewrites once this is accepted.

**Scope (only these files):** `packages/ratchet/` and this file.

## Steps

- [x] Find whether a headless run from a shell can write (probe in `trash/`)
- [x] Run records gain `billed`; a limit row in tokens or dollars; `spend` gates on its unit
- [x] `ratchet drive`: gates, launch, record, lint, commit, tripwires
- [x] Tests with stand-ins for `claude`, `claude-usage-rate`, `tripwires` (real git)
- [x] Checks clean; final report; commit

## Decisions

- `--since` is given by the caller, never derived. Records cannot say
  which runs belong to "this" pass without a gap rule nobody set, and a
  `since` reaching back past the week's start degrades to the whole-week
  pace the occasion says is not ours to gate on. Without `--since` the turn
  runs plain `claude-usage-rate` to log the baseline and gates nothing (the
  occasion's first launch); every launching turn prints the `since` to
  pass next. The 30-minute rule is measured from that `since`.
- A headless run from a shell can write: it inherits `defaultMode: auto`
  from `~/.claude/settings.json` (its init event says
  `"permissionMode": "auto"`). Shown on two runs in
  `trash/ratchet-drive/`: a probe agent wrote with Write and with Bash, and
  an end-to-end `ratchet drive` there launched a haiku `task-propose`
  that wrote `a=two/answer.yaml`, which was recorded and committed, with
  lint clean. Auto mode can still deny a command; that is a
  `permission_denials` entry, so a `run-failed` stop.
- `billed` is one nested object (four counts, `dollars`); `tokens` is
  their sum. `minutes` is wall time around the launch, not `duration_ms`.
- An eighth stop, `commit`, for git refusing the commit: a surprise the
  brief's seven do not name. A run with no result event is not recorded:
  `launch` if it never started (no init event), else `run-failed` with
  `recorded: false`; a record needs the result's `session_id` and bill.
- Commit is `git add -- PATH` then `git commit -m MSG -- PATH` (commits
  only PATH whatever else is staged), not `git commit-files`, so the
  command needs nothing beyond git. Every stop exits 1; the JSON names it.

## Open Questions

- The allowance gate will likely stop the real pass 30 minutes in: the
  `--since` pace counts every session on the account, and it read 375%
  over the last 40 minutes while this unit and its peers ran.
- A run that dies with no result event leaves files uncommitted and
  unrecorded; the owner decides what becomes of them.

## Final report

Checks, from `measure2/`: pytest 72 passed; black clean; basedpyright 0
errors. Real tree read-only: `ratchet lint` clean, `ratchet spend` gates on
the 500 000-token row (73 438 spent, 3 uncosted).

Where things are: the turn and its stops in
`packages/ratchet/src/ratchet/drive.py` (its docstring is the interface,
also `ratchet drive --help`); schema changes in `schema/run.jsonschema.yaml`
(`billed`) and `schema/spend-limit.jsonschema.yaml` (`tokens` or
`dollars`); `derive.spend`; tests in `tests/test_drive.py`.

Deviations: the `commit` stop and plain-git commit (Decisions). The
`record-run` command keeps its flags and writes no `billed`.
