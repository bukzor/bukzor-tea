---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md
  - spec/README.md
  - spec/canvas/README.md
  - spec/ask/README.md
  - spikes/integrated-python/README.md # an earlier loop: tooling and lessons, not the design
---

# `/python/`: the binding the owner reads, and its replay harness

**Parent:** [the bridge plan][plan] (wave 2)

## Problem Statement

Implement `/spec/` in Python: the data, a program, the loop's `start` and
`step`, a pump, the two example programs, and a harness that replays every file
under `spec/*/traces/` by the spec's procedure.

This is the implementation the owner reads to decide whether they believe the
spec. They read Python fluently and no Lean, and have not yet reviewed the
spec, so this code is likely their first close look at the design. Write it to
be read top to bottom by someone holding `spec/README.md` beside it: the same
names, the same order, the four steps of `step` visible as four steps. Where
readable and clever part ways, readable wins. The second reader is the
TypeScript binding's author, working in parallel, who cannot see your code;
you agree only through the spec and its traces.

The spec governs. `spikes/integrated-python/` is a loop built for an earlier
design: take its tooling (`uv`, strict `pyright`, `ruff`, `pytest`) and
whatever it learned, and do not port its shape. The spikes stay untouched.

The pump has no traces to answer to, so keep it the smallest thing that follows
the spec's four rules, with a test or two that runs each example through it
with fake interpreters and reconcilers. The canvas's real page is TypeScript's,
in a later wave.

Where the spec is silent, ambiguous or wrong, that is this unit's most valuable
finding: say so in Open Questions, with what you chose. Do not edit `/spec/`.

**Checks:** the harness passes on every trace, and fails with the spec's report
on a trace you corrupt by hand; `pyright` strict and `ruff` are clean.

**Scope (only these files):** `/python/` (new), and this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
