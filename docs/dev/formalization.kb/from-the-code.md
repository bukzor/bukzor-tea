# The Python, from its code alone: what the program does

Evidence: every `.py` file under `python/` and `python/README.md`, at `53d086c`,
and nothing else. A citation like `run.py:35` is under `python/tea/` or
`python/`. A script is under `trash/bridge-018/`, untracked, and runs from
`python/`: `PYTHONPATH=. uv run python ../trash/bridge-018/model.py`.

Each claim ends with what holds it in place, and is stale when that changes:
`type`, the checker; `assert`, an assertion or refusal at run time; `test`, a
test, as `file::name` with a parameter's id in brackets; `script`, a script of
mine, so nothing in the repository; `code`, nothing: one implementation does
it, and another that passed every test could do otherwise. Two tests are cited
short: `GIVEN` is
`run_test::it_gives_the_program_each_message_its_subscriptions_give`, and
`AT_ITS_TURN`,
`pump_test::it_gives_the_program_each_result_and_reading_at_its_turn`.

`[X]` is a finite sequence, `X?` an `X` or nothing, `A + B` a tagged sum, `A ⇀
B` a finite map kept in order. A bare claim is a fact with its evidence, `+`
is my judgment, `?` is open. A theory admits its priors' words, and theirs.

* WHOLE+ <- FOLD FILTER PAR_RUN PLACE_COMMUTES LATEST ERASE: Layer 0. A program
  is a state machine, read after every message. One pure mealy machine turns
  each event into what is to be performed: the subscriptions' machines before
  the program, `Changes` after it. A host closes the loop, first in first out.
* VALUES+: what is compared -- ontology: value, event, source, place, share
  * IS_VALUE: `is_value(v)` := `hash(v)` succeeds and `v`'s class defines
    `==`. An `Event` is an instance of a frozen dataclass to the checker, and
    any value at run time. machine.py:25, 58 -- type; test
    host_test::it_is_refused_by_the_checker_a_cause_nobody_performs
  * SHARE: `Placed = First(v) + Second(v)`. `share_P : Event → Event?` is `e`
    for an `e` in no place, `v` for `P(v)`, nothing for `Q(v)`, `Q ≠ P`. So an
    event placed at a path reaches, unplaced, every part at or below it.
    machine.py:35, par.py:20-31, 69-72 -- test par_test::it_nests
  * SOURCE: a source is a class `C`, and `e` is of `C` when `e`, taken out of
    every place, is an instance of it. A class named as a source, or as a
    cause's class, is no subscripted generic, protocol or place class;
    `object` and every string pass. machine.py:42-55 -- assert; test
    machine_test::it_refuses_a_class_of_no_events_naming_it
