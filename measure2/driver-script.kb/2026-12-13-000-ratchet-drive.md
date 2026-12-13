---
managed-by: Skill(llm-subtask)
status: open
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
  they are and must still validate. `ratchet spend` also reports the dollars
  spent, over the records that have them.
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

## Decisions

## Open Questions

## Final report
