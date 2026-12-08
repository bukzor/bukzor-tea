# The design, formalized: one account, reconciled from two

2026-12-08, bridge unit 020; notation `Skill(llm-claims)`. Of `/python/` and
`/spec/` at `8329ddb`, the ports' reference, and the kernel's build at
`dea5f7c`. It reconciles the two accounts of [`formalization.kb/`][accounts],
written blind to each other; CORRECTIONS says where one is wrong.

`[X]` is a finite sequence, `X?` an `X` or nothing, `A + B` a sum, `A ⇀ B` a
finite map in order. `Machine I O` is the kernel's: states, a first state, and
`step : I × State -> O × State`; `M ≈ N` is equal outputs at every list of
inputs. Its build, `mealy-kernel/`, has `arr`, `⟫`, `∥`, `loopD`, `mealy`,
`opt`, `each`; `K:name` is its `Mealy.Machine.name`, `T:name` its `Tea.name`.

A claim ends with what holds it. **Proved** `K:name`, `T:name`: in that build,
on Lean's axioms alone. A note of [the kernel session's][notes] is cited by its
name. **Tested** `x_test::it`: in `python/` or under `python/tea/`. **Script**:
run by a script, by no test; `D:NAME` is a section of
`trash/bridge-028/at-8329ddb/differences.py`, `row.py` and `run_term.py` beside
it, untracked. **By hand**. **Unchecked**. **Owed**, and whose. `S:n` is a line
of `spec/README.md`; `n.` an item of [the Python's plan][plan], "Vetoable, not
waiting". **Chosen**: what the Python's session chose of a finding and the unit
to land it (that plan, "From the reconciled account"); open till then. `!`: the
owner's words; bare, a fact; `+` mine, vetoable; `?+` a reading, and its closer.

- MEASURE!: "What I care about: formalism is rigorous and simple, implementation
  is useful and usable." The owner, 2026-12-07 ([the plan][plan]).
- STATE_IN_PROGRAM!: "at the formal desciption, yes, the state is fully in the
  program, if you include any/all subscription machines. the state held by the
  pump is an optimization to simulate those machines that 'would be' part of the
  program, otherwise." The owner, 2026-12-06 ([four statements][four]).
- BASIS+ <- STATE_IN_PROGRAM RUN PERFORMED: Layer 0. A program on a host is one
  kernel machine over events: its tea machine fed by the machines of the
  subscriptions it holds, `Run P`, and then `effects`. The rest chooses the
  events it is stepped at and performs what it gives. Example: the asker at
  `Started, Ask(5), Doubled(5, 10)` performs `Hold((Started, Ask, Doubled))`,
  `Show(View(0))`, `Hello()`, `Double(5)`, `Log(5)`, `Show(View(10))` (D:BASIS).
  Stale when what a program is given turns on more than its pump's events.
- LAYERS: `tea/core/`, THINGS to RUNS, is pure: the Lean formalizes it, every
  binding ports it. `tea/record/`, RECORD, a binding implements beside the core,
  and traces check both. `tea/host/`, WORLD, is effectful: none checks it.
- THINGS: 1 -- ontology: value, place, path, class, of, source, dense, reading
  - VALUE: `V` is a set with a decidable equality: in the Python, immutable all
    through, hashable, equal by `key`: of one class, with equal parts, a tuple
    as a list, else by `==`; so `True` is not `1`. `Event ⊆ V` is what happened,
    once. `is_value` is asserted of each event appended, subscription held and
    message given; never of a state, a view or a cause. S:15-32.
  - PLACE: `i·v`, the Python's `Placed(i, v)`, is `v` at index `i`: injective,
    its image disjoint from another index's and from the values in no place. A
    path `π` is a list of indexes, `π·v` is `v` placed, and `un i : V -> V?` is
    `v` at `i·v`, nothing at another index, and a value in no place itself. 22.
  - CLASS: a decidable set of values in no place; a class above it is a
    superset. `v` is of `C` when `v = π·c` with `c` in `C`, for some path or
    none. One exception: `object` is all of `V`, placed values too. S:38-47.
  - SOURCE: a class of events a host can give, and the stream of them all
    (S:55); dense, with "more events than a program could be given", its
    readings: what a world's reader returns.
- MEALY <- THINGS: 1, subscriptions -- ontology: mealy machine, den, src, opt
  - MEALY_IS: a mealy machine that gives messages `Msg` is the kernel's `Machine
    Event [Msg]`, its step pure and total. The Python holds one at a state: a
    value whose `step(e)` is the machine at its next, and the messages. S:78-81.
  - SUB: `Sub ⊆ V`, with `den : Sub -> Machine Event [Msg]`, its machine from
    its first state, `src : Sub -> Set Class`, what it asks a host for, and `smp
    ⊆ src`, those it says it samples. Equal subscriptions are one. S:83-97.
  - EACH: `den (Each C) = arr (e ↦ [e] if e in C else [])`, `src = {C}`:
    `Each(Tick)` at `Tick(1), 0·Tick(2), Tock(3)` gives `Tick(1), Tock(3)`
    (`row.py`; `machine_test::it_gives_at_each_event_just_what_it_matches`).
  - SAMPLED: `den (Sampled D X) = mealy V? nothing f`, `src = {D, X}`, `smp =
    {D}`: at `e` in `D`, `f` keeps `e` and gives nothing; at any other `e` in
    `X`, keeping `r`, it gives `[Sample(r, e)]`; else no change. S:104-110.
  - INPLACE: `den (InPlace i u) = arr (un i) ⟫ opt (den u) ⟫ arr (map (i·))`,
    `src` and `smp` those of `u`, where `opt M` takes nothing too, giving `[]`
    and keeping its state (`T:placing`, then its messages placed). It keeps `≈`
    (`T:placing_congr`); tested `par_test::it_nests`. So an event at `π` is for
    every part at or beneath `π`, and one in no place for all (`tea-run.md`, 1).
- TEA <- MEALY: 1, programs -- ontology: tea machine, Output, obs, row, pair
  - TEA_IS: a tea machine of messages `M`, causes `C`, views `W`: `(S, init : S,
    update : S × M -> S × [C], view : S -> W, subs : S -> [Sub])`. S:137-146.
  - OBS+: `Output = [C] × [Sub] × W`, and `obs P : Machine M? Output` is the
    program as one machine. At a message `m`, with `(s', cs) = update (s, m)`,
    it gives `(cs, subs s', view s')` and steps to `s'`: the Python's
    `step(program, state, message)`. At nothing it gives `([], subs s, view
    s)` and keeps `s`: at the first state that is `o0`, which `begin` gives.
    Mine (FIRST_OUTPUT); in the build, `T:Machine.obs`.
  - EQUIV+ <- OBS: `a ≈ b` when `obs a ≈ obs b`. The spec's two clauses
    (S:260-264: equal first subscriptions and views, and an equal `Output` at
    each call, at any list of messages) say the same: proved
    `T:Machine.equiv_iff`. The first is needed: machines that differ only in
    `view init` agree at every call, yet a row shows that view.
  - PAR: a row, `MachineParallel(p0, .., pn)`, has the tuple of its parts'
    states, `init` each part's. `update (s, i·m)` is `s` with `si'` at `i`, and
    `map (i·) cs`, where `(si', cs) = pi.update (si, m)`. `subs s` is each
    part's in the parts' order, part `i`'s `u` as `InPlace i u`; `view s =
    (0·v0, .., n·vn)`. `MachinePair(a, b)` is the row of two. A message past the
    row's end is refused, and an event there no part holds (`par_test`). 22.
- RUNS <- TEA: 1 -- ontology: run, held, giver, turn, Changes, effects
  - RUN: `Run P : Machine Event [Output]`. Its state is `(s, K)`, `K : Sub ⇀`
    the machine of each subscription held; at first `(init, {u ↦ den u})` over
    `subs init`. `Running(P)` is it as a tea machine: its message an event, its
    causes the outputs, `subs` and `view` the program's. S:319-329, S:359-381;
    tested `run_test`: `a sample dropped and taken up again within an event,
    started again`, `a sample held at every call of an event, kept`. At `e`:
    1. each machine of `K` steps at `e`, in `K`'s order;
    2. the messages they gave are listed in that order, each once (the first
       of equal ones), each with its givers, the subscriptions that gave it;
    3. from `(s, held = dom K)`, each message takes its turn: if no giver of
       it is in `held` it is skipped; else `obs P` steps at it, its output is
       given, and `held` becomes that output's subscriptions;
    4. the next `K` holds, for each `u` of `held`, its stepped machine if `u`
       was in `dom K` and in `held` after each call, else `den u`, unstepped.
  - CHANGES: `Changes : Machine Output [Hold + Show]` is `mealy (Set Class × W)?
    nothing g`: at an output, `Hold` of the sources its subscriptions name if
    that set differs from the last, then `Show` of its view if that differs, by
    `key`; at the first, both. S:330-335; tested `changes_test`, both.
  - PERFORMED <- RUN CHANGES: `effects : Machine Output [Hold + Show + C]`
    gives, at an output, what `Changes` gives there and then its causes. What
    a pump performs at the events `es` it takes is `effects` stepped down `o0`
    and then each output of `Run P` at `es`, in order; so it turns on the
    events so far alone (`K:run_causal`, under PURE). S:366-377; tested
    `pump_test::it_holds_and_shows_as_a_call_does_before_it_performs_what_it_caused`.
- WORLD <- RUNS: 1 -- ontology: pump, drain, host, give, performer, module, sync
  - PUMP: `Running(P)` or a monitor of it, `Changes`, a first-in-first-out queue
    of events, and its host's `refuse_unserved`, `perform : C -> ()` and `change
    : Hold + Show -> ()`. Appending steps nothing. `drain` takes each queued
    event from the head: it steps the run at the event, whole, then at each
    output refuses (HOLD_SOUND) and performs. A drain within a drain does
    nothing, so a result waits behind all queued. `drain` is partial: a program
    that causes at each result keeps the queue full (D:DRAIN_ENDS). S:336-381.
  - FAIL: a drain that raises fails the pump: every later drain, and its host's
    every later give, raises `Failed`. The run stands at a whole event: before
    it if the program or a subscription's machine raised, after it if a
    performer did. S:394-430; tested `pump_test::it_fails_at_a_whole_event`.
  - HOST_STREAM: a host is a pump and two performers, and knows no program.
    Made, it gives `Started`. `give(e1 .. en)` reads once for each `ei`, then
    appends `r1 e1 .. rn en`, all or none, and drains. A read asks the
    world's sync modules of `Read`, held or not, and asserts each reading in
    no place; the first, before the first `Hold` (D:FIRST_READ). S:495-529.
  - PERFORMER: a module of the class `C` performs each cause of `C`, in any
    place, once, and gives what follows as events through the `give` handed
    with the cause, whenever; a sync module, before it returns. A performer is
    modules in order; a cause none performs is an error naming it. A host has
    two: the program's, and the world's, of `Hold`, `Show`, `Read`. S:441-493.
- RECORD <- RUNS: 1 -- ontology: monitor, record, trace, Data, same, replay
  - MONITOR: `Monitor(name, P)` is `P`, each call also writing one record once
    it returns, while `name` is monitored: `Began`, `Updated(m, cs)`,
    `Showed(w)` or `Held(subs)`, none holding a state (the owner: "agreed",
    2026-12-06). Two of a name write one stream, replayed by neither. S:539-557.
  - WIRE: `Data = None + bool + int + str + [Data] + {str: Data}`. `encode`
    writes a sequence as a list, a class as `{name: null}`, a dataclass's
    instance as `{class: {field: data}}`, and refuses the rest. `decode` reads a
    list as a tuple, and a class or an instance by its bare name in a
    vocabulary. `same v w` when `encode v = encode w`. S:566-599.
  - TRACE: a run's trace is the records of `Monitor(name, Running(P))` on a
    pump, `Began Held Showed Updated*`: `o0`, then `Updated(e, outputs)` for
    each event the run takes, with the output of each call at `e`, in order. It
    holds of a caller that calls each function on the latest state. S:621-646.
  - REPLAY: `replay(Q, records)` folds over one monitor's records from `Q`'s
    first state: `Began` starts again; `Updated(m, cs)` steps by `m` and
    checks what that caused; `Showed` and `Held` check `view` and `subs` there,
    each by `same`. S:661-674.
- LAWS <- THINGS MEALY TEA RUNS WORLD RECORD: 2 -- ontology: thins, samples
  - NOOP: at an event of none of `src u`, `den u` gives `[]` and keeps its
    state, as what it gives after and not as `key`. Of `Each` and `Sampled`:
    proved `T:builtin_noop`. In a place, if of `u`: proved `T:placing_noop`;
    tested `par_test::it_gives_the_same_at_its_sources_events_alone`. Of an
    author's own subscription: unchecked (S:87-88).
  - FILTER <- NOOP: a machine that gives `[]` and keeps its state at each event
    outside a set gives the same stepped at those inside it alone: proved
    `K:run_filter`. So at an event of no source held `Run P` gives nothing and
    keeps its state: proved `T:Run_step_unheld`, under NOOP of each, and with
    none where a program holds only `Each` and `Sampled`
    (`T:Run_step_unheld_builtin`).
  - THINNING: `ys` thins `xs` for `D` and `X` when it keeps every event of `xs`
    but readings of `D` in no place, and of those at least the latest before
    each event of `X`, in any place. Then `den (Sampled D X)`, alone or placed
    at any depth, gives the same at `xs` as at `ys`. S:688-709; tested
    (`sampling_test`), proved with no place: `T:sampled_keepsLatest`; and a host
    keeping only the latest reading thins so (`T:latestOnly_thins`). In one
    place: proved `T:placing_sampled_thins`, of the streams as the part is given
    them, at depth through both places (`T:run_placing_within`). By hand: from
    whole streams to those (`tea-thinning.md`, 1; `row.py`).
  - HOLD_SOUND <- FILTER THINNING: a host may leave out any event that no
    subscription held at its turn could tell was left out, and no other
    (S:63-65). `u` says of which sources it cannot tell, `smp u`: of each, `den
    u` gives the same given only the latest event before each other event;
    unchecked (S:93-97). A host that has read `D` leaves out `D`'s other events,
    and refuses, as each output is performed, each `u` held that names a class
    `D` is of and does not sample it, in any place: `Each D`, `Each object`
    (S:520-529; `hosting_test`; D:HOLD_SOUND). That it then gives what the
    streams of every event would is S:779-798: proved from the streams' heads,
    `T:sampled_fastLayer`, `T:fastLayer_of_noop`; from just after any event of
    both, of a dense stream: `T:fastLayer_rest`, `T:fastLayer_rest_reading`.
  - PAR_TERM: `obs (MachinePair(a, b)) ≈ arr route ⟫ (obs a ∥ obs b) ⟫ arr
    merge`, `route` and `merge` pure: proved `T:pair_term`. A row of `n + 1` is
    the pair of its first part and the row of the rest, its places renamed, `i +
    1` to `1·i` (`T:row_succ`), a row of one its part (`T:row_one`).
  - PAR_CONGR <- PAR_TERM: if each `pi ≈ pi'` then the row of the `pi` `≈` the
    row of the `pi'`. Proved `T:row_congr`; of a pair, `T:pair_congr`, from
    `K:par_congr` and `K:seq_congr`. Of the Python, under FAITHFUL_EQ; it
    reaches through a parent written by hand only under BY_HAND. The owner asked
    for it: "an operation with a congruence law" (2026-12-07).
  - PAR_ASSOC <- PAR_TERM: flattening. A row holding a row at index `k` is the
    row of all the parts, `k·i·x` renamed `(k + i)·x` and so on: so a tree of
    pairs is a row. As tea machines: by hand from `T:row_append`, a row of n + m
    as a pair of rows. As runs, at each event in no place or in one leaf's:
    `row.py`, 18525 streams. Its exception survives flattening: `1·e` of `(a,
    (b, c))`, `e` in no place, reaches both `b` and `c`, and no event of the row
    becomes it. Tested `ask_test`, `DescribeARowOfThreeBesideAPairOfPairs`.
  - RUN_CONGR: if `a ≈ a'` then `o0` is equal for both and `Run a ≈ Run a'`,
    whatever the subscriptions' machines. Proved `T:Machine.first_eq_of_equiv`
    and `T:Run_congr`. Of the Python, under FAITHFUL_EQ.
  - RUN_TERM <- RUN OBS: the run is a kernel term around `obs P`: `Run P ≈ loopD
    K0 (arr stepAll ⟫ (each G ∥ arr id) ⟫ arr keep)`. `K0` is the first `K`;
    `stepAll` and `keep` are steps 1, 2 and 4; `each M` is `M` stepped down a
    list within a tick; and the gate is `G = loopD [Sub] (subs init) (arr pick ⟫
    (obs P ∥ arr id) ⟫ arr note)`: `pick` hands `obs P` a message if a giver of
    it is held, else nothing, and `note` keeps what is then held; `keep` reads
    what each output holds. Proved `T:Run_eq_runTerm`; so RUN_CONGR follows from
    the kernel's congruences too (`T:runTerm_congr`). Of the Python:
    `run_term.py`, 66429 streams, which the `keep` of `aabeb8b` fails.
  - PAR_RUN: at `e`, a row's run gives, for each part `i` in order, the outputs
    of `Run pi` at `un i e`, if any: its causes placed, beside every part's
    latest subscriptions, placed, and views. Tested
    `par_test::it_is_its_parts_runs_side_by_side`; proved `T:Run_row`.
  - OUTPUT_PLACED: performing commutes with placing: `perform(i·c, give) =
    perform(c, give ∘ (i·))`. What follows a cause at `π` is placed at `π`, and
    reaches each part at or beneath `π` holding its class: a part's own results
    reach it and no part beside it, and a hand-written parent's every part
    beneath it (`row.py`). A parent with results its own alone is itself a part,
    `MachineParallel(own, a, b)`. `ask_test::it_nests`; under GIVES_THROUGH.
  - ERASE: `Monitor(name, P)` gives what `P` gives, of a sink that returns:
    `monitor_test::it_gives_what_its_machine_gives_monitored_or_not`.
  - ROUND_TRIP: `encode (decode (encode v)) = encode v`, for `v` built of the
    vocabulary's classes, each made by its constructor from every field. Script
    D:ROUND_TRIP: the 117 records of the seven traces.
  - TRACE_IS_RUN <- TRACE REPLAY ROUND_TRIP: `replay(Running(Q), t)` gives no
    divergence if and only if `o0` of `Q` and the outputs of `Run Q` at each
    event of `t` are `same` as `t` records. So a trace of `P`'s run checks a
    binding that implements the run, the wire and replay (S:648-657;
    `run_trace_test`); read back from disk too, by WRITABLE (`traces_test`).
  - PREMISES: what a law rests on and nothing checks (`tea-places.md`, 2)
    - PURE: a tea machine's functions and a subscription's step are pure, total.
    - FAITHFUL_EQ: nothing tells apart what VALUE holds equal: a program, a
      parent written by hand, a subscription's machine. RUN's "once", `K`'s
      keys, `Changes` and both congruences rest on it. Python yet tells a view's
      tuple from a list, and `0.0` from `-0.0` (D:U_EQUAL).
    - GIVES_THROUGH: a module gives what follows a cause through the `give`
      handed with that cause, and a `Performs` written otherwise than as a
      `Performer` commutes with placing. Broken, a result reaches another part.
    - BY_HAND: a parent written by hand hands a part's state to that part's
      four functions alone; it holds what its parts hold (the owner: "a larger
      machine's subscriptions must be a superset of its components'",
      2026-12-04), and hands each what that gives. The canvas is one.
    - WRITABLE: `update` cannot tell a traced message from that message read
      back: where ROUND_TRIP holds, under FAITHFUL_EQ (D:WRITABLE; `wire_test`;
      064). An enum's member is read back plain, which `key` tells (D:U_EQUAL).
- UNDETERMINED <- LAWS: 3, where two bindings that both conform could differ
  in what a program or a trace observes, and whether a binding must be told
  - U_EQUAL: which values are equal. Determined since 070 (VALUE), down to what
    has no parts: there, the Python's `==`, as of `0.0` and `-0.0` (D:U_EQUAL).
  - U_ABOVE: which class is above which. `Each(Tick)` gives a `Tock`, "a kind of
    tick" (S:467), by the Python's subclassing. Told: a trace writes a class by
    its bare name, and no vocabulary carries the order. Chosen: open (064).
  - U_REHELD: determined since 065: one dropped and taken up again starts again,
    within one event as across two (S:378-381; `spec/held-again/`).
  - U_UNHELD <- HOLD_SOUND: determined since 063: a host may leave out an event
    of a source none holds at its turn, as none held could tell (S:332-334), and
    none at arrival, as one taken up in between could (S:506-508).
  - U_MOMENTS: which events are given together: `give(a, b)` is not `give(a);
    give(b)`. A run's trace tells, by event (S:642-644); of a host, nothing.
  - U_FAILED: past failing for good, each binding's own (S:433-437): a failed
    pump still appends, a reader raising outside a drain fails nothing
    (S:512-518), and a failed run's last records may be of calls unkept. Not
    told, nor the order of a `Hold`'s sources (D:U_HOLD_ORDER).
- NOT_SIMPLE <- MEASURE LAWS: 4, what is stated by cases, conditions or
  exceptions, most costly first, each with a simpler statement and its cost
  - PLACES+: an event in no place is for everyone, and one placed at `π` for
    every part beneath `π`. Five carry it: "of a class" reaches placed events,
    yet `Each C` gives only those in no place, but for `object`; OUTPUT_PLACED,
    its parent that causes; PAR_ASSOC, its exception; THINNING, "in no place";
    and VIEWS_PLACED, its premise (ARENA_WITHIN). Simpler, as the kernel's
    `par`: no event is for everyone, and sharing is a written copy. Cost:
    PLACE_BESIDE's. Chosen: kept (23.), for the canvas's key held by two parts;
    weighed again if the kernel's port finds the five dear to prove.
  - DENSE+ <- HOLD_SOUND: landed (063, 29.): a source is the stream of all its
    events, and a host may leave out any that no held subscription can tell;
    reading before every event is one use of that, and `Each D` is refused
    there. It cost `smp`, 19 lines of `tea/core/`, and a third function of the
    pump's host; a class first read late is dense only from then. Still by
    cases: `Read`, the one cause asked and not performed, of sync modules only;
    readings alone pass no `give`, all in no place; the first is read before any
    `Hold`. Not taken: reading lazily. The owner: "if it's going to cause
    complication and churn, save it for later."
  - EQUALITIES+ <- FAITHFUL_EQ: landed (070): `key`, in the run, `Changes` and
    `≈` (S:263); `same`, in traces. They agree where the wire writes both
    (`wire_test`), but `same` holds as one two classes of a bare name
    (S:596-597), and an enum's member and its value (D:U_EQUAL). Cost: 59 lines
    of `tea/core/`, a replay a quarter slower. Not taken: one, `same`, which
    refuses a float in a run: ruled out (the ledger's PROGRAM_FRACTIONS).
  - FIRST_OUTPUT+ <- OBS: the first state's output is stated apart five times:
    `≈`'s first clause, `begin`, `Changes` at its first output, the pump's first
    drain, a trace's first three records. Simpler, and taken here: OBS. Cost:
    none, `begin` read as `obs P` at nothing. A `start` beside `step` the owner
    rejected: "It seems to me it can't be minimal." Chosen: accepted so.
  - GATE+ <- RUN: landed (065): a machine is kept only while its subscription is
    held at every call of the event, so "held" is one notion. Declined: held
    judged once, as the event is taken, which breaks S:165-167.
  - FAILURE+ <- FAIL: three kinds of error (S:406-415), two places a failed run
    stands, records of calls it did not keep. Simpler: the formal layer has
    none, and a binding owes only that it fails for good. Cost: U_FAILED stays.
    Chosen: declined, the three kinds being the owner's ruling of 2026-12-07.
  - TWO_CLASSES+ <- SUB: in the Python a subscription is its machine at its
    first state, so one with state is two classes (`Sampled`, `Latest`;
    `InPlace`, `Placing`). Simpler: SUB's `den`, a first state and a step beside
    the key. Cost: `Run` keeps a state for each, and steps. Chosen: declined.
  - CLASS_ON_WIRE+ <- WIRE: landed (064, 30.): a class is written `{name: null}`
    and read back as the class, so `decode` builds `Each(Tick)`, which steps.
    Declined: a source as a value of the library's own, with a name, which would
    carry U_ABOVE: two parts' `Tick`s become one source. The owner: "I suspect
    we might should use our own objects rather than types."
- REACH <- LAWS NOT_SIMPLE: 5 -- ontology: names, arena, within
  - VIEW_INPUTS_UNPLACED: at `c3f1f4d` a part's view alone was unplaced: a click
    of one counter's "+" counted in both (`differences.py`, then).
  - VIEW_MAP+: the law, as the map of a view's inputs. `W` is a functor in what
    a view names: `map f w` renames each input and nothing else. A row's view is
    `(map (0·) v0, .., map (n·) vn)`, and an arena gives only what a view names,
    as named: `pick (map f w) = map f (pick w)`. So a click in one part's view
    steps that part as it would alone and leaves the rest: proved of a pair's
    first, `click_first` of the build's `Checks/ViewInputs.lean`. Mine;
    VIEWS_PLACED is one way to keep it (`tea-view-inputs.md`, 4).
  - VIEWS_PLACED <- VIEW_MAP: in a row's view (PAR) `i·v` is read as `map (i·)
    v`, the renaming left for the arena to do as it walks. One rule, for a view
    and a cause alike: `(i·x).within(give) = (x, give ∘ (i·))`, which
    `Performer` uses too. So OUTPUT_PLACED holds of what a part shows as of what
    it causes. 20.; tested
    `counter_test::it_counts_a_click_of_the_firsts_plus_in_the_first_alone`.
  - ARENA_WITHIN: its premise. An arena gives what a view names through the
    `give` that `within` handed it, at each place. Unchecked past the types,
    which make it unwrap: one that unwraps by `.value` gives to every part
    (`counter_test::it_counts_it_in_both_if_the_arena_unwraps_by_value_unchecked`).
    BY_HAND gains a third duty: a parent shows each part's view in its place, or
    hands the part what follows it.
  - NAMES_BY_PLACE: a trace's names are read by place. A vocabulary may name, by
    index, the vocabulary each place's values are read in, and a name is read in
    that of the innermost place that has one. So two parts whose classes share a
    bare name share a trace. It reaches messages, causes and views; a name in no
    place that the vocabulary lacks is read as the one class its places read it
    as, at any depth, and refused if they read it as two (`wire_test`). Tested
    `traces_test::it_reads_each_by_its_place_and_replays`.
  - PLACE_BESIDE: declined (18.): whom an event is for held beside it in the
    queue, an exact path or "everyone". It would buy OUTPUT_PLACED and PAR_ASSOC
    with no exception; it costs the run knowing places, a `give` taking an
    address, no giving to a subtree (`tea-places.md`), and places no view.
- OWNER <- MEASURE LAWS: the spec against the owner's words; they close each
  - ONE_LAYER?+ <- HOLD_SOUND: the owner, 2026-12-06: "a very formal layer and a
    less-formal but fast layer, with a (ideally, proven) equivalence relation
    between them"; of the pump serving `Sampled`, "To the extent that it matches
    the formalized (or, formalizable) definition, yes. But only to that
    extent."; and of whether an `Each` of a dense source means anything, "Yes.
    Why wouldn't it? ... It does have a meaning, just it may be infeasible to
    use." The spec states both (S:55-74); their equivalence is proved
    (HOLD_SOUND). Chosen: landed 063.
  - KINDS_DIFFER?+: the owner, 2026-12-06: "I'd rather that you/they determine
    the natural number of module-kinds from first principles, then work to
    minimize them." The spec derives the count from what a host asks of a module
    (S:444-453): one kind, a performer, and one property, giving before it
    returns, which `Read` alone needs. Chosen: landed 063.
  - WITNESS?+ <- TRACE_IS_RUN: "a spec that implementations can easily be
    checked against" (the owner, sensatim, the ledger's SPECCED) is met for a
    program and, since 067, for a run, by replay. Not for a pump or a host: "no
    trace records what a pump performs, or in what order" (S:656-657). Chosen:
    that waits for a binding whose host needs checking (24.).
- CORRECTIONS <- LAWS REACH OWNER: where a frozen account is wrong, by its label
  - Of the code's. PLACE_COMMUTES, "reaches that part alone": every part
    beneath (OUTPUT_PLACED). FILTER, "so a host may leave out each event
    `Hold` does not name": only what none held can tell (HOLD_SOUND).
    READER, "of each dense source held": held or not (HOST_STREAM).
    READ_AS_CAUSE's cut is declined by the owner's words: "What's wrong with
    'a call disguised as a cause'? The intent is to cause a call."
  - Of the intent's. THINNING, "`Mealy/` cannot state it": the build states and
    proves it. ROUND_TRIP does not give "the same once written and read back":
    WRITABLE is needed too. RUN_TERM's `dyn` and `scan` are one combinator,
    `each`. PLACES, "simpler, and no change": it is the costliest.
- BUILD <- LAWS: what the kernel's `Tea/` states otherwise than the Python, on
  purpose (`tea.md`). Equality is Lean's, and functions pure and total: so
  FAITHFUL_EQ and PURE are hypotheses of no theorem, and are the cost of reading
  one of the Python. A class is its test. A subscription and its machine are two
  things (SUB's `den`). `Run` keeps a state for every subscription, reads those
  held, and gives the same: checked in `run_test`'s cases, RUN's two too
  (`Tea/RunExamples.lean`). Places are typed where the Python asserts.
- LEAN_OWES+ <- BUILD REACH: of the kernel's stage 2 nothing is owed but
  flattening as one theorem, which it declines: its statement needs a cast at
  each part, and it follows from `T:row_append`. Of stage 3, `TeaTrace/` replays
  the seven traces at each `lake test`, and 1800 generated ones when asked,
  proving nothing. Owed: nothing; it declines TRACE_IS_RUN.

[accounts]: formalization.kb/CLAUDE.md
[notes]: mealy-kernel/docs/
[plan]: ../../python/.claude/rationalize.md
[four]: ../../python/.claude/postbox/from/python-formalized-for-tea/034-four-statements-of-the-owner.md
