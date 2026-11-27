---
label: DISPATCH_SYNCHRONY_MICROTASK_DRAIN
standing: open
why:
  - ../../findings.kb/sync-drain-swallows-update-bugs.md
  - ../../findings.kb/prior-art-dispatch-and-stop.md
---

# `dispatch` enqueues, and a microtask runs the drain after the current code finishes

`dispatch(msg)` always only enqueues. The first enqueue into an empty queue
schedules the drain with `queueMicrotask`, so the drain starts after the
caller's code has returned. This is the reading the spec's F7 suggests, in
that it names `queueMicrotask` as the one thing the core needs. No spike
built it, so everything below is argued from the other spikes' results.

What it keeps:

- `update` never runs inside an adapter's stack. A bug in `update` surfaces
  in the microtask, outside any adapter's `catch`, so the swallowing that a
  synchronous drain allows cannot happen ([swallowed][swallow]), with no
  failure policy needed for that purpose.
- Several `dispatch` calls in one tick share a drain, so they give one
  reconcile and one render. The synchronous design gives each outside
  call its own.
- A handler that replies synchronously never re-enters the drain, as it
  cannot be inside one.

What it costs:

- After `dispatch` returns, the model has not changed. Every test that
  dispatches must wait for the microtask before it reads anything.
- A scheduler in the core. In JavaScript that is `queueMicrotask`. Python
  has no equivalent without an event loop, so the core would depend on
  asyncio or a second scheduling mechanism, where the Python spike's core
  needs neither ([Python point 2][pl]).
- No precedent among the libraries read: Raj and Hyperapp dispatch
  re-entrantly and synchronously, and Elm queues effects without a
  microtask drain being shown in what was read ([prior art][pa]).
- It does not remove the need for a failure policy: a bug in the microtask
  still leaves the loop stale unless a policy says otherwise.

What it would change in `SPEC.md` if chosen:

- F7: keep the language "and `queueMicrotask`", and state what it is for.
  The Python wording would name an event loop (the [F7 environment
  amendment][f7] must then keep a scheduler clause).
- F8: add "A `dispatch` only enqueues. The drain runs in a microtask."

[swallow]: ../../findings.kb/sync-drain-swallows-update-bugs.md
[pa]: ../../findings.kb/prior-art-dispatch-and-stop.md
[pl]: ../../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
[f7]: ../../spec-amendments.kb/f7-language-neutral-environment.md
