# The spec in Python

[`../spec/README.md`][spec], implemented to be read beside it. Code outside `tea/` names the library only
through its public interface, `tea/tea.py`, which re-exports and defines
nothing: `from tea import tea`, then `tea.Machine`. A browser host's offerings
are the exception: `from tea import browser`. Inside `tea/`, in this order:

- `tea/machine.py`: the two kinds of machine. A tea machine, `Machine`, the
  one shape of a program and of its stateful parts; a mealy machine, `Mealy`,
  which is what a subscription is (`Each(Ask)`, the identity over the source
  `Ask`). And what an event is: a dataclass instance
- `tea/loop.py`: the loop's `step`
- `tea/sampling.py`: `Sample`, a reading of a dense source taken at an event
  of another; and `Sampled`, the subscription to them, and its mealy machine
- `tea/reference.py`: `Reference`, a program run as the mealy machines of its
  subscriptions define: what a subscription means, and what the pump is held
  to
- `canvas.py`, `ask.py`: the two example programs
- `tea/monitor.py`: `Monitor`, a machine whose calls are written as records
  while its name is monitored (`monitoring`), and `replay`, which checks
  records against a machine; `tea/wire.py`: how a record's values are written
  as JSON, and read back
- `tea/pump.py`: the pump, the impure caller of `step`, which serves `Each`
  and `Sampled` itself
- `tea/host.py`: what every host offers, the world's time and `Read`, which
  causes a reading of it; `tea/browser.py`: the events a browser host offers

The checks:

    uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

[spec]: ../spec/README.md
