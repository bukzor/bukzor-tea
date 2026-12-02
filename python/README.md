# The spec in Python

[`../spec/README.md`][spec], implemented to be read beside it, in this order:

- `tea.py`: data, a program, and the loop's `start` and `step`
- `canvas.py`, `ask.py`: the two example programs
- `replay.py`: the replay harness, which replays every trace under
  `spec/*/traces/` by the spec's procedure
- `pump.py`: the pump, the impure caller of `step`

The checks:

    uv run python replay.py
    uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

[spec]: ../spec/README.md
