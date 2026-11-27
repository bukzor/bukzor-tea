---
label: COMMAND_CANCELLATION_CANCEL_FUNCTIONS
standing: agent
why:
  - ../../findings.kb/late-reply-guards.md
  - ../../findings.kb/handler-sync-reply-before-cancel.md
  - ../../findings.kb/effect-cancellation-finalizers.md
  - ../../findings.kb/python-cancel-return-type.md
  - ../../findings.kb/worker-split-boundary.md
---

# A handler may return a cancel function, and `stop` calls it

This is the spec's present design. `Handler<C, R>` returns `Cancel | void`.
The core keeps the cancel functions of the handlers that returned one, and
`stop` calls each, so that timers, requests and fibers are released.
Subscriptions' sources always return their cancel function.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps:

- A clean `stop`: nothing the program started keeps running, as long as
  its handler cooperates.
- The Effect flavor's natural meaning: cancel interrupts the fiber and
  runs its finalizers ([Effect cancellation][ef]).
- Both loops already built it, in both languages, with four pieces of
  state: the set of cancel functions, a `done` flag per command, an `on`
  flag per source and a `stopped` flag per instance ([guards][late]).

What it costs:

- Late replies must still be dropped, because a handler may ignore its
  cancel or reply before it returns one ([guards][late]). The core
  cannot leave that to adapters.
- A bug family around timing: a handler that replies before the core holds
  its cancel function breaks the obvious code, in both languages
  ([sync reply][syncreply]).
- Two commands that return the same cancel object would collide in the
  set. The Python spike notes this for both languages and did not test it.
- In Python, `Cancel` has to return `object` so that `asyncio.Task.cancel`
  fits ([cancel type][pycancel]).
- A command that never replies holds its entry until `stop`.
  A split adapter has the same entry on both sides ([split][ws]).

What it would change in `SPEC.md` if chosen:

- Nothing in F9 or A.1 beyond the amendments already proposed
  ([late replies][f9], [the cancel return type][a1]).

[late]: ../../findings.kb/late-reply-guards.md
[syncreply]: ../../findings.kb/handler-sync-reply-before-cancel.md
[ef]: ../../findings.kb/effect-cancellation-finalizers.md
[pycancel]: ../../findings.kb/python-cancel-return-type.md
[ws]: ../../findings.kb/worker-split-boundary.md
[f9]: ../../spec-amendments.kb/f9-late-replies.md
[a1]: ../../spec-amendments.kb/a1-cancel-return-type.md
