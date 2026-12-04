# The spec in Python

[`../spec/README.md`][spec], implemented to be read beside it, in this order:

- `tea/tea.py`: a machine, the one shape of a program and of its stateful
  parts, and the loop's `step`
- `canvas.py`, `ask.py`: the two example programs, which use the package as
  `from tea import tea`
- `tea/pump.py`: the pump, the impure caller of `step`
- `tea/sources/sources.py`: what a subscription names, a source of messages,
  and `Inbox`, the one every host has; `tea/sources/browser.py`: those a
  browser host offers
- `tea/wire.py`: data, and the one encoding between it and typed values
- `replay.py`: the replay harness, which replays every trace under
  `spec/*/traces/` by the spec's procedure

The checks:

    uv run python replay.py
    uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

[spec]: ../spec/README.md
