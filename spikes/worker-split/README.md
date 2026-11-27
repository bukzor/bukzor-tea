# worker-split: does running `update` in a worker favor either branch of D1?

## Answer

**No. The worker split excludes nothing; hypothesis 1 loses its F7 leg.**

- The Elm-style rescue works, and it costs nothing extra: it is not a rescue
  the Elm flavor pays for. The split lives at A.1's `Handler`/`Source`
  boundary, and by the time the core calls a handler it has already
  separated the command's data from its reply function, in both flavors. So
  one adapter (`src/split.ts`, 106 lines, imports only `types.ts`) runs both
  cores unchanged. The table of reply closures keyed by id is in that shared
  adapter, and the first-order flavor needs it too: without it a reply that
  crosses a cancel in flight would still be dispatched, which breaks F9.
- An Elm-style command or subscription does fail `postMessage`
  (`DataCloneError`), but nothing in the split posts one. Only the leaf data
  crosses, plus ids, replies and views.
- F7's text supports only the weaker reading. "The core uses no DOM APIs: it
  needs only the language and `queueMicrotask`, so it runs unchanged in a
  worker or in Node" is a statement about the core's environment
  dependencies. It says the whole runtime can live in a worker. It says
  nothing about splitting `update` from the interpreters, and nothing about
  commands crossing a boundary. The coordinator's chain therefore fails at its
  first link (that reading of F7), and again at its third (the exclusion).

What first-order still buys at a boundary is real but narrower: a command or
subscription tree *can* be posted as is, so a design that diffs or logs on the
far side, or records commands for replay (Q3) across processes, is open to it
and closed to Elm-style. None of this is required by the spec.

## Evidence

All of it reproduces with `pnpm install && pnpm exec tsc --noEmit && pnpm test`
(14 tests) and `pnpm bench`.

### The arrangement and the minimal API it assumes

- `src/types.ts`: A.1 verbatim, plus `Leaf = {type: string, ...}` and
  loosely typed `Handlers`/`Sources` records keyed by leaf `type`. T2 typing
  is left to the sibling spikes.
- `src/core-fo.ts`: `none`, `batch`, `tag(k, cmd)`; replies are wrapped as
  `{type: k, value}` along the tag path; subscriptions are identified by
  `JSON.stringify({path, leaf})`.
- `src/core-elm.ts`: `cmd(leaf, toMsg)`, `sub(key, leaf, toMsg)`, `mapCmd`,
  and `mapSub(prefix, f, sub)`. Keys must be unique across the whole tree,
  so `mapSub` needs a prefix; plain `map` is not enough once one child type is
  embedded twice.
- Both: `run(program, handlers, sources, {render}) -> {dispatch, stop}`, with a
  synchronous drain, reconciliation and render after the queue empties, and
  `stop` cancelling in-flight commands.
- `src/split.ts`: `proxies(port, cmdTypes, subTypes)` gives the update side a
  handler set, a source set and a `render` that post to the effect side.
  `serve(port, handlers, sources, onView)` runs the real interpreters.
- `src/program-{fo,elm}.ts` hold the same program in each flavor: a parent
  embeds a child that ticks on an `every` subscription, rolls with a `random`
  command whose reply is turned into a message, and stops subscribing at
  count 6. The parent also issues a `never` command that never replies.

`test/split.test.ts`, for each flavor in a real `worker_threads` worker,
asserts:

- the final view is `child: count=6 rolls=4,4,4`;
- the subscription stops at the limit, and the main-side interval is cleared;
- `never` is still pending until `stop`; `stop` then sends a cancel and the
  main-side cancel runs.

A unit test asserts that a reply arriving after its cancel is counted as
dropped and not dispatched. Weakening the cancel in `split.ts` so that it no
longer forgets the pending reply fails both worker tests and the drop test.

### Leaks when a reply never comes

The update side keeps one map entry per pending command, holding the reply
closure. In the Elm flavor that closure retains the composed `toMsg` chain,
one closure per nesting level; in the first-order flavor it retains the tag
path. The core keeps a matching `inflight` entry. Nothing frees them except
the command's cancel or `stop`. That is hypothesis 9 restated: a command with
no completion signal is a permanent entry, in either flavor.

The effect side has a leak of its own, which surfaced when `pnpm bench` hung:
when the worker is terminated without sending `stop`, the main-side sources
keep running. `serve(...).close()` now tears them down. Any split adapter
needs that, and the spec's F9 does not mention it because it assumes one
side.

### What structured clone does (`test/clone.test.ts`, via `MessageChannel`)

