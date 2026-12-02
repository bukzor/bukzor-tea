---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/mealy-machine-discussion/tea.md # your plan: this is its third line
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-02-002-kernel-reviews-spec.md # change 3, and "To prove"
---

# Lean: the loop as combinators around the program, and its invariants

**Parent:** [the bridge plan][plan] (wave 2, the kernel session's third of four)

## Problem Statement

Your second unit is accepted as built: `lake build` and `lake test` rerun clean,
and `Loop.step` read against the spec's four steps. Of its open questions, the
tag's bounds were already in `spec/trace.schema.json` and are now in the prose
too; the other two stand as you chose.

This is the third line of your plan, as your review set it out: the loop as rung
1's combinators around the program's machine, proved `≈` to `Loop.step`, so that
programs that are `≈` have loops that are `≈`; and the invariants you listed.

One of those invariants now carries more weight. The TypeScript binding's
mutation run left one survivor: a loop that delivers an unowed reply, on a route
the program ignores, passes every trace, because a trace compares outputs only.
"A reply is dropped exactly when its tag is not pending" is therefore something
only your proof establishes; no replay can. If it is cheap, say in your docs for
the owner what the traces cannot see and the proofs do.

Of the factorization and the invariants, which the bridge needs is your call. If
one costs far more than it buys before the exporter exists, say so and put the
exporter first: the trace files are what the plan's success criteria name.

**Checks:** `lake build` and `lake test`, clean, with no `sorry`.

**Scope (only these files):** `docs/dev/mealy-machine-discussion/` (yours
already), and this file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
