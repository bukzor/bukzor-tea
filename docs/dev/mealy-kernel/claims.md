# Claim ledger: what the Mealy kernel offers its consumers

> [!DRAFT] seeded 2026-12-02 by the generalized-MVC session, from its own
> reading of this project; vetoable. From here on the kernel's agent owns this
> file.

Notation: `Skill(llm-claims)`. Paths are relative to this directory.

This is the one place other work reads the kernel's facts from.
`../claims.kb/generalized-mvc.md` cites these labels and restates none of them,
so a claim that goes stale here misleads its readers there.

- Update a claim in the same commit as the change that affects it: a theorem
  proved or weakened, a `sorry` added or removed, a definition a consumer could
  name renamed or removed, a decision in `docs/decisions.md` added or reversed.
- Keep a label once issued. A claim that stops being true is rewritten under the
  same label, or struck (`~~LABEL~~`) with what replaced it.
- A claim says what is built, with the check that shows it. Plans and work in
  flight stay in their plan files.
- Not here: the status of each law (`docs/laws.md`), or the reasons for a
  decision (`docs/decisions.md`). Point at them.

- KERNEL_CORE: `docs/decisions.md` D-002, D-003 and `Mealy/Term.lean`: the
  kernel's terms are built from `arr`, `seq`, `par` and `loopD`, and every term
  normalizes to one `loopD` around one `arr` (`normalize_correct`, proved,
  `Mealy/Normalize.lean`)
- KERNEL_ABSENT: `docs/background.md` section 6: zero or many outputs per input
  are built with an output type that has a "nothing" value
- KERNEL_SYNC: `Mealy/Semantics.lean`: one `step` takes an input and a state and
  returns an output and a next state. `seq` feeds the first part's output to the
  second within the same tick, and `par` advances both parts on every tick, so
  the kernel has synchronous composition only
- KERNEL_FEEDBACK: D-003: there is no bare `loop` or `delay`; delay is `loopD`
  around a swap, so a combinational cycle cannot be written and the semantics
  needs no fixpoint
- KERNEL_TYPES: D-004 and D-014: types are finite (`unit`, `sum`, `prod`), by
  the owner's ruling that the goal is general facility in reasoning and hardware
  is its extreme case
- KERNEL_FN_DATA: D-005: the pure parts of a machine are data (`Fn`), not host
  closures, so they can be inspected, compared and costed
- KERNEL_EQUIV: D-007: equality of machines is trace equivalence, for every
  input list, with bisimulation as a proof technique. Both are defined once, in
  `Mealy/Machine.lean`, on the record `Machine I O` (a state type, an initial
  state and a step function, over arbitrary types `I` and `O`). A term's `≈` is
  `Machine.TraceEq` of the records the terms denote (`Term.denote`), and its
  `Bisim.sound`, `TraceEq.of_map` and `bisim_iff_traceEq` are the record's --
  certified(lake build, Lean 4.36.0, 2026-12-02: passes, no `sorry` warning)
- KERNEL_PASS: D-010: an optimizer pass bundles a rewrite with a proof that it
  preserves trace equivalence (`Mealy/Opt.lean`). `fuseArr` is proved directly.
  `dropDeadReg` and `minimize` are sound by a `decEq` check on their result
  (`Pass.checked`), not by a proof of the rewrite. -- certified(lake build, Lean
  4.36.0, 2026-12-02: passes, no `sorry` warning)
- KERNEL_CONGRUENCE: `Mealy/Equiv.lean`: trace equivalence is an equivalence
  relation and a congruence for `seq`, `par` and `loopD`, proved through
  bisimulation (`bisim_iff_traceEq`). The congruences are proved on the record
  (`Machine.seq_congr`, `Machine.par_congr`, `Machine.loopD_congr`,
  `Mealy/Machine.lean`, for any types and any register type), and each
  term-level one is that theorem, since every term combinator denotes the record
  one by `rfl` (`denote_arr`, `denote_seq`, `denote_par`, `denote_loopD`) --
  certified(lake build, Lean 4.36.0, 2026-12-02: passes, no `sorry` warning)
