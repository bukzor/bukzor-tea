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
  repeat on every run -- certified(lake test, Lean 4.36.0, 2026-12-07: every law
  agrees; the run as a whole fails on TEA_PROGRAM's trace check)
- TEA_PROGRAM: `docs/tea.md` and `Tea/`: a typed TEA program (`Tea.Program`:
  `init`, `update`, `subscriptions`, `view`, each reading a level-input, and
  `onReply`) is a ports machine (`Tea.Ports`), which is a
  `Machine (Option Msg × Level) (List Cmd × View)` whose first tick sends
  `init`'s commands ahead of its own. A tick with no message, once nothing is
  unsent, changes no state and sends nothing (`Ports.toMachine_step_none`,
  proved). The canvas and the asker of `/spec/` are defined as programs, and
  checked by `decide` against the canvas's hand-written table and the asker's
  first rows without tags. The spec's loop, with tags, `pending` and `Reply`, is
  a `Machine` over any program (`Tea/Loop.lean`: `Loop.start`, `Loop.step`,
  `Loop.machine`), and it reproduces both hand-written tables in full, checked
  by `decide`: every output column, and the state columns (the canvas's
  `origin`, `frozen`, `help`; the asker's pending tags) through `Loop.states`.
  `Tea/LoopLaws.lean` proves, for every program: a reply is delivered, as
  `onReply` of its route, exactly when its tag is pending, and at most once
  (`step_reply_unowed`, `step_reply_owed`, `step_settled`); every loop reached
  from `start` has its pending tags below `nextTag` and distinct
  (`states_wellTagged`); and the tags sent over a run are 0, 1, 2, and so on
  (`run_tags`). A tick with no arrival, once nothing is unsent, changes no state
  and sends nothing (`step_none_idle`), so removing one from a run changes no
  other line, unless it is the first tick and `init` sends commands
  (`run_eraseIdx_none`). The loop is `≈` a `loopD` around the program's machine,
  with step 1 and step 3 as `arr`s and `(nextTag, pending)` as the register
  (`machine_traceEq_around`), so two programs whose machines are `≈` and whose
  `onReply` are equal have `≈` loops (`machine_congr`). The spec's `Data` is
  `Tea.Data` (`Tea/Data.lean`): an object keeps its keys sorted and unique by
  construction, so Lean's `=` ignores the order keys were given in, checked by
  `decide` on one example; its JSON printer refuses an integer past `2**53 - 1`
  (`#guard`). A `Wire` (`Tea/Wire.lean`) decodes a typed program's messages,
  level-input and outcomes from `Data` and encodes what it sends and shows; the
  loop over `Data` is `Loop.step` of the typed program behind its wire, where a
  message or level-input it does not accept changes nothing and a reply with a
  negative tag is dropped. Both programs have one. The executable `TeaTrace`
  (`TeaTrace.lean`) replays trace files by the spec's procedure through that
  loop, and `lake test` replays every file under `/spec/*/traces/`, both
  hand-written ones included. Every other file there is exported from that loop
  by `TeaTrace generate`, from fixed seeds (`Tea/TraceGen.lean`), and
  `lake test` checks that each is what the generator writes; the Python and
  TypeScript bindings replay all of them -- certified(lake build and lake test,
  Lean 4.36.0, 2026-12-02: pass, no warning; `#print axioms`: the examples none,
  `Tea/LoopLaws.lean`'s, `Tea/Data.lean`'s theorems and both wires at most
  `propext`, `Classical.choice`, `Quot.sound`; `python/replay.py` and
  `pnpm replay`, 2026-12-02: every trace ok)
  - refuted in part, 2026-12-06: `/spec/` and its traces were rewritten to
    follow `python/` (commits `a577375..2f2aaa3`). `Tea/` formalizes the spec as
    it stood before `a577375`, the files `TeaTrace` generates are no longer
    under `/spec/*/traces/`, and the three there now are in a format it does not
    read -- certified(lake test, Lean 4.36.0, 2026-12-06: the 19 laws agree; the
    trace check fails, eight generated files missing). What is proved of the
    loop is untouched; what it is a formalization of has moved
