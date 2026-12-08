# The design, formalized: one account, reconciled from two

2026-12-08, unit 020 of the bridge plan; notation `Skill(llm-claims)`. Of
`/python/` and `/spec/` at `c3f1f4d` (REACH: `b585672`) and the kernel's build
at `3fa0cc7`. It reconciles the two accounts of [`formalization.kb/`][accounts],
written blind to each other; CORRECTIONS says where one is wrong.

`[X]` is a finite sequence, `X?` an `X` or nothing, `A + B` a sum, `A ⇀ B` a
finite map in order. `Machine I O` is the kernel's: states, a first state, and
`step : I × State -> O × State`; `M ≈ N` is equal outputs at every list of
inputs. Its build, `mealy-kernel/`, has `arr`, `⟫`, `∥`, `loopD`, `mealy`,
`opt`, `each`; `K:name` is its `Mealy.Machine.name`, `T:name` its `Tea.name`.

A claim ends with what holds it. **Proved** `K:name`, `T:name`: in that build,
on Lean's own axioms alone. **Scratch** `file: theorem`: proved by Lean 4.36.0
in a file among [the kernel session's notes][notes], outside the build; a note
is cited by its name there. **Tested** `x_test::it`: in `python/tea/` or
`python/`. **Script**: run by a script and by no test; `D:NAME` is a section
of `trash/bridge-020/differences.py`, and `018:`, `019:` are the two accounts'
own scripts, under `trash/` too: all untracked. **By hand**. **Unchecked**.
**Owed**, and whose. `S:n` is a line of `spec/README.md`; `n.` an item of [the
Python's plan][plan], "Vetoable, not waiting". Sigils: `!` the owner's words;
bare, a fact; `+` mine, vetoable; `?+` a reading, with what closes it.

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
  `Show(View(0))`, `Hello()`, `Double(5)`, `Log(5)`, `Show(View(10))`
  (D:BASIS). Stale when what a program is given turns on more than the events
  its pump takes.
- THINGS: 1 -- ontology: value, place, path, class, of, source, dense, reading
  - VALUE: `V` is a set with a decidable equality: in the Python, immutable all
    through, hashable, compared by `==`. `Event ⊆ V` is what happened, once.
    `is_value` is asserted of each event appended, each subscription of an
    output and each message given; never of a state, a view or a cause. S:12-22.
  - PLACE: `First, Second : V -> V`, injective, their images disjoint from each
    other and from the values in no place. A path `π` is a list of them, `π·v`
    is `v` placed, and `un p : V -> V?` takes `p·v` to `v`, `q·v` for the other
    place to nothing, and a value in no place to itself. S:143-161.
  - CLASS: a decidable set of values in no place; a class above it is a
    superset. `v` is of `C` when `v = π·c` with `c` in `C`, for some path or
    none. One exception: `object` is all of `V`, placed values too. S:28-37.
  - SOURCE: a class of events a host can give; dense, with "more events than a
    program could be given" (S:45), its readings: what a world's reader returns.
- MEALY <- THINGS: 1, subscriptions -- ontology: mealy machine, den, src, opt
  - MEALY_IS: a mealy machine that gives messages `Msg` is the kernel's `Machine
    Event [Msg]`, its step pure and total. The Python holds one at a state: a
    value whose `step(e)` is the machine at its next, and the messages. S:56-59.
  - SUB: `Sub ⊆ V`, with `den : Sub -> Machine Event [Msg]`, its machine from
    its first state, and `src : Sub -> Set Class`, what it asks its host for.
    Equal subscriptions are one. S:61-64.
  - EACH: `den (Each C) = arr (e ↦ [e] if e in C else [])`, `src = {C}`: at
    `Tick(1), First(Tick(2)), Tock(3)`, `Each(Tick)` gives `Tick(1), Tock(3)`.
    Tested `machine_test::it_gives_at_each_event_just_what_it_matches`.
  - SAMPLED: `den (Sampled D X) = mealy V? nothing f`, `src = {D, X}`: at `e`
    in `D`, `f` keeps `e` and gives nothing; at any other `e` in `X`, keeping
    `r`, it gives `[Sample(r, e)]`; else nothing changes. S:76-81.
  - INPLACE: `den (InPlace p u) = arr (un p) ⟫ opt (den u) ⟫ arr (map p)` and
    `src (InPlace p u) = src u`, where `opt M : Machine I? [O]` is `M` with one
    more input, nothing, at which it gives `[]` and keeps its state. S:154-155;
    tested `par_test::it_nests`. So an event placed at `π` is for every part at
    or beneath `π`, and one in no place for all (`tea-run.md`, 1).
- TEA <- MEALY: 1, programs -- ontology: tea machine, Output, obs, Par
  - TEA_IS: a tea machine of messages `M`, causes `C`, views `W`: `(S, init : S,
    update : S × M -> S × [C], view : S -> W, subs : S -> [Sub])`. S:106-115.
  - OBS+: `Output = [C] × [Sub] × W`, and `obs P : Machine M? Output` is the
    program as one machine. At a message `m`, with `(s', cs) = update (s, m)`,
    it gives `(cs, subs s', view s')` and steps to `s'`: the Python's
    `step(program, state, message)`. At nothing it gives `([], subs s, view
    s)` and keeps `s`: at the first state that is `o0`, which `begin` gives.
    Mine (FIRST_OUTPUT); in the build, `T:Machine.obs`.
  - EQUIV+ <- OBS: `a ≈ b` when `obs a ≈ obs b`. The spec's two clauses
    (S:196-200: equal first subscriptions and views, and an equal `Output` at
    each call, at any list of messages) say the same: proved
    `T:Machine.equiv_iff`. The first is needed: machines that differ
    only in `view init` agree at every call, yet a `Par` shows that view.
  - PAR: `Par(a, b)` has `S = Sa × Sb`, `init` the pair; `update ((s1, s2),
    First m) = ((s1', s2), map First cs)` where `(s1', cs) = a.update (s1,
    m)`, and `Second` likewise; `subs = map (InPlace First) (a.subs s1) ++ map
    (InPlace Second) (b.subs s2)`; `view` the pair `(v1, v2)`, which REACH
    changes. Binary, by position (11.). S:143-155.
- RUNS <- TEA: 1 -- ontology: run, held, giver, turn, Changes, effects
  - RUN: `Run P : Machine Event [Output]`. Its state is `(s, K)`, `K : Sub ⇀`
    the machine of each subscription held, as far as it has run; at first
    `(init, {u ↦ den u})` over `subs init`. S:228-234, S:261-279; tested
    `run_test`: `each subscription held twice`, `a sample dropped at its turn,
    though one taken up then gives it`. At `e`:
    1. each machine of `K` steps at `e`, in `K`'s order;
    2. the messages they gave are listed in that order, each once (the first
       of equal ones), each with its givers, the subscriptions that gave it;
    3. from `(s, held = dom K)`, each message takes its turn: if no giver of
       it is in `held` it is skipped; else `obs P` steps at it, its output is
       given, and `held` becomes that output's subscriptions;
    4. the next `K` holds, for each `u` of `held`, its stepped machine if `K`
       had one, else `den u`: one newly held has not seen `e`.
  - CHANGES: `Changes : Machine Output [Hold + Show]` is `mealy (Set Class ×
    W)? nothing g`: at an output, `Hold` of the sources its subscriptions name
    if that set differs from the last, then `Show` of its view if that
    differs; at the first, both. S:235-239; tested `changes_test`, both.
  - PERFORMED <- RUN CHANGES: `effects : Machine Output [Hold + Show + C]`
    gives, at an output, what `Changes` gives there and then its causes. What
    a pump performs at the events `es` it takes is `effects` stepped down `o0`
    and then each output of `Run P` at `es`, in order; so it turns on the
    events so far alone (`K:run_causal`, under PURE). S:266-276; tested
    `pump_test::it_holds_and_shows_as_a_call_does_before_it_performs_what_it_caused`.
- WORLD <- RUNS: 1 -- ontology: pump, drain, host, give, performer, module, sync
  - PUMP: `Run P`, `Changes`, a first-in-first-out queue of events, and its
    host's `perform : C -> ()` and `change : Hold + Show -> ()`. Appending
    steps nothing. `drain` takes each queued event from the head: it steps the
    run at the event, whole, then performs its outputs. A drain asked for
    within a drain does nothing, so a result waits behind all that is queued.
    `drain` is partial: a program that causes at each result keeps the queue
    full (D:DRAIN_ENDS): unsaid by the spec, needed by no law. S:240-279.
  - FAIL: a drain that raises fails the pump: every later drain, and its host's
    every later give, raises `Failed`. The run stands at a whole event: before
    it if the program or a subscription's machine raised, after it if a
    performer did. S:292-329; tested `pump_test::it_fails_at_a_whole_event`.
  - HOST_STREAM: a host is a pump and two performers, and knows no program.
    Made, it gives `Started`. `give(e1 .. en)` reads once for each `ei`, then
    appends `r1 e1 .. rn en`, all or none, and drains. A read asks the
    world's sync modules of `Read`, held or not, and asserts each reading in
    no place; the first, before the first `Hold` (D:FIRST_READ). S:380-402.
  - PERFORMER: a module of the class `C` performs each cause of `C`, in any
    place, once, and gives what follows as events through the `give` handed
    with the cause, whenever; a sync module, before it returns. A performer is
    modules in order; a cause none performs is an error naming it. A host has
    two: the program's, and the world's, of `Hold`, `Show`, `Read`. S:333-378.
- RECORD <- TEA: 1 -- ontology: monitor, record, trace, Data, same, replay
  - MONITOR: `Monitor(name, P)` is `P`, each call also writing one record once
    it returns, while `name` is monitored: `Began`, `Updated(m, cs)`,
    `Showed(w)` or `Held(subs)`, none holding a state (the owner: "agreed",
    2026-12-06). Two of a name write one stream, replayed by neither. S:412-429.
  - WIRE: `Data = None + bool + int + str + [Data] + {str: Data}`. `encode`
    writes a sequence as a list, a class as its bare name, a dataclass's
    instance as `{class: {field: data}}`, and refuses the rest. `decode` reads
    a list as a tuple and an instance by its class's bare name in a
    vocabulary. `same v w` when `encode v = encode w`. S:438-455.
  - TRACE: a run's records are `Began Held Showed (Updated Held Showed)*`:
    `o0`, then each message given with its output. It holds of a caller that
    calls each function on the latest state. S:474-495.
  - REPLAY: `replay(Q, records)` folds over one monitor's records from `Q`'s
    first state: `Began` starts again; `Updated(m, cs)` steps by `m` and
    checks what that caused; `Showed` and `Held` check `view` and `subs` there,
    each by `same`. S:499-512.
- LAWS <- THINGS MEALY TEA RUNS WORLD RECORD: 2 -- ontology: thins, feasible
  - NOOP: at an event of none of `src u`, `den u` gives `[]` and keeps its
    state, as what it gives after and not as `==`. Of `Each` and `Sampled`:
    proved `T:builtin_noop`. Of `InPlace` of either: by hand (`tea-thinning.md`,
    1); tested `par_test::it_gives_the_same_at_its_sources_events_alone`. Of an
    author's own subscription: unchecked (S:65-66).
  - FILTER <- NOOP: a machine that gives `[]` and keeps its state at each event
    outside a set gives the same messages stepped at those inside it alone:
    proved `K:run_filter`. So at an event of no source held `Run P` gives
    nothing and keeps its state: proved `T:Run_step_unheld`, of NOOP of each
    subscription, and with no hypothesis where a program holds only `Each` and
    `Sampled` (`T:Run_step_unheld_builtin`); of the code, `018:laws.py` FILTER.
  - THINNING: `ys` thins `xs` for `D` and `X` when it keeps every event of `xs`
    but readings of `D` in no place, and of those at least the latest before
    each event of `X`, in any place. Then `den (Sampled D X)`, alone or placed
    at any depth, gives the same messages at `xs` as at `ys`. S:525-546; tested
    with no place (`sampling_test`), and proved so: `T:sampled_thins`, of a
    rule applied one event at a time (`Thins`: a reading may be left out, and
    then one is kept before the next event of `X`); `T:latestOnly_thins`, the
    host that keeps only the latest reading thins by it; and in this wording,
    `T:sampled_keepsLatest`, by `T:thins_of_keepsLatest`. By hand: places
    (`tea-thinning.md`, 1; script D:THINNING, of the code).
  - HOLD_SOUND <- FILTER THINNING: call `u` feasible for a dense `D` when `den
    u` gives the same at a stream as at each thinning of it for `D` and the
    rest of `src u`: `Sampled D X` is, and `Each D` is not. A host that leaves
    out an event of no source held leaves out the readings read for it too.
    Where each subscription held is feasible for each dense source, that
    changes nothing the program is given: by hand. `Each D` tells: script
    D:HOLD_SOUND, where `Each(Time)` is given 3 messages or 5, by two pokes
    nobody holds. Owed, the Python's: a test, and a sentence (S:45-52).
  - PAR_TERM: `obs (Par(a, b)) ≈ arr route ⟫ (obs a ∥ obs b) ⟫ arr merge`.
    `route` sends `First m` to `(m, nothing)`, `Second m` to `(nothing, m)`
    and nothing to `(nothing, nothing)`; `merge` places and joins the causes
    and subscriptions, and pairs the views. Scratch `tea-par.md`: `par_is_par`.
  - PAR_CONGR <- PAR_TERM: if `a ≈ a'` and `b ≈ b'` then `Par(a, b) ≈ Par(a',
    b')`. Scratch, the same: `tea_par_congr`, from `K:par_congr` and
    `K:seq_congr`. Its premise is FAITHFUL_EQ, and it reaches through a parent
    written by hand only under BY_HAND. The owner asked for it: "an operation
    with a congruence law" (2026-12-07). `InPlace p` has its like, by hand.
  - PAR_ASSOC: `Par(a, Par(b, c))` is `Par(Par(a, b), c)`, re-placed: as tea
    machines, by hand from PAR_TERM and `K:par_assoc`; as runs, at each event
    in no place or in one leaf's (script `018:laws.py` ASSOC). An event in
    the place of the pair `(b, c)` has no counterpart.
  - RUN_CONGR: if `a ≈ a'` then `o0` is equal for both and `Run a ≈ Run a'`,
    whatever the subscriptions' machines. Proved `T:Machine.first_eq_of_equiv`
    and `T:Run_congr`. Read of the Python, its premise is FAITHFUL_EQ.
  - RUN_TERM <- RUN OBS: the run is a kernel term around `obs P`: `Run P ≈
    loopD K0 (arr stepAll ⟫ (each G ∥ arr id) ⟫ arr keep)`. `K0` is the first
    `K`; `stepAll` and `keep` are steps 1, 2 and 4; `each M` is `M` stepped
    down a list within a tick; and the gate is `G = loopD [Sub] (subs init)
    (arr pick ⟫ (obs P ∥ arr id) ⟫ arr note)`: `pick` hands `obs P` a message
    if a giver of it is held, else nothing, and `note` keeps what is then
    held. Proved `T:Run_eq_runTerm`; so RUN_CONGR follows from the kernel's
    congruences too (`T:runTerm_congr`). Of the Python's `Run`: script
    `trash/bridge-020/run_term.py`, 37448 streams.
  - PAR_RUN: at each event, `Run (Par(a, b))` gives the outputs of `Run a` at
    `un First` of it, then those of `Run b` at `un Second` of it: each with
    its causes placed, and both parts' latest subscriptions, placed, and
    views. S:596-608; tested `par_test::it_is_its_parts_runs_side_by_side`.
    Owed, the kernel session's: stated in `tea-run.md`, unproven.
  - OUTPUT_PLACED: performing commutes with placing: `perform(p·c, give) =
    perform(c, give ∘ p)`. So what follows a cause made at `π` is placed at
    `π`, and reaches each part at or beneath `π` that holds its class, and no
    other: a part's own results reach it and no part beside it, and those of
    a parent written by hand reach every part beneath it (script
    D:OWN_RESULTS). S:163-173; `ask_test::it_nests`; under GIVES_THROUGH.
  - ERASE: `Monitor(name, P)` gives what `P` gives, monitored or not, of a
    sink that returns. Script `018:laws.py` ERASE. Owed, the Python's: a test.
  - ROUND_TRIP: `encode (decode (encode v)) = encode v`, for `v` built of the
    vocabulary's classes, each made by its constructor from every field.
    Script `018:laws.py` WIRE: the 111 records of the five traces.
  - TRACE_IS_RUN <- TRACE REPLAY ROUND_TRIP: `replay(Q, t)` gives no
    divergence if and only if `o0` of `Q` and each output of `obs Q` at `t`'s
    messages are `same` as `t` records. So a monitor's trace of `P` replays
    against any machine that causes, shows and holds the same; and read back
    from disk, under WRITABLE (`traces_test::it_replays_read_back_from_disk`).
  - PREMISES: what a law rests on and nothing checks, each the Python's price
    for what the kernel has by construction (`tea-places.md`, 2)
    - PURE: a tea machine's functions and a subscription's step are pure, total.
    - FAITHFUL_EQ: nothing tells apart what `==` holds equal: a program, a
      parent written by hand, a subscription's machine. RUN's "once", `K`'s
      keys, `Changes` and both congruences rest on it, and `True == 1`.
    - GIVES_THROUGH: a module gives what follows a cause through the `give`
      handed with that cause, and a `Performs` written otherwise than as a
      `Performer` commutes with placing. Broken, a result reaches another part.
    - BY_HAND: a parent written by hand hands a part's state to that part's
      four functions alone; it holds what its parts hold (the owner: "a larger
      machine's subscriptions must be a superset of its components'",
      2026-12-04), and hands each what that gives. The canvas is one.
    - WRITABLE: `update` cannot tell a traced message from that message read
      back. One that holds a class breaks it (D:WRITABLE); the spec is silent.
- UNDETERMINED <- LAWS: 3, where two bindings that both conform could differ
  in what a program or a trace observes, and whether a binding must be told
  - U_EQUAL: which values are equal. A run gives `True` and `1` of one event
    once (script D:U_EQUAL); `≈` takes a tuple for a list, and `==` does not.
    Told: a binding compares as the Python's `==`, until EQUALITIES is mended.
  - U_ABOVE: which class is above which. `Each(Tick)` gives a `Tock`, "a kind
    of tick" (S:352), by the Python's subclassing. Told: a trace writes a
    class by its bare name, and no vocabulary carries the order.
  - U_REHELD: a subscription dropped and taken up again within one event keeps
    its machine; across two events it starts again. Script `018:premises.py`
    REHELD; no test or trace has the case. Told, unless GATE is taken.
  - U_UNHELD <- HOLD_SOUND: whether a host gives an event of a source nobody
    holds. `Hold` says "and no others" run (S:237); the host "drops nothing at
    arrival" (S:391). Told, until DENSE is mended.
  - U_MOMENTS: which events are given together: `give(a, b)` is not `give(a);
    give(b)` (`018:premises.py` BATCH). Told with every script (WITNESS).
  - U_FAILED: past failing for good, each binding's own: a failed pump still
    appends, a reader that raises outside a drain fails nothing (S:396-402),
    and a failed run's last records may be of calls it did not keep. Not told;
    nor is the order of a `Hold`'s sources, a set (script D:U_HOLD_ORDER).
- NOT_SIMPLE <- MEASURE LAWS: 4, what is stated by cases, conditions or
  exceptions, most costly first, each with a simpler statement and its cost
  - PLACES+: an event in no place is for everyone, and one placed at `π` for
    every part beneath `π`. Five statements carry it: "of a class" reaches
    placed events, though `Each C` gives only those in no place, but for
    `object`; OUTPUT_PLACED has its parent that causes; PAR_ASSOC, its
    exception; THINNING, "in no place"; and at `c3f1f4d` what a view names
    reached every part. Simpler, as the kernel's `par`: no event is for
    everyone, and sharing is a copy someone wrote. Cost: PLACE_BESIDE's.
  - DENSE+ <- HOLD_SOUND: sources are of two kinds, with `Read` the one cause
    that is asked and not performed, of sync modules only; readings alone pass
    no `give`, and must be in no place; the first is read before any `Hold`;
    and what `Each D` of a dense `D` is given turns on events nobody holds.
    Simpler: a source is the stream of all its events, and a host may leave
    out any that no held subscription can tell: reading before every event is
    one such host, and reading lazily another. Cost: `Each D` of a dense `D`
    is refused or unbounded, and each kind of subscription owes a thinning
    lemma. The owner, of reading lazily: "if it's going to cause complication
    and churn, save it for later."
  - EQUALITIES+ <- FAITHFUL_EQ: three. `==` with hashing, in the run and in
    `Changes`; `==` "with sequences compared as sequences", in `≈` (S:199);
    `same`, in traces. They cross at `True` and `1`, at a tuple and a list,
    and at two classes of one bare name. Simpler: one, `same`, which is `=` on
    `Data`. Cost: the run and `Changes` compare by it.
  - FIRST_OUTPUT+ <- OBS: the first state's output is stated apart five times:
    `≈`'s first clause, `begin`, `Changes` at its first output, the pump's
    first drain, a trace's first three records. Simpler, and taken here: OBS.
    Cost: none, if `begin` stays and is read as `obs P` at nothing. A `start`
    beside `step` the owner rejected: "It seems to me it can't be minimal."
  - GATE+ <- RUN: what is held is judged at each message, and again as the
    event ends, which leaves U_REHELD. Simpler: a machine is kept only while
    its subscription is held at every call of the event, so "held" is one
    notion and the turn stands. Cost: two lines of `run.py`, and one dropped
    and taken up within an event starts again. Held judged once, as the event
    is taken, makes the run `each (obs P)` after a function, breaking S:134-136.
  - FAILURE+ <- FAIL: three kinds of error (S:304-313), two places a failed run
    stands, records of calls it did not keep. Simpler: the formal layer has
    none, and a binding owes only that it fails for good. Cost: U_FAILED stays.
  - TWO_CLASSES+ <- SUB: in the Python a subscription is its own machine at
    its first state, so one with a state is two classes (`Sampled` and
    `Latest`, `InPlace` and `Placing`). Simpler: SUB's `den`, a first state
    and a step beside the key. Cost: `Run` keeps a state for each, and steps.
  - CLASS_ON_WIRE+ <- WIRE: a class is written as a string. So `decode` builds
    `Each("Tick")`, which cannot step, the refusal of a class of no events
    admits every string, and `same` holds of two classes of one bare name.
    Simpler: a source is a value of the library's own, with a name. The owner:
    "I suspect we might should use our own objects rather than types." Cost:
    U_ABOVE is said some other way.
- REACH <- LAWS NOT_SIMPLE: 5, of `b585672` -- ontology: names, arena, within
  - VIEW_INPUTS_UNPLACED: at `c3f1f4d` `Par` placed every output of a part but
    its view, which names the events its arena gives: one click of the first
    "+" of `Par(Counter(), Counter())` counted in both: D:VIEW_INPUTS_UNPLACED.
  - VIEW_MAP+: the law, as the map of a view's inputs. `W` is a functor in
    what a view names: `map f w` renames each input and changes nothing else.
    `Par`'s view is `(map First v1, map Second v2)`, and an arena gives only
    what a view names, as named: `pick (map f w) = map f (pick w)`. Then a
    click in the first part's view steps the first as it would alone and
    leaves the second where it was: scratch `tea-view-inputs.Check.lean:
    click_first`. Mine, on the kernel session's advice (`tea-view-inputs.md`,
    4): the map is the law, and VIEWS_PLACED one way to keep it.
  - VIEWS_PLACED <- VIEW_MAP: `Par`'s view is `(First v1, Second v2)`, and
    `p·v` is read as `map p v`, the renaming left for the arena to do as it
    walks. One rule does it, for a view and a cause alike: `(p·x).within(give)
    = (x, give ∘ p)`, which `Performer` uses too. So OUTPUT_PLACED reads: what
    follows a part's output, what it causes or what it shows, is given in its
    place. In PAR_TERM and PAR_RUN `merge` places the views. 20.; tested
    `counter_test::it_counts_a_click_of_the_firsts_plus_in_the_first_alone`.
  - ARENA_WITHIN: its premise. An arena gives what a view names through the
    `give` that `within` handed it, at each place it passed. Unchecked past
    the types, which make it unwrap (`First[V]` is no `V`): one that unwraps
    by `.value` gives to every part, silently
    (`counter_test::it_counts_it_in_both_if_the_arena_unwraps_by_value_unchecked`).
    BY_HAND gains a third duty: a parent shows each part's view in its place,
    or hands the part what follows it. An event in no place, the world's key
    or a parent's own result, still reaches every part.
  - NAMES_BY_PLACE: a trace's names are read by place. A vocabulary may name,
    for a place, the vocabulary its part's values are read in, and a name is
    read in that of the innermost place around it that has one. So two parts
    whose classes share a bare name share a trace, as at `c3f1f4d` they could
    not (script D:NAMES_BY_PLACE). It reaches messages, causes and views; the
    subscription inside `InPlace(p, u)` is read beside its place, and what a
    parent shows in no place is refused. Tested
    `traces_test::it_reads_each_by_its_place_and_replays`.
  - PLACE_BESIDE: declined (18.), and for a port's author who thinks of it:
    whom an event is for held beside it in the queue, as an exact path or
    "everyone", and no event wrapped. It would buy OUTPUT_PLACED with no
    exception for a parent that causes; no reading in a place, by
    construction; "of a class" with no "in any place"; and PAR_ASSOC at every
    event. It costs the run knowing places, a `give` taking an address, no
    giving to a subtree, 34 lines (`tea-places.md`); and it places no view.
- OWNER <- MEASURE LAWS: the spec against the owner's words; they close each
  - ONE_LAYER?+ <- HOLD_SOUND: the spec states one layer: a host's readings
    define what `Each` of a dense source is given (S:45-52). The owner,
    2026-12-06: "a very formal layer and a less-formal but fast layer, with a
    (ideally, proven) equivalence relation between them"; of the pump serving
    `Sampled`, "To the extent that it matches the formalized (or,
    formalizable) definition, yes. But only to that extent."; and of whether
    an `Each` of a dense source means anything, "Yes. Why wouldn't it? ... It
    does have a meaning, just it may be infeasible to use." So the stream of
    every event is the definition, and the host's readings an implementation
    that THINNING licenses, of feasible subscriptions only (DENSE).
  - KINDS_DIFFER?+: the spec says "Its modules are of one kind" (S:334), and
    derives no count: by its own rules there is one kind and one property,
    giving before it returns, which `Read` alone needs. The owner, 2026-12-06:
    "I'd rather that you/they determine the natural number of module-kinds
    from first principles, then work to minimize them."
  - WITNESS?+ <- TRACE_IS_RUN: "a spec that implementations can easily be
    checked against" (the owner, sensatim, the ledger's SPECCED) is met for a
    program, by replay, and not for a run or a host: RUN, CHANGES, PUMP and
    HOST_STREAM are witnessed only by writing the same trace from the same
    script, in Python. A record of each event taken would meet it.
- CORRECTIONS <- LAWS REACH OWNER: where a frozen account is wrong, by its label
  - Of the code's. PLACE_COMMUTES, "reaches that part alone": every part
    beneath (OUTPUT_PLACED). FILTER, "so a host may leave out each event
    `Hold` does not name": only of feasible subscriptions (HOLD_SOUND).
    READER, "of each dense source held": held or not (HOST_STREAM).
    READ_AS_CAUSE's cut is declined by the owner's words: "What's wrong with
    'a call disguised as a cause'? The intent is to cause a call."
  - Of the intent's. THINNING, "`Mealy/` cannot state it": the build states and
    proves it. ROUND_TRIP does not give "the same once written and read back":
    WRITABLE is needed too. RUN_TERM's `dyn` and `scan` are one combinator,
    `each`. PLACES, "simpler, and no change": it is the costliest.
- BUILD <- LAWS: what the kernel's `Tea/` states otherwise than the Python, on
  purpose (`tea.md`). Equality is Lean's, and functions pure and total: so
  FAITHFUL_EQ and PURE are hypotheses of no theorem, and are what it costs to
  read one of the Python. A class is its test. A subscription and its machine
  are two things (SUB's `den`). `Run` keeps a state for every subscription,
  reads those held, and gives the same: checked in the ten cases `run_test`
  pins (`Tea/RunExamples.lean`). It has no place yet.
- LEAN_OWES+ <- BUILD REACH: still owed, with places, the kernel's stage 2:
  `InPlace` and `Par`; PAR_TERM, PAR_CONGR and VIEW_MAP moved in from scratch;
  PAR_RUN, and THINNING and NOOP in places, proved.

[accounts]: formalization.kb/CLAUDE.md
[notes]: mealy-kernel/docs/
[plan]: ../../python/.claude/rationalize.md
[four]: ../../python/.claude/postbox/from/python-formalized-for-tea/034-four-statements-of-the-owner.md