* MEALY+ <- VALUES -- ontology: mealy machine, gives, subscription, reading
  * MACHINE_AT: a mealy machine over `I` giving `O` is an `m` with `step : I →
    M × [O]`, `M` the machines: a machine at a state, the state hidden.
    `gives(m, [I]) : [O]` folds `step` and concatenates. Two are the same when
    `gives` agrees at every stream. machine.py:74-83, testing.py:102 -- type
  * SUB: a subscription of `M` is a value that is a mealy machine over events
    giving `M`, at its first state, with `sources : [Source]`. Two are one when
    `==`. machine.py:85-99 -- type; assert (VALUE_SITES)
  * EACH: `Each(C).step(e) = (Each(C), [e] if e is a C else [])`: a filter of
    one state, with sources `[C]`. machine.py:101-117 -- test
    machine_test::it_gives_at_each_event_just_what_it_matches
  * SAMPLED: `Sampled(R, A)` has the state `R?`, nothing at first. At an `R`, a
    reading, it keeps it and gives nothing; at an `A` that is no `R`, keeping
    `r`, it gives `[Sample(r, e)]`; otherwise nothing changes. Sources `[R,
    A]`. sampling.py:23-75 -- test GIVEN["a sample taken at every event,
    readings among them"]
  * THIN: `Sampled(R, A)` gives the same at a stream as at that stream less any
    readings but the latest before each `A`. It fails where a reading in a
    place counts as one. -- test
    sampling_test::it_gives_the_same_at_a_stream_as_at_each_thinning_of_it,
    sampling_test::it_gives_otherwise_if_a_reading_in_a_place_counts_for_the_thinning
  * IN_PLACE <- SHARE: `gives(InPlace(P, s), es) = map P (gives(s, es'))`,
    `es'` the shares `share_P` of `es`. Its sources are those of `s`, and it
    nests. par.py:38-74 -- test par_test::it_nests
  * NAMES_ITS_SOURCES: at an event of none of its sources, each of `Each`,
    `Sampled`, and an `InPlace` of either, gives nothing and is the same
    machine after. -- script laws.py FILTER; test, of one `InPlace`,
    par_test::it_gives_the_same_at_its_sources_events_alone
* TEA+ <- MEALY: a program -- ontology: tea machine, output, call
  * TEA_MACHINE: a tea machine is `(S, init : S, update : S × M → S × [C],
    view : S → V, subscriptions : S → [Sub M])`, and `init` causes nothing.
    machine.py:129-159 -- type
  * CALL: `Output = [C] × [Sub M] × V`, and one call is `step(p)(s, m) = (s',
    (c, subscriptions(s'), view(s')))`, where `(s', c) = update(s, m)`. So a
    tea machine is a mealy machine over messages giving causes, read at each
    state it reaches, and an output pairs the two. loop.py:13-44 -- type; code
* RUNS+ <- TEA: a program and its machines -- ontology: run, held, turn, giver
  * RUN: `Run = (p, s : S, K : Sub M ⇀ Mealy M)`, a mealy machine over events
    giving outputs. `begin(p) = (Run(p, init, {s ↦ s}), ((),
    subscriptions(init), view(init)))`. run.py:15-24, 62-72 -- type
  * RUN_STEP: `Run.step(e)` is four steps. (1) Step each machine of `K` at
    `e`, in order. (2) List the messages they gave, in order, each once by
    `==`, each with its givers: the subscriptions that gave it. (3) Fold over
    them from `(s, held = dom K)`: skip a message none of whose givers is in
    `held`; else make a call, give its output, and set `held` to that output's
    subscriptions. (4) `K'` maps each `s` in `held` to its stepped machine if
    `s ∈ dom K`, else `s`. run.py:27-59 -- test, the four below; script model.py
    * ONCE: a message two subscriptions give is given once. -- test
      GIVEN["each subscription held twice"]
    * TURN: a message is skipped when, at its turn, no giver of it is still
      held; one taken up meanwhile that would give it is no giver. -- test
      GIVEN["a sample dropped at its turn, though one taken up then gives it"]
    * FRESH: a subscription taken up at an event starts at its first state
      after it, having not seen it. -- test
      run_test::it_starts_a_sampled_taken_up_at_a_reading_having_seen_none
    * ORDER: an event's messages come in the order of the subscriptions held.
      -- test AT_ITS_TURN["a result held from a later message of the event
      that caused it"]
  * FOLD: a run at events is the left fold of `Run.step`, and its outputs are a
    function of the events alone, where `p`'s four functions and each
    machine's step are pure and total, which nothing checks. run.py:27 -- code
  * FILTER <- NAMES_ITS_SOURCES: at an event of no source held, a run gives no
    output and gives the same at every later event. So a host may leave out
    each event `Hold` does not name. The two runs differ as data: an
    `InPlace`, stepped, is a `Placing`. -- script laws.py FILTER (6372 such
    events over 10 programs)
* EFFECTS+ <- RUNS: what a host is asked -- ontology: change, performed
  * CHANGES: `Changes = (set of Source)? × V?`, both nothing at first. At an
    output it gives `Hold(sources)`, the sources its subscriptions name, each
    once in order, unless they are as a set those held; then `Show(view)`,
    unless the view `==` the one shown. changes.py:32-49 -- test
    changes_test::it_gives_hold_and_show_only_when_what_they_name_changes,
    changes_test::it_gives_no_hold_when_the_subscriptions_change_but_not_their_sources
  * LATEST: the `Hold`s given are the outputs' sets of sources, less each equal
    to the one before it, and the `Show`s their views likewise. So the last
    `Hold` and `Show` given are the last output's. The first output gives
    both, `Hold(())` and `Show(None)` included. -- script laws.py CHANGES
  * PERFORMED: what is performed at an event is, for each output of `Run.step`
    in order, its changes and then its causes: one mealy machine `Event → [Hold
    + Show + C]`, the run and then `Changes`. pump.py:107-121 -- test
    pump_test::it_holds_and_shows_as_a_call_does_before_it_performs_what_it_caused
* PARTS+ <- RUNS: two machines as one -- ontology: side by side, beside
  * PAR: `Par(a, b)` is the tea machine of state `S1 × S2`, view `V1 × V2`,
    messages `First M1 + Second M2` and causes `First C1 + Second C2`.
    `update((s1, s2), First(m)) = ((s1', s2), map First c)`, where `(s1', c) =
    a.update(s1, m)`; so too for `Second`. It holds `InPlace(First, s)` for
    each `s` of `a`, then `InPlace(Second, s)` for `b`'s. par.py:77-125 -- type
  * PAR_RUN <- IN_PLACE RUN_STEP: the outputs of `Run(Par(a, b))` at `e` are
    those of `Run(a)` at `share_First(e)`, then those of `Run(b)` at
    `share_Second(e)`: each beside the other's latest subscriptions and view,
    its causes placed. -- test par_test::it_is_its_parts_runs_side_by_side
  * PAR_ASSOCIATES: `Par(a, Par(b, c))` runs as `Par(Par(a, b), c)`, re-placed,
    at events in no place or in one leaf's; an event in the place of the pair
    `(b, c)` has no counterpart. No unit is defined, and `Par` does not
    commute: the first's outputs come first. -- script laws.py ASSOC
* PUMPING+ <- EFFECTS: the impure caller -- ontology: queue, drain, take
  * PUMP: a pump is a run, a `Changes`, a queue `[Event]`, the outputs not yet
    performed, and two procedures, `perform : C → ()` and `change : Hold + Show
    → ()`. Made, it holds `begin(p)`, that output unperformed. `append(es)`
    queues all of `es`, or none if one is no value, and steps nothing.
    pump.py:37-67 -- type; assert (VALUE_SITES)
  * VALUE_SITES <- IS_VALUE: `is_value` is asserted of each event appended,
    each subscription of each output and each message given; never of a state,
    a view or a cause. pump.py:61, loop.py:27, run.py:39 -- assert; test the
    `it_refuses_*` of pump_test, one, and of run_test, two
  * DRAIN <- PERFORMED: `drain` performs each output unperformed, then takes
    each queued event from the front until none is left. To take `e` is to
    step the run at `e`, whole, then to perform its outputs: so a cause is
    performed once the program has been given all of its event. A drain asked
    for within a drain does nothing, so what performing gives is taken behind
    everything queued. pump.py:69-121 -- test
    pump_test::it_queues_a_result_behind_earlier_events,
    pump_test::it_fails_at_a_whole_event
  * FAILS: a drain that raises anything fails the pump for good: each later
    drain raises `Failed` from it, its output half performed. pump.py:87 -- test
    pump_test::it_takes_nothing_once_a_drain_has_raised_and_says_so
* HOSTING+ <- PUMPING PARTS: the loop closed -- ontology: module, performer
  * PERFORMERS: a module of the class `C` is `performing : Cause × Give →
    bool`, `Give = Event → ()`: at a `C` it performs and says true, at
    anything else false. A `Performer` is `[module] × [sync module]`, a monoid
    under `+` with the unit `NOBODY`. `perform(c, g)` has each module perform,
    in order, and asserts that one did. host.py:18-29, 83-111, 135 -- type;
    assert; test host_test::it_fails_naming_a_cause_no_module_performs
  * COVERS: the checker refuses a host whose program's performer leaves out a
    class its program causes, or whose world's leaves out `Hold` or `Show`.
    host.py:209-214 -- type; test
    host_test::it_is_refused_by_the_checker_a_cause_nobody_performs
  * PLACE_COMMUTES <- PAR IN_PLACE: `perform(P(c), g) = perform(c, g ∘ P)`. So
    what follows a part's cause is an event in that part's place, and reaches
    that part alone. host.py:84-86 -- test ask_test::it_nests,
    host_test::it_places_what_a_module_gives_by_the_give_it_gives_through
  * READS: `SyncPerformer(C, f : C → [Event])` is a module that gives each of
    `f(c)`, and a sync module: `c ↦ f(c)` at a `C`, else `[]`. `ask(c)`
    concatenates what the sync modules return. `read() = world.ask(Read())`,
    each reading in no place. host.py:113-115, 161-184, 247-257 -- assert;
    test host_test::it_refuses_a_reading_in_a_place
  * GIVE: `give(e1 … en)` raises `Failed` if the pump has failed. Else it reads
    once for each `ei`, all before any is taken; appends `r1 e1 … rn en`, all
    or none; and drains. Every event but a reading passes through it, a
    module's too, from one thread. host.py:233-245 -- test AT_ITS_TURN["a
    reading just before every event: the start, an event, a result"],
    host_test::it_fails_and_queues_nothing_of_a_give_whose_reader_raises_outside_a_drain
  * STARTS: made, a host gives `Started()`. So the first `Hold` and `Show` are
    performed after the first read and before any event is taken. host.py:219,
    pump.py:84 -- script model.py; test AT_ITS_TURN["a cause at the start"]
  * REBUILT <- RUN_STEP CHANGES DRAIN GIVE PLACE_COMMUTES: a host written from
    these claims, as plain functions over plain data, performs each `Hold`,
    `Show` and cause the library's does, in the same order, where modules give
    only while they perform. -- script model.py (13 programs, 200 scripts each)
  * GIVEN_TOGETHER <- DRAIN: `give(a, b)` and `give(a); give(b)` differ once
    `a` causes what has a result: given together, the result is behind `b`.
    -- script premises.py BATCH
* MONITORING+ <- RUNS -- ontology: record, monitored, same, divergence
  * WRITER: `Record = Began(n) + Updated(n, m, [C]) + Showed(n, v) + Held(n,
    [Sub])`, `n` a monitor's name: what a call was handed and gave, never a
    state. `Monitor(n, p)` is `p`, each call also writing its one record once
    it returns, while `n` is monitored: a writer over `[Record]`, whose log is
    a context variable. monitor.py:17-111 -- type; test
    monitor_test::it_records_only_the_monitors_named
  * ERASE: less its records, `Monitor(n, p)` is `p`: their runs give the same
    outputs, monitored or not. -- script laws.py ERASE
  * GRAMMAR: a run's records are `Began Held Showed (Updated Held Showed)*`.
    loop.py:44, run.py:68-71 -- script laws.py WIRE; test, against files I did
    not open, traces_test::it_is_on_disk_as_the_python_writes_it
  * WIRE: `encode` writes `None`, a boolean, an integer, a string, a sequence
    as a list, a class as its bare name, and a dataclass's instance as `{name:
    {field: data}}`; it refuses the rest, a float among them. `decode` reads a
    list as a tuple and `{name: fields}` as `known[name](**fields)`. `same(a,
    b)` := `encode(a)` and `encode(b)` are one JSON text: coarser than `==` (a
    tuple and a list; a class and its name; two classes of one bare name) and
    finer (`True` and `1`). wire.py:49-98 -- test wire_test, all six; script
    premises.py WIRE
  * READ_BACK: `encode ∘ decode ∘ encode = encode` on the 111 records of the
    five traces, and `decode ∘ encode = id` on 55 of them. A `Held` reads back
    holding names for classes, and an `Updated` a tuple for a `Par`'s list.
    -- script laws.py WIRE
  * REPLAY: `replay(p, records) : [Divergence]` folds over one monitor's
    records from `s = init`. `Began` sets `s = init`, unchecked. `Updated(m,
    c)` steps `s` by `update(s, m)` and checks what that caused. `Showed` and
    `Held` check `view(s)` and `subscriptions(s)`. Each check is `same`.
    trace.py:45-84 -- assert; test trace_test::it_refuses_records_of_two_monitors
  * REPLAYS <- ERASE READ_BACK: `replay(q, the records of Monitor(n, p)) = []`
    for `q = p`, for a `q` that keeps its state otherwise, and at the records
    read back from JSON, whose messages hold no class and no list. -- test
    trace_test::it_replays_against_a_machine_that_keeps_its_state_otherwise,
    traces_test::it_replays_read_back_from_disk
* USES+ <- HOSTING MONITORING: what the programs beside it use of it
  * PUBLIC: a program is written with the 13 names `tea.py` re-exports. The
    asker, the counter and the book use only `Machine`, `Next`, `Each` and
    `Started`; `web.py`, `Give`; `traces.py`, `Par`, `Performer`, `monitoring`,
    `replay`, `as_json`, `vocabulary` and the world's `run`. tea.py:9 -- code
  * CANVAS: `Canvas` is a parent by hand of `Par(Monitor("clock", Clock),
    Help)`: it holds `Sampled(Time, at=KeyDown)` and what the pair holds, and
    hands the pair its placed messages, the duties of such a parent, which
    nothing checks (machine.py:141-145). At a key bound to an action it hands
    the pair `First(Sample(time, action))`, then `Second(action)`: there
    `Sample` is a plain pair, at no event. canvas.py:158-209 -- test canvas_test
* KEPT+ <- HOSTING MONITORING: what the caller keeps, and nothing checks
  * GIVES_ONLY_AT_SOURCES: an author's subscription gives only at events of
    the sources it names. Broken, this host still gives it every event, and
    FILTER fails. -- script premises.py SOURCES
  * READER: the world's reader returns a reading of each dense source held,
    each time it is asked. A `Sampled` taken up has seen none (FRESH), and the
    checker passes a world with no reader. README.md:66-69 -- code
  * GIVES_THROUGH_ITS_OWN: a module gives through the `give` handed with the
    cause it follows, and a `Performs` written by hand commutes with placing.
    Broken, a result is given to another part. -- test
    host_test::it_places_what_a_module_gives_by_the_give_it_gives_through
  * ONE_NAME: one monitor to a name. Two write one stream, which neither
    replays. -- script premises.py NAME
  * WRITABLE <- READ_BACK: a traced message holds no class and no list, as
    `update` is handed it read back. -- code
  * FAITHFUL_EQ: `==` tells apart whatever the program does: ONCE and `Show`
    rest on it, and `Tick(1) == Tick(True)`. -- code
* LOOSE+ <- HOSTING MONITORING: what a caller can see, and nothing fixes
  * REHELD: a subscription dropped and taken up again within one event keeps
    its machine; across two events it starts again. run.py:57-58 -- script
    premises.py REHELD
  * READS_SEEN: `Each(Time)` is given every reading, one before each event,
    results included. A host that thins (THIN) would give it otherwise, and
    no test says whether one may. -- test AT_ITS_TURN["a reading just before
    every event: the start, an event, a result"]
  * OBJECT_SOURCE: `object` passes as a source, and `Each(object)` is given an
    event in a place, as no other source is. -- script premises.py OBJECT
  * VIEW_EVENTS <- PAR: a view may hold the event its host gives when it is
    acted on (`Button.clicked`, counter.py:26-30). `Par.view` pairs its parts'
    views and places nothing, so a click on one of two `Counter`s side by side
    is given in no place, and both count it. -- script view_events.py. I
    looked after a file's title named it: the handoff's report says how
  * EDGES: the order of `Hold.sources` changes without a `Hold`. A failed pump
    still appends. A reader that raises fails the pump only within a drain. An
    inner `monitoring` replaces the outer's names. `replay` runs with no
    `Began`, and raises at a result the wire refuses. changes.py:46,
    monitor.py:65, trace.py:66 -- code; script premises.py FAILED, READER, NESTED
* MISFIT+ <- LOOSE: what I could state only by cases, or would cut
  * TWO_CLASSES+: a subscription with a state is two classes, `Sampled` and
    `Latest`, `InPlace` and `Placing`, because a subscription is its own
    machine at its first state (`{s ↦ s}`, run.py:72). As `(key, sources,
    first state, step)` each is one, and FILTER's two runs are equal as data.
  * GIVERS+ <- TURN REHELD: steps 2 to 4 of RUN_STEP are stated only by cases.
    TURN is designed, by its tests. REHELD is its untested corner, and goes if
    a machine is kept only while it is held at every call.
  * READ_AS_CAUSE+: `Read` is a class of cause that nothing causes: asked of
    sync modules, each a plain module too, and refused of a plain one by its
    own assertion (host.py:77), which `Performer(object, f)` passes. `read : ()
    → [Event]` beside the world's performer replaces it, `SyncPerformer`, `ask`.
  * DENSE+ <- READS_SEEN THIN: no code says which source is dense: it is
    whatever a reader returns. A reading is a queued event like any other, so
    THIN holds of `Sampled` alone, and nothing thins.
  * NAME_FOR_CLASS+ <- READ_BACK: the wire writes a class as a string. So
    `decode` builds `Each("Tick")`, which cannot step, and the refusal of a
    class that is no source admits every string for its sake (machine.py:42).
  * AMBIENT_SINK+ <- EDGES: the monitor's log is a context variable, so WRITER
    is by cases on what is monitored. Held by the `Monitor`, it is plain.
  * SMALLER+ <- OBJECT_SOURCE VALUE_SITES: `object` is a source; and `is_value`
    is asserted at three sites, one of them a constructor (loop.py:27).
* OPEN?: what the code cannot say, and its author can
  * REHELD_MEANT? <- REHELD: is one dropped and taken up within an event new?
  * THINNING_MEANT? <- DENSE: may `Each` hold a dense source, and who thins?
  * VIEW_EVENTS_MEANT? <- VIEW_EVENTS: who places the event a part's view holds?
  * OBJECT_MEANT? <- OBJECT_SOURCE: is `object` a source, of placed events too?
