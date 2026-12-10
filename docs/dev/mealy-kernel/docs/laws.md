# Laws

A catalog of every theorem stated in `Mealy/`, with its status. This file is the
source of truth for status; the Lean files are the source of truth for the exact
statement.

**Every statement type-checks and is proved. The laws of `Mealy/Laws.lean`
(sections A to E) are also tested.** Checked on Lean 4.36.0, 2026-12-08, by
`lake build` (passes; `Mealy/Example.lean` prints `"0 0 1 0 0 1 1"` twice) and
`lake test` (passes).

"Tested" here means: `lake test` builds `MealyTest.lean`, which runs both sides
of each law on 200 random cases, each on 4 random input lists of length 0 to 12,
and fails the build on any disagreement. Generator sizes: every generated type
has nesting depth at most 1 (at most 4 values), machines have combinator depth
at most 2 (`exchange`, `par_assoc`: 1), and pure functions have depth at most 2
above random tables. Each run draws fresh cases, and Lake reruns the tests only
when `MealyTest.lean` or a module it imports changes.

## Status values

- **stated**: written as a theorem with `sorry`. May not type-check.
- **checked**: type-checks. Record the toolchain version.
- **tested**: survived property testing. Record the trial count and generator
  sizes.
- **proved**: no `sorry` in the proof or anything it depends on.
- **refuted**: a counterexample was found. Keep the entry and record the
  counterexample.

## Notation

- `m ⟫ n`: `Term.seq m n`. Run `m`, feed its output to `n`.
- `m ∥ n`: `Term.par m n`. Run both on a pair.
- `arr f`: lift a pure function `f : Fn a b`.
- `loopD s i f`: feedback through a register of type `s` with initial value `i`.
- `delay s i`: `loopD s i (arr swap)`.
- `mealy s i f`: `loopD s i (arr f)`. The shape `normalize` produces.
- `m ≈ n`: trace equivalence. Equal outputs on every input list.

`⟫` and `∥` associate to the right, and `∥` binds tighter than `⟫`.

Each entry below is a name and status, then the statement.

A `Machine.` entry is a law on the record (`Mealy/MachineLaws.lean`), for
records `M`, `N`, `P` over any types and host functions `f`, `g`. It is listed
after the term-level law of the same name, which is it applied to the
denotations (`denote_arr`, `denote_seq`, `denote_par`, `denote_loopD`). The
tests run the term-level laws only.

---

## A. Category laws

- `seq_assoc`: proved, tested, Lean 4.36.0
  - `(m ⟫ n) ⟫ p ≈ m ⟫ (n ⟫ p)`
- `Machine.seq_assoc`: proved, Lean 4.36.0
  - `(M.seq N).seq P ≈ M.seq (N.seq P)`
- `id_seq`: proved, tested, Lean 4.36.0
  - `arr id ⟫ m ≈ m`
- `Machine.id_seq`: proved, Lean 4.36.0
  - `(arr id).seq M ≈ M`
- `seq_id`: proved, tested, Lean 4.36.0
  - `m ⟫ arr id ≈ m`
- `Machine.seq_id`: proved, Lean 4.36.0
  - `M.seq (arr id) ≈ M`

## B. Pure parts fuse

- `arr_seq_arr`: proved, tested, Lean 4.36.0
  - `arr f ⟫ arr g ≈ arr (comp f g)`
- `Machine.arr_seq_arr`: proved, Lean 4.36.0
  - `(arr f).seq (arr g) ≈ arr (g ∘ f)`
- `arr_par_arr`: proved, tested, Lean 4.36.0
  - `arr f ∥ arr g ≈ arr (prodMap f g)`
- `Machine.arr_par_arr`: proved, Lean 4.36.0
  - `(arr f).par (arr g) ≈ arr (Prod.map f g)`
- `arr_ext`: proved, tested, Lean 4.36.0
  - if `f.eval = g.eval` then `arr f ≈ arr g`
