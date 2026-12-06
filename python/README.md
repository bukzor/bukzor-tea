# The spec in Python

[`../spec/README.md`][spec], implemented to be read beside it. Code outside `tea/` names the library only
through its public interface, `tea/tea.py`, which re-exports and defines
nothing: `from tea import tea`, then `tea.Machine`. A browser host's offerings
are the exception: `from tea import browser`. Inside `tea/`, in this order:

- `tea/machine.py`: a machine, the one shape of a program and of its stateful
  parts
- `tea/loop.py`: the loop's `step`
- `tea/sampling.py`: `Sampled`, a subscription to a dense source read at each
  event of another, and its meaning, the machine `Sampling`
- `canvas.py`, `ask.py`: the two example programs
- `tea/monitor.py`: `Monitor`, a machine whose calls are written as records
  while its name is monitored (`monitoring`), and `replay`, which checks
  records against a machine; `tea/wire.py`: how a record's values are written
  as JSON, and read back
- `tea/pump.py`: the pump, the impure caller of `step`
- `tea/host.py`: what a program names of its host, commands and subscriptions,
  the event a subscription brings, and those every host offers; `tea/browser.py`:
  those a browser host offers

The checks:

    uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

[spec]: ../spec/README.md
