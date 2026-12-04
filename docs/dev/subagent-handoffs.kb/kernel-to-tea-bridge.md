# A bridge from the Lean kernel to a TEA program the owner can use

> [!DRAFT] agent-authored 2026-12-02 by the coordinator, vetoable. The goals it
> serves are the `!` claims of `../claims.kb/generalized-mvc.md`.

## Goal

One example carried the whole way: defined in Lean on the kernel's `Machine`
record, exported as trace files, and replayed by a readable Python
implementation and a readable TypeScript one. The example is a pausable shader
canvas driven by the keyboard, which is the owner's acceptance case (ACCEPTANCE,
KEYBOARD_PROBLEM). The spec the owner reads is prose plus the trace files
(SPEC_FORM).

## The rungs

Each rung is defined by a function into the one below it and adds no primitive
of its own, so trace equivalence has one definition and every law is inherited.

| #   | Rung        | What it is                                                                                            | Home                                     |
| --- | ----------- | ----------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| 0   | `Term`      | finite syntax, `decEq`, the optimizer passes                                                          | `../mealy-kernel/`, built                |
| 1   | `Machine`   | the record over arbitrary types; trace equivalence, congruence, the laws                              | `../mealy-kernel/`, built                |
| 2   | ports       | the ledger's SHAPE as a function into `Machine`                                                       | a sister Lean library                    |
| 3   | groups      | lockstep is rung 1's combinators; an interleaved group is a `Machine` (CLOSURE, SCHEDULE)             | deferred: one machine is enough for this |
| 4   | TEA program | `init`, `update`, `subscriptions`, `view`, with a function to rung 2                                  | a sister Lean library                    |
| 5   | the loop    | dispatch, tags and replies, written as a `Machine` whose inputs are arrivals; the queue is the pump's | a sister Lean library                    |
| 6   | traces      | rung 5 run on generated inputs, written as JSON lines in the spec's schema                            | exporter in Lean; files under `/spec/`   |
| 7   | bindings    | Python and TypeScript implementations that replay rung 6's files                                      | `/python/`, `/typescript/`               |

The bridge changes material at rung 6: below it are definitions and proofs,
above it an implementation is tested against the traces, never proved equal.

## Decisions taken for this plan

Agent-signed; each is cheap to reverse before wave 2 lands.

- The example is the pausable canvas, not Elm's counter with HTTP. It exercises
  an edge-input (a key-down), a level-input (the clock), and two level-outputs
  (interest in the frame loop, and the uniforms the shader draws from).
- A route is a string path in the trace. A binding may dress it as a
  constructor.
- The Python and TypeScript cores are ported from `/spikes/integrated-python`
  and `/spikes/integrated-typescript`, which stay untouched.

## Waves

- [ ] Wave 1: [the prose spec][w1], with the trace schema and the example stated
      in it (`/spec/`). Then the kernel session reviews it, and the rungs it is
      asked to build, before anything is briefed on top. The unit closes on the
      owner's review: the owner believing the spec is a success criterion.
- [x] Wave 2, in parallel: [the Python binding][w2p] and its replay harness
      (done); [the TypeScript binding][w2t] and its replay harness (done); and
      the kernel session's Lean, in the four units [its review][w1k] proposed,
      in order:
  - [x] [rungs 2 and 4][w2a], typed, with the canvas and the asker defined
  - [x] [rung 5's `step`][w2b], reproducing both hand-written traces
  - [x] [the loop as rung 1's combinators][w2c] around the program, proved
        equivalent to `step`, and the invariants
  - [x] [rung 6][w2d]: the exporter and the generated traces
- [x] Wave 3: [the canvas example][w3] in TypeScript on a real page (key-down,
      frame loop, a drawn canvas), and a page of prose mapping it onto
      `my-own-shadertoy`'s `apps/bukzor-shadertoy/src/pages/canvas/keys.ts`.
- [ ] Wave 4: the owner's review of 2026-12-04, carried into the Python first,
      since Python is what the owner reads. [The Python follows the
      review][w4p] (done), and [the ledger takes the owner's answers][w4l]
      (done). Then [the owner walks the Python][w4w], with a session of their
      own, before anything copies its shapes. Then counter-plus-HTTP in Python,
      on the interface that walk leaves, with the size comparison against
      Elm's.
- [ ] Wave 5: the spec's prose and its hand-written traces follow the Python.
      The kernel session reviews the change against the Lean.
- [ ] Wave 6, in parallel: the Lean follows and regenerates the traces; the
      TypeScript binding and its page follow.
- [ ] Wave 7: the owner walks the pump and the trace format, the rest of wave
      1's review, with a session of their own.

What the review leaves owed, site by site, is `/.claude/todo.md`.

## Success criteria

- The trace files are produced by the Lean loop, with `lake build` and
  `lake test` passing and no `sorry`.
- The Python and TypeScript bindings each replay every trace file exactly.
- The owner can read the prose spec and the Python, and believes the canvas
  example solves the keyboard problem.

[w1]: kernel-to-tea-bridge.kb/2026-12-02-001-prose-spec.md
[w1k]: kernel-to-tea-bridge.kb/2026-12-02-002-kernel-reviews-spec.md
[w2a]: kernel-to-tea-bridge.kb/2026-12-02-003-lean-ports-and-program.md
[w2p]: kernel-to-tea-bridge.kb/2026-12-02-004-python-binding.md
[w2t]: kernel-to-tea-bridge.kb/2026-12-02-005-typescript-binding.md
[w2b]: kernel-to-tea-bridge.kb/2026-12-02-006-lean-loop-step.md
[w3]: kernel-to-tea-bridge.kb/2026-12-02-007-canvas-page.md
[w2c]: kernel-to-tea-bridge.kb/2026-12-02-008-lean-loop-laws.md
[w2d]: kernel-to-tea-bridge.kb/2026-12-02-009-lean-trace-exporter.md
[w4p]: kernel-to-tea-bridge.kb/2026-12-04-010-python-follows-the-review.md
[w4l]: kernel-to-tea-bridge.kb/2026-12-04-011-ledger-takes-the-owners-answers.md
[w4w]: kernel-to-tea-bridge.kb/2026-12-04-012-the-owner-walks-the-python.md
