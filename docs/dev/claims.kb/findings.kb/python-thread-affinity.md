---
label: PYTHON_THREAD_AFFINITY
standing: bare
verify: >-
  cd spikes/python-loop && uv sync && uv run pytest -q -k DescribeConcurrency &&
  uv run python mutate.py no-thread-check &&
  ! (cd trash/no-thread-check && uv run --project ../.. pytest -q)
---

# In Python a reply from another thread runs `update` on that thread; a five-line owner check and adapter marshalling fix it

JavaScript has one thread, so the spec's F8 ("one message at a time, no
re-entrancy") costs nothing there. In Python, a handler that replies from
a `threading.Thread` runs `update`, the other handlers and `render` on
that thread. The loop stays synchronous and knows nothing of asyncio:

- It records the thread that created it. `dispatch` and `stop` raise
  `RuntimeError("called from a thread that does not own this loop")` from
  any other thread. That is 5 lines.
- Moving a reply onto the owning thread is the adapter's job, for example
  `loop.call_soon_threadsafe(reply, r)`. A test passes an adapter that does
  so.
- A handler that replies from an asyncio task on the owning thread needs
  nothing. A test runs `asyncio` handlers under the loop, with no asyncio
  in the loop.
- No lock is needed, and a lock would be the wrong fix: it would still
  let `update` and `render` run on arbitrary threads.

Removing the check makes the foreign-thread test fail (the command runs
that). The spike also hammered an unguarded loop from 8 threads with
16,000 messages and lost none in three runs under the global interpreter lock, and one run on
free-threaded 3.14; in every run `update` ran on a worker thread and never
on the main thread. That is weak evidence about the race itself and shows
only that thread affinity is the failure that actually appears; it is not
part of the command (`uv run python race.py`, after the mutation).

Evidence: [point 3][pl].

[pl]: ../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
