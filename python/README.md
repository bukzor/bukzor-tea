# The spec in Python

[`../spec/README.md`][spec], implemented to be read beside it. A program names
the library only through its public interface, `tea/tea.py`, which re-exports
what a program is written with and defines nothing: `from tea import tea`, then
`tea.Machine`. A browser host's events are the exception:
`from tea import browser`. A host, a test or a tool names what only it uses
through `tea`'s facade for its kind of reader: `tea/hosting.py` for hosting a
program (`hosting.Host`, `hosting.Performer`), and `tea/testing.py` for
testing one (`testing.run`, `testing.replay`, `testing.vocabulary`), each the
facade of the group of its name, `tea[hosting]` and `tea[testing]`. A name
`tea.py` gives is named only there (`tea.Machine`). Nothing beside `tea/` names
a layer inside it. Each module's test is beside it: `x_test.py` for `x.py`.

Inside, `tea/` is cut into four layers, each a package with one facade, named
for it (`tea/core/core.py`), which re-exports what the rest of `tea/` names of
it. A layer's modules are three groups: its own code; its testing,
`tea/core[testing]`, what tests are written with, its `fixtures.py` and `testing.py`; and its tests,
`tea/core[tests]`. `layering.py` declares each group and the groups it may
name, once; `uv run python layering.py` prints it, and `layering_test.py` holds
every import to it, and reports a declared edge that no module of its group
names:

    tea: tea/core tea/derived tea/record
    tea[hosting]: tea/core tea/host
    tea[testing]: tea tea/core tea/core[testing] tea/host[testing] tea/record tea/record[testing]
    tea/browser:
    tea/core:
    tea/core[testing]: tea/core
    tea/core[tests]: tea/core tea/core[testing]
    tea/derived: tea/core
    tea/derived[tests]: tea/core tea/core[testing] tea/derived
    tea/host: tea/core
    tea/host[testing]: tea/core tea/core[testing] tea/host tea/record
    tea/host[tests]: tea/core tea/core[testing] tea/host tea/host[testing] tea/record
    tea/record: tea/core
    tea/record[testing]: tea/core tea/record
    tea/record[tests]: tea/core tea/core[testing] tea/record tea/record[testing]

- `tea/core/`: what a tea machine is, and what running one means. Pure: what
  the Lean formalizes and every binding ports.
- `tea/derived/`: what is defined with the core's public interface alone, and
  adds no law, so a formal account defines it and need not take it as given.
- `tea/record/`: a monitor's records, written as a trace and replayed. What a
  binding implements beside the core, to be checked by the traces.
- `tea/host/`: the pump and the host. Effectful, and checked by no trace.

The modules, in this order:

- `tea/core/machine.py`: the two kinds of machine. A tea machine, `Machine`, the
  one shape of a program and of its stateful parts; a mealy machine, `Mealy`,
  which is what a subscription is (`Each(Ask)`, the identity over the source
  `Ask`). And what an event is (`Event`): a value (`is_value`), told apart by
  its key (`key`), which tells `True` from `1` from `1.0` at any depth, of a frozen
  dataclass, in no place or at a part's index (`Placed`); how a module gives one
  (`Give`); what a place holds with `give` in that place (`Placed.within`); and
  what a class named as a source or a cause's class cannot be
  (`refuse_unless_class_of_events`)
- `tea/core/loop.py`: the loop's `step`
- `tea/core/clock.py`: the world's clock, a source like any other: its readings,
  `Time`, each at an `Instant`; `tea/core/started.py`: what every host gives
  first, `Started`
- `tea/core/sampling.py`: `Sample`, a reading and what it was taken at; and
  `Sampled`, the subscription to the latest event of a source taken at each
  event of another, and its mealy machine
- `tea/core/par.py`: `MachineParallel`, a row of tea machines side by side as
  one, each part told apart by its place, its index, its view among them; and
  `MachinePair`, the row of two; `InPlace`, a subscription at a place, and its
  mealy machine; `Anywhere`, a cause in places at any depth
- `tea/derived/parent.py`: `Parent(parts, holds=..., handed=..., shows=...)`,
  a tea machine made of a row, the subscriptions it holds of its own, and two
  functions of its author's: what its parts are handed of each of its own messages, and
  what it shows of its parts' views. Each type is said by its arguments.
  Tentative: the canvas is its one user, and a second parent settles it
- `canvas.py`, `ask.py`: the two example programs
- `counter.py`, `book.py`: the Elm guide's counter and HTTP example, side by
  side in a trace; `web.py`: what the book causes, `Get`, what follows it, and
  two host modules of it, one over `urllib` and one that answers from a table
- `tea/record/monitor.py`: `Monitor`, a machine whose calls are written as
  records while its name is monitored (`monitoring`)