- `Machine.arr_ext`: proved, Lean 4.36.0
  - if `f x = g x` for every `x` then `arr f ≈ arr g`

These three are what the first optimizer pass, `fuseArr`, relies on.

## C. Parallel composition

- `exchange`: proved, tested, Lean 4.36.0
  - `(m ∥ n) ⟫ (m' ∥ n') ≈ (m ⟫ m') ∥ (n ⟫ n')`
- `Machine.exchange`: proved, Lean 4.36.0
  - `(M.par N).seq (M'.par N') ≈ (M.seq M').par (N.seq N')`
- `par_unit_left`: proved, tested, Lean 4.36.0
  - `(arr id ∥ m) ⟫ arr snd ≈ arr snd ⟫ m`, with `arr id` on `unit`
- `Machine.par_unit_left`: proved, Lean 4.36.0
  - `((arr id).par M).seq (arr Prod.snd) ≈ (arr Prod.snd).seq M`, with `arr id`
    on `Unit`
- `par_unit_right`: proved, tested, Lean 4.36.0
  - `(m ∥ arr id) ⟫ arr fst ≈ arr fst ⟫ m`, with `arr id` on `unit`
- `Machine.par_unit_right`: proved, Lean 4.36.0
  - `(M.par (arr id)).seq (arr Prod.fst) ≈ (arr Prod.fst).seq M`, with `arr id`
    on `Unit`
- `par_assoc`: proved, tested, Lean 4.36.0
  - `((m ∥ n) ∥ p) ⟫ arr assocR ≈ arr assocR ⟫ (m ∥ (n ∥ p))`
- `Machine.par_assoc`: proved, Lean 4.36.0
  - `((M.par N).par P).seq (arr r) ≈ (arr r).seq (M.par (N.par P))`, with
    `r ((x, y), z) = (x, (y, z))`
- `par_swap`: proved, tested, Lean 4.36.0
  - `(m ∥ n) ⟫ arr swap ≈ arr swap ⟫ (n ∥ m)`
- `Machine.par_swap`: proved, Lean 4.36.0
  - `(M.par N).seq (arr w) ≈ (arr w).seq (N.par M)`, with `w (x, y) = (y, x)`
- `swap_swap`: proved, tested, Lean 4.36.0
  - `arr swap ⟫ arr swap ≈ arr id`
- `Machine.swap_swap`: proved, Lean 4.36.0
  - `(arr w).seq (arr w) ≈ arr id`, with `w (x, y) = (y, x)`

`exchange` says `∥` preserves `⟫`. The next four laws say that the unitors
(`snd`, `fst`), the associator (`assocR`), and the symmetry (`swap`) commute
with machines run in parallel, and `swap_swap` that the symmetry is its own
inverse. The coherence equations among the structure maps (pentagon, triangle,
hexagon) involve no machine, so `arr_ext` reduces each to an equation between
pure functions; none is stated.

## D. Feedback

- `loop_tighten_left`: proved, tested, Lean 4.36.0
  - `h ⟫ loopD s i f ≈ loopD s i ((h ∥ arr id) ⟫ f)`
- `Machine.loop_tighten_left`: proved, Lean 4.36.0
  - `H.seq (loopD S i F) ≈ loopD S i ((H.par (arr id)).seq F)`
- `loop_tighten_right`: proved, tested, Lean 4.36.0
  - `loopD s i f ⟫ h ≈ loopD s i (f ⟫ (h ∥ arr id))`
- `Machine.loop_tighten_right`: proved, Lean 4.36.0
  - `(loopD S i F).seq H ≈ loopD S i (F.seq (H.par (arr id)))`
- `loop_merge`: proved, tested, Lean 4.36.0
  - `loopD s i (loopD t j f) ≈ loopD (s × t) (i, j) (arr assocL ⟫ f ⟫ arr assocR)`
