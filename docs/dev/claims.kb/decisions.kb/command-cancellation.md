---
label: COMMAND_CANCELLATION
standing: open
why:
  - ../python-implementation.md
---

# Can an in-flight command be cancelled?

The spec's F9 and Addendum A.1 let a handler return a `Cancel` function,
and `stop` calls every one that is still in flight. The question is
whether that belongs in the design. The library the spikes studied most
closely for this, effect-tea, says the opposite: once a command starts it
runs to its end and its reply always arrives. Two candidates:

- [Cancel functions][fn]: the spec's design. A handler may return a
  function that cancels its work, and `stop` calls it.
- [No cancel][none]: handlers return nothing. A reply that arrives after
  the program no longer wants it is dropped or judged by `update`. Work
  that should stop is a subscription.

Subscriptions keep their `Cancel` under both: a source must be stoppable,
or a changed subscription could not stop the old one. The question is
about commands only.

| | Cancel functions | No cancel |
|---|---|---|
| `stop` can release a command's timer, request or fiber | yes, if the handler cooperates | no, only a subscription or the end of the process |
| State the core keeps per command | a set of cancel functions, a `done` flag, plus the shared `stopped` flag | a `done` flag and the `stopped` flag |
| A handler that replies before it returns | needs the cancel variable pre-declared | no such case |
| A handler that ignores its cancel | still replies, so the core must drop it | not applicable |
| A handler typed `void` that returns a value anyway (TypeScript) | the core must check that the return is a function, or it calls the value on `stop` | the return is ignored |
| Effect flavor | interrupts the fiber, running its finalizers | the fiber runs on after `stop` |
| Python's `asyncio.Task.cancel` | fits once `Cancel` returns `object` | not needed for commands |
| `update` deciding if a reply still applies | only after a cancel the handler ignored | always |

Rows come from [the late-reply guards][late], [the cancel-timing
bug][sync-bug], [Effect cancellation][ef], [effect-tea][et],
[Python's cancel type][pycancel] and [the void return][void]. The [worker split's pending-reply
table][ws] serves both: it exists to drop late replies, which arrive
either way.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend [cancel
> functions][fn]. It is what the spec and both language spikes already
> have, `stop` can leave nothing running, and the bookkeeping it costs is
> small (one check that a return is a function, beyond the flags the
> late-reply guards needed anyway). effect-tea's
> reason for the opposite is that cancelling would cut an operation in
> half; that is a property of its design (commands as plain data) and
> nothing a spike here tested against it. The user can veto it if running
> every command to completion matters more than a clean `stop`.

## Ruling

[fn]: command-cancellation.kb/cancel-functions.md
[none]: command-cancellation.kb/no-cancel.md
[late]: ../findings.kb/late-reply-guards.md
[sync-bug]: ../findings.kb/handler-sync-reply-before-cancel.md
[ef]: ../findings.kb/effect-cancellation-finalizers.md
[et]: ../findings.kb/effect-tea-no-cancellation.md
[pycancel]: ../findings.kb/python-cancel-return-type.md
[void]: ../findings.kb/void-handler-return-as-cancel.md
[ws]: ../findings.kb/worker-split-boundary.md