- KERNEL_LAWS_GENERIC: `Mealy/Machine.lean`, `Mealy/MachineLaws.lean`,
  `Mealy/Semantics.lean` and `Mealy/Laws.lean` contain no use of `Ty.elems`,
  `Ty.card` or `Fn.ofFun`, and `Mealy/Equiv.lean` first uses one at `decEq`,
  after the bisimulation and congruence theorems. Every law of `Mealy/Laws.lean`
  is its record-level form in `Mealy/MachineLaws.lean`, stated for any types and
  host functions, applied to the denotations; every record-level law is proved
  by exhibiting a map between state types and simplifying `step`. Finiteness is
  used by `Fn.ofFun`, `normalize` and `decEq` only. -- certified(grep -c -E
  'elems|card|ofFun' Mealy/Machine.lean Mealy/MachineLaws.lean
  Mealy/Semantics.lean Mealy/Laws.lean: 0, 0, 0 and 0; lake build, Lean 4.36.0,
  2026-12-02: passes)
- KERNEL_CAUSAL: `Mealy/Machine.lean`: `run_length`, one output per input, and
  `run_causal`, equal input prefixes give equal output prefixes, are proved for
  every record, and the term-level ones in `Mealy/Semantics.lean` follow by
  `run_denote` -- certified(lake build)
- KERNEL_DECEQ: `Mealy/Equiv.lean`: `decEq` decides trace equivalence by
  exploring reachable pairs of states, with a fuel bound of the product of the
  two state sizes. Its correctness theorem `decEq_correct` is proved, and
  `Pass.checked` rests on it -- certified(lake build)
- KERNEL_TIMING: `docs/decisions.md` D-018 (`[!DRAFT]`) and `Mealy/Timing.lean`:
  `Machine.Delayed k M N`, on records over any types, says `N` emits from tick
  `k` on what `M` emits from tick 0, its first `k` outputs unconstrained;
  `Delayed 0` is `≈` (`delayed_zero_iff`, proved). Delays add (`Delayed.trans`),
  and `≈` on either side is absorbed (`Delayed.of_traceEq_left`,
  `Delayed.of_traceEq_right`), and a machine followed by a one-tick register is
  it delayed by 1 (`Delayed.seq_delay`), all proved; on terms, `registered m i`
  is `m` delayed by 1 (`Term.registered_delayed`, proved, in `Mealy/Laws.lean`).
  It is a congruence for `seq` with the second machine delayed
  (`Delayed.seq_right`), for `seq` into `arr` with the first delayed
  (`Delayed.seq_left_arr`), and for `par` with both sides delayed alike
  (`Delayed.par`), all proved. It is not one for `seq` into a stateful machine
  with the first delayed (`Delayed.seq_left_counterexample`), nor for `loopD`
  (`Delayed.loopD_counterexample`), both proved counterexamples --
  certified(lake build, Lean 4.36.0, 2026-12-02: passes, no `sorry` warning)
- KERNEL_EXEC: D-006 and `Mealy/Semantics.lean`: the semantics is a computed
  state type, initial state and step function, with no streams, so `run`
  executes on finite input lists and doubles as the simulator. `docs/laws.md`
  records `Mealy/Example.lean` printing the example's trace
- KERNEL_LAZY: D-009: `normalize` multiplies machine state spaces, so passes
  work on factored terms and normalization is for proofs and export
- KERNEL_NONDET: D-011: the kernel is deterministic; nondeterminism, if needed,
  is a sibling library with its own term type and a `determinize` function into
  the core
