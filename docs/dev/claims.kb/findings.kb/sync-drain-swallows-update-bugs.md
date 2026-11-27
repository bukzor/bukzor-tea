---
label: SYNC_DRAIN_SWALLOWS
standing: bare
verify: >-
  (cd spikes/runtime-loop && pnpm install && node --test --test-name-pattern='^microtask:') &&
  (cd spikes/python-loop && uv sync && uv run pytest -q -k swallowed)
---

# A synchronous drain lets an adapter's error handler swallow a bug in `update`

This refutes half of the plan's hypothesis that a synchronous drain makes
`queueMicrotask` unnecessary. The ordering half holds: a drain that runs
synchronously needs no microtask to keep messages in order. The other half
fails: `update` then runs inside the stack of whichever handler or source
called `reply`, so a bug in `update` becomes an exception in adapter code,
and the common error-handling idiom swallows it.

- **TypeScript.** A handler written `fetch().then(reply).catch(fallback)`
  has its `catch` meant for the fetch, but it also catches the throw from
  `update`, which runs inside `reply`. The fallback reply is then dropped
  by the rule that a handler replies at most once. The model does not
  change and nothing is logged: the bug disappears completely.
- **Python.** `try: reply(await fetch()) except Exception: reply(fallback)`
  is the same idiom and has the same result. The loop under test stops
  on the error, so the fallback is dropped; the bug stays hidden until the
  handle's exit re-raises it ([fail-stop cost][cost]).

The loop can rethrow such an error outside the adapter's stack. In
TypeScript that is the one justified use of `queueMicrotask`. Python has no
microtask without an event loop, so the Python loop records the error and
re-raises it on exit instead.

Evidence: [TypeScript, the `microtask:` test][rl], [Python][pl].

[cost]: fail-stop-cost.md
[rl]: ../../../../spikes/runtime-loop/README.md#answers
[pl]: ../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
