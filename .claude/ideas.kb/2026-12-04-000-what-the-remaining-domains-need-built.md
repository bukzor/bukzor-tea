# What the remaining domains need built

> [!DRAFT] agent-authored 2026-12-04 by session `mvc-domain-gaps`
> (`d92bb7b9`), vetoable. Not in the ledger. Read from both ledgers,
> `spec/README.md`, both pumps and `Tea/`; no build or replay was re-run.

Read before the design was reshaped in the Python (from 2026-12-05): an item
that names a level-input, a reply or the trace format is re-read against the
Python before it is used.

"The core" is the Lean `Machine` record and its laws, the Lean `Tea` library,
the spec (data, program, loop, pump rules, trace format) and the two bindings.
The remaining domains of DOMAINS are games, 3D, embedded, CLI, networking and
shaders.

## 1. Mere technology: buildable today, core untouched

1. Adapters and interpreters for argv, stdin, signals, stdout, files (CLI)
2. TUI screen reconciler (CLI)
3. Fixed-timestep adapter: ticks as messages, the interpolation fraction as a
   level-input (games, 3D)
4. Gamepad, pointer and key adapters (games, 3D)
5. Draw-list reconciler, one-shot sound interpreter (games)
6. Rollback and time travel: save states and re-step, since step is pure (games)
7. Resource-owning reconciler for a GPU device, buffers and pipelines; the
   TypeScript reconciler already receives `next` and `prev` (3D)
8. Scene-graph diff (3D)
9. C binding of one program: structs, tagged unions, a pump, a replay harness
   (embedded)
10. Pin, PWM and hardware-timer reconcilers; UART interpreters (embedded)
11. Socket and timer adapters; one protocol connection as a program (networking)
12. A property-tested or model-checked machine, with Hypothesis or TLA+ (all)

## 2. Core additions: design chosen, nothing existing changes meaning

13. Any number of named level-outputs, each reconciled at its own rate. Touches
    the program type and the pumps; Lean's `Ports` already allows it. (games,
    3D, embedded)
14. Lockstep groups in the bindings. Touches the spec and the bindings; Lean has
    the combinators and the congruences. (games, embedded)
15. Interleaved groups: mailboxes, routes, the schedule as an input. Touches
    Lean, the spec, the trace format and the bindings. The largest single piece
    on this list. (networking, UI)
16. Run-time membership: the set of running members as a level-output. Sits on
    15 and 18. (networking)
17. A declared bound on commands per step. Touches the program type. (embedded)
18. Stop: a machine ending its own run, its level-outputs withdrawn. Touches the
    spec, the Lean loop and the pumps. (CLI, networking)
19. Recording a large level-output by its hash, and a level-input only when it
    is read. Touches the trace format. (games, 3D)

## 3. Core modifications: something built changes, each behind a decision

20. Floats in `Data`. The spec's `Data` has none: integers up to `2**53 - 1`
    only. Changes data, equality, the trace format and the Lean `Data` proofs.
    To decide: fixed point only, bit-exact floats, or hashes over quantized
    values. The only item that reaches back into what is proved and traced.
    (games, 3D, shaders)
21. Failure, restart and incarnations. The spec says a program's functions are
    total; a reply needs an incarnation, so that an old one cannot match a new
    tag. Nothing to decide: the ledger chose fail-stop (FAIL_POLICY), and the
    TypeScript pump already does it, unspecified. (networking, embedded)
22. A bounded input queue. Changes pump rule 1, "whatever happens is appended",
    and exactly-once delivery. To decide: on overflow, drop, block or fail.
    (embedded, networking)
23. Cancellation, and "every request gets an outcome" (CANCEL_FATE). Changes
    the loop's `pending` and pump rule 3. To decide: cancel or not; a timeout of
    the machine's own or a guarantee of the runtime's. (networking)

## 4. Decisions with nothing to build yet

24. Delivery between nodes over a real network. Recommended: a link is an
    interpreter and an adapter, never a wire inside a group. Loss is then the
    world's behavior, exactly-once stays true inside a node, and this becomes
    item 11.
25. A shader as a machine in its own right. Recommended: decline for now. A
    shader stays the target of a level-output, which works today; revisit after
    item 20.

## 5. New theory: needed for proofs, not for running

26. Equivalence up to skipped level values (TIMING_RELATIONS). (all)
27. Schedule independence for interleaved groups (INTERLEAVED_AS_SCHEDULED).
    (networking)
28. Liveness under a fair schedule (LIVENESS). (networking)
29. The runtime rules as predicates over traces (RULES_AS_TRACE_PREDICATES).
    (all)
30. Finite kernel-terms compiled to C (FINITE_CODEGEN). Optional. (embedded)

## Reading it

- Twelve of thirty items are plain technology. A CLI and a first game with
  integer state need only those.
- The core work is seven additions and four modifications. Decide item 20
  before more traces accumulate.
- Networking carries items 15, 16, 21, 22, 23, 27 and 28.
- The Mealy basis blocks none of it. BASIS_FIT's disconfirmer names 27 and 28
  and omits 26, which is the one nearest to TEA, since TEA's view is a level.