- KERNEL_NO_EXPORT: D-013: no netlist exporter exists, to hardware or elsewhere;
  the stubs in `Mealy/Opt.lean` are a comment. A trace exporter does exist,
  `Term.traceJson` in `Mealy/Export.lean`, printing a run as JSON with a
  provisional encoding (`unit` as `null`, `prod` as a two-element array, `sum`
  as `{"inl": v}` or `{"inr": v}`) -- certified(lake build, Lean 4.36.0,
  2026-12-02: prints the example's trace). D-014 removed `bit` and `nand` so as
  not to commit the kernel to circuits, with a backend free to lay a `sum` out
  in bits
- KERNEL_TESTED: `MealyTest.lean`: each `≈` law of `Mealy/Laws.lean` agrees on
  200 random cases of 4 input lists each (`registered_delayed`, a `Delayed` law,
  is proved and untested); the seed is fixed at 0 by `checkLaw`, so the cases
  repeat on every run -- certified(lake test, Lean 4.36.0, 2026-12-08: every law
  agrees; the run passes, and a law broken in a scratch edit fails it)
- TEA_PROGRAM: `docs/tea.md` and `Tea/`: the `Tea` library states
  `/docs/dev/formalization.md`, the account of the Python as settled on
  2026-12-07, on the record `Machine`. Built so far: a tea machine and the
  program as one machine (`Tea.Machine`, `obs`); a subscription as a mealy
  machine (`Tea.Subscription`, `eachOf`, `sampled`); the run (`Tea.Run`) and
  what a pump performs (`changes`, `effects`). Proved: the spec's two clauses
  define `≈` (`Machine.equiv_iff`); equivalent programs have equivalent runs
  (`Run_congr`); a run is a kernel term around the program with one derived
  form, `each` (`Run_eq_runTerm`); at an event of no source held a run gives
  nothing and keeps its state, given that each subscription's machine does at an
  event of none of its sources (`Run_step_unheld`); and `Sampled` gives the same
  at a thinning of a stream (`sampled_thins`); the spec's thinning, which leaves
  out only readings and keeps the latest before each event of the class, is one
  (`thins_of_keepsLatest`, `sampled_keepsLatest`). At the stream a host that
  reads `D` gives, `Sampled(D, at=X)` and a machine that does nothing at an
  event of `D` give the same as at the stream of every event, and `Each(D)` does
  not (`sampled_hostStream`, `hostStream_of_noop`, `eachOf_hostStream_differs`,
  `Tea/HostStream.lean`). Of a dense source's stream, the stream the host gives
  after an event not of `D` is the stream it gives of the rest, so the law holds
  of a machine started just after the same event of both (`hostStream_rest`), or
  just after a reading the host kept (`hostStream_rest_reading`). After an event
  a run keeps the machine of a subscription held before it and at each of its
  calls, and starts any other then held at its first state (`Run`, rule 5).
  `Run` gives each output `/python/tea/core/run.py` gives, whole, on the nine
  programs its test pins (`Tea/RunExamples.lean`, by `decide`; the Python as
  exported at `2fce49f`), and `changes` and `effects` give what
  `/python/tea/core/changes.py` and the pump give on eleven cases
  (`Tea/ChangesExamples.lean`). `Run` of a row gives each output
  `/python/tea/core/par.py` gives, whole, on thirteen cases of six rows of two
  and of three parts, nested ones among them, at events in no place, at each
  index, at two places deep and past the row's end (`Tea/RowExamples.lean`, by
  `decide`; the Python as exported at `2fce49f`). The run's law at an event
  nobody holds has no `noop` hypothesis left for `Each` and `Sampled`, given
  that an event of a class is of that source (`builtin_noop`,
  `Run_step_unheld_builtin`). Whether an event is of a source, and its place,
  are the events' to say (`Sources`, `Places`). A subscription in its place
  (`placing`) gives nothing and keeps its state at an event at another index,
  gives what its machine gives at the events at its place and in no place
  (`run_placing`), is a congruence (`placing_congr`), does nothing where its
  machine does nothing (`placing_noop`), and in a place `Sampled` gives the same
  at a thinning (`placing_sampled_thins`) (`Tea/PlacingLaws.lean`). In a row a
  message at `i` steps part `i` alone (`row_update_at`, `row_update_other`), and
  `MachinePair` is the kernel's `par` of its parts between two pure functions
  (`pair_term`), so a part of a pair may be replaced by an equivalent one
  (`pair_congr`). A row of `n + 1` parts is the pair of its first part and the
  row of the rest, and a row of one is its part, each behind a pure renaming of
  places (`row_succ`, `row_one`); so a part of a row may be replaced by an
  equivalent one (`row_congr`) (`Tea/RowLaws.lean`). A row of `n + m` parts is
  the pair of the row of its first `n` and the row of its last `m`, behind a
  pure renaming of places (`row_append`, `Tea/RowAppend.lean`). The run of a row
  is its parts' runs side by side: each part's run stepped at its share of an
  event, each output beside what every part then holds and shows (`Run_row`,
  `Tea/RowRunLaws.lean`). A parent of a row (`parent`,
  `/python/tea/derived/parent.py` at `2fce49f`) of parts that no messages tell
  apart is not told apart (`parent_congr`, `Tea/Parent.lean`). Each program
  under `/spec/` is a `Tea.Machine` (TEA_REPLAY). The library of 2026-12-04 was
  removed (D-019); commit `6751a4c` holds it last -- certified(`lake build` and
  `lake test`, Lean 4.36.0, 2026-12-08: pass, no `sorry`; `#print axioms`: each
  theorem named at most `propext`, `Quot.sound`, and `Run_row`
  `Classical.choice` besides)
