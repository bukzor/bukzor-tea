---
label: F4_RECONCILE_TIMING
standing: agent
why:
  - ../findings.kb/reconcile-and-render-per-drain.md
---

# F4 and F8 disagree on when subscriptions are reconciled

F4 should say subscriptions are reconciled once the message queue is
empty, as F8 does, instead of after each update.

> [!DRAFT] agent-authored 2026-11-27, vetoable

F4 now reads:

> The runtime diffs it after each update, starting and stopping sources
> to match.

F8 now reads:

> Subscriptions are reconciled, and `render` is called, only once the
> queue is empty.

A loop can do one or the other. The spike's loop does what F8 says,
once per drain, and its tests pin that ([finding][f]). F8 is the right
one: reconciling after every update would start and stop sources for
models that never reach `render`.

Proposed F4, last sentence:

> The runtime diffs it once the message queue is empty (see F8), starting
> and stopping sources to match.

Proposed addition to F8, after its second sentence:

> A source may reply while it is being started. Its message is processed
> before `render`, so `render` only sees a model whose queue is empty.
> Three messages queued together cause one reconcile and one render;
> three dispatches from outside the loop cause three.

[f]: ../findings.kb/reconcile-and-render-per-drain.md
