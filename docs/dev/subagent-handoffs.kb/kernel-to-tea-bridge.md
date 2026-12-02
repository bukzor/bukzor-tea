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

| #   | Rung        | What it is                                                                                               | Home                                     |
| --- | ----------- | -------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| 0   | `Term`      | finite syntax, `decEq`, the optimizer passes                                                             | `../mealy-machine-discussion/`, built    |
| 1   | `Machine`   | the record over arbitrary types; trace equivalence, congruence, the laws                                 | `../mealy-machine-discussion/`, built    |
| 2   | ports       | the ledger's SHAPE as a function into `Machine`                                                          | a sister Lean library                    |
| 3   | groups      | lockstep is rung 1's combinators; an interleaved group is a `Machine` (CLOSURE, SCHEDULE)                | deferred: one machine is enough for this |
| 4   | TEA program | `init`, `update`, `subscriptions`, `view`, with a function to rung 2                                     | a sister Lean library                    |
| 5   | the loop    | queue, dispatch, replies, reconciliation, written as a `Machine` whose inputs are dispatches and replies | a sister Lean library                    |
| 6   | traces      | rung 5 run on generated inputs, written as JSON lines in the spec's schema                               | exporter in Lean; files under `/spec/`   |
| 7   | bindings    | Python and TypeScript implementations that replay rung 6's files                                         | `/python/`, `/typescript/`               |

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
- [ ] Wave 2, in parallel: the kernel session's Lean, one unit per rung in order
      (2, 4, 5, then 6 with the trace files); the Python binding and its replay
      harness; the TypeScript binding and its replay harness.
- [ ] Wave 3: the canvas example in TypeScript on a real page (key-down, frame
      loop, a drawn canvas), and a page of prose mapping it onto
      `my-own-shadertoy`'s `apps/bukzor-shadertoy/src/pages/canvas/keys.ts`.

## Success criteria

- The trace files are produced by the Lean loop, with `lake build` and
  `lake test` passing and no `sorry`.
- The Python and TypeScript bindings each replay every trace file exactly.
- The owner can read the prose spec and the Python, and believes the canvas
  example solves the keyboard problem.

[w1]: kernel-to-tea-bridge.kb/2026-12-02-001-prose-spec.md
