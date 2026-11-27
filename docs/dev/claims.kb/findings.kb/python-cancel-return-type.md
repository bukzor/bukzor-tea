---
label: PYTHON_CANCEL_TYPE
standing: bare
verify: >-
  cd spikes/python-loop && uv sync && uv run pyright &&
  rm -rf trash/cancel-none && mkdir -p trash/cancel-none &&
  sed 's/type Cancel = Callable\[\[\], object\]/type Cancel = Callable[[], None]/' tea.py > trash/cancel-none/tea.py &&
  cp tea_test.py trash/cancel-none/ &&
  echo '{"typeCheckingMode":"strict","pythonVersion":"3.13"}' > trash/cancel-none/pyrightconfig.json &&
  cd trash/cancel-none && ! uv run --project ../.. pyright tea_test.py
---

# `asyncio.Task.cancel` returns `bool`, so a Python `Cancel` has to return `object`

A handler written with asyncio naturally returns `task.cancel` as its
cancel function. `Task.cancel` returns `bool`, and pyright rejects it where
the loop's type says `Callable[[], None]`: "Function return type `bool` is
incompatible with type `None`". Declaring `Cancel` as `Callable[[], object]`
accepts it and every other native cancel without a wrapper.

The command applies the narrower type to a scratch copy of the loop and
shows pyright failing on the spike's asyncio test, after checking that the
real loop is clean.

The spec's TypeScript `Cancel` is `() => void`, which already accepts a
function that returns a value, so the problem is Python's alone. The
spike's README suggests `unknown` for TypeScript too; nothing it ran needed
that.

Evidence: [point 4][pl].

[pl]: ../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
