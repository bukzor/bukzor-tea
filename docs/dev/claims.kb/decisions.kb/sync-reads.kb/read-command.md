---
label: SYNC_READS_READ_COMMAND
standing: agent
why:
  - ../../findings.kb/reconcile-and-render-per-drain.md
  - ../../findings.kb/late-reply-guards.md
  - ../../findings.kb/handler-sync-reply-before-cancel.md
  - ../../findings.kb/prior-art-sync-reads.md
---

# A read is a command, and its handler replies at once

The current time, a random number and any other read are commands such as
`randomInt(1, 10)`. The handler reads the value and calls `reply` before
it returns. The loop enqueues that reply behind the message being
processed, so `update` sees it as the next message of the same drain,
before `render` is called. No new mechanism is added: the spec's existing
command and reply path carries it.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner. The
> evidence is thin.

What it keeps:

- One mechanism for every read, including ones that are not a function of
  a seed.
- A reply that comes before the handler returns is already handled, in
  both languages: it is queued, not run re-entrantly, and the core's
  `done` flag and a pre-declared cancel variable make it safe
  ([ordering][order], [sync reply][syncreply]).
- Tests by equality: the program returns `randomInt(1, 10)`, and the test
  hands it a fixed reply.
- Elm uses the same shape for the clock and for `Random.generate`
  ([prior art][pa]).

What it costs:

- A read takes a round trip through `update`: the program asks, then
  handles a message. A step that needs three random numbers has three
  messages, or one command that returns all three.
- A handler and a route per kind of read, which the plain value would not
  need.
- Nothing in the spikes measured it beyond using a random command in the
  acceptance programs.

What it would change in `SPEC.md` if chosen:

- D4, resolved: "A synchronous read is a command. A handler may reply
  before it returns; the reply is processed in the running drain, before
  `render`."
- F8: nothing beyond the sentence on replies already proposed in the
  [F4 and F8 amendment][f4].

[order]: ../../findings.kb/reconcile-and-render-per-drain.md
[syncreply]: ../../findings.kb/handler-sync-reply-before-cancel.md
[pa]: ../../findings.kb/prior-art-sync-reads.md
[f4]: ../../spec-amendments.kb/f4-reconcile-timing.md
