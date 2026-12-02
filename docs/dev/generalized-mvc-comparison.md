# The generalized-MVC ledger, compared with the other two efforts

> [!DRAFT] agent-authored 2026-12-02, vetoable. Every claim below is a reading
> of prose, not of code. Read: `SPEC.md`, `claims.md`, `claims.kb/` index files,
> `design-space-exploration.md`, and the Mealy project's `CLAUDE.md`,
> `docs/decisions.md`, `convergence.md` and `docs/user-prompts.md`. Not read:
> any Lean source, spike code, individual decision candidates, `docs/laws.md`.

[The generalized-MVC ledger](claims.kb/generalized-mvc.md) was written in a
session that was told not to read the rest of this repo, so it is an independent
derivation. This file compares it with the two efforts already here.

- The TEA spec (`SPEC.md`, `claims.kb/`, twenty spikes in TypeScript and
  Python): a runtime contract. It is an actual TEA, with commands, subscriptions
  and handlers, and is at the stage of ruling on D1 to D4.
- The Mealy kernel (`mealy-machine-discussion/`, Lean 4): a component algebra of
  four combinators (`arr`, `seq`, `par`, `loopD`) over finite types, with trace
  equivalence, `normalize_correct` and pass soundness proved. It has no effects,
  no I/O and no runtime.

## Vocabulary map

| generalized-MVC ledger | TEA spec                                           | Mealy kernel                      |
| ---------------------- | -------------------------------------------------- | --------------------------------- |
| `component-state`      | Model                                              | register type `s` of `loopD`      |
| `step-fn`              | `update`                                           | `step` of `stateTy`/`init`/`step` |
| `edge-input`           | Message                                            | input `a`                         |
| `edge-output`          | Command                                            | output `b`                        |
| `level-output`         | `subscriptions(model)` and `view`                  | none                              |
| `level-input`          | none (D4 is the open question about it)            | none                              |
| `replay-trace`         | Q3 hook: message, model before and after, commands | `run`: input list to output list  |
| `lockstep`             | none                                               | `seq`, `par`, `loopD`             |
| `interleaved`          | F6 and F8: a tree of children, one serial queue    | none                              |

## Where they converge

- **Effects are data.** F3 and F4 are the ledger's `edge-output` and
  `level-output`. D-005 (`Fn` is data) and the D1 front-runner (first-order
  commands) both defunctionalize so that terms can be inspected, compared and
  serialized.
- **Subscriptions are reconciled.** F4's "the runtime diffs it after each
  update" is the ledger's reconciliation of a `level-output`. The spec treats
  `view` and `subscriptions` as two mechanisms; the ledger unifies them, which
  supports its claim that TEA is the edge-input-only special case.
- **Conformance is trace equivalence.** D-007 (`m ≈ n` iff `run` agrees on every
  input list) is the ledger's `replay-trace` rule with the quantifier left open.
  Plausible checking a law is the ledger's Hypothesis plan. Q3 is the in-process
  form of the ledger's trace schema.
- **Portability with some loss of type safety.** The Python spikes (u8, u9) test
  which of T1 to T3 survive in Python, which is the ledger's PORTABLE claim
  under test.
- **Fail-stop with restart.** The D3 front-runner is compatible with the
  ledger's supervision and restart story.

## Where they sharpen or contradict the ledger

1. **D4 is the ledger's `level-input`, answered the TEA way.** The front-runner
   makes a synchronous read a command with a reply message. That is the encoding
   the ledger calls TEA's restriction. It replays correctly, because the reply
   is a message. It does not sample atomically a value that should not be
   queued, such as a sensor or a clock. The ledger should say when each encoding
   is right.
2. **D-003 beats the ledger's lockstep rule.** The ledger states "cycles delayed
   one tick" as a convention. The kernel has no bare `loop` and merges delay
   into `loopD`, so a combinational cycle cannot be written. The ledger should
   adopt that wording for `lockstep`.
3. **The kernel is finite-state.** D-004 and D-014 restrict types to `unit`,
   `sum` and `prod`. The ledger's components need unbounded state (pending
   requests, strings, maps). Nothing read bridges the two, so the kernel proves
   the finite-state core, not the whole component layer.
4. **Reconciliation needs identity, and the ledger assumed it.** CONVERGE says
   the runtime keeps a `level-output` current by diffing. D2 (structural
   identity versus keys) shows that needs a decidable sameness. It fails for
   non-comparable outputs such as a GPU pipeline; hypothesis 10 found that a
   subscription owns that resource.
5. **Re-entrancy is a rule the ledger omits.** Spike findings 7 and 8: a
   synchronous reply from a handler enqueues into the running drain, and
   `update` must not run in the adapter's stack. The ledger's SERIAL rule should
   say so.
6. **Cancellation and unanswered commands.** Hypothesis 9 (held): a command that
   never replies has no completion signal, and replies after cancel or stop have
   no stated fate. The ledger's corrected edge-output claim, which dropped
   at-most-once, has the same hole.

> [!DRAFT] agent-authored 2026-12-02, vetoable: an inference, not a finding.
> With D-014's sums an `edge-input` could be `sum unit a` (absent or present)
> and a `level-input` plain `a`, so the kernel could host four-port components
> with no new constructor. Untested; nothing in the Mealy docs claims it.

## What only the ledger has

- Edge versus level as the primary split, with the restart rule that
  `edge-output`s are never replayed and `level-output`s are re-derived.
- `lockstep` nested inside `interleaved`. The kernel is only lockstep, and the
  spec is one serial queue.
- BEAM-style actors and supervision as a composition mode.
- A language-neutral JSON trace for conformance across Python and C. The spec's
  acceptance test is a list of TypeScript programs and their properties.
- Shaders and C as targets. `SPEC.md` has a DOM-free core and no embedded story.

## Conclusions

- The three pieces stack. The kernel is the ledger's `MACHINE` plus `lockstep`,
  proved. The spec is the ledger's `IO` plus a single-queue `interleaved`
  runtime, specified and spiked. The ledger is the only frame with the level and
  edge split.
- The strongest support for the ledger is D4: the spec already carries the
  question that `level-input` answers.
- Three ledger claims want amending against this evidence: the `lockstep` cycle
  rule (item 2), SERIAL (item 5) and CONVERGE (item 4). Not yet done.
- One gap stays open and is not to be filled by guessing: how infinite-state
  components connect to a finite-type kernel (item 3).
