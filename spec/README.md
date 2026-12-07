# The spec: a tea machine, its pump, and its traces

The design is the Python under [`python/`][python]; this page states it, in the
order a reader needs its terms, and names the file that holds each. A
formalization or another binding starts here and checks against the Python. Two
programs are carried the whole way: [the asker][ask], which causes events that
have results, and [the pausable canvas][canvas], which reads the time.

## Events and sources

An event is a frozen dataclass instance: something that happened, once. A
program is given events and causes events, and meets nothing else. A part of a
program is handed what its parent hands it, which need not be events: the
canvas's help is handed actions.

A source is a class of events that a host can give (`Source`, in
[`tea/machine.py`][machine]). Every host gives `Started`
([`tea/host.py`][host]), once, before every other event but a dense source's
readings; and `Time(now)` ([`tea/clock.py`][clock]), a reading of the world's
clock, where `now` is an `Instant` in whole milliseconds. A browser host's are
in [`tea/browser.py`][browser]: `KeyDown(key)` and `Frame()`. A program may name
its own: the asker's `Ask` and `Doubled`.

A dense source has a reading just before every other event's turn; a host gives
that one, and leaves out the rest. `Time` is one, so a reading of the time comes
before even `Started`.

## Mealy machines and subscriptions

A mealy machine (`Mealy`, in [`tea/machine.py`][machine]) is a state and a step.
At each event, `step(event)` gives the machine at its next state, and the
messages it gives its holder. It has no view and holds no subscriptions.

A subscription (`Subscription`, in the same file) says which events its holder
is given. It is a mealy machine at its first state, with two more things:

- `sources`: the sources it asks its host to give it. Its machine is stepped at
  each of their events.
- `match(event)`: `event` as a message, if it is one this subscription gives;
  otherwise `None`.

There are two:

- `Each(source)` (in [`tea/machine.py`][machine]): each event of the class
  `source`. Its machine is the identity: at each event of `source` it gives that
  event, and at any other it gives nothing.
- `Sampled(source, at)` (in [`tea/sampling.py`][sampling]): the dense source
  `source`, read at each event of the class `at`, given as
  `Sample(reading, event)`. Its sources are `source` and `at`. Its machine keeps
  each reading as the latest; at any other event of `at` it gives the latest
  reading, taken at that event. So it is never taken at a reading of `source`.
  Until it has seen a reading it gives nothing. Its `match` takes a `Sample`
  whose reading is of `source` and whose event is of `at`.

A subscription is a value: two equal subscriptions are one subscription.

## A program

A program is a tea machine: `Machine`, in [`tea/machine.py`][machine], a mealy
machine with a view and subscriptions. It is a frozen dataclass that implements
four functions, each pure and total:

- `init()`: its first state. It causes nothing.
- `update(state, message)`: a `Next`, which is the next state and the events it
  causes, in order.
- `view(state)`: what it shows, to whoever reads it.
- `subscriptions(state)`: the subscriptions it holds, which give it its
  messages.