- `Machine.loop_merge`: proved, Lean 4.36.0
  - `loopD S i (loopD T j F) ≈ loopD (S × T) (i, j) ((arr l).seq (F.seq (arr r)))`,
    with `l (x, (y, z)) = ((x, y), z)` and `r ((x, y), z) = (x, (y, z))`
- `loop_reencode`: proved, tested, Lean 4.36.0
  - if `d ∘ e = id` then
    `loopD s i f ≈ loopD t (e i) ((arr id ∥ arr d) ⟫ f ⟫ (arr id ∥ arr e))`
- `Machine.loop_reencode`: proved, Lean 4.36.0
  - if `d (e x) = x` for every `x` then
    `loopD S i F ≈ loopD T (e i) (((arr id).par (arr d)).seq (F.seq ((arr id).par (arr e))))`

The tightening laws move a machine into or out of a loop it does not interact
with. `loop_merge` collapses nested registers into one register on a pair, and
is the main step toward the normal form. `loop_reencode` changes how the state
is stored (binary, one-hot, a minimized encoding) without changing behavior.

## E. Registers

- `delay_par_delay`: proved, tested, Lean 4.36.0
  - `delay s i ∥ delay t j ≈ delay (s × t) (i, j)`
- `Machine.delay_par_delay`: proved, Lean 4.36.0
  - `(delay S i).par (delay T j) ≈ delay (S × T) (i, j)`
- `retime`: proved, tested, Lean 4.36.0
  - `delay a v ⟫ arr f ≈ arr f ⟫ delay b (f v)`
- `Machine.retime`: proved, Lean 4.36.0
  - `(delay A v).seq (arr f) ≈ (arr f).seq (delay B (f v))`
- `retime_mealy`: proved, tested, Lean 4.36.0
  - with `(y, j) = f (v, i)`:
    `delay a v ⟫ mealy s i f ≈ mealy s j f ⟫ delay b y`
- `Machine.retime_mealy`: proved, Lean 4.36.0
  - with `(y, j) = f (v, i)`:
    `(delay A v).seq (mealy S i f) ≈ (mealy S j f).seq (delay B y)`

`Machine.delay` and `Machine.mealy` are the records `Term.delay` and
`Term.mealy` denote: `loopD` around `arr` of a swap, and of `f`.

`retime` moves a register across a pure function. Both sides emit `f v`, then
`f x₀`, `f x₁`, and so on, so no output is shifted and `≈` states it exactly.

`retime_mealy` moves a register across a stateful machine in normal form. The
left side's first step consumes `v`; the right side takes that step ahead of
time, starting the machine in `j` and the register at `y`. With `s = unit` it is
`retime` up to `≈`. By `normalize_correct` and congruence it applies to any
term, after normalizing it.

## F. Congruence

Needed before any law can be applied underneath a combinator.

- `seq_congr`: proved, Lean 4.36.0
  - if `m ≈ m'` and `n ≈ n'` then `m ⟫ n ≈ m' ⟫ n'`
- `Machine.seq_congr`: proved, Lean 4.36.0
  - if `M ≈ M'` and `N ≈ N'` then `M.seq N ≈ M'.seq N'`, for any records; the
    term-level `seq_congr` is this one, by `denote_seq`
- `par_congr`: proved, Lean 4.36.0
  - if `m ≈ m'` and `n ≈ n'` then `m ∥ n ≈ m' ∥ n'`
- `Machine.par_congr`: proved, Lean 4.36.0
  - if `M ≈ M'` and `N ≈ N'` then `M.par N ≈ M'.par N'`, for any records; the
    term-level `par_congr` is this one, by `denote_par`
- `loopD_congr`: proved, Lean 4.36.0
  - if `f ≈ f'` then `loopD s i f ≈ loopD s i f'`
- `Machine.loopD_congr`: proved, Lean 4.36.0
  - if `F ≈ F'` then `loopD S i F ≈ loopD S i F'`, for any records and any
    register type `S`; the term-level `loopD_congr` is this one, by
    `denote_loopD`
