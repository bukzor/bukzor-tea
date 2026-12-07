# Lines for the formalization todo, from reading the Lean beside the Python

From the session `lean-vs-python`, 2026-12-06, at the owner's request ("please
act on your suggestions"). For the writer of
`../../../todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`: these
are lines to add to it or to correct in it. **Standing: this session's claims**,
from reading `docs/dev/mealy-kernel/` whole beside `python/` and `spec/`. None
asks for a change to the Python.

## One correction

The todo says of the relation: "A home in the kernel's term language
(`Mealy/Term.lean`, `Equiv.lean`, `Opt.lean`) is likely; the fit is
unverified." It does not fit. A `Term` is over finite types only (`Ty`: unit,
sum, product), and `decEq` decides by enumerating them. The time is an
unbounded integer and events are open. The relation is proved on the record,
`Machine`, by a bisimulation written by hand (`Machine.TraceEq.of_map`,
`Bisim.sound`).

## Lines to add

- The relation is not an instance of the kernel's `≈` (`TraceEq`: one input
  list, outputs equal tick for tick, for every input list), so the kernel's
  congruences do not prove it. It differs three ways. The two runs read
  different streams: the reference every reading, the pump a thinned stream
  and readings it asks for. What is compared is the messages concatenated, and
  the view at a drain's end, not each tick's output. And it holds under
  premises, where the kernel has no equivalence under an assumption about the
  environment, and no congruence for one. The Lean owes a new relation, not a
  new theorem about the old one.
- To state the relation at all, the Lean must hold what it left out by design
  (the bridge plan's rung 5: "the queue is the pump's"): the pump, its queue,
  and a host. `drain` runs until the queue is empty, which a program whose
  results cause more results never reaches, so it is not a total function as
  written. A statement event by event avoids it.
- A subscription is two things in the Lean. The Python's is a value with
  equality (`Reference` keys machines by it) and is also a mealy machine. A
  Lean `Machine` holds its state's type as a field and has no decidable
  equality. So: a code with decidable equality, and a function from the code
  to its `Machine`, as `Term` and `Term.denote` already are.
- Events need a universe of their own. A source is a class, matched by
  `isinstance`, so sources carry a subclass order (`Tock` is a `Tick`;
  `at=object` is every event). A `Sample` holds two events, so the type is
  recursive. And a message is given back to `step` as an event (`Reference`
  does), so messages embed in events.
- A tea machine's view and subscriptions exist before any event (the pump
  reconciles both when it is made). The kernel's `Machine` gives an output only
  at a step. The Lean needs a convention for the first outputs, and "equivalent
  programs have equivalent loops" (today's `Loop.machine_congr`) needs equal
  first subscriptions as a side condition, as it needs equal `onReply` now.
- What gets simpler, so that it is not rebuilt: the loop is a `loopD` around
  the program whose register is the subscriptions held, and nothing else. No
  tag, `pending`, `unsent`, empty tick or level-input survives in the loop, and
  about twenty of `Tea/LoopLaws.lean`'s twenty-three theorems are about those.
  "A reply is delivered exactly when it is owed, and once" has no successor:
  that a result is given once is now the host's affair.
- `Tea/Ports.lean`'s level-input is not dead. The pump takes a reading at an
  event's turn, which is a machine given an event beside a reading. That is
  the natural Lean statement of the fast layer, and more exactly so if unit
  024 makes `Read` a function.
- For the kernel session, which has not been told: `lake test` cannot pass
  now. `TeaTrace test` requires eight generated trace files under
  `spec/*/traces/` and replays every file there in the old line format; unit
  025 replaced them all. Read from `TeaTrace.lean` (`compareGenerated`,
  `Line.ofData`); not run.

## Changed by a ruling of the same day

The note beside this one,
`024-the-relation-and-what-a-monitor-writes.md`, carries the owner's ruling
that a monitor writes no state. It rewrites two of the todo's lines ("A
monitor", "The trace's JSON") and the spec's obligations 2 and 3: a trace
becomes a run's inputs and outputs in order, valid for a machine when the run
on those inputs gives those outputs. That is the kernel's `run`, so two `≈`
machines satisfy the same traces by definition.
