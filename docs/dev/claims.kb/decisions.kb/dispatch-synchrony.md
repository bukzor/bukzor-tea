---
label: DISPATCH_SYNCHRONY
standing: open
why:
  - failure-policy.md
  - ../python-implementation.md
---

# Does `dispatch` from outside the loop run the drain before it returns?

The spec's F7 says the core "needs only the language and `queueMicrotask`"
and does not say what the microtask is for; F8 promises messages are
processed one at a time, in dispatch order, with no re-entrancy. The
question is when a `dispatch` made from outside a drain does its work. The
plan's guess was that a synchronous answer makes the microtask
unnecessary. Two candidates:

- [Synchronous drain][sync]: `dispatch` enqueues the message and, if no
  drain is running, drains the queue before returning. A `dispatch` made
  from inside a drain only enqueues.
- [Microtask drain][micro]: `dispatch` enqueues, and a microtask runs the
  drain after the current code finishes.

| | Synchronous drain | Microtask drain |
|---|---|---|
| Ordering of replies, reconcile once, render once | holds, tested | not built |
| After `dispatch` returns, the model has changed | yes | no, a test must wait |
| `update` runs inside the replying adapter's stack | yes, so its bugs are swallowable (measured in both languages) | no |
| Needs an event loop or scheduler in the core | no | yes: JavaScript's microtask; Python needs asyncio |
| Fits the Python core that "knows nothing about asyncio" | yes | no |

Rows come from the [ordering finding][order], the [swallowing
finding][swallow] and the Python loop's [point 2][pl]. The first candidate
makes the swallowing problem worse, and the
[failure policy][fp] decides how bad it is: under fail-stop
a swallowed bug has already stopped the program. In Python the stopped
program re-raises the error at the handle's exit. In TypeScript the error
is only recorded, and an application whose adapter swallowed it learns of
it by calling `failure()`, so a synchronous drain with fail-stop needs a
notification the core does not yet have ([surfacing][surf]).

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend the
> [synchronous drain][sync], on condition that the failure policy is
> fail-stop with a notification in TypeScript, or another policy that
> defines a surfacing path. The ordering needs no
> microtask, a Python core without an event loop has none to use, and the
> cost of a synchronous drain, swallowed bugs, is a failure-policy matter.
> If the user rules the failure policy stale-continue, weigh this again:
> the microtask drain is then the only candidate that keeps a bug in
> `update` out of an adapter's `catch` block. The microtask candidate was
> never built, so it is argued here, not measured.

## Ruling

[fp]: failure-policy.md
[sync]: dispatch-synchrony.kb/sync-drain.md
[micro]: dispatch-synchrony.kb/microtask-drain.md
[order]: ../findings.kb/reconcile-and-render-per-drain.md
[swallow]: ../findings.kb/sync-drain-swallows-update-bugs.md
[surf]: ../findings.kb/fail-stop-surfacing.md
[pl]: ../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