- `TraceEq.equivalence`: proved, Lean 4.36.0
  - `≈` is reflexive, symmetric, and transitive

`loopD_congr` holds even though the loop feeds its body a register value that
varies: that value arrives as part of the body's input, and `f ≈ f'` covers
every input list.

## G. Semantics and metatheory

Not rewrite laws, but facts the rest depends on.

- `Ty.elems_complete`: proved, Lean 4.36.0
  - every value of a type code appears in `elems`
- `Ty.elems_length`: proved, Lean 4.36.0
  - `t.elems.length = t.card`
- `Fn.eval_ofFun`: proved, Lean 4.36.0
  - `(ofFun f).eval = f`: the `Fn` basis is complete
- `Machine.run_length`: proved, Lean 4.36.0
  - `(M.run xs).length = xs.length`, for any record `M : Machine I O`
- `Machine.run_causal`: proved, Lean 4.36.0
  - equal input prefixes give equal output prefixes, for any record
- `Machine.run_seq`, `Machine.run_arr`, `Machine.run_par` (`Mealy/Machine.lean`)
  and `Machine.run_delay` (`Mealy/MachineLaws.lean`): proved, Lean 4.36.0
  - `(M.seq N).run xs = N.run (M.run xs)`
  - `(arr f).run xs = xs.map f`
  - `(M.par N).run xs` zips `M.run` of the first components with `N.run` of the
    second
  - `(delay S i).run xs = (i :: xs).dropLast`
- `Machine.TraceEq.equivalence`: proved, Lean 4.36.0
  - `≈` on records is reflexive, symmetric, and transitive
- `Machine.TraceEq.of_map`: proved, Lean 4.36.0
  - a map of states preserving the initial state, outputs and steps gives `≈`
- `Machine.bisim_iff_traceEq`: proved, Lean 4.36.0
  - `Bisim M N ↔ M ≈ N`, for any records `M N : Machine I O`
- `run_denote`: proved, Lean 4.36.0
  - `m.run = m.denote.run`: a term runs as the record it denotes
- `denote_arr`: proved (`rfl`), Lean 4.36.0
  - `(arr f).denote = Machine.arr f.eval`
- `denote_seq`: proved (`rfl`), Lean 4.36.0
  - `(m ⟫ n).denote = m.denote.seq n.denote`
- `denote_par`: proved (`rfl`), Lean 4.36.0
  - `(m ∥ n).denote = m.denote.par n.denote`
- `denote_loopD`: proved (`rfl`), Lean 4.36.0
  - `(loopD s i f).denote = Machine.loopD s.denote i f.denote`
- `run_length`: proved, Lean 4.36.0
  - `(m.run xs).length = xs.length`
- `run_causal`: proved, Lean 4.36.0
  - equal input prefixes give equal output prefixes
- `bisim_iff_traceEq`: proved, Lean 4.36.0
  - `Bisim m n ↔ m ≈ n`
- `decEq_correct`: proved, Lean 4.36.0
  - `decEq m n = true ↔ m ≈ n`
- `decEq_sound`: proved, Lean 4.36.0
  - if `decEq m n = true` then `m ≈ n`
- `decEq_complete`: proved, Lean 4.36.0
  - if `m ≈ n` then `decEq m n = true`
- `stepFn_eval`: proved, Lean 4.36.0
  - the reified step function evaluates to `step`
- `normalize_correct`: proved, Lean 4.36.0
  - `m.normalize ≈ m`

`normalize_correct` is the normal-form theorem: every term is trace-equivalent
to a single Mealy machine.

## H. Pass soundness

Each is the `sound` field of a `Pass`, or a lemma it is built from.

- `seqFuse_equiv`: proved, Lean 4.36.0
  - `seqFuse m n ≈ m ⟫ n`
- `parFuse_equiv`: proved, Lean 4.36.0
  - `parFuse m n ≈ m ∥ n`
- `fuse_equiv`: proved, Lean 4.36.0
  - `m.fuse ≈ m`: the soundness of `fuseArr`
- `dropDead_equiv`: proved, Lean 4.36.0
  - `m.dropDead ≈ m`: the soundness of `dropDeadReg`
- `Pass.checked` (`sound` field): proved, Lean 4.36.0
  - `(if decEq (f m) m then f m else m) ≈ m`
  - `minimize` is `Pass.checked Term.minimal`, so this is its soundness

## I. Timing

`Machine.Delayed k M N` (`Mealy/Timing.lean`): `N` is `M` delayed by `k` ticks.
On every input list, `N`'s outputs from tick `k` on are `M`'s outputs from tick
0; what `N` emits in its first `k` ticks is unconstrained. These are laws on the
record, with no test. Only `Term.registered_delayed` has a term-level form.

- `Term.registered_delayed`: proved, Lean 4.36.0
  - `Machine.Delayed 1 m.denote (m.registered i).denote`: `registered` is `m`
    delayed by one tick. `(m.registered i).denote` is
    `m.denote.seq (Machine.delay b.denote i)` by `rfl`, so this is
    `Machine.Delayed.seq_delay`. Axioms: `propext`, `Classical.choice`,
    `Quot.sound`.

- `Machine.delayed_zero_iff`: proved, Lean 4.36.0
  - `Delayed 0 M N ↔ M ≈ N`
- `Machine.Delayed.trans`: proved, Lean 4.36.0
  - if `Delayed j M N` and `Delayed k N P` then `Delayed (j + k) M P`
- `Machine.Delayed.of_traceEq_left`: proved, Lean 4.36.0
  - if `M ≈ M'` and `Delayed k M' N` then `Delayed k M N`
- `Machine.Delayed.of_traceEq_right`: proved, Lean 4.36.0
  - if `Delayed k M N` and `N ≈ N'` then `Delayed k M N'`
- `Machine.Delayed.seq_delay`: proved, Lean 4.36.0
  - `Delayed 1 M (M.seq (delay O i))`, for any initial value `i`: a registered
    output is the machine delayed by 1
- `Machine.Delayed.seq_right`: proved, Lean 4.36.0
  - if `Delayed k N N'` then `Delayed k (M.seq N) (M.seq N')`
- `Machine.Delayed.seq_left_arr`: proved, Lean 4.36.0
  - if `Delayed k M M'` then `Delayed k (M.seq (arr f)) (M'.seq (arr f))`
- `Machine.Delayed.par`: proved, Lean 4.36.0
  - if `Delayed k M M'` and `Delayed k N N'` then
    `Delayed k (M.par N) (M'.par N')`
- `seq` with the first machine delayed, into any machine: refuted, Lean 4.36.0
  - if `Delayed k M M'` then `Delayed k (M.seq N) (M'.seq N)`
  - Counterexample, proved as `Machine.Delayed.seq_left_counterexample`:
    `M = arr id`, `M' = delay Bool false`, and `N` the machine that flips its
    input on odd ticks. On input `[false, false]` both sides emit
    `[false, true]`, so the right side's output at tick 1, `true`, is not the
    left side's at tick 0, `false`. `M'` feeds `N` one output too many, so `N`
    sees the real stream out of phase.
- `loopD` with the body delayed: refuted, Lean 4.36.0
  - if `Delayed k F F'` then `Delayed k (loopD S i F) (loopD S i F')`
  - Counterexample, proved as `Machine.Delayed.loopD_counterexample`: `F` swaps
    input and register, so `loopD Bool false F` is a one-tick delay, and `F'` is
    `F` followed by a register starting at `(false, true)`. On input
    `[false, false, false]` the loop of `F` emits `[false, false, false]` and
    the loop of `F'` emits `[false, false, true]`. Delaying the body delays the
    feedback path too, so the register is read late.

