---
label: PYTHON_HANDLE
standing: bare
verify: >-
  cd spikes/python-loop && uv sync &&
  uv run pytest -q -k 'swallowed or on_exit' &&
  uv run python mutate.py no-exit-raise &&
  ! (cd trash/no-exit-raise && uv run --project ../.. pytest -q)
---

# `with Loop(...) as h` stops the program on exit and re-raises a swallowed error there

In the Python loop the handle is a context manager. Leaving the `with`
block stops the instance: it stops live sources, cancels in-flight
commands, and drops later replies. If an error was recorded during the run
and no one has seen it, the exit raises it again, outside any adapter's
`except` block ([how it got swallowed][swallow]).

- `Loop(...)` starts the program in its constructor, as `run` does in
  TypeScript, so there is no separate start step in these tests.
- Removing the re-raise on exit makes the swallowed-bug test fail.
- Not tested: an `on_error` hook as an alternative to re-raising on exit;
  a `stop` or a cancel function that itself throws during `stop()`; a
  Python handler with no `except`, whose exception asyncio reports only as
  "Task exception was never retrieved" when it is garbage-collected.

Evidence: [cancel, stop and the handle][pl].

[swallow]: sync-drain-swallows-update-bugs.md
[pl]: ../../../../spikes/python-loop/README.md#cancel-stop-and-the-handle