The view and the subscriptions are the program's two level-outputs, each a
function of its state. Its host is handed the view anew when it changes, and the
sources the subscriptions name anew when those change ([the pump](#the-pump),
rule 3).

What a program causes only causes. If it has a result, the result is one more
event, which a host gives as any other; the program is given it only if it holds
a subscription that matches it. The asker causes `Double(n)`, and its host gives
`Doubled(n, 2 * n)`, which the asker holds `Each(Doubled)` for.

Starting is an event. A program that does something at the start holds
`Each(Started)`, and does it when given `Started`.

Every message a program is given comes from a subscription it holds: a program
is given an event only if a subscription it holds matches it.

Machines compose by hand. A part with state is a tea machine of its own, held by
its parent: the parent's subscriptions contain the part's, and the parent hands
the part messages, which may be more than the part holds. The canvas is built
so, of a clock and a help overlay.

A program is written with what [`tea/tea.py`][tea] re-exports, and names the
library only through it: `from tea import tea`, then `tea.Machine`.

## The loop

The loop is one deterministic function, `step(program, state, event)`, in
[`tea/loop.py`][loop]. Its state is the program's state. It reads no clock,
performs nothing and draws nothing.

If a subscription the program holds in `state` matches `event`, the program is
given the first such match, by `update`. Otherwise the event is dropped, and
nothing is caused. `step` gives the next state and an `Output`: what was caused,
and the subscriptions and view at the next state.

## The pump

A pump (`Pump`, in [`tea/pump.py`][pump]) is the impure caller of `step`. It
holds the program's state, a first-in-first-out queue of events, a performer of
what the program causes, a reconciler for each level-output (one for the sources
the subscriptions name, one for the view), and a reader of dense sources. Each
is its host's.

A pump wires no source itself. The sources reconciler starts and stops the
sources that the program's subscriptions name, and a source appends what it
gives. Made, a pump holds the program's first state and has reconciled both of
its level-outputs, so its host knows what the program holds before it gives any
event. Its host calls `drain`.

1. Whatever happens is appended to the queue: an event a source gives, and the
   result of something caused. Appending never calls `step`.
2. `drain` takes events from the head of the queue, one at a time, until it is
   empty. For each, it calls `step` once for each message the program is to be
   given (below).
3. After each call, it reconciles each level-output that changed. So a source
   the call took up runs by the time what it caused is performed.
4. Then it performs what that call caused, in order, each once. A result is
   appended (rule 1), so it is given after every event already queued.

A pump serves `Each` and `Sampled` itself, and no other subscription. For an
event, the program is to be given what each subscription it holds gives at that
event, each once, in order, and each by `step`, so only if a subscription the
program holds at its turn matches it:

- `Each(source)` gives the event, if it is of `source`.
- `Sampled(source, at)`, at an event of `at` that is not a reading of `source`,
  gives `Sample(reading, event)`. The pump reads `source` there and then, by its
  host's reader: the reading just before this turn.

## The host

A host (`Host`, in [`tea/host.py`][host]) is a pump and modules, and knows no
program. Every test and every trace runs on it. Its modules are of three kinds:

- A performer (`Performer(cause, perform)`) performs each cause of the class
  `cause`, once, and gives what follows as events. The host performs each cause
  by the performer of its class; the asker's are `ASKER_PERFORMERS`, in
  [`python/traces.py`][traces].
- A reconciler is handed one level-output anew when it changes: one for the
  sources the program holds, which a source may run by, and one for the view,
  which it draws.
- The world's clock, the one dense source's reader.

It gives the pump `Started` first, then whatever the world and its performers
give, all of it: it drops nothing at arrival, as the pump judges each event at
its turn. Before each event it gives a reading of the clock, which reads the
same until the pump has drained; and the pump's reader gives that reading too.
So each event's turn has a reading of `Time` just before it, the one a `Sampled`
is given there.

A test's host has test modules ([`tea/testing.py`][testing]): a clock the script
sets, reconcilers that record what they are handed, and performers such as the
doubler, `DOUBLER`.

## The reference

`Reference(program)`, in [`tea/reference.py`][reference], runs `program` as the
mealy machines of its subscriptions define. It is what a subscription means, and
what a pump is held to.

It is a tea machine. Its state is the program's state, and for each subscription
the program holds, that subscription's machine at the state it has got to. It
holds `Each(source)` for each source those subscriptions name, and nothing else.
At each event, the machine of each subscription the program holds steps. The
program is given what they give, in order, each once, by `step`: so each only
if, at its turn, a subscription the program holds matches it. Then the machine
of each subscription the program no longer holds is dropped, and each
subscription it newly holds starts its machine at its first state. Its view is
the program's.

A pump serves `Sampled` with no machine: it reads at the event. A pump and the
reference are related, as the docstring of `Reference` states:

- Run a program as it is written on one host, and `Reference(program)` on
  another with the same performers and clock, the world giving each the same
  events at the same readings of the clock. Not "the same events" in all: what a
  performer gives depends on the run.
- Premise: the program takes up no `Sampled` of a dense source at a turn it is
  given one of that source's readings.
- Then the program is given the same messages, in the same order, in the same
  states, and shows the same view once each host has drained.

The premise is needed: with it broken, the two runs differ. What the host does
(a reading before each event, read the same until drained; every event given) is
no premise: it is the one host's code.

## Monitors

A monitor (`Monitor(name, machine)`, in [`tea/monitor.py`][monitor]) is
`machine`, unchanged, under a name. While its name is monitored
(`monitoring(*names, into=sink)`), each call is written to the sink as a record
of the monitor's name and what the call was handed and gave, but never the
machine's state:

- `Began(monitor)`: `init` was called.
- `Updated(monitor, message, caused)`: `update` was given `message`, and caused
  `caused`.
- `Showed(monitor, view)`: `view` gave `view`.
- `Held(monitor, subscriptions)`: `subscriptions` gave `subscriptions`.

That write is its one side effect. A record holds no state so that a machine
that behaves the same, its state kept otherwise, is checked by the same records.

A monitor may wrap any machine, a part as well as a whole: the canvas is
monitored as `canvas`, and its clock, inside it, as `clock`. A part's records
are its run as its parent ran it: each message its parent handed it, and what it
caused, showed and held.

## The wire

How a value is written as data, and read back, is [`tea/wire.py`][wire]:

    type Data = None | bool | int | str | list[Data] | dict[str, Data]

- `encode` writes `None`, a boolean, an integer and a string as themselves; a
  sequence as a list; a class as its bare name; and a dataclass instance as a
  dict of its class's name to a dict of its fields. It writes nothing else: a
  float, a dict or a function is an error. So a machine whose records are
  written is given, causes, shows and holds only values made of these. Its
  state is never written, and may be anything: `Reference(program)`, whose state
  holds a mapping, may be monitored and its records written.
- `decode` reads that back, building an instance only of a class in the
  vocabulary it is given (`vocabulary(*modules)`: the dataclasses of those
  modules, by bare name). A list is read as a tuple. A class is read as its
  name, a string.
- Two values are the same (`same`) when they are written the same. So `True` is
  not `1`, and a tuple is a list.

> [!TODO] The owner's ruling of 2026-12-04, sensatim: whole numbers only binds
> traces and conformance. Whether an end-user's program may carry a fraction is
> undetermined.

A record is a dataclass instance, and is written as any other
(`as_json(record)`, in [`tea/trace.py`][trace]), as one JSON object:

    {"Updated": {"monitor": "asker", "message": {"Ask": {"n": 5}}, "caused": [{"Double": {"n": 5}}, {"Log": {"n": 5}}]}}

So a trace names the classes and fields of what it holds by the Python's own
names: a subscription is `{"Each": {"source": "Ask"}}`.

## Traces

A trace is a monitor's records, one per line, in call order, as a UTF-8 file of
JSON lines. Those of this spec are at `spec/<program>/traces/*.jsonl`: each the
records of a program's monitor while a host with its performers runs the program
through a script. [`python/traces.py`][traces] writes them; from `python/`:

    uv run python traces.py

and [`python/traces_test.py`][traces-test] checks that those on disk are what it
writes, and that each replays read back from disk.

A trace is a claim about a run, not about calls one by one: it holds only of a
caller that calls each function on the state the latest `update` gave (or
`init`, before any). The pump is such a caller, and so is the canvas of its
clock.

A program's trace, made by a pump, records its calls in this order. Once, as the
pump is made: `Began`, then `Held` and `Showed` at the first state. Then for each
call of `step`: `Held` at the state the message is given in; `Updated`, unless
no subscription the program holds matches it (it is dropped); then `Held` and
`Showed` at the next state. An event at which no subscription gives anything
makes no call. Replay needs only the order of `Began` and `Updated`, and where
each other record falls among them; a binding that writes conforming traces
needs all of it.

## Replaying a trace

`replay(machine, records)`, in [`tea/trace.py`][trace], runs `machine` through
the records, with a state of its own: begun at each `Began`, and given each
`Updated`'s message at the state it has reached. At that state it checks each
record, by `same`: an `Updated`'s `caused`, a `Showed`'s view, a `Held`'s
subscriptions. It yields a `Divergence`, the record and the result given
instead, for each that does not match.

A divergence changes no state, so `replay` checks every record. Past the first
divergence, though, the records may hold what this machine would not have been
given (the result of a cause it did not cause), so later divergences may follow
from the first.

Replayed alone, a part is checked as a function of what its parent handed it:
the clock, given the canvas's messages, shows and holds what it did. Whether the
parent handed it the right messages is the parent's trace to check.

A trace is read back by `from_json(line, known)`, where `known` is the
vocabulary of the program it records.

## What the formalization is owed

The Python tests these, and proves none:

1. The relation, under its premises ([The reference](#the-reference)). Tested by
   `it_gives_the_program_what_its_reference_gives_it` in
   [`tea/pump_test.py`][pump-test], and
   `it_is_given_what_its_reference_is_given` in
   [`python/canvas_test.py`][canvas-test]; the premise's need by
   `it_gives_the_program_otherwise_with_the_premise_of_the_relation_broken`,
   beside the first. Observed, not proven: the relation holds of a program that
   holds an `Each` of a dense source but takes up no `Sampled` at its readings.
2. A monitor changes nothing: for every function and arguments,
   `Monitor(name, machine)` gives what `machine` gives, monitored or not; and
   its records hold no state. `Monitor` is written so, and no test states it.
3. A trace replays: the records a monitor makes of a machine, run by a caller
   that calls each function on the latest state, replayed against that machine,
   give no divergence, and the same once written and read back. So do they
   against any machine that, from its first state, given the same messages,
   causes, shows and holds the same, however it keeps its state. Tested in
   [`tea/trace_test.py`][trace-test] (the second against `Reference` of the
   machine recorded), [`python/canvas_test.py`][canvas-test] and
   [`python/traces_test.py`][traces-test].
4. A subscription's machine gives only what its `match` matches: so `step` finds
   held what the reference's machines give, while their subscriptions are held.
   Tested for `Each` in [`tea/machine_test.py`][machine-test], which also tests
   that it gives all of it, and for `Sampled` in
   [`tea/sampling_test.py`][sampling-test].

[python]: ../python/README.md
[ask]: ask/README.md
[canvas]: canvas/README.md
[machine]: ../python/tea/machine.py
[host]: ../python/tea/host.py
[clock]: ../python/tea/clock.py
[browser]: ../python/tea/browser.py
[sampling]: ../python/tea/sampling.py
[tea]: ../python/tea/tea.py
[loop]: ../python/tea/loop.py
[pump]: ../python/tea/pump.py
[pump-test]: ../python/tea/pump_test.py
[reference]: ../python/tea/reference.py
[monitor]: ../python/tea/monitor.py
[trace]: ../python/tea/trace.py
[trace-test]: ../python/tea/trace_test.py
[testing]: ../python/tea/testing.py
[machine-test]: ../python/tea/machine_test.py
[sampling-test]: ../python/tea/sampling_test.py
[wire]: ../python/tea/wire.py
[traces]: ../python/traces.py
[traces-test]: ../python/traces_test.py
[canvas-test]: ../python/canvas_test.py