`par` needs the same delay on both sides: with `Delayed j M M'` and
`Delayed k N N'` for `j ≠ k`, the pair `M'.par N'` emits `M`'s outputs `j` ticks
late beside `N`'s `k` ticks late, which in general no single delay of `M.par N`
matches. No counterexample is stated.

## J. Machines that give lists

`Machine.opt M` (`Mealy/Each.lean`) is `M` with one more input, `none`, at which
it gives `[]` and keeps its state. `Machine.each M` steps `M` down a list of
inputs within one tick. These are laws on the record, with no test:
`MealyTest.lean` generates terms, and neither form is one.

- `Machine.opt_congr`: proved, Lean 4.36.0, 2026-12-08
  - if `M ≈ N` then `M.opt ≈ N.opt`. Axioms: `propext`.
- `Machine.each_congr`: proved, Lean 4.36.0, 2026-12-08
  - if `M ≈ N` then `M.each ≈ N.each`. Axioms: `propext`.
- `Machine.run_each`: proved, Lean 4.36.0, 2026-12-08
  - `(M.each.run xss).flatten = M.run xss.flatten`. Axioms: none.
- `Machine.run_filter`: proved, Lean 4.36.0, 2026-12-08
  - if `M` gives `[]` and keeps its state at every input `x` with
    `inside x = false`, then
    `(M.run xs).flatten = (M.run (xs.filter inside)).flatten`. Axioms:
    `propext`.

