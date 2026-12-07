# The design, formalized from its intent

2026-12-07, unit 019 of the bridge plan; notation `Skill(llm-claims)`. Written
blind to the account from the code; lines as of `9aadcc0`. Who says so:

- `O:n` the owner, quoted in `python/.claude/rationalize.md`; `O34:n` in
  `034-four-statements-of-the-owner.md` under `python/.claude/postbox/`; `L:n`
  in `docs/dev/claims.kb/generalized-mvc.md`. "The plan's": an agent's, there.
- `S:n` `spec/README.md`; `Sa:n`, `Sc:n` its asker's and canvas's pages; `T:` a
  trace under `spec/`. The mathematics is my rendering. "Tested" and "on a
  scratch file" are the spec's word: I opened no code, test or note.
- `K:name` the kernel's `Mealy.Machine` (`Machine.lean`, `MachineLaws.lean`).
- `M` my model, written from the spec alone (`trash/bridge-019/`, untracked): it
  writes four of the five traces byte for byte. It proves nothing.

Sigils: `!` the owner's words; bare, its source says so or its arrows give it;
`+` mine, vetoable; `?+` my inference, with what closes it; `?` open.

- MEASURE!: "What I care about: formalism is rigorous and simple, implementation
  is useful and usable." The owner, 2026-12-07, O:406-407.
- STATE_IN_PROGRAM!: "at the formal desciption, yes, the state is fully in the
  program, if you include any/all subscription machines. the state held by the
  pump is an optimization to simulate those machines that 'would be' part of the
  program, otherwise." The owner, 2026-12-06, O34:27-30.
- BASIS+ <- STATE_IN_PROGRAM RUN PERFORMED: a program is one kernel machine over
  events, `Run P : Machine Event [Output]`, its tea machine fed by the machines
  of the subscriptions it holds; the rest only chooses the events it is stepped
  at and performs what it gives. Four laws refine it: PAR_CONGR with RUN_CONGR,
  NOOP with THINNING, PERFORM_PLACED, TRACE_IS_RUN. Stale when what a program is
  given turns on more than the events its pump takes.
- THINGS: what there is -- ontology: value, place, path, class, event, source
  - VALUE: `V` is a set with decidable equality (EQUALITIES): immutable,
    compared by `==`, hashable. `Event ⊆ V` is what happened, once. S:12-15.
  - PLACE: `First, Second : V -> V`, injective, images disjoint. A path `π`
    lists them; `π·v` is `v` placed; others are unplaced. S:143-147, S:160-161.
  - CLASS: a class `C` is a decidable set of unplaced values, one above it a
    superset. `v` is of `C` when `v = π·c`, `c ∈ C`, for some path or none. The
    exception is `object`: all of `V`. S:29-32, S:83-87, S:352.
  - SOURCE: a class of events a host can give. A dense one has "more events than
    a program could be given", its readings (HOST_STREAM). S:28, S:45.
