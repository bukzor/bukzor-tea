# runtime-loop: the semantics of the loop, and whether it fits the budget

The loop is [`run.ts`][run], written for the first-order branch of D1. Every
claim below is pinned by a test in [`run.test.ts`][tests] or
[`run-elm.test.ts`][elmtests]. To reproduce all of it:

    cd spikes/runtime-loop && pnpm install && node --test && pnpm exec tsc --noEmit

## Answers

**Against the hypotheses first.**

- **Hypothesis 8 is half wrong.** A synchronous drain does cover all of the
  ordering, and nothing about ordering needs `queueMicrotask`. But a synchronous
  drain runs `update` inside the stack of whichever handler or source called
  `reply`, so a bug in `update` turns into an exception in adapter code. The
  common idiom `promise.then(reply).catch(fallback)` catches it. The fallback
  reply is then dropped by the at-most-once guard, so the bug disappears
  completely: the model does not change and nothing is logged (test
  `microtask:`). One use of `queueMicrotask` is justified: rethrowing such an
  error outside the adapter's stack.
- **Hypothesis 6 leaves the loop in a state that is consistent but stale, not
  a clean one.** If `update` throws, the model keeps its last good value and the
  bad message is consumed. Messages behind it stay queued until some unrelated
  dispatch drains them. Subscriptions are not reconciled and render is not
  called. If a handler throws, the model has already advanced and been
  observed, the rest of that command's batch is skipped, and render is not
  called. In both cases the exception goes to whoever called `dispatch`, which
  is often a handler (tests `failure:`).
- **F4 and F8 conflict, and F8 is the right one.** Subscriptions are reconciled
  once per drain, not once per update: three queued messages give one reconcile
  and one render. "Once the queue is empty" means per drain, though. Three
  `dispatch` calls from outside a drain give three renders (tests `ordering:`).
- **Two bugs came up while writing the loop.** A spec this short does not
  warn against either, and each needed a test. (1) A handler that replies
  synchronously does so before its `cancel` has been assigned, which raised a
  TDZ `ReferenceError`. (2) A source that replies during its own start used to
  let render see the model from before that reply. The fix re-checks the queue
  after reconciling.

**Ordering, as implemented.** `dispatch` enqueues the message. If no drain is
running, it drains. A drain processes the messages one at a time: `update`,
then `observe`, then the handlers, in that order. A synchronous reply is queued
behind the message being processed. When the queue is empty, the drain
reconciles subscriptions. If a source replied while starting, it goes back to
processing messages. Otherwise it renders. A dispatch from inside `render` is
processed after `render` returns, and `render` runs again.

**Subscription identity (hypothesis 5) holds, and it is cheap.** The `key`
function is 6 lines (JSON with sorted keys) over `[tags, leaf]`. That is less
than D2's "about 15". Key order does not matter, and a change of parameter
stops the old source before starting the new one. The weak points:

- Values outside JSON collide or throw. `NaN` and `null` are the same key, and
  so are `-0` and `0`. Every `Date` is the same key, and so is every `Map` and
  every function. A `BigInt` throws, and `{x: undefined}` is not the same key
  as `{}`.
- Two children asking for the same source get two instances, because their
  tags differ. That is correct, and it costs one listener per child.
- Two identical tagged subscriptions, for example list items with no index in
  their tag, collapse to one instance. Each event then produces one message
  rather than two.

**Lifecycle (hypothesis 9) holds.** F9 needs four pieces of bookkeeping:

1. A set of cancel functions, holding only handlers that returned one.
2. A `done` flag on each command, which enforces at-most-once replies and
   drops a second reply.
3. An `on` flag on each source, which drops replies once its subscription has
   stopped.
4. A `stopped` flag on the instance, which drops replies and dispatches after
   `stop`.

A command that never replies but returned a cancel holds its entry until
`stop`. Nothing signals completion other than a reply. Calling `stop` from
inside `render` ends the drain. Instances share nothing.

**Q3 holds.** A single `observe({msg, before, after, cmd})` hook is enough. The
logged messages, after a JSON round trip, rebuild the final model through
`update` with no handlers, even when replies arrived out of order. This works
because every reply becomes a message. Under the first-order branch, commands
are logged as plain data.

**Q1: 134 lines as written, of which 9 are type declarations.** Prettier
formats it to 153. The test-only accessors on the handle (`model`, `live`,
`inflight`) take one of those lines. The public types are another spike's
work. T2's recursive leaf-tag extraction plus generic `Program`, `Handler` and
`Source` types are plausibly 40 to 70 lines. My estimate is about 210
prettier-formatted lines, so 200 is realistic only if the types stay under 50
lines.

**The Elm-style branch changes 24 of the 134 lines and adds 1.** Prettier
formats it to 169 lines, 16 more than the first-order version. See
[`run-elm.ts`][elm], and `diff run.ts run-elm.ts` for the change. The renaming
is mechanical. Two changes are not:

- A live subscription must take on the newest closures at each reconcile.
  Otherwise it routes replies through the function it started with, which may
  have captured an old model. The test goes red when the refresh line is
  removed.
- Keys become mandatory, and two maps that share a key collapse without any
  warning: one child stops receiving its events.

## What I would change in the spec

- **F8.** State that reconcile and render happen once per drain. A source may
  reply while it starts, and render only ever sees a model with an empty queue.
  Drop "after each update" from F4.
- **F7.** The core does not need `queueMicrotask` for ordering. Keep it only
  for reporting errors: an exception from `update`, or from a handler while it
  runs inside `reply`, is rethrown outside the adapter's stack. That stops
  adapter `catch` blocks from swallowing program bugs.
- **D3.** Make a throw from `update` or from a handler stop the instance
  (fail-stop) rather than leave it stale. That costs about 3 lines: `stop()`,
  then rethrow. This matches hypothesis 6's "a throw is a defect". I have not
  implemented or tested it.
- **F2 and D2.** Define "data" as JSON values: no `NaN`, `-0`, `undefined`
  fields, `Date`, `Map` or `BigInt`. Structural identity is then exact.
- **F9.** Say that replies after `stop`, or after their subscription stops, are
  dropped, and that a handler replies at most once and should return a cancel
  function only if it can still reply.
- **F6.** Namespace the core's wrapper tags, for example `tea/batch`. As
  written, `none`, `batch` and `tag` are reserved, and a user command named
  `batch` would be misrouted.

## Not tested

- Any of the types (T1 to T3): the interpreter tables are loose, and a missing
  interpreter is a runtime throw.
- A `render` or `observe` that throws.
- A source whose start throws partway through a reconcile. During `run`, this
  would leak the sources already started, and no handle would be returned.
- Performance, the DOM, real adapters, and the Effect flavor.

[run]: run.ts
[tests]: run.test.ts
[elm]: run-elm.ts
[elmtests]: run-elm.test.ts
