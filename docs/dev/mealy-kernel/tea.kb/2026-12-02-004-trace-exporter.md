---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - tea.kb/2026-12-02-003-loop-laws.md
required-reading:
  - tea.kb/CLAUDE.md
  - tea.md
  - CLAUDE.md
  - docs/tea.md
  - Tea/Program.lean
  - Tea/Loop.lean
  - Tea/Canvas.lean
  - Tea/Ask.lean
  - ../../../spec/README.md
  - ../../../spec/trace.schema.json
  - ../../../spec/canvas/README.md
  - ../../../spec/ask/README.md
  - ../subagent-handoffs.kb/kernel-to-tea-bridge.kb/2026-12-02-002-kernel-reviews-spec.md
---

# `Data`, the trace exporter, and the generated traces

**Parent:** <../tea.md>

## Problem Statement

Make the proved loop the source of the spec's trace files. The repo root is
three directories up; `spec/README.md` there is the spec ("Data", "The trace
format", "Replaying a trace"), and it has gained sentences since the earlier
units. Where a sentence does not match the Lean, do not patch either silently:
record it in Open Questions with your reading of which is wrong.

One commit each, every one leaving `lake build` and `lake test` passing with no
`sorry` and no warning:

1. `Tea/Data.lean`: the spec's `Data` (no float; an object keeps its keys sorted
   and unique, so Lean's equality is the spec's), with a JSON printer written by
   hand in plain Lean. The printer refuses an integer outside the spec's bound.
2. `Tea/Wire.lean`: what a typed program needs to meet the wire: decoders for a
   message (from a route and a value), the level-input and a reply's outcome,
   and encoders for a request, a reply route, `subscriptions` and `view`. From
   these, the loop over `Data`, as the spec states it: an arrival the decoders
   reject is treated as the spec says (read it; at the time of writing, a
   message the program does not accept leaves the state and sends nothing), and
   a reply with a negative tag is dropped. Give both programs their wire
   instances, beside each program.
3. A `lean_exe`, whose `Main` alone may import core's `Lean.Data.Json`, with a
   mode that reads trace files and replays them by the spec's procedure (first
   diverging line, which of the three values, both values). Replay both
   `hand-written.jsonl` files and make that part of `lake test`, which must
   still run the kernel's law tests too.
4. A generator, in the same exe: for each program a few files a person can still
   open (tens of lines each, not thousands), each from a fixed seed and each
   with a stated purpose in its file name. Aim at where a binding that read the
   prose differently would diverge, and where the hand-written tables did not
   go. Candidates, to be judged against the spec as it now reads: for the
   canvas, a clock that jumps or runs backwards, negative and large readings,
   long runs of one key, `step` and `resume` in every state; for the asker,
   replies out of order, a second reply, a reply to a command that wanted none,
   a tag never sent, a negative tag, a dispatch straight onto the reply's route,
   `None` ticks between, and many commands so tags run well past one digit. A
   generator that needs the loop's state to aim (a pending tag) runs beside the
   loop. Write the files to `spec/<program>/traces/`, never touching
   `hand-written.jsonl`. `lake test` regenerates and compares with the committed
   files.
5. Run, from the repo root, and report each result:
   `uv run spec/validate-trace.py spec/*/traces/*.jsonl`;
   `(cd python && uv run python replay.py)`;
   `(cd typescript && pnpm install --frozen-lockfile && pnpm replay)`. A binding
   that fails on a generated trace is the best finding this unit can make and is
   not yours to fix: record the file, the line and which of the three values in
   Open Questions, with your reading of who is wrong (the binding, the spec, or
   the Lean). Never edit `python/` or `typescript/`. If the Lean is wrong, fix
   it, regenerate, and say so.
6. `docs/tea.md`: a line per new definition; how to regenerate and how to
   replay; what each generated file is for. `docs/project-factorization.md` and
   `claims.md` for what now exists.

**Check:** `lake build` and `lake test` pass, no `sorry`, no warning; the three
commands of step 5.

