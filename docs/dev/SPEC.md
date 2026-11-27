# @bukzor/tea — specification

Status: draft. Open decisions are listed in [Decisions](#decisions) and block
the design of the command and subscription types.

## Purpose

A tiny runtime that turns a pure description of a program (state, messages,
outputs, inputs) into a running one, with all impurity confined to interpreters
registered at the edge.

The pattern is The Elm Architecture: `update` is a Mealy machine (state and
input in, state and outputs out), and this package is the loop that drives it.

## Terms

| Term           | Meaning                                                                                                                    |
| -------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Program        | The pure description the user writes: `init`, `update`, `subscriptions`, and optionally `view`.                            |
| Model          | The program's state.                                                                                                       |
| Message        | A value describing something that happened. The only input to `update`.                                                    |
| Command        | A value describing an output the program wants performed.                                                                  |
| Subscription   | A value describing an input source the program wants to listen to.                                                         |
| Handler        | An interpreter that performs a command.                                                                                    |
| Source         | An interpreter that runs a subscription: given a description and a reply callback, it starts, and returns a stop function. |
| Reply          | The value a handler or source produces. How a reply becomes a message is decided by D1.                                    |
| Core           | The `@bukzor/tea` package itself.                                                                                          |
| Adapter        | A separate package that provides handlers, sources, or a view binding.                                                     |
| Flavor adapter | An adapter that lets handlers and sources be written in another effect system, such as Effect.                             |

## Functional requirements

- **F1. Pure program.** A program is `init`, `update` and `subscriptions`, all
  pure functions. `view` is optional.
- **F2. Messages are data.** A message type is a discriminated union with no
  functions inside.
- **F3. Outputs are data.** `update` returns the next model plus commands. The
  runtime hands each command to a handler; the program never performs one.
- **F4. Inputs are data.** `subscriptions(model)` returns a description of what
  the program is listening to. The runtime diffs it after each update, starting
  and stopping sources to match.
- **F5. Open interpreters.** Users can add a handler or a source without
  changing the core.
- **F6. Composition by mapping.** Commands and subscriptions each have `map`,
  `batch` and `none`. Embedding a child program needs nothing else, and it works
  at any depth.
- **F7. View-agnostic, DOM-free.** The view's type is a parameter, rendering is
  a callback, and a program can run headless. The core uses no DOM APIs: it
  needs only the language and `queueMicrotask`, so it runs unchanged in a worker
  or in Node. A frame loop is a subscription, provided by an adapter.
- **F8. Defined ordering.** Messages are processed one at a time, in dispatch
  order, with no re-entrancy. Subscriptions are reconciled, and `render` is
  called, only once the queue is empty. The core does nothing more about render
  timing; coalescing renders to one per frame is the render callback's job.
- **F9. Lifecycle.** `run` returns a handle with `dispatch` and `stop`. `stop`
  tears down every live subscription and cancels every in-flight command whose
  handler returned a cancel function. Multiple instances can coexist, with no
  globals.
- **F10. Composable handler sets.** Handlers and sources from several packages
  combine into one set that is passed to `run`.
- **F11. Style-neutral.** The core places no constraint on how `update` is
  written, such as a required matching or immutability helper. The runtime never
  mutates a model.
- **F12. Opaque to the core.** The core never inspects the payload of a command
  or subscription beyond what routing requires, and never runs an effect itself.
  Everything impure happens inside a handler or source.

## Typing requirements

- **T1. Exhaustive messages.** Adding a message variant is a compile error in
  every `update` that doesn't handle it.
- **T2. Exhaustive interpreters.** The program's command and subscription types
  determine which handlers and sources `run` requires. A missing one is a
  compile error. The check applies to the combined set from F10.
- **T3. Inference first.** No `any` in the public API. User code rarely needs
  annotations beyond the model and message types.

## Quality requirements

- **Q1. Size.** One file, zero runtime dependencies, under a line budget
  (target: 200 lines). Type-only dev dependencies are allowed, provided none of
  their types appear in the public API.
- **Q2. Testability.** `update` and `subscriptions` are testable by plain
  equality on their return values, with no DOM and no mocks.
- **Q3. Observability.** One hook receives each message with the model before
  and after and the commands emitted. That covers logging and replay.

## Packaging

- **P1. Core and adapters.** The library ships as the core plus separate adapter
  packages, named `@bukzor/tea-<name>` (for example `@bukzor/tea-keyboard`,
  `@bukzor/tea-frame`, `@bukzor/tea-idb`).
- **P2. One dependency per adapter.** Each adapter has at most one runtime
  dependency. View adapters declare theirs as a peer dependency.
- **P3. No privileged access.** Every adapter, including first-party ones, is
  written against the core's public API only. If a first-party adapter needs
  something internal, the public API is incomplete.
- **P4. Validation lives in adapters.** Replies enter the program as `unknown`
  where they come from outside, and are decoded by the application or the
  adapter. An adapter may accept a Standard Schema; the core knows nothing about
  schemas.
- **P5. The effect system is chosen per application.** Whether handlers are
  written with promises or with Effect is decided by which flavor adapter an
  application installs (for example `@bukzor/tea-effect`). `update`, the
  messages, the commands and the subscriptions are identical either way, and an
  application that skips the flavor adapter never loads Effect.
- **P6. Shared adapters are plain.** Adapters meant for general use
  (`@bukzor/tea-idb` and the like) are written against the plain handler and
  source signatures and do not depend on Effect. Effect applications lift them.
  The reverse direction would force an Effect runtime on every application.

## Non-goals

- A view layer or virtual DOM
- A router
- An HTTP client
- An async runtime
- A `Task` type or any other way to sequence effects inside the core (see D5)
- A core that is generic over the effect type (a `Program<F>`)
- Schema validation
- Persistence
- A devtools UI
- Any knowledge of Effect or fp-ts in the core

Each of these is either a handler someone writes or a separate library.

## Decisions

### Open

D1 should be made first, because D2 follows from it.

- **D1. How pure is "data"?**
  - _Elm-style:_ a command holds a function (the callback that builds the reply
    message), and `map` composes it. Simpler to build.
  - _First-order:_ a command carries only tags, and replies are routed back by a
    path. Commands become comparable and serializable. This is what
    "defunctionalized" strictly means, and it keeps the plain and Effect flavors
    most cleanly interchangeable.
- **D2. Subscription identity.** How the runtime decides that a subscription is
  the same one as before.
  - If D1 is first-order, structural equality is well defined (about 15 lines)
    and no keys are needed.
  - If D1 is Elm-style, equality can't work on functions, and explicit keys are
    mandatory.
- **D3. Failure policy.** When a handler throws or rejects, does it become a
  message, or crash the program? The Effect flavor adapter enforces "becomes a
  message" at compile time by requiring an error type of `never`; the plain
  flavor needs a stated policy.
- **D4. Synchronous reads.** Are things like the current time or a random number
  commands with a reply message, or is there a lighter mechanism?

### Resolved

- **D5. Sequencing. Resolved: no `Task` in the core.** "Do A, then B with A's
  result" is expressed either as two commands with an intermediate message, or
  as one composite command whose handler chains the steps internally, with
  promises or with Effect. A core `Task` would be a second effect system
  competing with the flavor adapter.

## Acceptance test

Write three small programs in which no function appears in any model, message,
command or subscription:

1. A counter driven by keydown, nested two levels deep.
2. A frame-driven WebGPU loop.
3. An IndexedDB load and save.

The library meets this spec when all of the following hold:

- All three programs type-check.
- Removing one adapter's handlers from the combined set fails to compile.
- Each `update` can be tested without a browser.
- The core's manifest lists no dependencies.
- The core's tests pass in Node with no DOM shim.
- The keydown and frame sources are implemented outside the core.
- Program 3 runs once with plain handlers and once with Effect handlers, with no
  change to its `update`, messages, commands or subscriptions.
- A bundle of the plain-handler build contains no Effect code.

---

## Addendum A: adapter sketches

Non-normative. These sketches show that the requirements above can be met with
small adapters. None of this code has been compiled or run, and the exact types
depend on D1.

### A.1 The interface adapters target

The whole public surface an adapter needs is two function types. Handlers and
sources produce _replies_; turning a reply into a message is the core's job and
depends on D1.

```ts
// @bukzor/tea (public types)
export type Reply<R> = (reply: R) => void;
export type Cancel = () => void;

/** Performs one command. May return a function that cancels it. */
export type Handler<C, R> = (cmd: C, reply: Reply<R>) => Cancel | void;

/** Runs one subscription until the returned function is called. */
export type Source<S, R> = (sub: S, reply: Reply<R>) => Cancel;
```

A handler replies at most once. A source replies any number of times.

### A.2 Plain adapters

**`@bukzor/tea-keyboard`** (no dependencies). The reply is a plain record, so
the application decides what a key means. No `KeyboardEvent` reaches the
program.

```ts
export type KeydownSub = { type: "keydown" };
export type Key = {
  code: string;
  ctrl: boolean;
  alt: boolean;
  shift: boolean;
  meta: boolean;
  repeat: boolean;
};

export const keydown: Source<KeydownSub, Key> = (_sub, reply) => {
  const on = (e: KeyboardEvent) =>
    reply({
      code: e.code,
      ctrl: e.ctrlKey,
      alt: e.altKey,
      shift: e.shiftKey,
      meta: e.metaKey,
      repeat: e.repeat,
    });
  addEventListener("keydown", on);
  return () => removeEventListener("keydown", on);
};
```

**`@bukzor/tea-frame`** (no dependencies). The next frame is requested before
replying, so that a reply which causes the subscription to stop cancels the
right request.

```ts
export type FrameSub = { type: "frame" };
export type Frame = { time: number };

export const frame: Source<FrameSub, Frame> = (_sub, reply) => {
  let id = requestAnimationFrame(function tick(time) {
    id = requestAnimationFrame(tick);
    reply({ time });
  });
  return () => cancelAnimationFrame(id);
};
```

**`@bukzor/tea-idb`** (one dependency: `idb`). Failures are replies, not
rejections, and the stored value comes back as `unknown` for the application to
decode (P4).

```ts
import { openDB } from "idb";

export type IdbGet = {
  type: "idb/get";
  db: string;
  store: string;
  key: IDBValidKey;
};
export type IdbResult =
  | { ok: true; value: unknown }
  | { ok: false; error: string };

export const idbGet: Handler<IdbGet, IdbResult> = (cmd, reply) => {
  openDB(cmd.db)
    .then((db) => db.get(cmd.store, cmd.key))
    .then(
      (value) => reply({ ok: true, value }),
      (error) => reply({ ok: false, error: String(error) }),
    );
};
```

### A.3 The Effect flavor adapter

**`@bukzor/tea-effect`** (one peer dependency: `effect`). It converts in both
directions. The names below are from Effect v3 and must be checked against the
version in use.

Writing a handler as an Effect. The error type is `never`, so every failure must
be mapped to a reply before this compiles (D3). Cancelling interrupts the fiber,
which runs its finalizers.

```ts
import { Effect, Fiber, ManagedRuntime, Stream } from "effect";

export const fromEffect =
  <C, A, R>(
    runtime: ManagedRuntime.ManagedRuntime<R, never>,
    f: (cmd: C) => Effect.Effect<A, never, R>,
  ): Handler<C, A> =>
  (cmd, reply) => {
    const fiber = runtime.runFork(
      Effect.tap(f(cmd), (a) => Effect.sync(() => reply(a))),
    );
    return () => void runtime.runFork(Fiber.interrupt(fiber));
  };
```

Writing a source as a Stream:

```ts
export const fromStream =
  <S, A, R>(
    runtime: ManagedRuntime.ManagedRuntime<R, never>,
    f: (sub: S) => Stream.Stream<A, never, R>,
  ): Source<S, A> =>
  (sub, reply) => {
    const fiber = runtime.runFork(
      Stream.runForEach(f(sub), (a) => Effect.sync(() => reply(a))),
    );
    return () => void runtime.runFork(Fiber.interrupt(fiber));
  };
```

Lifting a plain handler into an Effect, so that an Effect application can reuse
shared adapters such as `@bukzor/tea-idb` (P6):

```ts
export const toEffect =
  <C, A>(handler: Handler<C, A>) =>
  (cmd: C): Effect.Effect<A> =>
    Effect.async<A>((resume) => {
      const cancel = handler(cmd, (a) => resume(Effect.succeed(a)));
      return cancel ? Effect.sync(cancel) : undefined;
    });
```

### A.4 What an application chooses

|                              | Plain application      | Effect application                                       |
| ---------------------------- | ---------------------- | -------------------------------------------------------- |
| Installs                     | core + shared adapters | core + shared adapters + `@bukzor/tea-effect` + `effect` |
| Writes handlers as           | functions and promises | Effects, converted with `fromEffect`                     |
| Reuses shared adapters       | directly               | directly, or lifted with `toEffect` to compose them      |
| Typed failures               | by convention (D3)     | enforced: error type must be `never`                     |
| Cleanup on stop              | the returned `Cancel`  | fiber interruption and finalizers                        |
| `update`, messages, commands | identical              | identical                                                |
