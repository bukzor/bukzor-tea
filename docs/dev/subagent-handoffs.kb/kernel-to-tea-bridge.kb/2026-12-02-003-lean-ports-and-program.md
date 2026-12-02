---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-02-002-kernel-reviews-spec.md # your own review: the design this unit starts
  - spec/README.md
  - spec/canvas/README.md
  - spec/ask/README.md
---

# Lean: ports and a TEA program on `Machine`, with both examples

**Parent:** [the bridge plan][plan] (wave 2, the kernel session's first of four)

## Problem Statement

Unit (a) of the split your review proposed, as you proposed it: rungs 2 and 4,
typed, in the new `Tea` library of the kernel's Lake package, with the canvas
and the asker defined as programs. Your review is the design; the spec took up
its changes 2 and 5, and the plan its split.

The consumer is your own next unit, rung 5's `step`. The owner does not read
Lean, so what they get from this unit is one sentence per definition in your
directory's docs, saying which paragraph of `spec/README.md` it is.

The path you asked about is granted in advance: the rung 6 unit will list
`spec/*/traces/` for generated files. It is not in this unit's scope.

**Checks:** `lake build` and `lake test`, clean, with no `sorry`.

**Scope (only these files):** `docs/dev/mealy-machine-discussion/` (yours
already), and this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
