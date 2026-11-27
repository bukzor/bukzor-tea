---
label: FAIL_STOP_COST
standing: bare
verify: >-
  cd spikes/python-loop && uv sync &&
  uv run pytest -q -k 'DescribeFailStop or DescribeSwallowing' &&
  for m in no-fail-stop no-exit-raise; do
  uv run python mutate.py $m && ! (cd trash/$m && uv run --project ../.. pytest -q);
  done
---

# Fail-stop costs 4 lines in the loop and 3 more to resurface the error

In the Python loop, a throw from anywhere in a drain stops the instance,
records the error, and re-raises it. That is 4 lines in the drain (catch,
record, stop, re-raise) plus 3 lines for the `error` attribute and the
re-raise when the `with` block exits. The integrated TypeScript core
implements fail-stop too, but its cost there is not separable from the
other changes that core made, and its error has no such exit to resurface
at ([surfacing][sf]).

After a throw:

- The queue is cleared, live sources are stopped and in-flight commands
  are cancelled. Later replies and dispatches are dropped.
- If `update` threw, the model is its last good value. If a handler
  threw, the model has already advanced and been observed, and the rest of
  that command's batch never runs.
- The error stays on the instance and is raised again on `__exit__`, so an
  adapter that swallowed it cannot hide it. The cost: an application that
  sits in `await` inside the `with` block learns of the bug only when the
  block ends.
- A failure while the program starts stops the sources that had already
  started. The integrated TypeScript core does the same: a `render` that
  throws while starting makes `run` throw, and the source `init` had
  started is stopped.

The one `except` clause wraps the whole drain, so it covers every callback
the drain runs. The tests exercise `update`, a handler and a source
that fails to start. A throw from `observe` or `render` is covered by the
same clause but was not tested in Python. The integrated TypeScript core
tests both.

Removing the stop call, or the re-raise on exit, makes the tests fail
(the command runs both removals).

Evidence: [failure in the Python spike][pl].

[pl]: ../../../../spikes/python-loop/README.md#failure-d3-fail-stop-is-cheap
[sf]: fail-stop-surfacing.md
