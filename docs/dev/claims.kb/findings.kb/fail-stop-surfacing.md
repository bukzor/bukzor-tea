---
label: FAIL_STOP_SURFACING
standing: bare
verify: |
  (cd spikes/integrated-typescript && pnpm install --silent && node --test test/failure.test.ts >/dev/null) &&
  (cd spikes/integrated-python && uv sync -q && uv run pytest -q tea_test.py -k DescribeFailStop)
---

# Under fail-stop, a TypeScript application whose adapter swallowed the error can learn of it only by asking

Fail-stop works in the TypeScript core: a throw stops the instance, the
sources stop, and later replies are dropped. But when `update` throws
inside a reply that an adapter made within its own `.then(reply).catch(fallback)`,
the adapter's `catch` takes the error and the fallback reply is dropped,
so the error reaches the application only if it calls the handle's
`failure()`. Python has a point the program always reaches, the exit of
the `with` block, where the recorded error is raised again. TypeScript
has no such point, so a recorded error becomes a silent one unless the
core also notifies someone.

Where each throw surfaces in the TypeScript core, and what is left:

| Throw from | Surfaces at | Model afterwards |
|---|---|---|
| `update`, on a dispatch from outside | thrown from `dispatch`; also `failure()` | last good value |
| a handler | thrown from the `dispatch` whose message emitted the command; also `failure()` | the message's update applied and observed |
| `update`, in a reply made inside an adapter's `try` | only `failure()` | last good value |
| `render` while starting | thrown from `run`; no handle returned | none |
| `observe` | thrown from `dispatch`; also `failure()` | already advanced |

In every row the instance is stopped, sources are stopped, and later
dispatches are dropped. A `render` that throws while starting also stops
the source `init` had started, so a started source does not leak there.
In Python, a throw from `update` or from a handler surfaces at the
`dispatch` call and again at the exit; a throw from `update` inside an
adapter's `try` is caught by the adapter, its fallback reply is dropped,
and the recorded error is raised at the exit. A synchronous reply made
inside a drain only enqueues, so that third case arises in Python only
for a reply made outside a drain.

Not tested: an `onFailure` callback and a `queueMicrotask` rethrow in
TypeScript (neither was built); a throw from `render` after start, or
from a source's start, in the integrated Python core; an explicit `stop`
in the middle of a batch; a cancel function that throws.

Evidence: [TypeScript][ts], [Python][py].

[ts]: ../../../../spikes/integrated-typescript/README.md#questions-from-the-brief
[py]: ../../../../spikes/integrated-python/README.md#fail-stop-where-each-error-surfaces