- `tea/record/trace.py`: a trace, a monitor's records written as JSON lines and
  read back, and `replay`, which checks records against a machine;
  `tea/record/wire.py`: how a record's values are written as JSON, and read
  back, each in its place's `Vocabulary` if one is given, and a name in no place
  in the one part's that holds it
- `tea/core/changes.py`: what a host is asked to do when what a program holds
  or shows changes, `Hold(sources)` and `Show(view)`; and `Changes`, the mealy
  machine over a program's outputs that gives them
- `tea/core/run.py`: a program's `Run`, the program with the mealy machine of
  each subscription it holds, as one mealy machine over events, which calls
  `step`: what a subscription means. Pure. And `Running(program)`, the run as a
  tea machine, which a pump steps and a monitor wraps as any machine
- `tea/host/pump.py`: the pump, the impure caller of a run, which queues events,
  steps the run at each, and performs what each call gives: what `Changes`
  gives at its output, then what it caused. And what it raises once a drain has
  raised, `Failed`
- `tea/host/hosting.py`: the host, which knows no program: a pump of a
  program's run, `Running(program)` or a monitor of it, and two performers,
  each handed only its own: the program's (`Performs`), of what it causes, and
  the world's (`PerformsAndReads`), of `Hold` and `Show`, which it also asks of
  `Read`. A `Performer` is the sum of modules, each of a class of cause in any
  place, and each a `SyncPerformer` if it returns what it gives. And what it
  causes just before every event, `Read`. `tea/browser.py`: the events a
  browser host gives
- `testing.py` in each layer: what its tests are written with. The core's,
  what a subscription's mealy machine gives; the record's, what monitors record
  of a program stepped by hand; the host's, a test's world, the arena that
  holds, shows and reads its clock, and a program, or its run, played on a host
  through a script. `tea/core/fixtures.py`: the events and machines several
  tests share, two of which, `HeldAgain` and `HeldAgainWithinAnEvent`, have
  a trace in the spec;
  `tea/host/fixtures.py`: the doubler, a host module they share;
  `tea/host/test_host_refused.py`: what the checker refuses of a host,
  which `hosting_test.py` has it check
- `traces.py`: the spec's traces, each of a monitor of a program's run, with
  its performer and a script, written to `../spec/`; `run_trace_test.py`: what
  they catch of a run that is wrong
- `tea/hosting.py` and `tea/testing.py`: `tea`'s facades for a host and for a
  test or a tool; `tea/testing.py` also defines `vocabulary`, what a trace of a
  program may hold: its modules' dataclasses, and those of tea's own a run
  writes
- `layering.py`: the layering, declared, and each import held to it

To run a program, make it a host, of its run, the performer of what it causes,
and the world's performer of `Hold` and `Show` (`from tea import hosting`). Each
performer is a sum of modules, `Performer(cause, perform)`, one for each class
of cause; `hold` and `show` here are the arena's, of `(Hold, Give)` and
`(Show[ask.View], Give)`:

    world = Performer(Hold, hold) + Performer[Show[ask.View]](Show, show)
    host = Host(Running(ask.Asker()), ASKER_PERFORMER, world)
    host.give(ask.Ask(5))

A part's view is shown in its place: a `MachinePair`'s is
`(Placed(0, v0), Placed(1, v1))`. A module of `Show` gives what a placed view
names through the `give` that `within` hands it, at each place it passes, so it
is given in that place. Of `MachinePair(Counter(), Counter())`, whose view is
`Two` in `counter_test.py`, a click of the first's "+":

    def show(show: Show[Two], give: Give) -> None:
        first, _ = show.view
        (_, _, plus), give = first.within(give)
        give(plus.clicked)  # on a click, as Placed(0, Increment())

One that takes `first.value` instead gives in no place, to both, and the checker
cannot tell.

A program that samples a dense source, as the canvas samples `tea.Time`, is
given a reading only if the world reads that source: add a sync module of
`Read` that returns its present reading, `+ SyncPerformer(Read, read)`.
Without one the host passes the checker and the program is given no sample.
With one, the host leaves out every other event of the source, and refuses,
as it is held, a subscription that would be given every one, `Each(tea.Time)`
or `Each(object)`: a subscription samples only what its `samples` names.

Events reach it by `host.give(*events)`: the world's, given by whoever owns the
host, and each module's, through the `give` it is handed with its cause. A test
does it through a script: `testing.run(program, script, performer)`, as
`ask_test.py` runs the asker with `ASKER_PERFORMER` from `traces.py`.

A program is given an event, the result of what it caused too, only while it
holds a subscription that gives it (`Each(Doubled)`): one it does not hold is
dropped, silently. So is one the world gives at a place past a row's end, which
no part holds.

The checks:

    uv run basedpyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

[spec]: ../spec/README.md
