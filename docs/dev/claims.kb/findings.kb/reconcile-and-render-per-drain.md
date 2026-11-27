---
label: RECONCILE_PER_DRAIN
standing: bare
verify: cd spikes/runtime-loop && pnpm install && node --test && pnpm exec tsc --noEmit
---

# How often the loop reconciles subscriptions and renders

In the runtime-loop spike's TypeScript loop, subscriptions are reconciled
and `render` is called once per drain, not once per message.

- Three messages queued within one drain give one reconcile and one
  render.
- Three `dispatch` calls made from outside any drain give three drains,
  so three renders.
- A source that replies while it is being started puts a message on the
  queue after the queue was empty. The loop then goes back to processing
  messages before it renders, so `render` never sees a model with
  messages still queued. Without that re-check, `render` saw the model
  from before the reply; a test pins the fix.

The spec's F4 says the runtime diffs subscriptions "after each update",
and F8 says it reconciles "only once the queue is empty". The loop can
satisfy only one of them, and the tests pin F8's.

The Python port carries the same ordering over line for line.

Evidence: [answers][answers], [Python port][py].

[answers]: ../../../../spikes/runtime-loop/README.md#answers
[py]: ../../../../spikes/python-loop/README.md
