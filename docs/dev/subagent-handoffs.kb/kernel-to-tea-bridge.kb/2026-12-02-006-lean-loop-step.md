---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/mealy-machine-discussion/tea.md # your plan: this is its second line
  - spec/README.md # "The loop", and "The loop as a `Machine`"
  - spec/ask/README.md # the trace whose tag columns are unchecked so far
---

# Lean: the loop's `step`, reproducing both hand-written traces

**Parent:** [the bridge plan][plan] (wave 2, the kernel session's second of
four)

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

- [x] Briefed and ran one sub-agent; its brief and record are
      `docs/dev/mealy-machine-discussion/tea.kb/2026-12-02-002-loop-step.md`.
- [x] Reviewed its report and commits; reran `lake build` and `lake test`.

## Decisions

- `Loop.step` is one `let` per step of the spec, each under a comment naming it.
  `Loop.machine` only swaps the pair into `Machine`'s order.
- The machine's edge-input is an optional arrival, an arrival being a dispatch
  or a reply: the spec's "nothing, or one arrival".
- A tag is a natural number. `pending` is a list of tag and route in the order
  sent.
- `Loop.states`, the states after each tick, is added so the tables' state
  columns can be checked.

## Open Questions

Places where Lean forced a choice the prose does not make. Neither blocks.

- **A reply's tag may be negative.** The spec types `Reply.tag` as `int`, so a
  negative tag is well formed and, by step 1, dropped. Chosen: natural-number
  tags, with the last unit's decoder turning a negative tag into a dropped
  reply. A binding that rejects it as malformed would diverge. Suggest the spec
  say so, or bound the tag below at 0 in the schema.
- **`next_tag` has no upper bound.** A trace's integer stops at `2**53 - 1`; the
  spec is silent on a loop that sends more commands than that. Chosen:
  unbounded, and the exporter will refuse to write a tag past the bound.
- **One outcome type for all routes.** In the prose a reply's value is `Data`
  and the route gives it meaning. Typed, the choice is one `Outcome` type for
  every route (chosen) or a type per route. The bindings, on `Data`, do not face
  it.
- Otherwise the four steps read one way. Step 1's removal and step 3's insertion
  cannot touch the same tag, since tags are fresh, and a reply before the first
  step meets an empty `pending`.

## Final report

- Checks, rerun by the kernel session, Lean 4.36.0, 2026-12-02: `lake build`
  passes with no warning and no `sorry`; `lake test` passes.
- Four commits, `5e71e81` to `57ef7a6`: `Tea/Loop.lean`; the canvas table; the
  asker table; the docs and claim.
- What is checked, each by `decide` on whole outputs: the canvas's thirteen
  lines give every column of its table (`subscriptions`, `time`, `help`, and the
  state columns `origin`, `frozen`, `help`), with `edge_out` empty throughout.
  The asker's eight lines give the table's sent commands (tag, reply route,
  request), `total`, and "pending after" on every line, including the three
  dropped replies.
- So both hand-written traces agree with the Lean loop, read from their tables.
  The `.jsonl` files themselves are not read until the last unit.
- The sub-agent reports that one mutated expected value per check makes `decide`
  fail, and that no check depends on an axiom; not rerun here.
- For the owner: `docs/dev/mealy-machine-discussion/docs/tea.md` gained a line
  per new definition and check.
- To remove or simplify: nothing found.

[plan]: ../kernel-to-tea-bridge.md
