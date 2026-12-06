# The spec in Python

[`../spec/README.md`][spec], implemented to be read beside it. Code outside `tea/` names the library only
through its public interface, `tea/tea.py`, which re-exports and defines
nothing: `from tea import tea`, then `tea.Machine`. A browser host's offerings
are the exception: `from tea import browser`. Inside `tea/`, in this order:

- `tea/machine.py`: a machine, the one shape of a program and of its stateful
  parts, and what an event and a subscription are (a dataclass instance, and
  one that matches events: `Each(Ask)`); and a `Program`, a machine a host
  runs as it is, which holds only `Each`
- `tea/loop.py`: the loop's `step`
- `tea/sampling.py`: `Sample`, a reading of a dense source taken at an event
  of another; `Sampled`, the subscription to them; and its meaning, the machine
  `Sampling`, a `Program` made of a machine that may hold `Sampled`
- `canvas.py`, `ask.py`: the two example programs
- `tea/monitor.py`: `Monitor`, a machine whose calls are written as records
  while its name is monitored (`monitoring`), and `replay`, which checks
  records against a machine; `tea/wire.py`: how a record's values are written
  as JSON, and read back
- `tea/pump.py`: the pump, the impure caller of `step`
- `tea/host.py`: what every host offers, the world's time and `Read`, which
  causes a reading of it; `tea/browser.py`: the events a browser host offers

The checks:

    uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

[spec]: ../spec/README.md
