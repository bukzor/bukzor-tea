# Where do stateful resources live?

## Answer

**A subscription owns the resource; a per-instance factory only shares it.**
The spec already has a term with the right lifetime: a source runs from the
moment `subscriptions(model)` lists it until the core stops it, including on
`stop` (F9). A WebGPU device wants exactly that lifetime. Put the device inside
a `gpu/device` source, let it reply `ready`, `lost` and `failed`, re-acquire on
loss by itself, and destroy the device in its stop function. Draws are commands
addressed to the device by a name the application picks (`canvas: "main"`).
The factory survives only as the per-run scope in which the source and the draw
handler share a `Map<name, device>`.

Hypothesis 10 is **half held, half refuted**. Held: no term in the spec
describes a resource, and the model cannot hold one. Refuted: the guessed home,
a closure-holding factory with acquisition as a command, leaks the device on
`stop`, because the core cannot reach anything the factory holds. The factory
needs a lifecycle hook the spec does not provide; the subscription needs
nothing new.

Drawing belongs in `update`, not `render`. With draw-in-`render`, two frames
with two other messages between them produced four draws (test 2). F8 calls
`render` after every drain, not every frame. Emitting `gpu/draw` from the
`Frame` case gives exactly one draw per frame message, and that draw is
testable by plain equality (Q2).

## Candidates

| | A: factory (hypothesis 10) | B: ids in model, registry outside | C: all in `render` | **D: subscription owns** |
|---|---|---|---|---|
| In the model | status, generation | status, device id | nothing | status |
| Crosses as data | acquire cmd, `Acquired`, `Lost` | acquire/draw/destroy cmds with ids | nothing | `gpu/device` sub, `gpu/draw` cmd, `Gpu` events |
| Async acquisition | command, one reply | command, reply carries the id | lazy, hidden in render | source, replies `ready` |
| Loss | a second subscription keyed by generation; re-acquire is a new command | same as A, plus stale ids | invisible to the program | another reply of the same source; source re-acquires |
| Destroyed on `stop` by | the application, calling `dispose()` out of band | the application | nobody | **the core**, via the source's stop |
| Draw | `render` (more than once per frame) | command | `render` | command (once per frame) |
| Needs from the core | a stop hook | a stop hook | a stop hook | nothing new |
| Coded here | yes | no | no | yes |

B is D with runtime-minted ids where D uses names known at `init`, and with A's
lifecycle gap, so it was not coded. C cannot show "GPU unavailable", gives the
program no say over re-acquisition, and is untestable through `update`.

The two axes are independent: A could emit draw commands, and D could draw in
`render`. The comparison above pairs each with its natural drawing style.

## Evidence

```sh
cd spikes/gpu-resources && pnpm install && pnpm exec tsc --noEmit && pnpm test
```

11 tests, all passing, against a fake GPU (`src/fake-gpu.ts`) typed by
`@webgpu/types`. Each behavioural assertion was seen to fail under a targeted
mutation (removing the destroy in D's stop, the late-device destroy in A and D,
D's re-acquisition loop, A's loss reply).

- `test/a-factory.test.ts`
  - *render draws more than once per frame*: 2 ticks + 2 `Hue` messages give 4
    submits, plus one before any frame from the `Acquired` drain.
  - *stop leaves the device alive*: after `handle.stop()`,
    `fake.liveDevices() === 1` until `gpu.dispose()`.
- `test/d-subscription.test.ts`
  - *exactly one draw per frame message*: the same interleaving gives 2.
  - *loss and re-acquisition are replies of the same source*: `lost` keeps the
    subscription description unchanged, so the core does not restart the
    source, and the source acquires `device2` itself.
  - *the core's stop destroys the device*: `liveDevices() === 0` after `stop`.

Minimal core invented for this spike (`src/core.ts`, 112 lines): first-order
commands and subscriptions `{type, reply?}`; a reply `r` becomes
`{type: reply, value: r}`; subscriptions are identified by `JSON.stringify`;
handlers run synchronously in the drain; `render` runs after each drain;
`stop` stops sources, then cancels in-flight commands. Reply types are not
checked (T2/T3 are a sibling unit's).

## What I would change in the spec

1. **Name resources and give them a home.** Add to Terms: _a resource is a
   long-lived handle owned by a source for as long as its subscription is
   live; commands reach it by a name carried as data._ Add a `tea-webgpu`
   sketch to Addendum A.2 in the shape of `src/d-subscription.ts`.
2. **Adapters are instantiated per run.** F9's "no globals" and F10's handler
   sets imply it, but say it: a handler set may be the result of a factory
   call, and the core keeps no state between instances.
3. **Handlers run within the drain.** F8 orders messages but says nothing about
   when a command reaches its handler. A draw emitted on `Frame` must run
   before the animation-frame callback returns, or at least before the next
   macrotask. State: "commands are handed to handlers in emission order before
   the drain returns."
4. **Rewrite F8's last sentence.** "Coalescing renders to one per frame is the
   render callback's job" steers program 2 into the wrong design. Per-frame
   output is a command emitted from the frame message; `render` is for views.

## Does the same answer serve program 3?

By argument only, untested: yes. An `idb/connection` source keyed by
`{db, version}` owns the `IDBDatabase`, replies `open`, `blocked`,
`versionchange` and `closed`, and closes on stop. `get` and `put` are commands
addressed by `db`. One difference matters: a draw on a lost GPU device is a
silent no-op (test 8 relies on it), but a transaction on a closed IndexedDB
connection throws `InvalidStateError`, so the IDB handler must catch and reply
a failure (D3). Opening per command, as Addendum A.2's `idbGet` does,
also works for IDB but cannot react to `versionchange`, and as sketched it
never calls `db.close()`, so every `get` leaks a connection that will block a
later version upgrade.

## Testable without a browser (Q2)

- D: `init`, `update` and `subscriptions` entirely, draws included, by
  equality. The adapter and its loss/stop behaviour against the fake.
- A: `update` and `subscriptions` by equality; what gets drawn only through
  `render` with a fake, since the draw never appears as data.
- B and C (not coded): B like D; C only `update`, and C's draws not at all.

## Not tested

- A real GPU or browser; the fake's `lost` timing and its no-op-after-loss
  behaviour model the WebGPU spec, not an implementation.
- Retry storms: D re-acquires immediately and forever after loss. A real
  adapter needs a backoff or a cap, or should end after one loss and let the
  program re-subscribe (by changing a field in the subscription).
- A draw addressed to a name with no live `gpu/device` subscription is not a
  compile error; T2 cannot see the link between a command and a subscription.
- Buffers whose contents come from the model (meshes): after re-acquisition
  they must be re-uploaded. In D the program would see `ready` again and
  re-emit an upload command; not written.
- Two canvases, or two runs sharing one factory instance.