- MEALY <- THINGS: subscriptions -- ontology: mealy machine, den, src, feasible
  - MEALY_IS: a mealy machine that gives messages `Msg` is the kernel's `Machine
    Event [Msg]`, its step pure and total. S:56-59, K:Machine. It inherits
    K:run_causal; its equivalence is K:TraceEq.
  - SUB: `Sub` is a set of values with `den : Sub -> Machine Event [Msg]`, its
    machine at its first state, and `src : Sub -> Set Class`, what it asks its
    host for. Equal subscriptions are one. S:61-64, S:89-90.
  - EACH: `den (Each C) = arr (e ↦ [e] if e ∈ C else [])`, `src = {C}`. S:73-75.
    A pure function, K:arr; K:run_arr is its run.
  - SAMPLED: `den (Sampled D X) = mealy (Option V) none f`, `src = {D, X}`: `f
    (e, l)` is `([], some e)` if `e ∈ D`; else `([Sample r e], l)` if `e ∈ X`
    and `l = some r`; else `([], l)`. S:76-81. K:mealy, a K:loopD of a K:arr.
  - INPLACE: `den (InPlace p s) = arr (un p) ⟫ opt (den s) ⟫ arr (map p)`: `un p
    (p·v) = some v`; `un p (q·v) = none` for the other place; `un p e = some e`
    for `e` unplaced; `opt M : Machine (Option I) [O]` gives `[]` and keeps its
    state at `none`. S:154-155, S:588-592. K:seq, K:arr; `Mealy/` has no `opt`.
  - INPLACE_SRC+ <- INPLACE: `src (InPlace p s) = src s`. Unsaid; NOOP needs it.
  - ADDRESS <- INPLACE EACH SAMPLED: an `Each` or `Sampled` not naming `object`,
    placed at path `ρ`, gives something at `π·e` only when `π` is a prefix of
    `ρ`: it is stepped as at `e`, and gives at `ρ`. So an event placed at `π` is
    for every part beneath `π`, an unplaced one for all. S:157-161.
  - NOOP: at an event of none of `src s`, `den s` gives `[]` and keeps its
    state. S:65-69; tested of a subscription in places. It follows for `Each`,
    `Sampled` and `InPlace`; of an author's own (S:90-91) nothing checks it.
  - THINNING: `ys` thins `xs` for `D` and `X` when it keeps every event of `xs`
    but unplaced readings of `D`, and of those at least the latest before each
    event of `X`. Then `den (Sampled D X)`, alone or placed at any depth, from
    its first state, gives the same messages at `xs` as at `ys`. S:525-546:
    tested without places; with places, derived by hand in a note. M: holds with
    places. `Mealy/` cannot state it: K:TraceEq fixes the input.
  - FEASIBLE+ <- THINNING: call `s` feasible for `D` when, for some classes `X`,
    `den s` gives the same messages at every stream as at each of its thinnings
    for `D` and `X`. `Sampled D X` is; `Each D` is not: `[r]` at `[r]`, nothing
    at `[]`. Stale when a subscription keeps more of `D` than the latest.
- TEA <- MEALY: tea machines -- ontology: tea machine, Output, loop, obs, ≈, Par
  - TEA_IS: a tea machine over messages `M`, causes `C`, views `W` is `(S, init
    : S, update : S × M -> S × [C], view : S -> W, subs : S -> [Sub])`, each
    pure and total; `init` causes nothing. S:106-115. Nothing checks purity.
  - LOOP: `Output = [C] × [Sub] × W`, and `loop P = mealy S init ((m, s) ↦ ((cs,
    subs s', view s'), s'))` for `(s', cs) = update (s, m)`: the spec's
    `step(program, state, message)`. S:214-221. K:mealy.
  - EQUIV: `a ≈ b` when `(subs init, view init)` is equal for both and `loop a ≈
    loop b` by K:TraceEq. S:196-200. An equivalence by K:TraceEq.equivalence.
  - OBS?+ <- EQUIV: let `obs P : Machine (Option M) Output` be `loop P` with one
    more input, `none`, at which it keeps its state `s` and gives `([], subs s,
    view s)`. Then `a ≈ b` iff `obs a ≈ obs b`, by K:TraceEq alone: K:Bisim on
    the pairs of states one list of messages reaches, whose outputs at `none`
    agree by EQUIV's first clause or by the last output. A Lean proof closes it.
  - FIRST_CLAUSE <- EQUIV PAR: PAR_CONGR needs EQUIV's first clause. If `a` and
    `a'` differ only in `view init`, then `loop a ≈ loop a'`, yet `Par(a, b)`
    given `Second(m)` shows the `view init` of each.
  - PAR: `Par(a, b)` is the tea machine with `S = Sa × Sb`; `init` the pair;
    `update ((s1, s2), First m) = ((s1', s2), map First cs)` for `(s1', cs) =
    a.update (s1, m)`, `Second` likewise; `view` the pair; `subs = map (InPlace
    First) (a.subs s1) ++ map (InPlace Second) (b.subs s2)`. S:143-155; binary,
    by position: the plan's, O:456-461. T:ask/traces/two-side-by-side.jsonl:4.
  - PAR_TERM <- PAR OBS: `obs (Par(a, b)) ≈ arr route ⟫ (obs a ∥ obs b) ⟫ arr
    merge`: `route` sends `First m` to `(some m, none)`, `Second m` to `(none,
    some m)`, `none` to `(none, none)`; `merge` places and appends causes and
    subscriptions, and pairs views. S:583-585, from a note: "given one more
    input that changes nothing". K:arr, K:seq, K:par. M: equal at 781 lists.
  - PAR_CONGR <- PAR_TERM: if `a ≈ a'` and `b ≈ b'` then `Par(a, b) ≈ Par(a',
    b')`. S:200-201; the owner asked for "an operation with a congruence law"
    (2026-12-07, L:329-330). From K:par_congr and K:seq_congr. By the spec,
    checked by Lean on a scratch file (S:581-586): `lake build` states none.
  - BY_HAND: a parent may hold parts by hand. PAR_CONGR reaches through it only
    if it hands a part's state to that part's four functions alone; and it must
    hold what its parts hold (the owner: "a larger machine's subscriptions must
    be a superset of its components'", 2026-12-04, L:139-141) and hand each what
    that gives. S:206-210; nothing checks either.
- RUN_THEORY <- TEA: a pump's pure part -- ontology: run, Changes, dyn, scan
  - RUN: `Run P : Machine Event [Output]`. Its state is `P`'s, with a machine's
    state for each subscription held. At `e`: each of those machines steps; the
    messages they gave, in order, each once, are given by `loop P`, each only if
    a subscription that gave it is held at its turn, and each call's output is
    given; then machines of subscriptions no longer held are dropped, and those
    newly held start at their first states. `begin P` is the run at `init`, and
    the output `([], subs init, view init)`. S:228-234, S:261-265, S:277-279;
    tested. So a held subscription gave each message given (S:134-136).
  - RUN_READING?+ <- RUN: what RUN leaves to its reader. The order is that of
    `subs` as the event is taken, then each machine's own; "once" keeps the
    first of equal messages among all the event gave; "held at its turn" is
    membership in `subs` of the state then, so one dropped and retaken within an
    event counts, and keeps its machine. No trace tests it. The code closes it.
  - RUN_CONGR: if `a ≈ a'` then `begin` gives equal outputs and `Run a ≈ Run
    a'`, if nothing tells apart what `==` holds equal. S:572-579: proved
    directly (`runOf_congr`), not from the combinators, on a scratch file.
  - RUN_TERM?+ <- RUN_READING RUN_CONGR: by the spec the run at one tick per
    event "is no kernel combinator around the program" (S:560-568). Against
    that: `Run P = loopD [Sub] (subs init) (arr dup ⟫ (dyn den ∥ arr id) ⟫ arr
    collect ⟫ scan (loop P) pick note)`, the register what is held. `dyn den :
    Machine (Event × [Sub]) [Sub × [Msg]]` steps the machine of each
    subscription it is handed, starting the new and dropping the rest. `scan M
    pick note : Machine ([A] × Q) ([O] × Q)` steps `M` along a list within a
    tick: at `pick a q` when there is one, then `q := note q o`. `Mealy/` has
    neither. RUN_CONGR is then inherited: `scan_congr`, K:loopD_congr,
    K:seq_congr, K:par_congr. M: equal at 7775 streams. Lean closes it.
  - PAR_RUN: `Run (Par(a, b))` at `e` gives the outputs of `Run a` at its share
    of `e`, then those of `Run b`, each with its causes placed and both parts'
    latest subscriptions and views. A share of an unplaced event is the event;
    of `p·v`, `v` for the part at `p` and nothing for the other. S:596-608:
    stated in a note, unproven, tested. M: holds at 4665 streams.
  - CHANGES: `Changes = mealy (Option (Set Class × W)) none g : Machine Output
    [Hold | Show]`: at an output, `Hold` of the sources its subscriptions name
    if that set differs from the last, then `Show` of its view if that differs;
    at the first, both. S:235-239; tested with no program. K:mealy.
  - PERFORMED <- RUN CHANGES: what a pump performs is a function of the events
    it takes: for `begin`'s output, then each of the run's in order, what
    `Changes` gives there, then what that call caused. S:266-276, S:568-571;
    tested. `Hold` and `Show` first: the plan's, O:432-433.
- WORLD <- RUN_THEORY: what is no machine -- ontology: pump, host, performer
  - PUMP: a run, a first-in-first-out queue, and its host's `perform` and
    `change`. Appending never steps the run. `drain` takes events from the head,
    one at a time, till it is empty: it steps the run, performs, and appends
    what that gives behind what is queued. S:240-279. No kernel operation: it
    "adds only the queue, re-entry and failure" (S:571).
  - DRAIN_ENDS? <- PUMP: `drain` returns only if the queue empties, and no
    premise says it does: an asker that causes `Double` at each `Doubled`, on a
    sync performer, never returns. Owed: the premise, or `drain` partial.
  - FAIL: a drain that raises fails the pump, which takes nothing more: later
    calls raise `Failed`. The run stands before the event if the program or a
    subscription's machine raised, after it if a performer did. S:292-329;
    tested. Failing loudly at any exception is the owner's ("the first reading
    is right", 2026-12-07, O:396-399); no more, the plan's, O:445-448.
  - HOST_STREAM: a host gives `Started` first, then what its world and its
    performers give. The stream its pump takes is, for each event `g` given, one
    unplaced reading of each dense source, in the world's order, then `g`.
    S:37-39, S:45-48, S:190-194, S:380-397. Reading so is the plan's
    (O:429-431); the owner: "Sure. I wonder how much work it would take to get
    these to be lazily evaluated, called upon need. But if it's going to cause
    complication and churn, save it for later." (2026-12-06, O:383-385).
  - HOLD_SOUND?+ <- NOOP FEASIBLE HOST_STREAM: `Hold` says which sources run
    (S:235-237). Stopping one no held subscription names leaves what the program
    is given unchanged only if each held subscription is feasible for each dense
    source: `Each D` of a dense `D` is given a reading for each event of any
    source, held or not. The spec does not state it. A host test holding
    `Each(Time)` beside a source nobody holds closes it.
  - PERFORMER: a performer of a class `C` performs each cause of `C`, once, and
    gives what follows as events, whenever; a sync one, before it returns. `p +
    q` performs by each module of a class the cause is of, in order; a cause
    none performs is an error. A host has two, the program's and the world's
    (`Hold`, `Show`, `Read`), and knows no program. S:333-358, S:374-378; two is
    the plan's, O:469-471. No kernel operation: it acts on the world.
  - PERFORM_PLACED: performing commutes with placing: at `π·c` a performer gives
    `π·e` for each `e` it gives at `c`. S:163-166, S:175-178; the plan's,
    O:462-464. A `Performer` keeps it of modules that give through the `give`
    handed with the cause; of one that keeps a `give`, or of a `Performs`
    written otherwise, nothing checks it (S:178-182, S:371-372).
  - OWN_RESULTS <- PERFORM_PLACED ADDRESS: what follows a cause made at `π` is
    placed at `π`, so it is for each part beneath `π` that holds its class, and
    no other. S:166-172 says it with a condition (no parent above causes events
    of its own), which is this with `π` that parent's place. Tested (S:593-595).
- RECORD <- TEA: what is written -- ontology: monitor, trace, Data, same, replay
  - MONITOR: `Monitor(name, P)` gives what `P` gives, and writes a record of
    each call, `Began`, `Updated(m, cs)`, `Showed(w)` or `Held(subs)`, none
    holding a state (the owner: "agreed", relayed, 2026-12-06, O:360-364).
    S:412-429. Owed, 2: "written so, and no test states it" (S:547-550).
  - WIRE: `Data = None | bool | int | str | [Data] | {str: Data}`. `encode`
    writes a sequence as a list, a class as its bare name, an instance as
    `{class: {field: v}}`; `decode` reads a vocabulary's instances by bare name,
    a list as a tuple; `same v w` iff `encode v = encode w`. S:438-455.
  - ROUND_TRIP? <- WIRE: `encode (decode (encode v)) = encode v` for `v` of the
    vocabulary. TRACE_IS_RUN needs it for "the same once written and read back";
    the spec states neither it nor that a vocabulary's bare names are distinct.
  - TRACE: the trace of `P` given `ms` is `Began, Held (subs s0), Showed (view
    s0)`, then for each `m`: `Updated(m, cs), Held, Showed`: that is `ms`, the
    first output and `(loop P).run ms`, written. S:474-495. It holds only of a
    caller that calls each function on the latest state.
  - TRACE_IS_RUN <- TRACE MONITOR ROUND_TRIP: `replay Q t` yields no divergence
    iff `Q`'s first output and `(loop Q).run ms` are `same` as those `t` records
    (S:499-512; K:run). So a monitor's trace of `P` replays against `P`, and any
    machine that causes, shows and holds the same: owed, 3, tested (S:551-559).
- UNDETERMINED: where two bindings that both conform could differ in what a
  program or a trace observes. Beside these: RUN_READING, HOLD_SOUND, WITNESS
  - U_EQUAL <- EQUALITIES: `==` takes `True` for `1`, so a run gives `True` and
    `1` of one event once, and `Changes` shows nothing when a view goes from one
    to the other. A binding that tells them apart gives twice, and shows.
  - U_FIRST_READ?+ <- HOST_STREAM: the reading for `Started` is read before the
    first `Hold` is performed: a give reads before it appends (S:395-396), and
    the first drain performs the first `Hold` (S:248-251). So a dense source
    that must be started to be read is first read unstarted. The code closes it.
  - U_ABOVE: `Each(Tick)` holds a source of `Tock`, "a kind of tick" (S:352),
    and a trace writes a class by bare name (S:443): no wire has the order.
- NOT_SIMPLE <- MEASURE: what the spec states by cases, conditions or
  exceptions; the simpler statement and its cost are mine. Refusals "as it is
  named" or "made" (S:32-37, S:90-102, S:385-388) state no law
  - EQUALITIES+: three. `==` and hashing, in the run (S:94, S:99); `==` "with
    sequences compared as sequences", in `≈` (S:199-200); `same`, in traces
    (S:454-455). The last two cross (`True`, `1`; a class, its name), and both
    congruences carry "if nothing tells apart what `==` holds equal" (S:575-577,
    S:586-587). Simpler: one, `=` on `Data` with named constructors, which is
    `same`. Cost: the Python compares by `same`, or differs at `True` and `1`.
  - FIRST_OUTPUT+ <- OBS PAR_TERM: the first state's output is stated apart five
    times: `≈`'s first clause (S:197), `begin` (S:232-234), `Changes` at the
    first output (S:239), the pump's first drain (S:248-251), a trace's first
    three records (S:490). Simpler: a tea machine is `obs P`; `≈` is K:TraceEq,
    `Par` a kernel term as it stands, `begin`'s output the step at `none`. Cost:
    an input no host gives. The other way, a `start` beside `step`, the owner
    rejected: "It seems to me it can't be minimal." (2026-12-06, O:303).
  - DENSE+ <- FEASIBLE TWO_LAYERS: a second kind of source; `Read`, the one
    cause a host "does not perform but asks", of sync modules only, a plain
    module of it refused (S:382-388); readings alone pass no `give` (S:380) and
    must be unplaced; read "whoever holds what" (S:48); U_FIRST_READ;
    HOLD_SOUND. Simpler: a source is the stream of all its events; a host may
    leave out any that no held subscription can tell (THINNING). Reading before
    every event is one such host; lazily, one more. Cost: `Each D` of a dense
    `D` is refused or unbounded; each kind of subscription owes a lemma.
  - PLACES <- ADDRESS OWN_RESULTS: "of a class" reaches placed events (S:29-31),
    yet `Each C` gives only unplaced ones (S:73-75), but for `object` (S:83-87);
    each part is given its own results, on a condition (S:167-172). Simpler, and
    no change: ADDRESS and OWN_RESULTS say all of it but `object`. The plan
    declined "place beside the event" (O:482-488), in a note I did not open.
  - GATE+ <- RUN_TERM: "each only if, at its turn, a subscription that gave it
    is still held" (S:264-265): held is judged at each message, and again as the
    event ends (S:277-279). Simpler: once, as the event is taken; `scan` needs
    no `pick`. Cost: a program that drops a subscription at one message is still
    given the next from it (M: 1 message gated, 2 not), against S:134-136.
  - FAILURE+ <- FAIL: three kinds of error (S:304-313), two places a failed run
    stands (S:315-323), records of calls the run did not keep (S:325-329).
    Simpler: the formal layer has no failure. The owner models a total function
    as one that raises `AssertionError` out of bounds, for want of types: "given
    we don't have dependent types i don't know that's feasible" (2026-12-07,
    O:390-403). Lean's types carry the bounds; a binding owes fail-stop alone.
    Cost: where a failed run stands is each binding's promise.
- DIFFERENCES <- MEASURE: the spec against the owner's words. Each `?+` is my
  reading, which the owner's word closes; I follow the ruling
  - TWO_LAYERS!: "a very formal layer and a less-formal but fast layer, with a
    (ideally, proven) equivalence relation between them"; of the pump serving
    `Sampled`: "To the extent that it matches the formalized (or, formalizable)
    definition, yes. But only to that extent." The owner, 2026-12-06, O:330-336.
  - EACH_DENSE_MEANS!: of whether an `Each` of a dense source means anything:
    "Yes. Why wouldn't it? ... It does have a meaning, just it may be infeasible
    to use." The owner, 2026-12-06, O:369-371.
  - ONE_LAYER?+ <- TWO_LAYERS EACH_DENSE_MEANS HOST_STREAM: the spec states one
    layer. What `Sampled` and `Each` are given is defined through the host's
    readings (S:48-52), THINNING owed as a property of that; so `Each` of a
    dense source means a reading for each other event, not each event of the
    source. By the rulings the stream of every event is the definition, and the
    host's readings an implementation THINNING licenses (DENSE).
  - MODULE_KINDS!: of "the one kind" in a brief: "this phrase makes me nervous.
    I'd rather that you/they determine the natural number of module-kinds from
    first principles, then work to minimize them." And: "So it's more like
    Performer versus SyncPerformer?" The owner, 2026-12-06, O:354-357, O:389.
  - KINDS_DIFFER?+ <- MODULE_KINDS DENSE: the spec says "Its modules are of one
    kind" (S:334). By its rules there is one kind and one property, giving
    before it returns, that `Read` alone needs. It derives no count.
  - WITNESS?+ <- TRACE_IS_RUN: "has a spec that implementations can easily be
    checked against" (the owner, sensatim, L:50) is met for a program, not for a
    run or a host. Replay checks a tea machine's four functions alone; RUN,
    CHANGES, PUMP and HOST_STREAM are witnessed only by writing the same trace
    from the same script, and the scripts are Python (S:477, Sa:29, Sc:70). No
    file under `spec/` holds the events a pump took; the fifth trace (S:8) has
    no page. A record of each event taken would meet it.
- LEAN_OWES+ <- INPLACE RUN_TERM OBS TWO_LAYERS: a file beside `Mealy/` would
  add `opt`, `dyn` and `scan`, with `opt_congr` (`M ≈ M' -> opt M ≈ opt M'`, for
  S:588-590) and `scan_congr`; TEA_IS's record, with `obs`, `Par`, `Run`,
  `Changes` as terms; then PAR_CONGR, RUN_CONGR, PAR_RUN and THINNING as
  theorems, for the owner's "ideally, proven". Needed and not stated by the
  spec: INPLACE_SRC, OBS, FIRST_CLAUSE, HOLD_SOUND, DRAIN_ENDS, ROUND_TRIP, and
  whether `Par` is associative (K:par_assoc: only up to re-placing).
