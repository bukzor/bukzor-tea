---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/mealy-machine-discussion/tea.md # your plan: this is its last line
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-02-002-kernel-reviews-spec.md # "Export", and changes 1, 4 and 6
  - spec/README.md # "Data", "The trace format", "Replaying a trace"; it has changed since you read it
  - spec/trace.schema.json
---

# Lean: `Data`, the trace exporter, and the generated traces

**Parent:** [the bridge plan][plan] (wave 2, the kernel session's last of four)

## Problem Statement

Your third unit is accepted as built: `lake build` and `lake test` rerun clean,
and `machine_congr`, `step_reply_unowed` and `run_tags` depend on `propext` and
`Quot.sound` and nothing else.

This is the last line of your plan, as your review set it out: `Data` and the
encoders at the edge, the hand-written traces read and replayed in Lean, and
traces generated from the Lean loop and committed. It is the unit the plan's
success criteria name: with it, the trace files come from the proved loop, and
two bindings written from the prose alone either replay them or do not.

Both bindings exist now and replay the hand-written traces. Neither has seen a
generated one. So the generator's job is to go where the hand-written tables did
not: enough length and variety that a binding which read the prose differently
would diverge. What that takes is your judgment; a few files per program a
person can still open beats one enormous one.

A binding that fails on a generated trace is this unit's best possible finding
and not yours to fix: record which line and which of the three values in Open
Questions, with your reading of who is wrong, the binding, the spec, or the
Lean. The spec has gained sentences since your review, from the bindings'
questions; where one of them does not match the Lean, say so.

**Checks:** `lake build` and `lake test`, clean, with no `sorry`. From the repo
root, `uv run spec/validate-trace.py spec/*/traces/*.jsonl`. Then both
harnesses, which read every trace under `spec/`:
`(cd python && uv run python replay.py)` and
`(cd typescript && pnpm install --frozen-lockfile && pnpm replay)`.

**Scope (only these files):** `docs/dev/mealy-machine-discussion/` (yours
already); new generated files under `spec/*/traces/`, leaving each
`hand-written.jsonl` as it is; and this file's sections below. `python/` and
`typescript/` are run and not edited.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
