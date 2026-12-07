# The spec in Python

[`../spec/README.md`][spec], implemented to be read beside it. A program names
the library only through its public interface, `tea/tea.py`, which re-exports
what a program is written with and defines nothing: `from tea import tea`, then
`tea.Machine`. A browser host's events are the exception:
`from tea import browser`. A host, a test or a tool imports what only it uses
from that thing's own module: `from tea.pump import Pump`. Each module's test is
beside it: `x_test.py` for `x.py`. Inside `tea/`, in this order:

- `tea/machine.py`: the two kinds of machine. A tea machine, `Machine`, the
  one shape of a program and of its stateful parts; a mealy machine, `Mealy`,
  which is what a subscription is (`Each(Ask)`, the identity over the source
  `Ask`). And what an event is: a dataclass instance
- `tea/loop.py`: the loop's `step`
- `tea/clock.py`: the world's clock: its readings, `Time`, each at an `Instant`
- `tea/sampling.py`: `Sample`, a reading of a dense source taken at an event
  of another; and `Sampled`, the subscription to them, and its mealy machine
- `tea/reference.py`: `Reference`, a program run as the mealy machines of its
  subscriptions define: what a subscription means, and what the pump is held
  to
- `canvas.py`, `ask.py`: the two example programs
- `tea/monitor.py`: `Monitor`, a machine whose calls are written as records
  while its name is monitored (`monitoring`)
- `tea/trace.py`: a trace, a monitor's records written as JSON lines and read
  back, and `replay`, which checks records against a machine; `tea/wire.py`:
  how a record's values are written as JSON, and read back
- `tea/pump.py`: the pump, the impure caller of `step`, which serves `Each`
  and `Sampled` itself
- `tea/host.py`: the host, which knows no program: a pump, and modules (a
  `Performer` of each class of cause, a reconciler of each level-output, the
  world's clock). And what every host gives: `Started`, once, before all else
  but readings. `tea/browser.py`: the events a browser host gives
- `tea/testing.py`: what a test is written with: a test's world, the doubler
  (a performer), a program run on a host through a script, as written and as
  its reference; `tea/fixtures.py`: the events and machines several tests
  share
- `traces.py`: the spec's traces, each a program, its performers and a script,
  written to `../spec/`

The checks:

    uv run pyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

[spec]: ../spec/README.md