## K. The `Tea` library

Laws of `/python/tea/` as `Tea/` states it. `docs/tea.md` gives each as a
sentence of the spec. They are laws on the record over any types, with no random
test; `Tea/RunExamples.lean` checks `Run` itself against the Python's pinned
cases. All proved, Lean 4.36.0, 2026-12-08.

- `Tea.Machine.equiv_iff`: `a ≈ b` exactly when the first outputs are equal and
  every list of messages gives equal outputs at each call. Axioms: `propext`.
- `Tea.Machine.first_eq_of_equiv`: if `a ≈ b` then `a.first = b.first`. Axioms:
  `propext`.
- `Tea.Run_congr`: if `a ≈ b` then `Run a ≈ Run b`, from the two below. Axioms:
  `propext`, `Quot.sound`.
- `Tea.Run_eq_runTerm`: `Run P ≈ runTerm P`. Axioms: `propext`, `Quot.sound`.
- `Tea.runTerm_congr`: if `a ≈ b` then `runTerm a ≈ runTerm b`, from the
  kernel's congruences. Axioms: `propext`.
- `Tea.Run_step_unheld`: at an event of no source held,
  `(Run P).step e st = ([], st)`, under `noop`. Axioms: `propext`, `Quot.sound`.
- `Tea.sampled_thins`: if `Thins D X false xs ys` then `sampled D X` gives the
  same at `xs` as at `ys`. Axioms: `propext`.
- `Tea.latestOnly_thins`: `Thins D X false xs (latestOnly D X xs)`. Axioms:
  `propext`.
- `Tea.thins_of_keepsLatest`: if `KeepsLatest D X marked` then
  `Thins D X false (Marked.all marked) (Marked.kept marked)`. Axioms: `propext`,
  `Quot.sound`.
- `Tea.eachOf_noop`, `Tea.sampled_noop`, `Tea.builtin_noop`: at an event of none
  of its sources, the machine of `Each`, of `Sampled`, and of either gives `[]`
  and keeps its state. Axioms: `propext`.
- `Tea.Run_step_unheld_builtin`: `Run_step_unheld` of subscriptions built of the
  two, with no `noop` hypothesis. It and `builtin_noop` take `of_holds`: an
  event `holds` says is of a class is of that source. Axioms: `propext`,
  `Quot.sound`.
- `Tea.pair_term`: `(pair a b).obs ≈ arr route ⟫ (a.obs ∥ b.obs) ⟫ arr merge`.
  Axioms: `propext`, `Quot.sound`.
- `Tea.pair_congr`: if `a ≈ a'` and `b ≈ b'` then `pair a b ≈ pair a' b'`.
  Axioms: `propext`, `Quot.sound`.