| Value                                    | Result                                                            |
| ---------------------------------------- | ----------------------------------------------------------------- |
| Function (any Elm-style `Cmd`/`Sub`)     | throws `DataCloneError: (v        ) => v could not be cloned.`    |
| Symbol                                   | throws `DataCloneError`                                           |
| Class instance                           | plain `Object`; prototype and methods silently gone               |
| Custom `Error` subclass                  | nearest built-in `Error`; class and extra fields silently gone    |
| Getter                                   | read once; arrives as a plain data field                          |
| `undefined` field or array slot          | preserved (JSON would drop the field and turn the slot into null) |
| `Date`, `Map`, `Set`, `RangeError`, `bigint` | preserved with their types                                    |
| `IDBValidKey`: number, string, Date, ArrayBuffer, nested array | preserved                                   |
| Transferred `ArrayBuffer`                | sender's copy detached (`byteLength 0`)                           |
| First-order command tree                 | crosses intact, `deepEqual` and JSON-equal to the original        |

Two notes on that table:

- The `DataCloneError` message quotes the function's source after Node's
  type stripping, with blanks where the annotations were. It names no command,
  so it will not tell a user which command it came from.
- These tests describe the platform and passed on the first run. There is no
  production code for them to fail against.

### Who diffs subscriptions, and D2

The core on the update side diffs. The effect side holds only running
instances keyed by an opaque id, starts and stops them on instruction, and
never compares anything. So there is one copy of the subscription
description, and D2's identity rule applies exactly as it would without the
split. The "separate copies" problem arises only if the effect side diffs.
Elm-style cannot do that at all, since its subscriptions do not cross. A
first-order design can, but then its structural equality runs on clones, and
the JSON key in `core-fo.ts` is wrong for that. The last clone test shows two
subscriptions holding different `Set`s getting the same JSON key, and two
objects with the same fields in a different order getting different keys. A
real D2 implementation needs a clone-aware structural equality, or a
restriction of subscription payloads to JSON-safe data.

### View placement and frame round trips (`pnpm bench`)

The arrangement puts `view` on the update side. The view value is posted, and
the effect side draws. A 16 ms interval stands in for `requestAnimationFrame`,
and each sample is the time from a frame reply to the view it causes
arriving back on the effect side. Three runs of 120 frames each:

| Arrangement | p50          | p95          | max           |
| ----------- | ------------ | ------------ | ------------- |
| in-process  | 0.12-0.13 ms | 0.23-0.30 ms | 0.25-3.1 ms   |
| worker      | 0.49-0.86 ms | 3.1-4.0 ms   | 7.6-21.1 ms   |

The median fits a frame easily, but the tail does not. The view never comes
back inside the same `requestAnimationFrame` callback, so the effect side
draws it on the next frame: one frame of added latency by construction, and
an occasional dropped frame at the observed maxima.

F8 survives inside the worker: one port carries replies, events and
dispatches in send order, the drain is the same, and render still follows an
empty queue. What changes is that "render" now means "post the view", so the
actual draw is decoupled from the drain. Coalescing to the latest view per
frame is the effect side's job, which is the same place F8 already puts it.

### Does the split need anything from the core? (P3)

No. `split.ts` imports only the A.1 types, and the worker entry uses only
`run`, `render` and `handle.dispatch`. Two things the adapter does need are
outside the core:

1. The list of command and subscription types, to build a proxy per type.
   Under T2 that list would come from the program's types, so typing the
   proxy set is the same problem T2 already has.
2. Reply, view and leaf payloads must be cloneable. P4's "replies enter as
   `unknown`" fits this. A `Cloneable` constraint, if wanted, belongs to the
   split adapter, not the core.

## What I would change in the spec

- **F7**: either keep it as an environment claim and drop "worker" from any
  argument about D1, or state the split explicitly ("interpreters may run in
  another realm; only leaf command and subscription payloads, replies and
  views cross"). The second wording is honest for both D1 branches.
- **Plan, hypothesis 1**: strike the F7 leg. The acceptance-test and Q2 legs
  are unaffected by this spike.
- **F9**: add "a reply arriving after its command is cancelled or the program
  is stopped is discarded". The split adapter has to implement that, and so
  does the core (both cores here do).
- **Addendum**: a split adapter's effect side must tear down its interpreters
  when the update side goes away without a `stop`.

## Not tested

- A browser Web Worker, real `requestAnimationFrame`, or `OffscreenCanvas`.
  For program 2 the likelier arrangement is the whole runtime plus WebGPU in
  the worker, via `OffscreenCanvas`, because a `GPUDevice` cannot be posted.
  That is the reading of F7 that the spec's text supports.
- The variant where the effect side diffs subscriptions or routes replies by
  path with no update-side table. This was argued, not built: without a table
  it cannot drop late replies.
- T2/T3 typing of the proxy sets. The cores' types are loose on purpose.
- Effect-flavor handlers on the effect side. They have the same `Handler`
  signature, so I expect no difference.
