# The driver as a script

> [!DRAFT] agent-authored 2026-12-13, ed3978c0, vetoable. The owner asked
> "what's next?" and then said to continue; the shapes below are the agent's.

The first pass over `questions/` was driven by a session following
`.claude/must-read.kb/when/driving-the-questions-tree.md`. This plan
replaces that session with a command, `ratchet drive`, that carries out one
turn of the same loop per call. Why, and what closes the question, is
`problem-solving-process.kb/design.kb/architecture.kb/the-driver-is-a-program.md`;
why the run records must change with it is `spend-counts-every-party.md`
beside it.

## What was tested first

A headless run launches as a named agent definition and reports what it was
billed. From `measure2/`, on 2026-12-13:

    claude -p --agent task-propose --output-format json '<prompt>'

exits 0 and prints a JSON array of events. The first lists the agent's
tools as the definition gives them. The last has `"type": "result"` and
carries `session_id`, `is_error`, `num_turns`, `permission_denials`,
`total_cost_usd`, and `usage` with `input_tokens`, `output_tokens`,
`cache_read_input_tokens` and `cache_creation_input_tokens`. The captured
output is `trash/headless-launch-test.json` at the repository root.

Not tested: a headless run that uses tools. The first one is the propose
run on `questions/q=read-footprint-tells-sides-apart`.

## Scale

One launch per call, as before. The script adds no enforcement that no
tripwire has asked for: no timeout, no loop, no order of its own.

The tripwire row "runs are launched by hand" has not fired. Its measure is
how many actions wait, and the first pass showed a different cost: the
session that drove. The row goes when the script is accepted.

## Units

Handoffs: [`driver-script.kb/`](driver-script.kb/CLAUDE.md).

- [ ] [`ratchet drive`, and run records that carry what was billed](driver-script.kb/2026-12-13-000-ratchet-drive.md)

Then the coordinator rewrites the driving occasion to call the command, and
drops the tripwire row.

## Success

`sitting-psp-manager` drives the second question to a verdict by calling
`ratchet drive`, each run's record carries its billed totals, and no
session did a driver's step by hand.

## Waiting for the owner

The unit of the spend limit is ruled: dollars. What waits is the amount,
which the owner appends as a row to `questions/spend-limit.yaml` once the
build unit adds a `dollars` row to its schema.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: 10 dollars. The
> one headless test launch (one turn, no tools, on the task agents' model)
> was billed $0.033; a run that works a question takes tens of turns, so
> the estimate is about a dollar a run and about three runs a question.
> 10 dollars is two questions to a verdict with room, and small enough
> that an overrun shows early.