- `Tea.row_succ`: a row of `n + 1` parts is the pair of its first part and the
  row of the rest, between `arr`s that rename places. `Tea.row_one`: a row of
  one is its part, likewise. Axioms: `propext`, `Quot.sound`.
- `Tea.row_append`: a row of `n + m` parts is the pair of the row of its first
  `n` and the row of its last `m`, between `arr`s that rename places. Axioms:
  `propext`, `Quot.sound`.
- `Tea.row_congr`: if `p i ≈ q i` for each `i` then `row σ p ≈ row σ q`. Axioms:
  `propext`, `Quot.sound`.
- `Tea.row_update_at`, `Tea.row_update_other`: a message at `i` steps part `i`
  as its own `update` does, and leaves each other part's state. Axioms:
  `propext`.
- `Tea.placing_step_elsewhere`, `Tea.placing_step_here`, `Tea.placing_noop`,
  `Tea.inPlace_step_elsewhere`: what a subscription in its place gives at an
  event at another index (nothing), at its own, and where its machine gives
  nothing. `Tea.placing_congr`: `placing i` of equivalent machines is
  equivalent. Axioms: `propext`.
- `Tea.run_placing`:
  `((placing i m).run es).flatten = (m.run (es.filterMap (Places.un i))).flatten`.
  `Tea.placing_sampled_thins`: thinning, of the events at `i` and in no place.
  Axioms: `propext`.
- `Tea.run_placing_within`: `run_placing` twice, for a place within a place.
  Axioms: `propext`.
- `Tea.parent_congr`: if `a ≈ b` then
  `parent a holds handed shows ≈ parent b holds handed shows`. Axioms:
  `propext`.
- `Tea.sampled_hostStream`:
  `((sampled D X).run (hostStream D xs)).flatten = ((sampled D X).run xs).flatten`.
  `Tea.hostStream_of_noop`: the same of a machine that does nothing at `D`.
  `Tea.sampled_readFrom`, `Tea.runFrom_readFrom_of_noop`: each from a state
  mid-stream. `Tea.hostStream_rest`: if `Dense D (pre ++ e :: rest)` and `e` is
  not of `D`, then
  `hostStream D (pre ++ e :: rest) = hostStream D (pre ++ [e]) ++ hostStream D rest`.
  `Tea.hostStream_rest_reading`: the same after a reading the host kept:
  `hostStream D (pre ++ r :: e :: rest) = hostStream D pre ++ r :: hostStream D (e :: rest)`.
  `Tea.eachOf_hostStream_differs`: `eachOf D` differs on one dense stream.
  Axioms: `propext`; the last, none.
- `Tea.Run_row`: `Run (row σ p) ≈ sideBySide σ p`. Axioms: `propext`,
  `Quot.sound`, `Classical.choice`.
- `click_first` (`Checks/ViewInputs.lean`): a click in the first part's view
  steps the first part as it would alone and leaves the second. No axioms.
  `click_at`, `click_other`: the same of a row of any length. Axioms: `propext`.

---

## Planned, not yet stated

Each entry is a law, then what blocks stating it.

- Moore to Mealy, Mealy to Moore
  - Nothing blocks it. Mealy to Moore shifts outputs by one tick, which
    `Machine.Delayed` (section I) states.
- `m.minimal ≈ m` for every `m`
  - Nothing blocks it; `minimize` does not need it, since it checks each result
    with `decEq`. Stating it is the first step toward a direct proof that drops
    the check.

## Adding or changing a law

1. State it as a theorem with `sorry` in `Mealy/Laws.lean`.
2. Add an entry here with status `stated`.
3. Add a `checkLaw` test to `MealyTest.lean` and run `lake test`. Update the
   status, with the trial count.
4. Prove it. Update the status.
5. If it is refuted, keep the entry, mark it `refuted`, and record the
   counterexample. If the statement is corrected, add the corrected law as a new
   entry.
