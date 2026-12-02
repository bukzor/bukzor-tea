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
  - spikes/integrated-typescript/README.md # an earlier loop: tooling and lessons, not the design
  - ../my-own-shadertoy/apps/bukzor-shadertoy/src/pages/canvas/keys.ts # where this code is headed, with the `./app` it imports
---

# `/typescript/`: the binding the owner will use, and its replay harness

**Parent:** [the bridge plan][plan] (wave 2)

## Problem Statement

Implement `/spec/` in TypeScript: the data, a program, the loop's `start` and
`step`, a pump, the two example programs, and a harness that replays every file
under `spec/*/traces/` by the spec's procedure.

The owner's acceptance case is a keyboard problem in their app
`my-own-shadertoy`: `keys.ts` turns a key-down into a command and stops at a
`run(command)` with no body. A later wave puts the canvas example on a real
page and maps it onto that file. This unit is what that wave builds on, so
shape the pump so a browser page can supply its parts (a key adapter, a clock,
a `requestAnimationFrame` reconciler, a drawing reconciler) without touching
the core, and so that it reads naturally to the author of `keys.ts` and
`./app`. No browser code in this unit: the pump is exercised here with fakes.

A Python binding is being written in parallel by an agent who cannot see your
code; you agree only through the spec and its traces. The spec governs.
`spikes/integrated-typescript/` is a loop built for an earlier design: take its
tooling (`pnpm`, `tsc --noEmit`, `node --test` on `.ts` files) and whatever it
learned, and do not port its shape. The spikes stay untouched.

Equality is the spec's, not `===`. Types may be narrower than `Data` where that
helps the program's author; a trace still shows the data.

Where the spec is silent, ambiguous or wrong, that is this unit's most valuable
finding: say so in Open Questions, with what you chose. Do not edit `/spec/`.

**Checks:** the harness passes on every trace, and fails with the spec's report
on a trace you corrupt by hand; `tsc --noEmit` is clean under `strict`.

**Scope (only these files):** `/typescript/` (new), and this file's sections
below.

## Steps

- [x] Tooling: `package.json`, `tsconfig.json`, lockfile
- [x] Data, program, loop, the two examples, and the replay harness, red then green on every trace
- [x] The pump, exercised with fakes
- [x] Checks: a hand-corrupted trace, `tsc --noEmit`; this record

## Decisions

Agent-signed, vetoable.

- The in-memory `Arrival` and `Sent` are the trace's own shapes (`{dispatch}`, `{reply}`, `null`; `{tag, reply, request}`), so the harness passes `edge_in` to `step` unchanged. Only `Output.edgeOut` is renamed, to camelCase.
- `Program<State, M, L, Subs, View>` narrows every port; a `Cmd`'s `reply` must be one of `M`'s routes. `key("toggle")` dresses the route, and `Key` is `keys.ts`'s `Command` less `noop`, so its `run` becomes `app.dispatch(key(command))`.
- "Appending never calls `step`" is taken literally: an append only queues and asks a host-supplied `schedule` (default `queueMicrotask`) for one drain. Two things follow. A part may close over the pump (`() => app.refresh()`), because nothing runs inside `pump()`. And a throw lands in the scheduler's task, the host's uncaught-error report, never in the adapter's `try`: the spike's finding 1 is solved with no `onFailure` callback.
- Reconcile once the queue is empty (TEA's schedule, which the ledger allows and warns can starve under a flood). A reconciler is called only on a difference, as `(next, prev)`.
- Any throw during a drain (from `step`, an interpreter or a reconciler, or a command with no interpreter) is fail-stop: drop the queue, withdraw, rethrow, then drop every later append.
- The harness does not re-check a trace's form; `spec/validate-trace.py` does.

## Open Questions

Spec findings, each with what I chose. None blocks this unit.

1. Who guarantees a reply's value fits its route? The spec makes `update` total over "any other message", but a reply's value comes from an interpreter, and a narrow `M` then needs one cast (`step`'s `as M`). I trust the interpreter as I trust an adapter. The asker given `Reply(1, "x")` would set `total` to a string.
2. "An interpreter for each kind of request": the spec never says what a request's kind is. I took one `interpret(request, answer)` function, and the host dispatches inside it.
3. FAIL_POLICY's "level-outputs are withdrawn" does not say what a reconciler sees. I chose `next === undefined`.
4. The ask trace's lines 6 and 7 cannot catch a loop that delivers an unowed reply, as long as it delivers it on a route the program ignores. A mutant that keeps `pending[2] = "/"` survives every test, because a total `update` ignores `"/"`. The spec's procedure compares outputs only, so "dropped" is only observable as "no accepted message resulted".

## Final report

**Checks.** `pnpm check` (`tsc --noEmit`, strict and more) is clean. `pnpm test` passes 8 of 8: both traces replay exactly, a guard test confirms every trace directory has a program and every program a trace, and the pump runs with fakes for the clock, the frames, the draws, the interpreter and the scheduler. A hand-corrupted trace (`trash/ts-binding/ask/traces/corrupt.jsonl`, with line 4's reply value 10 changed to 11) fails with `corrupt.jsonl:4: view differs`, then `trace: {"total":24}` and `step: {"total":25}`, and exit status 1. Each test was seen red before it went green. Mutation (`trash/ts-binding/mutate.py`): 15 of 16 mutants are killed, and the survivor is Open Question 4.

**Where.** `typescript/` (the README maps each spec section to its file). Commits: the tooling, then the core and the harness, then the pump, then this record with the README.

**Deviations.** I added `typescript/README.md`, which is inside the scope. There is no browser code. I did not read `/python/`.

**What I would remove or simplify.** The two "totality" fall-throughs in `canvas.ts` and `ask.ts` guard only data that the types already exclude. Keep them only if the spec keeps question 1's clause. Five type parameters on `Program` is heavy. `Subs` and `View` exist so that wave 3's reconcilers are typed, so drop them if that wave does not use them.

[plan]: ../kernel-to-tea-bridge.md
