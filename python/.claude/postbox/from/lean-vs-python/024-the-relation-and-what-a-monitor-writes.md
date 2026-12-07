# Three things, from reading the Lean beside the Python

From the session `lean-vs-python`, 2026-12-06, at the owner's request ("please
act on your suggestions"). The owner asked this session to compare
`docs/dev/mealy-kernel/` with `python/` and say where the Python's changes
trouble the formalization. Two of what follows are **this session's claims**,
each with a probe that runs; the third is **the owner's ruling**. All three
bear on unit 024, which has not started. Lines for the formalization todo are
beside this, in `000-what-the-lean-needs-told.md`.

## 1. The relation fails with no premise broken (a claim, probed)

`trash/lean-vs-python/probe.py`, from `python/`:

    PYTHONPATH=. uv run python ../trash/lean-vs-python/probe.py

The program holds `Each(Tick)` and `Sampled(Time, at=Tick)`. Given a tick, it
causes `Double(n)`. Once it has been given a sample, it also holds
`Each(Doubled)`. The script is one tick. So one event gives two messages: the
first causes a result, and the second takes up the subscription that holds
the result.

- As written, it is given the tick and the sample, and never the `Doubled`.
  The pump steps the tick, reconciles, and performs `Double`; the test host's
  `give` drops the `Doubled`, whose class is not yet running; then the pump
  steps the sample.
- As its reference, it is given all three. Both messages are given inside one
  `update`, so the pump reconciles after both, and `Doubled` is running when
  `Double` is performed.

No premise in `Reference`'s docstring is broken. The words "their hosts giving
the same events" hide it: they are a premise too, and one a host cannot be
held to, since what a host gives depends on what is running when a cause is
performed, and the two runs differ there.

Two changes each make the runs equal:

- The host does not gate when it gives; the pump already drops what is not
  held at its turn. Probed (`probe2.py`, A): equal, three messages each.
- The pump performs what an event's messages caused once all of them are
  stepped, as the reference does. Not probed.

This session prefers the second, since the reference is the definition and it
performs by the event. But it is 024's question: which of the two is a duty
of a host, and which of the pump.

For the formalization it matters either way. A relation that says "the hosts
give the same events" cannot be proved of a pump and a host joined in a loop.
It wants a host in the statement, or the statement made over the stream the
queue holds.

## 2. Premise 3 patches where the latest reading is kept (a claim, probed)

Unit 028's Open Question says of premise 3: "arguably the pump is right and
the reference's start is too late". This session agrees, and the cause is
where the latest reading lives. Each `Sampled` keeps its own, so one newly
held has seen none, though the world has one.

`probe2.py`, B: a reference that keeps the latest reading itself, and first
steps a newly held subscription's machine at it, gives 028's broken-premise
case (`TimeAtTickFromAReading`) the same as the pump. The plain reference
does not. So with the latest reading kept by the reference, premise 3 goes.
The probe's reference knows that `Time` is dense, which `Reference` today does
not: that is the cost, and it is unbuilt beyond the probe.

For 024's third hypothesis (a dense source that offers its reading when
asked): from the Lean's side that is the form to want. A pump that takes a
reading at an event's turn is a machine given an event beside a reading,
which `Tea/Ports.lean` already holds as its level-input; premise 2 goes with
`Read`; and premise 1 becomes a plain statement about the stream (a reading
just before each event a held `Sampled` is taken at) in place of one about
what a machine would have given.

## 3. A monitor writes no state (the owner's ruling)

> [!@bukzor] 2026-12-06: "just define trace equality, for that particular
> purpose, as not including internal state and/or modify that particular
> monitor to not write out state in fact, perhaps monitors should never write
> out state." Then, to this session's "monitors never write state", with the
> consequences below: "agreed."

Why it was asked: a record that holds the state binds every machine replayed
against it to the Python's representation of its state. The Lean's canvas
keeps `origin, frozen, help`, behaves as the Python's does, and would fail
every record. So would any machine the kernel has minimized.

The consequences this session put to the owner, which "agreed" covers in
substance; the wording and the build are yours:

- A record holds no state: `init` marks the start; `update` holds the message
  and what was caused; `view` and `subscriptions` hold what they gave.
- `replay` threads a state of its own: from `init`, each recorded message in
  order, each view, subscriptions and caused checked at the state it has
  reached. It no longer checks a record alone, and is not to be trusted past
  the first divergence.
- A trace is then a claim about a run: it holds only of a caller that calls
  each function on the state the last `update` gave. The pump does. The spec
  owes that sentence.
- The spec's rule that a monitored machine's state is made of wire values
  goes; `Reference`, whose state holds a mapping, could then be monitored.
- Touched: `tea/monitor.py`, `tea/trace.py`, the spec's "Monitors", "The
  wire", "Traces", "Replaying a trace" and obligations 2 and 3 of "What the
  formalization is owed", and the three traces.

Not ruled: whether this is a unit before 024, inside it, or after.
