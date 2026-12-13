# The first system that carries out the problem-solving process

> [!DRAFT] agent-authored 2026-12-13, 821bd063, vetoable. The owner accepted
> the artifact list ("continue"); the shapes below are the agent's.

The process is `problem-solving-process.kb/design.md`. This plan builds the
smallest system that can run it on one question, by hand, with every record
the full system would keep. Rule: a first version may skip an enforcement,
never a record. Each skipped enforcement is a row in
`questions/tripwires.yaml` with a command that says when it is outgrown.

The shapes this plan first held now live where they are defined: the record
schemas in `packages/ratchet/src/ratchet/schema/`, states, next actions and
lint in that package's modules, the roles in `.claude/agents/`, the driver's
loop in `.claude/must-read.kb/when/driving-the-questions-tree.md`.

## Scale

`SCALE_FOLLOWS_TRUST`, `SPEND_EARNED`
(`problem-solving-process.kb/design.kb/`): one run at a time; the first limit
is 500 000 tokens; only the owner raises it, on the record of answers that
hold and that the owner judged needed.

Tokens are what a run can be charged with; the scarce thing is the account's
weekly allowance, shared with every other session and counted per model.
`claude-usage-rate --since WHEN` reports the pace since WHEN. So the driver
runs it before each launch, with WHEN its own first launch (the whole-week
pace also counts every other session), and launches nothing while any line
projects over 100% at reset: that is a question for the owner. Role agents name a model below the driver's, since
the top model's allowance is the tightest.

## Units

Handoffs: [`first-system.kb/`](first-system.kb/CLAUDE.md).

Wave 1
- [x] [ratchet package](first-system.kb/2026-12-13-000-ratchet-package.md)

Wave 2 (consumes the schemas and command line of wave 1)
- [x] [role and driver instructions, tripwire register, spend limit](first-system.kb/2026-12-13-001-role-and-driver-instructions.md)
- [x] [the first question, seeded from `measure/`](first-system.kb/2026-12-13-002-first-question.md)

Then the coordinator drives the first question to a verdict by hand.

## Success

`ratchet lint` passes on a tree in which one real question has an answer
with a verdict, written by three separate runs, each with a run record; and
`tripwires questions/tripwires.yaml` runs every row.

## Closed

2026-12-13 (accepted: coordinator). Commits `c8f53de7..1be3e12` on
`measure2/`. `questions/q=context-tokens-tell-sides-apart` is answered:
`a=no-majority-exceed-margin` holds, by a propose, a work and an accept run
(three agents, 73 438 tokens recorded), lint clean, no tripwire fired. The
handoff files are in `git log -- measure2/first-system.kb/`.