- TEA_REPLAY: `TeaTrace/`: the library `TeaTrace` writes what a trace holds as
  `/python/tea/record/wire.py` writes it, and compares two values by what they
  are written as (`Wire`, `same`); it reads a trace's records and replays them
  against any `Tea.Machine` with a `Wiring`, as `trace.py`'s `replay` does
  (`TeaTrace/Replay.lean`). The programs of `/spec/held-again/` are
  `Tea.Machine`s, and their runs (`Tea.running`) reproduce every record of its
  two traces (`TeaTrace/HeldAgain.lean`). The counter beside the book
  (`Tea.pair` of the two) reproduces every record of the trace of
  `/spec/counter-and-book/`, events in a place and subscriptions `InPlace`
  included (`TeaTrace/CounterAndBook.lean`: 13 of 13 records agree, against the
  Python at `2fce49f`; eight copies with one record changed are refused, scratch
  in `/trash/030k/`). So do the asker, and two of them side by side
  (`Tea.pair`), of the two traces of `/spec/ask/` (`TeaTrace/Ask.lean`); and the
  canvas, a `Tea.parent` of a `Tea.pair` of its clock and its help, as the
  Python's is at `2fce49f`, of the two traces of `/spec/canvas/`
  (`TeaTrace/Canvas.lean`). `replaySpec` replays each file under
  `/spec/*/traces/` against the program the table `traces` names for it, and
  fails at a divergence, at a line it cannot read and at a file the table does
  not name; it lists a trace the table names as not yet replayed, and the table
  names none (`TeaTrace/Spec.lean`). `lake test` runs it, and
  `lake exe tea-replay PROGRAM FILE...` replays files given.
  `TeaTrace/generate.py`, run from an export of the Python, writes traces of
  each program through scripts drawn at random from a seeded generator, and
  `TeaTrace/replay-generated.sh` replays them; neither is in `lake test`.
  Nothing of it is proved, and that a trace is a run (TRACE_IS_RUN) is not
  stated -- certified(`lake test`, Lean 4.36.0, 2026-12-08: 17 of 17 records
  agree in each trace; a copy of each with one record changed is refused, and
  `held-again-within-an-event` is refused by a run that keeps a machine held
  before and after an event, scratch in `/trash/028k/`; the Python at `2fce49f`:
  13 of 13 and 17 of 17 records agree in the two traces of `ask`, and a copy of
  each with a view, a cause or what is held changed is refused, scratch in
  `/trash/029k/`; 21 of 21 and 19 of 19 in the two traces of `canvas`, and four
  copies with a view, a cause or what is held changed are refused, scratch in
  `/trash/031k/`; 200 generated traces of each of the six programs, seed 0, the
  Python at `2fce49f`: 66222 of 66222 records agree, and two copies with one
  record changed are refused, scratch in `/trash/2fcek/` and `/trash/032k/`)