**Scope (only these files):** `lakefile.toml`, `lake-manifest.json`, `Tea.lean`,
`Tea/*.lean`, the exe's `Main` file, `docs/tea.md`,
`docs/project-factorization.md`, `claims.md`, this file, and new generated files
under `../../../spec/*/traces/` (commit them by path, as everything else).

## Steps

- [x] 1. `Tea/Data.lean`: `Data`, its printer
- [x] 2. `Tea/Wire.lean`, and a wire beside each program
- [x] 3. the exe: replay, in `lake test`
- [x] 4. the generator, and the generated traces
- [x] 5. the three binding checks
- [x] 6. `docs/tea.md`, `docs/project-factorization.md`, `claims.md`

## Decisions

- `Data`: a `Raw` JSON value plus a proof that object keys strictly increase
  (Lean rejects the proof as a nested constructor's field, and derives no
  `DecidableEq` for a nested inductive, so `Raw`'s is by hand). Decoders match
  on `Data.head`. That `=` is the spec's equality is by design, not a theorem.
- The loop over `Data` is `Loop.step` on `Wire.program`, so `Tea/LoopLaws.lean`
  holds of it. A reply's message is `Msg(route, value)` through `decodeMsg`, as
  the spec has it; `decodeMsg_reply` ties the outcome decoder and `onReply` to
  it. A negative tag becomes no arrival, not tag 0.
- The executable `TeaTrace` needs `MealyTest`, which keeps the law tests in
  `lake test`; it is not a default target.
- Generated lines keep the record's keys in the spec's order and sort keys
  inside values. Owed asker replies carry twice the asked number.
- Dropped against the spec: a negative tag (Open Questions), and inputs a
  program does not accept ("a trace of it holds no others").

## Open Questions

- Negative reply tags: the brief asks for one; the spec now says a tag "in a
  reply as in a sent command, is an integer from 0 to `2**53 - 1`", and the
  schema's `minimum: 0` would fail `validate-trace.py`. No file has one; the
  decoder still drops one. Reading: the brief predates the sentence.
- The canvas leaves the bound from inputs it accepts (`{"now": n}` "for any
  integer `n`"): from `init`, `resume` at `now = 2**53 - 1`, then a tick at
  `-(2**53 - 1)`, gives `time = -(2**54 - 2)`. Lean refuses to print it and the
  generator redraws, so no trace has one; a TypeScript `number` would round.
  Reading: the canvas README is wrong; bound `n`, or say what overflow does.
- The spec is silent on level-outputs for a level-input a program does not
  accept; `Wire.program` gives `null`. No trace can show it.

## Final report

All six steps done, one commit each, plus one naming the executable; no `sorry`.

- Checks, Lean 4.36.0, 2026-12-02: `lake build` passes with no warning;
  `lake test` passes: the law tests, then 8 generated files "regenerated, the
  same" and 10 traces "ok". Observed failing: a changed `view`, `edge_out`, or
  `subscriptions` value, and a `14.0`, each reported at its line; an edited
  generated file fails `lake test`. `#print axioms` (`trash/trace/Axioms.lean`):
  `Tea/Data.lean`'s theorems, `Data.obj`, both wires, the generated files: at
  most `propext`, `Classical.choice`, `Quot.sound`.
- From the repo root: `uv run spec/validate-trace.py spec/*/traces/*.jsonl`
  exits 0; `(cd python && uv run python replay.py)`: all 10 ok;
  `(cd typescript && pnpm install --frozen-lockfile && pnpm replay)`: all 10 ok.
- Results: `Tea/{Data,Wire,Trace,TraceGen}.lean`, `TeaTrace.lean`, a `wire` in
  `Tea/Canvas.lean` and `Tea/Ask.lean`; eight `/spec/*/traces/` files, each's
  purpose in `docs/tea.md`, "The traces"; claim TEA_PROGRAM.
- Deviations: no negative-tag file (Open Questions). `../CLAUDE.md`, the
  coordinator's, still says `lake test` runs the law tests only and does not
  list `TeaTrace`.
