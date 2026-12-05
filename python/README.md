# The spec in Python

[`../spec/README.md`][spec], implemented to be read beside it, in this order:

- `tea/machine.py`: a machine, the one shape of a program and of its stateful
  parts
- `tea/loop.py`: the loop's `step`
- `canvas.py`, `ask.py`: the two example programs, which use the package as
  `from tea import tea`; `tea/tea.py` only re-exports
- `tea/pump.py`: the pump, the impure caller of `step`
- `tea/sources/sources.py`: what a program names of its host, subscriptions
  and commands, the event or reply each brings, and those every host offers; `tea/sources/browser.py`: those a browser host offers
- `tea/wire.py`: data, how a typed value is written as data, and how data is
  checked to be of a type
- `replay.py`: the replay harness, which replays every trace under
  `spec/*/traces/` by the spec's procedure

The checks:

    uv run python replay.py
    uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

[spec]: ../spec/README.md
