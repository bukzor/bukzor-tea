---
label: F9_LATE_REPLIES
standing: agent
why:
  - ../findings.kb/late-reply-guards.md
---

# F9 says nothing about replies that arrive too late

F9 should state which replies the core drops: a second reply, a reply
to a cancelled command, a reply from a stopped subscription, and every
reply and dispatch after `stop`.

> [!DRAFT] agent-authored 2026-11-27, vetoable

F9 now reads, in part:

> `stop` tears down every live subscription and cancels every in-flight
> command whose handler returned a cancel function.

It does not say what happens to a reply that arrives after its command
was cancelled, after its subscription stopped, or after `stop`, nor how
many replies a command may make. Every loop the spikes built, in both
languages, had to drop the same four kinds of reply, and could not leave
it to adapters, because a handler may ignore its cancel or reply before
its cancel exists ([finding][f]). The spec's Addendum A.1 says "a handler
replies at most once", but only as a description of handlers.

Proposed addition to F9:

> A handler replies at most once; the core drops any later reply. The
> core also drops a reply to a cancelled command, a reply from a source
> whose subscription has stopped, and every reply and dispatch after
> `stop`. A handler returns a cancel function only if it may still reply.
> A command that never replies stays in flight until it is cancelled or
> the program stops.

[f]: ../findings.kb/late-reply-guards.md
