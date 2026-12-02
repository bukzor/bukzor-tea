---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Briefed and ran one sub-agent; its brief and record are
      `docs/dev/mealy-machine-discussion/tea.kb/2026-12-02-004-trace-exporter.md`.
- [x] Reviewed its report and commits; reran every check below.

## Decisions

- The loop over `Data` is the typed `Loop.step` on a program wrapped by its wire
  (decoders and encoders), so every theorem of `Tea/LoopLaws.lean` holds of what
  generated the traces.
- A reply's message goes through the same decoder as a dispatch on its route, as
  the spec has it (`Msg(route, value)`).
- Eight generated files, 30 to 64 lines each, each from a fixed seed, with its
  purpose as its file name. `lake test` regenerates them and fails if a
  committed file differs.
- No trace holds an input a program does not accept, or a negative tag: the spec
  now excludes both.

## Open Questions

- **The canvas can leave the integer bound from inputs it accepts.** It accepts
  `{"now": n}` for any integer `n`. From `init`, `resume` at `now = 2**53 - 1`,
  then a tick at `-(2**53 - 1)`, gives `time = -(2**54 - 2)`. Lean refuses to
  print it and the generator redraws, so no trace shows it; a TypeScript
  `number` would round silently. Reading: `spec/canvas/README.md` is wrong;
  bound `n`, or say what overflow does.
- **Level-outputs for a level-input a program does not accept.** The spec says
  what `update` does with a message it does not accept and is silent here. Lean
  gives `null` for both. No trace can show it.
- **No binding diverged.** Both replay all ten files. So the generated traces
  found no misreading of the prose; the one mutation survivor known (an unowed
  reply delivered on an ignored route) stays invisible to replay, as proved.

## Final report

- Checks, all rerun by the kernel session, 2026-12-02, Lean 4.36.0:
  - `lake build`: passes, no warning, no `sorry`.
  - `lake test`: passes: the law tests, then all ten traces replayed in Lean,
    then the eight generated files regenerated and found the same.
  - `uv run spec/validate-trace.py spec/*/traces/*.jsonl`: every file ok.
  - `(cd python && uv run python replay.py)`: all ten ok.
  - `(cd typescript && pnpm replay)`: all ten ok.
- Seven commits, `5033c66` to `47454b4`: `Tea/Data.lean`, `Tea/Wire.lean`,
  `Tea/Trace.lean`, `Tea/TraceGen.lean`, the executable `TeaTrace`, and the
  docs.
- Generated, under `spec/canvas/traces/`: `clock-jumps-and-runs-backwards`,
  `every-key-in-every-state`, `long-runs-of-one-key`,
  `readings-negative-and-near-the-bound`. Under `spec/ask/traces/`:
  `dispatches-on-the-reply-route`, `many-commands-tags-past-100`,
  `replies-nobody-is-owed`, `replies-out-of-order`.
- For the owner: `docs/dev/mealy-machine-discussion/docs/tea.md`, "The traces",
  says what each file is for, how to regenerate and how to replay.
- The sub-agent reports that a changed `view`, `edge_out` or `subscriptions`
  value, a `14.0`, and an edited generated file are each caught at their line;
  not rerun here.
- That Lean's equality on `Data` is the spec's is by construction (sorted,
  unique keys), not a theorem.
- To remove or simplify: nothing found. The kernel session's plan,
  `docs/dev/mealy-machine-discussion/tea.md`, is complete.

[plan]: ../kernel-to-tea-bridge.md
