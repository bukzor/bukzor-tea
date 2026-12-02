---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Briefed and ran one sub-agent; its brief and record are
      `docs/dev/mealy-machine-discussion/tea.kb/2026-12-02-001-ports-program.md`.
- [x] Reviewed its report and commits; reran `lake build` and `lake test`.

## Decisions

- The kernel session's own plan for its four units is
  `docs/dev/mealy-machine-discussion/tea.md`.
- A program has seven type parameters: message, level-input, request, reply
  route, reply outcome, subscriptions, view. `onReply : Route → Outcome → Msg`
  is the typed form of the spec's `Msg(reply, outcome)`.
- All level-outputs of a ports machine are one value, `View`; a program's is the
  pair of `subscriptions` and `view`.
- The canvas's level-input is the integer `now`, not a `{"now": n}` record. The
  record form returns with `Data`, in the last unit.

## Open Questions

- None for the owner. The spec's "any other message returns the state and no
  commands" has no typed counterpart: the message type is what a program
  accepts. It applies at the `Data` decoder, in the last unit.

## Final report

- Checks, rerun by the kernel session, Lean 4.36.0, 2026-12-02: `lake build`
  passes with no warning and no `sorry`; `lake test` passes.
- Six commits, `c201dd3` to `4063368`, one per step: the `Tea` library in the
  Lake package, `Tea/Ports.lean`, `Tea/Program.lean`, `Tea/Canvas.lean`,
  `Tea/Ask.lean`, then the docs.
- For the owner: `docs/dev/mealy-machine-discussion/docs/tea.md` has one line
  per definition, naming its paragraph of `spec/README.md`, and one per check in
  plain words.
- What is checked: the canvas, run on the thirteen arrivals and clock readings
  of the hand-written table, gives that table's `subscriptions`, `time` and
  `help` on every line, and sends nothing. The asker, run on two asks and the
  message a reply becomes, sends the table's commands in order and totals the
  answer. A tick with no message, once `init`'s commands have left, changes no
  state and sends nothing.
- The sub-agent reports that changing one expected value makes the canvas check
  fail, and that no result depends on an axiom; not rerun here.
- Not built, by the split: tags, `Reply` and `pending` (next unit), so the
  asker's tag columns are unchecked so far.
- To remove or simplify: nothing found. `Tea` imports `Mealy.Machine` only.

[plan]: ../kernel-to-tea-bridge.md
