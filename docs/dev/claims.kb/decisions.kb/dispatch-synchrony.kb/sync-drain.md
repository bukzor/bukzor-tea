---
label: DISPATCH_SYNCHRONY_SYNC_DRAIN
standing: agent
why:
  - ../../findings.kb/reconcile-and-render-per-drain.md
  - ../../findings.kb/sync-drain-swallows-update-bugs.md
  - ../../findings.kb/prior-art-dispatch-and-stop.md
  - ../../findings.kb/python-thread-affinity.md
---

# `dispatch` drains the queue before it returns, unless a drain is already running

`dispatch(msg)` puts the message on the queue. If no drain is running it
runs one, to completion, before returning. A `dispatch` made from inside a
drain (by a handler or source replying synchronously, or by `render`) only
enqueues, and the running drain gets to it. Messages are processed one at a
time in the order they were enqueued, and subscriptions are reconciled and
`render` called once the queue is empty. No microtask is involved, in
either language.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner, on
> condition that the failure policy defines where a bug in `update`
> surfaces.

What it keeps:

- All the ordering F8 promises, with nothing to schedule: the loop's tests
  pin a synchronous reply queued behind the current message, one reconcile
  and one render per drain, and a `dispatch` from `render` processed after
  it returns ([ordering][order]).
- A core that needs only the standard library. Python has no microtask
  without an event loop, and its core is deliberately free of asyncio; the
  core is owned by one thread and adapters marshal replies onto it
  ([threads][threads]).
- A test can `dispatch` and read the model on the next line.
- Precedent: Raj and Hyperapp dispatch synchronously, and Elm queues
  the effects a synchronous command produces rather than dispatching them
  from inside the step ([prior art][pa]).

What it costs:

- `update` runs inside the stack of whichever handler or source called
  `reply`. A bug in `update` becomes an exception in adapter code, where
  the common `.then(reply).catch(fallback)` idiom swallows it
  ([swallowed][swallow]). The failure policy has to cover this; fail-stop
  does.
- If the failure policy re-raises outside the adapter's stack, TypeScript
  may want `queueMicrotask` for that one purpose, which would keep the call
  in F7 for error reporting only.

What it would change in `SPEC.md` if chosen:

- F7: remove "and `queueMicrotask`". The wording of the whole sentence for
  both languages is the amendment [F7 environment][f7], which leaves this
  clause to this decision.
- F8: add "A `dispatch` from outside a drain runs a drain before it
  returns. A `dispatch` from inside a drain, whether from a handler,
  a source or `render`, only enqueues."

[order]: ../../findings.kb/reconcile-and-render-per-drain.md
[threads]: ../../findings.kb/python-thread-affinity.md
[pa]: ../../findings.kb/prior-art-dispatch-and-stop.md
[swallow]: ../../findings.kb/sync-drain-swallows-update-bugs.md
[f7]: ../../spec-amendments.kb/f7-language-neutral-environment.md
