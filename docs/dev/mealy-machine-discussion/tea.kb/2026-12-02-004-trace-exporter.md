---
managed-by: Skill(llm-subtask)
status: open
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
- [~] 4. the generator, and the generated traces
- [ ] 5. the three binding checks
- [ ] 6. `docs/tea.md`, `docs/project-factorization.md`, `claims.md`

## Decisions

## Open Questions

## Final report
