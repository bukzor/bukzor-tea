# A monitor as a no-op at one layer and a machine at another

> [!DRAFT] agent-authored 2026-12-09 by a sub-agent of the session
> `python-layering`, for the owner's question below. `python/` read at
> `be19456`. Every result marked "measured" is rerun by
> [`monitor.d/check.sh`][check]; a cost in `python/` is an estimate, and
> marked "predicted" where nothing was run.

> In my vision, we have a "lasagna" of code, whereby monitors are defined as
> noop at one layer, but as a strict layer "machine" (be it tea, mealy or
> moore) at another. Is there a good, cheap way to achieve that duality
> today?

## Findings

- **Yes.** The program keeps `tea.Monitor(name, m)` exactly where it is
  composed, and there it is a marker: `m` on all four functions, reading and
  writing nothing. Whoever makes the run reads the markers: a function of the
  program and a mapping from names to sinks swaps each named marker for a
  machine that records. Nothing is looked up by name while the run steps, and
  no parent passes anything on. Measured on the canvas, whose clock is
  monitored two parts deep: the same world unmonitored and monitored, the same
  records as monitoring by name gives today, and all seven traces under
  `spec/` remade byte for byte.
- **Why it is cheap: the tree already has the traversal.** A program is a
  frozen dataclass (the spec's "A program"), and every combinator holds its
  parts in fields: a row in a tuple, a parent in `parts`, a run in `program`.
  So the walk that `key` and the wire's `encode` already make of a value finds
  every monitor. The spike's walk is about 40 lines.
- **There is no cheap channel.** A part's only way to the root is its
  parents' return values, and only `update` returns more than its result. So
  records as outputs that parents pass on would change every combinator and
  every hand-written parent, or what a trace records. Read, not measured: no
  channel in `python/tea` runs from a part to the root but the call stack;
  `Placed.within`'s `give` and the pump's queue are the world side's.
- **The machine can be strict.** Read as the run is stepped, the recording
  side is a mealy machine over the run's events whose output at each is the
  run's outputs and the records its monitors made, in call order. Its sink is
  a list that lives inside one step, as `Parent.update` keeps a local list of
  causes. Measured: stepped at the canvas run's events, it gives the run's
  outputs and the clock's 25 records exactly.
- **What it settles**: OBSERVATION's premise, that a monitor's sink taken as
  a value is threaded through every parent, is false: the sink goes to the
  root's reading, not to the monitor. So OBSERVATION can be answered either
  way without costing MONITORS, and the question that remains is CALLABLE?
  (below).

## The duality, in the tree's terms

**Where it is a no-op: the layer a program is composed in.** That is the core
and every program, `tea/core`, `tea/derived` and `canvas.py`, with the marker
from the record. `Monitor(name, machine)` holds a name and a machine, and
each of `init`, `update`, `view` and `subscriptions` is the machine's. That
is what the Lean already says (the Python formalized, MONITOR_ID: "`Monitor(name, m)`
is `m` on all four functions"), so the formalization changes nothing.

**Where it is a machine: the layer that makes the run.** Two forms, both in
the spike ([`monitor.d/tap.py`][tap]):

- **World side, a tea machine: `Tap(name, machine, sink)`.** The same four
  functions as `machine`; each also gives one record (`Began`, `Updated`,
  `Showed`, `Held`) to `sink`. `monitored(program, {name: sink})` builds it
  in place of each marker of a named name, rebuilding only the path to each.
  The sink is a value the root holds (`records.append`); the tap writes to it.
- **Strict, a mealy machine: `Recording(run, names)`.** Its state is the run
  of the program as composed, markers in place. Its input is an event of the
  run. At each it taps a copy of the program whose sinks append to a list made
  for that step, steps the run, and gives `Stepped(outputs, records)`. Records
  reach a sink only through whoever steps it, on the world side, which writes
  them.

## The candidates weighed

| | The candidate | Cost in `python/` | Traces under `spec/` | MONITORS kept | Strict layer performs nothing |
| --- | --- | --- | --- | --- | --- |
| A | Marker read by the root into taps (`Tap`, `monitored`) | Below. About 120 lines changed. | Unchanged, measured. | Yes: `canvas.py` unchanged. | Its own code, yes; but a tap made on the world side is called inside the core's `Run.step` (CALLABLE?). |
| A' | Marker read into a strict `Recording` | A's, and the pump and host step a recording (about 60 lines more, predicted). | Unchanged, predicted from A and the strict check. | Yes. | Yes: no callable crosses, and the only write is the root's. |
| B | Records as outputs parents pass on | The `Machine` protocol's four functions each return records (about 35 machine classes, the Lean's and TypeScript's), or records from `update` alone, which changes what a trace records. `par.py`, `parent.py`, `run.py`, `loop.py`, and every hand-written parent (`HelpWithAKey` in `canvas_test.py` among them). | All seven change, if records ride in `Output.caused`. | Yes. | Yes. But the marker is no no-op: a monitored part's type gains its records, and a parent that drops them loses them silently. |
| C | The present `ContextVar` | None. | Unchanged. | Yes. | No: `Monitor.write` reads ambient state by name and performs. It stands only if OBSERVATION is answered "no effect". |
| D | The sink handed to `Monitor` (the probe's row 7) | Row 7 of [the probe][probe]: about 80 lines, and `canvas.py` takes its clock from its root. | Unchanged, predicted. | No: the sink is threaded through every parent. | Yes. |

C is the duality already, chosen by dynamic scope: outside `monitoring` a
monitor is a no-op, inside it a writer. A is the same choice made by a value
the root holds, which is what AUTHORITY asks.

**A's cost, file by file** (predicted, from the spike's 99 lines of
`tap.py` before `Recording`):

- `tea/record/monitor.py`: `Monitor` keeps its four delegations and loses
  `write`, `SINKS`, `monitoring` and two standard-library imports (about 30
  lines out). `Tap` and `monitored` (about 70 in) go to the record's world
  side, the probe's `bkz/world/tea/record`, or for now beside the host.
- `tea/record/record.py`: `monitored` for `monitoring` (1 line).
- The nine `with monitoring(...)` sites, measured by `git grep`: `traces.py`,
  `tea/record/testing.py`, `tea/host/testing.py`, `ask_test.py`,
  `hosting_test.py`, `pump_test.py` (2), `monitor_test.py` (2); about 20
  lines. A test that a monitor in a row is found, with the spike's mutant.
- `spec/README.md`, "Monitors" and "Replaying a trace" (about 8 lines).
  `tea.py`, `canvas.py`, the Lean and the traces: nothing.
- The TypeScript mirrors it (`monitor.ts`, `record.ts`, and the four files
  that call `monitoring`, measured by `git grep`). Its classes are not dataclasses; a walk of own
  properties does the same, predicted.

**What A relies on, and its limits.**

- A monitor is found only in a dataclass's field, or a tuple in one. One
  reached only through a function (a `Parent`'s `handed`), built inside a
  method, or kept in a state records nothing, silently. Every monitor in the
  tree today is in a field. `monitored` could refuse a name it found no
  marker of, which turns that silence into an error; the spike does not.
- The walk rebuilds a node past its constructor (`object.__new__`, then each
  field set as a frozen dataclass's own `__init__` sets it), since
  `MachineParallel` overrides both. A `__post_init__` is not run again, and
  an attribute set outside the fields would be lost; the tree has none.
- It rebuilds the path from the root to each monitor once, as the run is
  made. The Python's unit 013 chose the `ContextVar` so that "a program built
  with monitors is never rebuilt to turn them on"; that was the agent's
  choice, and the owner's words there ("a decorator that noops when disabled,
  but yields an output stream ... when enabled") fit A as well.

## The spike

[`monitor.d/spike.py`][spike], run by [`check.sh`][check], against `python/`
unchanged. Measured:

- The canvas run on a test's host through `RUN_PAUSE_STEP`, unmonitored and
  through its markers (`canvas` at the run, `clock` two parts deep): the same
  sources held and views shown. Its 21 run records and 25 clock records,
  each handed to a list of its own, equal what `monitoring` gives today.
- `Recording`, stepped at the 18 events the run's records hold: the run's
  outputs at each, and the clock's 25 records.
- Each of the seven traces under `spec/`, remade by `traces.py`'s recipe with
  the sink handed to `monitored`: the file on disk, byte for byte.
- basedpyright (all checks), ruff check and format: clean. One cast, in
  `monitored`: the checker cannot see that a rebuilt node keeps its types.
- A mutant that walks no tuple, and so finds no part of a row, fails.

## What it settles in the policy

- **OBSERVATION** need not be answered for monitors. Its premise was that an
  effectful monitor needs its sink threaded through every parent; under A the
  sink is the root's. Answered "an effect", it costs MONITORS nothing; left
  open, nothing waits on it. A write elsewhere that no result depends on, a
  log, would still raise it.
- **Row 7 of [the probe][probe]** is priced again: not "threaded through every
  parent", and `canvas.py` keeps its monitor.
- **CALLABLE?** decides between A and A'. Under A, no strict code performs a
  write of its own, but the core's `Run.step` calls a tap the world side made.
  If that is an authority handed in (AUTHORITY), A is enough; if it is an
  effect (REQUESTS), A' is, at about 60 lines more.

## What the policy didn't answer

- **A callable that performs, called inside strict code** (CALLABLE?): A
  needs the answer "an authority", A' needs none.
- **Mutation that never leaves a call.** `Recording`'s step appends to a list
  made inside the step and gone after it, as `Parent.update` keeps a local
  list. Whether that is an effect is unsaid; A' and the core both need "no".
  MEMO asks it of a cache that outlives a call, not of this.
- **A walk of a higher layer's values.** `monitored` reads every field of the
  program's dataclasses, which are a higher layer's. On the world side
  MAY_NAME allows it. Kept strict, as A' wants, it is reflection over values
  the strict layer did not make (REFLECTION?, GRADES).
- **Where a reading of a layer lives.** The marker is the program's and
  strict; what reads it is the root's. The policy has the root interpret a
  layer's requests (REQUESTS, ROOT), and says nothing of a root that
  reinterprets a layer's values, which is what A and A' do.

[check]: monitor.d/check.sh
[spike]: monitor.d/spike.py
[tap]: monitor.d/tap.py
[probe]: python-tea.md
