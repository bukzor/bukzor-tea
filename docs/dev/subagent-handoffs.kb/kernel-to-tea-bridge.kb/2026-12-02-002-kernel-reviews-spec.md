---
managed-by: Skill(llm-subtask)
status: done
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
kernel can carry. What would you change, in the spec or in the rungs, before you
are asked to build?

In particular, and in whatever order serves:

- Does "The loop as a `Machine`" in `spec/README.md` say something you can
  define on `Machine` as it stands, and is its account of ports, program and
  loop as one construction at three depths the right cut for Lean?
- What do you inherit for free at each rung (trace equivalence, congruence,
  `run_causal`), and what would you have to prove or forgo?
- What does exporting traces from Lean need: generated inputs, JSON, a `lake`
  target? Is anything in the trace format awkward to produce exactly?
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

- [x] Read the plan, `spec/README.md`, both examples; checked both hand traces
      against their tables (they agree).

## Decisions

- Built nothing. D-015 to D-018 and the semantic layer stand as built.
- The Lean goes in one new library, `Tea`, in the kernel's Lake package,
  importing `Mealy.Machine` and `Mealy.MachineLaws` only.

## Open Questions

- Rung 6 writes under `/spec/*/traces/`, outside the kernel session's paths.
  Either that path is granted for generated files, or the exporter writes into
  the kernel directory and the coordinator places them.

## Final report

The spec is buildable on `Machine` as it stands. Six changes, most important
first.

1. **Type the Lean rungs; meet `Data` only at rung 6.** The spec allows it ("may
   type them more narrowly"). Messages, level-input, requests and views are type
   parameters at rungs 2, 4 and 5; routes and `Data` enter through an encoder
   beside the exporter. Two reasons. `≈` quantifies over every input list, so
   over `Data` it also compares programs on messages they do not accept; with
   typed inputs "accepted" is the type. And an `update` that parses `Data` is
   unreadable Lean with a junk branch per call.
2. **Say what a program does outside what it accepts.** "Total on those" is not
   total. Suggested: `update` returns its state and no commands. A trace never
   shows it; Lean needs it only at the decoder.
3. **Make "three depths" a theorem, not only a description.** The loop is rung
   1's combinators around the TEA machine: resolve in front, tagging behind,
   `pending` and `next_tag` as one `loopD` register. Its one-tick delay is the
   spec's "a reply matches only a command an earlier call sent". Then
   `seq_congr` and `loopD_congr` give, for free: programs that are `≈` have
   loops that are `≈`, so equal traces. I would define `step` directly, as the
   spec's four steps, and prove it `≈` that construction.
4. **Dict equality.** Lean's equality on a dict is structural, so key order
   would distinguish outputs the spec calls equal. Lean's `Data` keeps keys
   sorted and unique by construction; the spec need not change.
5. **Named ports lose their rates.** A `Machine` tick computes every view. That
   is right for a trace and silent on NAMED_PORTS' per-port rate, which stays
   the pump's. Worth one sentence in "The loop as a `Machine`".
6. **Integers.** Lean's `Int` is unbounded; the exporter refuses a value past
   the spec's bound instead of writing it.

Free at each rung: `run`, `run_length`, `run_causal`, `≈` with bisimulation, and
the 19 laws, for any `Machine`. Nothing finite carries: no `decEq`, no passes.
To prove, all short invariants: tags leave in order from 0; `pending`'s keys are
below `next_tag`; a reply is dropped exactly when its tag is not pending; and a
`None` tick after the first changes no state and sends nothing. The last is the
formal content of "level": such ticks can be added or removed without changing
any other line. Forgone: the pump's rules (SERIAL, NESTED_REPLY), since the pump
is not modelled.

Export: a `lean_exe` in the same package, run by a `lake` script. The printer is
hand-written (no float, so about 30 lines; replay compares parsed values, so no
byte-exactness is owed). The exe alone imports core's `Lean.Data.Json`, to read
the hand-written traces and replay them in Lean first: that tests the Lean loop
against the prose before anything is generated from it. Generated inputs come
from a fixed seed (`mkStdGen`), and the generator runs beside the loop so
replies can aim at pending tags. `lake test` regenerates and compares with the
committed files.

Split, four units in order: (a) rungs 2 and 4 together, with the canvas and the
asker defined; rung 4 alone is ten lines. (b) rung 5's `step`, with both
hand-written tables reproduced by `decide`. (c) the factorization of change 3
and the invariants. (d) rung 6. I would remove nothing else: the spec's
no-float, tags-count-everything and drop rules all make the Lean shorter.

[plan]: ../kernel-to-tea-bridge.md
