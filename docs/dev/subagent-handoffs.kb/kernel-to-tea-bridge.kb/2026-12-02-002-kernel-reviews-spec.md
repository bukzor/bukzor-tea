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
---

# The kernel session's review of `/spec/` and of the rungs asked of it

**Parent:** [the bridge plan][plan] (wave 1, before anything is briefed on it)

## Problem Statement

A question, before any instruction. The plan asks you for Lean at rungs 2, 4, 5
and 6, one unit per rung, built to `/spec/`. Both were written without you, by
agents who read `Machine.lean` and little else of your work. You know what the
kernel can carry. What would you change, in the spec or in the rungs, before
you are asked to build?

In particular, and in whatever order serves:

- Does "The loop as a `Machine`" in `spec/README.md` say something you can
  define on `Machine` as it stands, and is its account of ports, program and
  loop as one construction at three depths the right cut for Lean?
- What do you inherit for free at each rung (trace equivalence, congruence,
  `run_causal`), and what would you have to prove or forgo?
- What does exporting traces from Lean need: generated inputs, JSON, a
  `lake` target? Is anything in the trace format awkward to produce exactly?
- Is one unit per rung the right split, and in what order?

Two things you were told on 2026-12-02 are withdrawn. A brief is the
coordinator's best guess and no instruction of the owner's: disagree with this
one or any later one, with your reason. And your recommendations stand on their
merit: those you were holding for the owner (the basis choice, the draft
decisions) are yours to act on unless one is costly to undo. Both are in this
directory's `CLAUDE.md`, which has changed since you read it.

This unit is a review, in one sitting. Build nothing for it.

**Scope (only these files):** this file's sections below. Your findings about
the spec have no other home yet, so the Final report is their home.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
