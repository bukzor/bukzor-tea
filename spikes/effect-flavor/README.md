# effect-flavor: does Addendum A.3 compile and behave?

Versions: `effect` **4.1.6** (the current release; the spec's sketches say v3),
TypeScript 7.0.2, Node 22.21. Also checked against `effect` 3.22.5 (below).
Reproduce everything: `pnpm install && pnpm exec tsc --noEmit && pnpm test`
(17 tests, all pass).

## Answers

**1. What had to change.** One identifier on v4: `Effect.async` is now
`Effect.callback`. `fromEffect`, `fromStream`, `ManagedRuntime.runFork`,
`Fiber.interrupt` and `Stream.runForEach` compile unchanged under strict
TypeScript. On v3.22.5 the A.3 text compiles verbatim (`Effect.async`). Final
code: `src/effect.ts` (A.3 + that rename); A.1 types verbatim in
`src/core-types.ts`.

**2. Cancellation works, and is synchronous on v4.** Calling the returned
`Cancel` interrupts the fiber and runs its finalizers, for both `fromEffect`
(`Effect.ensuring`) and `fromStream` (`Stream.ensuring`); no reply is made
afterwards. On v4 the finalizer has already run when `cancel()` returns
(`runFork` runs synchronously until it suspends); on v3 it ran a tick later
(checked by hand, `trash/v3`). Do not promise synchronous teardown in the spec.
`toEffect`: interrupting the Effect calls the plain handler's cancel exactly
once; a normal reply never calls it. All in `test/effect.test.ts`.

**3. D3, compile time: yes. Defects: swallowed, which refutes the spec text.**
`Effect.fail("nope")` and `Effect.tryPromise(...)` are rejected, with readable
messages ending `Type 'string' is not assignable to type 'never'.` and
`Type 'UnknownError' is not assignable to type 'never'.` (asserted with
`@ts-expect-error`). But a throw inside `Effect.sync` is a defect: the fiber
dies, `reply` is never called, and **nothing is logged or thrown** (v4 and v3
both; `test/defects.test.ts`, `test/fixtures/defect.ts`). The hypothesis "a
throw is a defect and propagates" is false for A.3 as written: the command just
never completes. `src/effect-defects.ts` fixes it with a fiber observer that
rethrows the cause from a microtask (uncaught exception, like a throw in a plain
handler); same signatures, ~10 lines. Recommend the spec adopt that or an
`onDefect` option.

**4. Reply after cancel.** In `fromEffect`/`fromStream` on v4, no: resolving the
underlying promise and calling `cancel()` in the same tick yields no reply, and
a reply that calls `cancel()` on an asynchronous stream stops further replies.
Plain handlers have no such guarantee (a plain handler that ignores cancel
still replies; `plainStore` returns no cancel at all). So the guard belongs in
the core (drop replies from a cancelled or stopped entry), not in adapters.
Related: a source or handler may reply synchronously, before the core holds its
`Cancel` (`Stream.make(1,2,3)` replies 1,2,3 before `src()` returns even if
`reply` calls cancel). The core needs a "stopped" flag set before the Cancel
exists. Not tested: reply racing `stop` under the real runtime (no core yet).

**5. Round trip** `fromEffect(runtime, toEffect(plain))` preserves reply and
cancel (cancel called once, no late reply). Tested with a timer-based handler.

**6. Same command, plain and Effect, one test body.** `src/store-types.ts`
(command, reply, shared `apply`), `src/store-plain.ts` (promises),
`src/store-effect.ts` (`Effect.try` + `Effect.catch(Effect.succeed)`). One
`conformance(name, make)` body in `test/conformance.test.ts` passes against
both, including failure-as-reply on an empty key.

**7. P5 bundle claim.** Held, with one condition. esbuild (`--bundle
--minify`): plain entry 257 bytes, no occurrence of "effect"; the Effect entry
95.5 kB. A barrel that re-exports both packages still tree-shakes to 248 bytes
because `effect` declares `sideEffects`. But if any module on the plain path
does top-level work with Effect (`export const rt = ManagedRuntime.make(...)`),
the plain bundle grows to 56.7 kB. So the split must be separate packages and
the flavor adapter must have no module-level effect. Commands:
`pnpm exec esbuild src/entry-plain.ts --bundle --minify --format=esm --outfile=trash/bundle/plain.js`.

**8. Version matters, mildly.** v4 renames `Effect.async` to `Effect.callback`,
`Fiber.interruptUnsafe` replaces v3's `unsafeInterruptAsFork`, `Effect.catch`
replaces `catchAll`, and `Exit.hasInterrupts` does not exist in v3. P6 (`toEffect`)
and a peer range of `effect` need to name which major; one source cannot span both.

## What I would change in the spec

- A.3: `Effect.callback` (v4) or state "v3"; add defect surfacing; drop any
  implication that teardown is synchronous.
- D3 / hypothesis 6: a throw inside an Effect handler is not propagated today;
  decide the policy and make the adapter implement it.
- F9: the core guards late replies and handles replies before the Cancel exists.
- P5: add "no module-level Effect use" to the flavor package's rules.

## Not tested

IndexedDB itself; the real core runtime; `Layer`-provided services (only
`Layer.empty`); runtime disposal; Effect 4 beta/other minors; browsers.
`trash/v3/` (gitignored) holds the v3 copy used for the compatibility notes.
