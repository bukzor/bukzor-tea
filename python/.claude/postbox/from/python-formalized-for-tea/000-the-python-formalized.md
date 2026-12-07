# The Python, formalized from first principles

> [!DRAFT] agent-authored 2026-12-06 by the session `python-formalized-for-tea`,
> at the owner's request: "a /formalization of the python as it is now, from
> first principles, to start thinking about a replacement for Tea/". Vetoable
> throughout. Nothing here changes the Python, the spec or the Lean.

> [!WARNING] Stale in part, found 2026-12-06 23:05 at `ab3385c`. Units 030 and
> 031 landed after this was read: the pump now runs each held subscription's
> mealy machine (`Pump.machines`), and `reference.py`, the relation and its
> premise are gone. So `SERVE`, `TURN`, `PUMP_GRAIN`, `REFERENCE`, `RELATION`,
> `PREMISE_CAUSE`, `PUMP_SIMULATES` and the probe describe a tree that no
> longer exists; `FORMAL_STATE` and `ELABORATION` are now the code. Unit 033,
> in flight, removes `match`, which `ACCEPTS` and `DELIVER` rest on. `EVENTS`,
> `MACHINES`, `TRACES`, `COMPOSITION`, `SAMPLING_GENERAL` and
> `MEMORY_IS_THE_SUBSCRIPTIONS` stand. No re-read is owed by this session: the
> handover's formalization replaces this file, by two blind passes and a
> reconciler (`docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md`, "The
> formalization at the handover").

Read from `python/` and `spec/` at commit `1181abd`, with units 024 (the host
knows no program) and 029 (a monitor writes no state) taken as done. Notation:
`Skill(llm-claims)`. Each identification says what the things are, what acts on
them, what must hold, its smallest example in the tree, and when it goes stale.

The probe behind the claims marked `certified(probe)`, from `python/`:

    PYTHONPATH=. uv run python ../trash/python-formalized-for-tea/probe.py

## Layer 0

A program is a pure state machine over messages, Mealy in what it causes and
Moore in what it shows. A run feeds it, in queue order, the messages that its
own shown subscriptions make of each (reading, event) the world offers, each
delivered only if a subscription shown at that moment accepts it.

Five laws carry it: `TEA`, `SERVE`, `DELIVER`, `TURN`, `QUEUE`. Everything else
in `python/tea/` is either the environment of that machine (`HOST_ENV`), a
second definition of `SERVE` (`REFERENCE`), or an observation of it (`TRACE`).

## The ledger

* EVENTS+: what the world and a program exchange -- ontology: event, source, dense source, reading, item, message
  * EVENT: an event is a value of one universe `E` with decidable equality: a frozen dataclass instance. Eg `Ask(5)`. Stale when an event carries identity or mutable state.
  * SOURCE: a source is a decidable predicate on `E` (a class, asked by `isinstance`), ordered by inclusion, with `object` on top. Eg `Tock` is within `Tick`, so `Each(Tick)` gives `Tock(10)`. Stale when a subscription selects by anything but membership.
  * DENSE: a dense source has a present value, its reading, at every turn. `Time` is the only one. The host exhibits it as one reading queued just before each event, the same reading until the queue is drained (`Host.give`). Stale when a second dense source is read at a different instant from the first.
  * ITEM <- DENSE: so what the world offers at each turn is a pair `(reading, x)`, where `x` is an event or that reading itself. The queue holds the pair as two entries. Eg `[Time(5000), KeyDown("r")]`. Stale when a host queues an event with no reading before it.
  * MESSAGE: a program's message is an event or a `Sample(reading, event)`: `M = E + R x E`, with no recursion. A part's message is whatever its parent hands it. Eg the clock's `Sample(Time(5000), "toggle")`, whose second field is no event. Stale when a message is queued again as an event (only `Reference` does, and it is itself a program).
* MACHINES+ <- EVENTS: the two shapes -- ontology: mealy machine, tea machine, causes, shows
  * MEALY: a mealy machine is a state with `step : E -> Self x List M`: the kernel's `Machine E (List M)` at one of its states. Eg `Latest(sampled, reading)`. Stale when a step reads anything but its event.
  * TEA: a tea machine is `(S, init : S, update : S x M -> S x List C, view : S -> V, subscriptions : S -> List Sub)`, each pure and total. Over `n` messages it gives `n` lists of causes and `n + 1` shown values: Mealy in what it causes, Moore in what it shows. Eg `Asker`: `S = int`. Stale when `init` causes something, or a function reads beyond its arguments.
  * SHOWN+ <- TEA: view and subscriptions are one level-output, `shows : S -> List Sub x V`. Nothing in the tree treats the two differently before the host splits them. The Python's two methods stay, as they read better. Stale when one of the two stops being a function of the state alone.
  * FIRST_SHOWN <- TEA: the kernel's `run` gives one output per input (`run_length`), so `shows(init)` has no tick. A tea machine in the kernel is `Machine M (List C x Shown)`, giving the next state's `shows`, beside one more datum, `shows(init)`. Two tea machines are equal when those data are equal and the machines are `≈`. Eg the first two lines after `init` in `asked-twice.jsonl`. Stale when a host first reads `shows` only after `Started`.
* SUBSCRIPTIONS+ <- MACHINES: how events become messages -- ontology: subscription, accepts, serves, held
  * SUB_CODE: a subscription is a value with decidable equality, of two kinds, `Each(C)` and `Sampled(R, A)`, read three ways: the sources it names, the messages it accepts, and the mealy machine it denotes. A program holds the ones its state shows. Stale when a third kind is added: `Pump.serve` raises on it.
  * ACCEPTS: `match` is a predicate. For both kinds it returns its argument or `None`. So "the first such match" in `loop.matched` is "any match", and the order of subscriptions never decides whether a message is delivered. Eg `Sampled(Time, at=Tick).match(m) == m`. Stale when a subscription's `match` returns something other than its argument, as a mapping subscription would. -- certified(probe in session, 2026-12-06: `match is identity: True True`)
  * SERVE: what a subscription gives at an item is a function of the item alone: `Each(C)` gives `x` if `x` is of `C`; `Sampled(R, A)` gives `Sample(reading, x)` if `x` is of `A` and not of `R`. This is `Pump.serve`. Neither kind keeps state once the reading is beside the event. Stale when a kind of subscription needs memory (a debounce).
  * SUB_ORDER <- SERVE: the order of the held list decides two things only: the order of one item's messages, and the order of the sources handed to the reconciler. Its messages at one item are a duplicate-free sequence, by value. Eg `Twice`: `Sampled(Time, at=Tick)` and `Sampled(Time, at=Tock)` both give `Sample(Time(200), Tock(10))`, delivered once. Stale when two deliveries of equal messages at one item must be told apart.
  * SAMPLED_MACHINE: the mealy machine `Sampled(R, A)` denotes is a register of the latest reading, empty at first, before `SERVE`'s sampler. The register is the subscription's own, and starts empty each time the subscription is taken up. Eg `Latest`. Stale when the latest reading is kept anywhere else.
  * GIVES_WITHIN_ACCEPTS <- ACCEPTS SERVE: every message a subscription gives, it accepts (the spec's obligation 4). The converse fails for `Sampled`: `Sampled(Time, at=object)` accepts `Sample(t, t')` of two readings, which it never gives. So `accepts` is an upper bound of what is given. Harmless while only served messages reach `DELIVER`. Stale when a caller hands `loop.step` a message nothing served. -- certified(probe in session: `match` gives the sample; `gives(s, [t, t, Tick(1)])` gives one message)
* RUN+ <- SUBSCRIPTIONS: a program run -- ontology: deliver, turn, queue, drain, pump, reference
  * DELIVER <- ACCEPTS: `deliver(P, s, m)` is `update(s, m)` if a subscription in `subscriptions(s)` accepts `m`, and `(s, [])` otherwise. This is `loop.step`, whose parameter `event` is a message. Acceptance is by value: by any held subscription, which need not be the one that gave it. Eg `UntilPoked` in `pump_test.py`: a sample served, then dropped at its turn. Stale when delivery depends on which subscription gave the message.
  * TURN <- SERVE DELIVER SUB_ORDER: `turn(P, s, item)` folds `deliver` over the messages that `subscriptions(s)` serve at `item`, and concatenates what they cause. The messages are served from the state at the turn's start; each is gated at the state it meets. Its state is the program's and nothing more, so it is a kernel `Machine (R x E) (List C x Shown)` with `State = P.State`. Stale when the pump keeps anything between items that is no function of the program's state. -- certified(probe: on all nine programs of `pump_test.py`'s relation tests, the messages given, the states they are given in and the last view equal the real `Host`'s)
  * QUEUE <- TURN: the closed system is `turn` and one first-in-first-out queue of items. What a cause's performer gives is appended behind everything queued. The queue is the only feedback: a `loopD` whose register is the queue. Eg `asked-twice.jsonl`: `Doubled(5, 10)` is given after `Ask(7)`. Stale when a result is given ahead of a queued event.
  * DRAIN <- QUEUE: `drain` iterates `turn` until the queue is empty, so it is partial: a program whose results cause results never ends it. Every law here is stated item by item.
  * STARTED: the first item is `(reading, Started())`, and no later one is. This is a premise on the stream of items, and no part of any machine.
  * PUMP_GRAIN <- TURN: `Pump.drain` reconciles and performs after each message; `turn` yields once per item. A program cannot tell them apart, since a result lands behind the queue either way. A host can: it is handed the views between one item's messages. So the pump is `turn` up to: causes concatenated per item, and the last `shows` per item. That is coarser than the kernel's `≈`, which compares tick for tick. Stale when a host gates an event at arrival by what is running (before 024, the test host did).
  * REFERENCE <- SAMPLED_MACHINE DELIVER: `Reference(P)` is a tea machine over raw events. Its state is `P`'s and, for each held subscription, its mealy machine. It folds `deliver` over what those machines give, then drops and starts machines by what `P` now holds. It holds `Each` of every source named.
  * RELATION?+ <- REFERENCE TURN: `P` and `Reference(P)`, on like hosts, are given the same messages in the same states and end on the same view, if `P` takes up no `Sampled` of a dense source at a turn it is given one of that source's readings. Eight programs agree and one breaks the premise and differs (`pump_test.py`). A proof would close it.
  * PREMISE_CAUSE <- RELATION SAMPLED_MACHINE ITEM: the premise has one cause in two parts. A level travels the queue as events, and each `Sampled` keeps its own register, empty when taken up. A fresh register sees a reading before its first event, by `ITEM`, unless it is taken up at the reading's own turn. And a program has a turn at a reading only by holding `Each` over a dense source. Eg `TimeAtTickFromAReading`, which holds `Each(Time)`.
* HOST_ENV+ <- RUN: the host is the environment of `turn` -- ontology: performer, reconciler, reader
  * HOST_KINDS <- TURN QUEUE: each of the host's three kinds of module is one edge of `turn`'s type. The reader supplies the `R` of each item. A performer closes `C` back to the queue. A reconciler consumes `Shown`. None is inside a program's machine, so a law of a program is stated over every stream of items.
  * RECONCILE: a reconciler is handed its level only when it changes, so what it does is a function of `shows` with repeats removed. The sources reconciler is handed the sources named, never the subscriptions. Eg `it_reconciles_only_what_changed`: `[(Poke,), (Poke, Tick), (Poke,)]`.
  * HOST_DUTIES+: three things hold of a host and are invisible in `turn`: each cause is performed once, in order; a source that is held runs before any cause is performed that could make it give; a held source's events are all queued. They are the host's to keep and no theorem of the program layer.
* TRACES+ <- MACHINES: a run, observed -- ontology: monitor, record, trace, replay, wire
  * MONITOR_ID: `Monitor(name, m)` is `m` on all four functions. Writing a record is outside the model. So the Lean defines no monitor, and "a monitor changes nothing" (the spec's obligation 2) has nothing to prove.
  * TRACE! (todo) <- FIRST_SHOWN: the owner, 2026-12-06: "perhaps monitors should never write out state", and "agreed" to a trace as a run's inputs and outputs in order. So a trace is `shows(init)`, then for each message what was caused and shown. It is valid for a machine when the kernel's `run` on its messages gives its outputs, and `≈` machines with equal first `shows` satisfy the same traces.
  * TRACE_INPUTS <- TRACE DELIVER: a monitor sees `update`, so a trace's inputs are delivered messages. A dropped message and an item nothing serves leave no record. A trace binds the tea machine and says nothing of `SERVE`, `DELIVER` or `QUEUE`.
  * WIRE_EQ: `same` is equality of encodings, and `encode` is many-to-one: a tuple is a list, and a class is its name. `decode` does not undo it for a class: `Each(source="Ask")`. Outputs are compared by `same`, so that is harmless. Inputs are fed to `update` decoded, so a message holds no class and no list. Stale when an event carries a class.
  * PART_TRACE <- TRACE: a monitor on a part records the part's run under the messages its parent hands it. Eg `clock` inside `canvas`.
* COMPOSITION+ <- MACHINES: parts -- ontology: part, parent
  * PART: a part is a tea machine in a field of its parent. The parent's state holds the part's, its subscriptions list the part's, and its `update` routes by the message's value. In the kernel that is `par` of the parts behind an `arr`. Nothing in the tree is a combinator, so this is a convention with one instance, `Canvas`. Stale when a combinator is written.

## Reductions

What the basis shows unnecessary. Each is this session's, and none is built.

* REDUCTIONS+ <- RUN SUBSCRIPTIONS: -- ontology: level beside event
  * ~~LEVEL_BESIDE_EVENT~~: state what a subscription denotes over the item, `(reading, event)`, in place of over a stream in which readings are events. Then both kinds are memoryless (`arr`), and `Pump.serve` is the definition, with nothing to be held to. Six things go: the reading as a queue entry, `not isinstance(event, source)`, a dense source among `Sampled.sources`, the per-subscription machines of `Reference`, the premise, and `RELATION` as a theorem between two runs. One lemma remains, in the kernel's own terms: a register over the stream of readings is the level. The program stays edge-only; the level is at the boundary of host and subscription, where `Tea/Ports.lean` already has a place for it. `Mealy` stays the general shape of a subscription, for a kind that needs memory. Evidence: the probe above, whose `turn` has no register and matches the host on the premise-breaking program too; and `trash/lean-vs-python/probe2.py`, B. The owner's ruling closes it, against "every subscription is a small machine" as built in 022. -- retracted 2026-12-06 on the owner's two points: removing the level deleted a great deal, and "sampling is not particular to time": many sources give edges faster than a program cares to take them. For such a source nothing in the world holds a present value to read, so a latest-holder over edges is the definition and no reduction of it. Succeeded by `SAMPLING_GENERAL` and `REGISTER_PER_SOURCE`.
  * SAMPLING_GENERAL! : the owner, 2026-12-06: "there are in general many events that *can* send edges much more quickly than we care to process them, and so sampling is not particular to time".
  * DENSE_IS_THE_SUBSCRIBERS+ <- SAMPLING_GENERAL: so density is a way of holding a source, and no kind of source. `Each(S)` asks for every edge of `S`; `Sampled(S, at=A)` asks for the latest edge of `S` at each `A`. Both are meaningful of any source. `DENSE` above is then one fact about `Time` alone: it has no "every edge", so its host gives the one reading before each other event. Eg a pointer's moves: `Each(Move)` or `Sampled(Move, at=Frame)`. Stale when a source can be sampled but not listened to.
  * ~~REGISTER_PER_SOURCE~~: the register of the latest edge belongs to the source and lives while anything the program holds names that source; `Sampled(S, A)` is the memoryless sampler behind it. Today it belongs to the subscription and starts empty when the subscription is taken up (`SAMPLED_MACHINE`), which is the premise's whole cause: at the breaking turn the program already holds `Each(Time)`, so the source's register has the reading that the fresh subscription's has not. With it, "nothing until a reading is seen" stays, honestly, for a source nobody held before; `Reference`'s state is the program's and one latest edge per source; every input stays an edge; and the premise goes. It is also where a host keeps it: one latest value per listener. Evidence: `trash/lean-vs-python/probe2.py`, B, by that session's report (it no longer imports against the moving tree; not rerun here). A reference so built, agreeing with the pump on `TimeAtTickFromAReading`, would close it. -- retracted 2026-12-06 on the owner's point (`MEMORY_IS_THE_SUBSCRIPTIONS`): it factors `Sampled` alone, whose whole memory happens to be the source's last edge. Succeeded by `MEMORY_AT_TAKE_UP` and `PUMP_SIMULATES`.
  * MEMORY_IS_THE_SUBSCRIPTIONS!: the owner, 2026-12-06: "sample need not be so simple. 'Sample at X Hz, when value > Y' -- the sample will be differ depending on X an Y, which are (i assume, still?) denoted by the subscription. To try to take the samples befcore the subscription is known... I don't know how you'd do that."
  * MEMORY_AT_TAKE_UP <- MEMORY_IS_THE_SUBSCRIPTIONS SAMPLED_MACHINE: a subscription's memory is its own and begins when it is taken up, since what it must remember depends on its parameters, which nobody has before then. So `SAMPLED_MACHINE` and `Reference` are the definition as they stand, and at the premise-breaking turn the reference is right: the pump answers with a reading from before the subscription existed. Stale when every kind's memory is a function of its sources' last edges alone.
  * FORMAL_STATE!: the owner, 2026-12-06: "at the formal desciption, yes, the state is fully in the program, if you include any/all subscription machines. the state held by the pump is an optimization to simulate those machines that 'would be' part of the program, otherwise."
  * ELABORATION+ <- FORMAL_STATE REFERENCE MEMORY_AT_TAKE_UP: so the formal object is one tea machine, `Reference(P)`: its state is `P`'s and the machine of each subscription `P` holds, and it holds `Each` alone. A program with subscriptions elaborates to it, and `Each` is the one subscription the formal layer needs as a primitive. `TURN` is the fast layer's form of it, exact for kinds the pump serves with no memory. Eg `Reference(Witness())` holds `Each(Time)`, `Each(Tick)`, `Each(Poke)`. Stale when the pump serves a kind that `Reference` cannot run.
  * PUMP_SIMULATES?+ <- MEMORY_AT_TAKE_UP RELATION PREMISE_CAUSE: state the relation kind by kind: what the pump keeps for a held subscription simulates that subscription's mealy machine from take-up. For a kind with memory (a rate, a threshold) the pump must keep such state anyway. For `Sampled` it keeps none, and is wrong by one bit: whether a reading has arrived since take-up. Keeping that bit makes the pump conform and removes the premise, which is a hypothesis about the whole program; a per-kind simulation has none, and composes as kinds are added. What the pump keeps is then no state of the design: it represents the machines of `FORMAL_STATE`. Declined: keeping the premise, which every proof and every binding then carries for a corner only `Each` of the time reaches. A pump so changed, agreeing with `Reference` on `TimeAtTickFromAReading`, would close it.
  * ~~EACH_DENSE~~: whether `Each` over a dense source means anything. It is the one way to break the premise (`PREMISE_CAUSE`). Two things hold one: the fixture `TimeAtTickFromAReading`, written to break the premise, and `Reference` itself, which is how its machines are given readings. So readings are events for the reference's sake alone. If a program's `Each` ranges over sources that are not dense, `RELATION` holds with no premise as the Python stands; `Reference` is then the one holder, and under `LEVEL_BESIDE_EVENT` there is none. -- retracted 2026-12-06: answered by `DENSE_IS_THE_SUBSCRIBERS`. `Each` over a fast source is meaningful, so the premise is not removed by forbidding it.
  * ACCEPTS_IS_IMAGE?+ <- GIVES_WITHIN_ACCEPTS SERVE: define `accepts(sub, m)` as "`sub` serves `m` at some item". Under a memoryless `SERVE` it is decidable per kind, the spec's obligation 4 holds by construction, and `Sampled`'s gap closes. A third kind of subscription that could not say what it gives would refute it.

## The questions, sorted

* QUESTIONS+: what the formalization was owed, by the todo and by `lean-vs-python`'s notes
  * Q_DECIDED <- TURN TEA: the basis decides these.
    * The loop's state is the program's state alone (`TURN`).
    * `init`'s unsent commands, tags, `pending` and "a reply is delivered exactly when owed" have no successor (`TEA`, `DELIVER`).
    * The first outputs are one datum beside the machine (`FIRST_SHOWN`).
    * The pump against `turn` is a coarsening by item, and a new relation (`PUMP_GRAIN`); the kernel's `≈` serves everywhere else.
  * Q_DISSOLVED <- ACCEPTS MESSAGE MONITOR_ID DRAIN: these stop being askable.
    * "Which subscription matches first": `match` is a predicate (`ACCEPTS`).
    * "Events need a recursive universe, since a message is given back to `step`": `step` takes messages, and `M = E + R x E` (`MESSAGE`, `DELIVER`).
    * "The erasure law of a monitor": a monitor is the identity (`MONITOR_ID`).
    * "`drain` is not total": no law is stated of `drain` (`DRAIN`).
    * Under `PUMP_SIMULATES`: the relation's premise. The relation stays, as one simulation per kind of subscription.
  * Q_OPEN: these stay.
    * `PUMP_SIMULATES`, which is the owner's.
    * TRACE_SCRIPT?: a trace holds no events, so replay cannot check another binding's pump (`TRACE_INPUTS`). Whether the script that made a trace belongs on the wire beside it.
    * PART_ROUTING?: whether a parent owes a part every message the part's subscriptions give. Nothing checks it.
    * RECORD_SHAPE?: what each of the four records holds once it holds no state. Unit 029's to settle.
    * Whether a program's values may carry a fraction (the spec's own `[!TODO]`).

## What becomes of `Tea/`

For the kernel session, whose tree it is. A part's fate is by the claims above;
`Level` has no successor: every input is an edge (`SAMPLING_GENERAL`).

| `Tea/` holds                                                    | Fate                                                                                         |
| --------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `Ports.Level`, read by `step` and `view`                        | obviated: a fast source is sampled by a subscription (`DENSE_IS_THE_SUBSCRIBERS`)          |
| `Ports.init`'s commands, `unsent`                               | obviated: `init` is a state; starting is `Started` (`TEA`, `STARTED`)                        |
| `Program.Cmd`, `Route`, `onReply`                               | obviated: a result is an event, gated like any other (`DELIVER`)                             |
| `Program.Subs`, `View`                                          | preserved, as one `Shown`, with `shows(init)` beside the machine (`SHOWN`, `FIRST_SHOWN`)    |
| `Loop.Arrival`, `Sent`, tags, `pending`                         | obviated: no successor                                                                       |
| `Loop.step`, `Loop.machine`                                     | improved: `turn`, with `State = P.State`                                                     |
| `LoopLaws`: the tag and reply laws (about seventeen)            | obviated with what they are about                                                            |
| `LoopLaws.step_none_idle`, `run_eraseIdx_none`                  | preserved in substance: an item nothing held serves changes nothing and causes nothing       |
| `LoopLaws.machine_traceEq_around`, `machine_congr`              | preserved: `turn` as a `loopD` around the program; equal first `shows` replaces equal `onReply` |
| `Canvas`, `Ask`                                                 | rewritten: the canvas's `Level = Int` becomes two `Sampled`; its clock becomes a part        |
| `Data`, `Wire`                                                  | reshaped to `tea/wire.py`: a class's name over its fields; `same` as the equality            |
| `Trace`, `TraceGen`, `TeaTrace`                                 | replaced: a trace is `run` and `shows(init)` (`TRACE`); the generator's seeds have no heir yet (`TRACE_SCRIPT`) |

Who still reads the old addresses: `claims.md`'s `TEA_PROGRAM`, which
`docs/dev/claims.kb/generalized-mvc.md` cites by label, and `lake test`, which fails
today on the trace check. When: after unit 029 lands and `PUMP_SIMULATES`
is ruled, since the second decides the shape of the relation and whether it
carries a premise.
