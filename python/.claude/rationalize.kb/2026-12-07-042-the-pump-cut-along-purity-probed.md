---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/postbox/from/gmvc-layers/000-cut-the-pump-along-purity.md # the suggestion: this unit's brief, all of it
  - python/.claude/postbox/from/generalized-mvc-boss/000-on-cutting-the-pump-along-purity.md # the coordinator's recommendation, and its answers to "what the owner would rule"
  - python/.claude/rationalize.md # the owner's rulings; criteria; "For the owner"
  - python/tea/pump.py
  - python/tea/loop.py
  - python/tea/host.py
  - python/tea/machine.py
  - python/tea/monitor.py
  - python/tea/pump_test.py
  - spec/README.md # The loop; The pump
  - python/.claude/rationalize.kb/2026-12-07-040-two-askers-probed.md # its Final report: `Par`'s host rule
  - docs/dev/mealy-kernel/docs/tea-par.md # sections 1 and 2 only; read only
---

# The pump cut along purity, probed

**Parent:** [the plan](../rationalize.md) (forty-second)

## Problem Statement

The owner asked another session, 2026-12-07: "Do we have an implementation
of the formally-defined pump? That's the thing to measure, i'd think, as
long as we have some confidence the optimized, less-formal pump is
comparable (wanted: proof, or something, probably later)". And, 2026-12-06:
"at the formal desciption, yes, the state is fully in the program, if you
include any/all subscription machines. the state held by the pump is an
optimization to simulate those machines that 'would be' part of the
program".

The tree holds no such thing: `Pump.take` is the definition, written between
the queue, re-entry, failure, `apply` and performing. The session
`gmvc-layers` suggests keeping one implementation and cutting it where it
stops being pure: a pure turn, and a shell. The coordinator recommends
probing it before composition is built. This unit is that probe. It changes
nothing under `python/` or `spec/`: copy the tree into `trash/042/base/` and
work on copies beside it.

Build the cut, in at least these two forms, each a runnable tree that passes
the checks with the traces under `spec/` byte-equal:

- **A.** The turn is a function: handed the program's state, the machine of
  each held subscription and one event, it gives each message's (state,
  output) in order as they are asked for, and then the machines. The shell
  takes each and performs it before asking for the next (unit 038's failure
  rule needs that grain: its test must pass unchanged).
- **B.** The turn is a mealy machine over raw events, whose state is the
  program's with its subscriptions' machines (the owner's formal
  description; what `Reference` was, units 022 to 031: `git show
  13f32f8^:python/tea/reference.py`). Say whether a monitor then wraps it as
  it wraps any machine, and what becomes of the grain: a mealy step gives
  all of an event's outputs at once, so say exactly what 038's rule and
  pump rule 3's order (the world brought to a call's levels before what the
  call caused is performed) cost or need in this form.

For each, and for today's tree as the third column:

- Where each of the pump's five rules, "held is one rule", and the failure
  rule lives, and whether it is stated once.
- Where a changed view or changed sources become a cause (`Hold`, `Show`):
  in the shell, or as a small machine of its own between turn and shell (the
  coordinator's suggestion: for outputs what `Sampled` is for inputs). Build
  the small machine in one of the trees if it is cheap, and say whether
  "level" then goes from the pump's words.
- Whether `loop.step` survives.
- `pump_test.py` split: how many of its tests run with no host, and whether
  each reads better so. Split it in the tree you would recommend.
- Lines, by module, outside tests; and whether `ask.py`, `canvas.py` and a
  host's author's view (`host.py`) read the same, better or worse.
- Where 040's host rule for `Par` (what follows a placed cause is given in
  its place) would be written: the turn or the shell. Do not build `Par`.
- What the formalization would mirror: the function or machine a law is
  stated of, in one paragraph, against `tea-par.md`'s encoding.

The suggestion's own disconfirmer: a form that cannot keep 038's failure
test and the rule-3 order test passing is refuted; say so plainly.

This goes to the owner for a ruling. Final report, for them: a table (today,
A, B) over the rows above; your recommendation in three sentences, which may
be "leave it"; what you could not settle. At most 100 lines.

**Scope (only these files):** this file; `trash/042/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
