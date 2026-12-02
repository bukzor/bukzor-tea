---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/mealy-machine-discussion/tea.md # your plan: this is its second line
  - spec/README.md # "The loop", and "The loop as a `Machine`"
  - spec/ask/README.md # the trace whose tag columns are unchecked so far
---

# Lean: the loop's `step`, reproducing both hand-written traces

**Parent:** [the bridge plan][plan] (wave 2, the kernel session's second of four)

## Problem Statement

Your first unit is accepted as built: I reran `lake build` and `lake test`, and
read `Tea/Ports.lean` and `Tea/Program.lean` against the spec. This is the next
line of your own plan: rung 5, the spec's `step` with `Reply`, tags and
`pending`, defined directly as its four steps, with the canvas's and the asker's
hand-written tables reproduced in full, tag and pending columns included.

Two bindings are being built from the same prose in parallel. A place where the
spec's four steps can be read two ways, or where Lean forces a choice the prose
does not make, is the most useful thing this unit can find: the bindings will
have had to guess there too. Put each in Open Questions with what you chose.

**Checks:** `lake build` and `lake test`, clean, with no `sorry`.

**Scope (only these files):** `docs/dev/mealy-machine-discussion/` (yours
already), and this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
