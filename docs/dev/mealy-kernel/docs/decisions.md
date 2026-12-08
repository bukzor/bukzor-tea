# Decisions

One entry per decision. Add new entries at the end; do not renumber. To reverse
a decision, change its status to "superseded by D-0xx" and add the new entry.

All entries so far date from 2026-12-02. The code builds on Lean 4.36.0 and
`laws.md` records what is tested and proved.

---

## D-001 Single focus: Lean 4 with property-based testing

- **Status:** accepted
- **Decision:** Build the kernel, its semantics, its laws, and its optimizer in
  Lean 4, and test with Plausible. Use no other verification tool for now.
- **Why:** One set of definitions serves as simulator, test subject, and proof
  subject, so there is no exporter to maintain. Only a proof assistant gives
  results for all machines. Plausible can attack a theorem statement before
  proof effort is spent on it.
- **Cost accepted:** No exhaustive small-scope search (Alloy's strength) and no
  mature gate-level optimization (ABC's strength).
- **Revisit if:** the goal shifts from a trustworthy optimizer to fast circuits
  soon. ABC alone would pay off sooner for that.

## D-002 Combinators are primitive; the Mealy machine is derived

- **Status:** accepted
- **Decision:** The kernel is a combinator language. A Mealy machine is a
  derived form (`Term.mealy`) and the normal form of every term.
- **Why:** Composition stays visible in the syntax, so machines can be kept
  factored and rewritten by algebraic laws. The design follows causal
  commutative arrows, where every term normalizes to one feedback loop around
  one pure function (see `background.md`).

## D-003 Four constructors, with delay and feedback merged

- **Status:** accepted
- **Decision:** `Term` has exactly `arr`, `seq`, `par`, and `loopD`. There is no
  bare `loop` and no bare `delay`; `delay` is `loopD` around a swap.
- **Why:** An earlier five-element version (pure, seq, par, delay, loop) needed
  a side condition that every loop pass through a delay. Merging them makes that
  condition syntactic. Combinational cycles cannot be written, and the semantics
  needs no fixpoint.
- **Consequence:** Adding a constructor is expensive by design (CLAUDE.md, rule
  1).

## D-004 Closed universe of finite types

- **Status:** accepted; the choice of codes is superseded by D-014
- **Decision:** Types are codes: `unit`, `bit`, `prod`. `Ty.denote` interprets
  them, and `Ty.elems` enumerates every value.
- **Why:** Finiteness gives decidable equality and exhaustive checks. Because
  `loopD` takes a code and not an arbitrary `Type`, `Term` avoids a universe
  bump.
- **Rejected:** Lean types directly (no enumeration without instances
  everywhere).
- **Open:** see O-004 (`vec`).

## D-005 Pure functions are data

- **Status:** accepted; the choice of basis is superseded by D-014
- **Decision:** `Fn` is an inductive type: a cartesian core (`id`, `comp`,
  `fst`, `snd`, `pair`, `drop`, `const`) plus `nand`.
- **Why:** A host-language closure is opaque to an optimizer. Data can be
  inspected, compared (`Fn.beq`), costed, and lowered to a target.
- **Completeness:** `Fn.eval_ofFun` shows the basis is complete (proved under
  D-014's basis).

## D-006 Semantics by compilation to a step function

- **Status:** accepted
- **Decision:** A term's meaning is `stateTy`, `init`, and `step`, computed by
  recursion on syntax. `run` simulates on finite input lists. No stream type.
- **Why:** Lean 4 has no native coinductive data types (checked 2026-12-02; see
  `tooling.md`). This semantics is executable, so it doubles as the simulator.
- **Rejected:** causal stream functions `(ℕ → I) → (ℕ → O)` as the primary
  semantics. Equality would be plain function equality, but nothing would
  execute and the state would not be a value the kernel can enumerate.
- **Consequence:** `stateTy` returns a type code, so the normal form is a term
  of `Term` and needs no separate structure.

## D-007 Trace equivalence is the definition of equality

- **Status:** accepted
- **Decision:** `m ≈ n` means `∀ xs, m.run xs = n.run xs`. Bisimulation is
  available as a proof technique through `bisim_iff_traceEq`.
- **Why:** A universally quantified statement over input lists is directly
  testable. "A bisimulation exists" is existential, which random testing handles
  badly.
- **Limit:** `≈` cannot express laws that shift timing. See D-018.

## D-008 Workflow: state, test, prove

- **Status:** accepted
- **Decision:** Write each law as a theorem, test it, and prove it only if it
  survives. `sorry` is acceptable while visible. `laws.md` tracks status.
- **Why:** Testing is cheap and proof is expensive. Most wrong laws fail on tiny
  machines.

## D-009 Keep terms factored; normalize on demand

- **Status:** accepted
- **Decision:** `normalize` is used for proofs and export. Optimizer passes work
  on factored terms by default.
- **Why:** The normal form's state type is the product of every component's
  state type. Flattening eagerly reintroduces state explosion.

## D-010 Optimizer passes carry proofs

- **Status:** accepted
- **Decision:** A pass is a `Pass` structure: a function on terms plus a proof
  that it preserves `≈`. One pass per file.
- **Why:** Nothing joins the pipeline without a soundness proof or a visible
  `sorry`.
- **Rejected:** an untrusted optimizer that returns a bisimulation certificate
  for a trusted checker. It costs a second trusted interface, and `decEq`
  already gives the same thing: a rewrite kept only when `decEq` confirms it is
  a `Pass`, sound by `decEq_correct`. That is how external optimizers
  (`tooling.md`: egg, ABC) would join.

## D-011 Nondeterminism stays out of the kernel

- **Status:** accepted
- **Decision:** `Term` is deterministic. Nondeterminism, if needed, is a sibling
  library with its own term type and a `determinize` function into the core.
- **Why:** It is not derivable from the four constructors, and adding it would
  complicate every law.

## D-012 One Lake package, several libraries

- **Status:** accepted; both libraries exist
- **Decision:** Follow `project-factorization.md`: libraries `Mealy` (core) and
  `MealyTest` (Plausible). `MealyExport` joins when a netlist exporter is
  written (D-013); the trace exporter is `Mealy/Export.lean` in the core.
  Imports point one way:
  `Ty → Fn → Term → Semantics → Equiv → Laws → Normalize → Opt`, with the
  record's modules (`Machine → MachineLaws → Timing`) imported by `Semantics`
  and `Laws`. The namespace is `Mealy`.
- **Why:** Lean rejects import cycles, so file boundaries enforce the layering.
  Keeping Plausible out of the core keeps the core dependency-free.
- **Caveat:** Lake declares dependencies per package, so "the core does not
  import Plausible" is a convention unless the libraries become separate
  packages.

## D-013 External tools: one dropped, the rest deferred

- **Status:** accepted
- **Decision:** TLC is dropped. Alloy, ABC, egg, reactive synthesis, and
  automata learning are deferred until a specific need appears. Netlist
  exporters (AIGER, Alloy) are not written until then. A trace exporter exists:
  `Ty.toJson` and `Term.traceJson` in `Mealy/Export.lean` print a run as JSON,
  so that `run` can serve as a reference for implementations in other languages.
  Its encoding is provisional, because the record format of the generalized-MVC
  replay-trace is not fixed yet.
- **Why:** See `tooling.md` for roles, dominance, and triggers.

## D-014 Sums, not bits

> [!@bukzor] 2026-12-02, sensatim: replace `bit` with `sum`. The goal is general
> facility in reasoning; compile-to-hardware is its extreme case and the system
> must not overfit to it.

- **Status:** accepted
- **Decision:** The type codes are `unit`, `sum`, `prod`. `Fn` is products,
  sums, and distribution (`inl`, `inr`, `case`, `distr`), with no primitive
  operations. `bit` is `sum unit unit`; constants and `nand` are derived.
  `Ty.card` and `Fn.size` replace `Ty.bits` and the gate count.
- **Why:** `bit` and `nand` commit the kernel to circuits, while `Term`, `≈`,
  the laws, `normalize`, and `Pass` never use them. Sums are what software
  targets want (an enumeration, a `case` that compiles to a branch), and a
  backend can still lay a `sum` out in bits. `ofFun` becomes three short
  structural recursions.
- **Settles:** state counts that are not powers of two. A `k`-state type is a
  `k`-fold `sum` of `unit`.
- **Rejected:** keeping `bit` and making the primitive operations a parameter of
  `Fn`. It threads a parameter through every signature to buy what sums give
  without one.
- **Evidence:** the kernel builds on Lean 4.36.0 with `eval_ofFun` and every law
  in `laws.md` sections A to F proved.
- **Revisit if:** arithmetic on wide words makes table-shaped terms too large;
  primitive operations would then earn their parameter.

## D-015 The cost model is a parameter

> [!@bukzor] 2026-12-04: "That seems like an obviously good idea."

- **Status:** accepted
- **Decision:** `Term.cost` takes a `CostModel`: a cost for each `Fn` and for
  each register type. `CostModel.size` (`Fn.size`, `Ty.card`) is the default and
  commits to no target.
- **Why:** What "cheaper" means belongs to a target (gates and bits, table size,
  branch count). Fixing one measure in the kernel would overfit it to that
  target, against the ruling recorded on D-014.

## D-016 `dropDeadReg` checks each register with `decEq`

> [!DRAFT] agent-authored 2026-12-02, vetoable.

- **Status:** accepted
- **Decision:** `dropDeadReg` rewrites bottom-up. At each `loopD s i body` it
  builds `dropReg s i body` (the body fed the constant `i` in place of the
  register, its next-state output dropped) and keeps it only where `decEq`
  confirms it equals the loop. `dropDead_equiv` lifts each check through the
  congruence lemmas and `decEq_sound`.
- **Why:** One refused rewrite leaves the others in place, which `Pass.checked`
  around the whole term would not. The proof is a structural induction, with no
  reasoning about which registers are dead.
- **Removes:** any register whose replacement by its initial value leaves every
  output unchanged. That covers dead registers and also registers that hold `i`
  whenever they are read.
- **Does not catch:**
  - A dead part of a register, such as one component of a `prod`.
  - Dead logic. The body's next-state computation stays.
  - Cost. Under `CostModel.size` the rewrite adds the size of `Fn.const s i`
    plus 3 and saves `Ty.card s`, so it makes small registers dearer. The pass
    does not consult a cost model.
- **Cost of the check:** each `loopD` costs one `decEq`, which explores pairs of
  states of the loop and of the candidate.

## D-017 `minimize` is `Pass.checked` around the minimal machine

> [!DRAFT] agent-authored 2026-12-02, vetoable.

- **Status:** accepted
- **Decision:** `Term.minimal m` finds the states reachable from `m.init`,
  refines them by partition refinement into the coarsest partition the step
  function respects, and builds one `mealy` whose state code is `Ty.enum k`, a
  `k`-fold `sum` of `unit` for `k` classes. `minimize` is
  `Pass.checked Term.minimal`.
- **Why:** The rewrite replaces the whole machine with one normal form, so there
  is one rewritten node and a check per node would buy nothing. Soundness is
  `decEq_correct`; because `decEq` is complete, a correct `minimal` is never
  refused.
- **Does not catch:**
  - Cost. The result's step function is an `Fn.ofFun` table over input and
    class, so a machine whose factored terms are smaller than that table gets
    dearer. The pass does not consult a cost model, and it is never a default
    step (D-009).
  - Function size. The result aims at fewest states, not smallest `Fn.size`.
  - A wrong `minimal`. Nothing proves it minimal or equivalent; if `decEq`
    refuses it, the pass returns `m` unchanged, without notice.
- **Cost of running it:** `minimal` enumerates every state reached and every
  input in each refinement round; the check explores pairs of states of `m` and
  of the result.

## D-018 Timing-tolerant equivalence is `Machine.Delayed`

> [!DRAFT] agent-authored 2026-12-02, vetoable.

- **Status:** accepted
- **Decision:** `Machine.Delayed k M N` (`Mealy/Timing.lean`), on records:
  `∀ xs, (N.run xs).drop k = (M.run xs).take (xs.length - k)`. `N` emits from
  tick `k` on what `M` emits from tick 0, and its first `k` outputs are
  unconstrained.
- **Why:** It states the timing laws `≈` cannot (D-007): a machine followed by a
  register is it delayed by 1 (`Delayed.seq_delay`). Like `≈`, it quantifies
  over finite input lists, so it is testable. `Delayed 0` is `≈`, delays add,
  and `≈` on either side is absorbed.
- **Unconstrained prefix:** the coarser choice. `seq_delay` holds for every
  initial value of the register, and delays compose without tracking prefixes. A
  law that needs a fixed prefix can add it as a conjunct.
- **Congruence, partial:** it holds for `seq` with the second machine delayed,
  for `seq` into `arr` with the first delayed, and for `par` with both sides
  delayed alike. It fails for `seq` into a stateful machine with the first
  delayed, and for `loopD` with the body delayed, each by a proved
  counterexample (`laws.md` section I). A rewrite under `loopD`, or before a
  stateful machine, therefore needs `≈`.
- **Answers:** O-001 in part.

---

## D-019 `Tea/` is written anew

> [!DRAFT] agent-authored 2026-12-08 by the kernel session, vetoable. It answers
> what was O-008.

The `Tea` library of 2026-12-04 formalized a ports machine and a loop with tags
and replies. The design the Python settled on has neither: a program is a tea
machine fed by the machines of the subscriptions it holds
(`/docs/dev/formalization.md`, BASIS). None of `Tea/LoopLaws.lean` states a law
of that design, and its traces no longer exist, so the old library is removed
whole and the new one is written from the account. What it cost is no reason to
keep it (`principles.md`, "Nothing kept without a use"). It stays in git: its
last commit is the parent of the one that removes it.

Consequences:

- `lake test` runs the law tests alone until the new library replays the traces
  under `/spec/*/traces/` (`../tea-port.md`, stage 3).
- The new library keeps the name `Tea`.

## D-020 A cited proof of a kind `Tea/` lacks is built in `Checks`

- **Status:** accepted
- **Decision:** A third library, `Checks`, in the default build. It holds a
  proof that a note cites and that is about a kind `/python/tea/` does not have,
  so that working rule 13 keeps it out of `Tea/`. Its first file is
  `Checks/ViewInputs.lean`: the click law on a view that names its inputs
  (`click_first`), which `tea-view-inputs.md` and the account's VIEW_MAP cite.
- **Why:** `principles.md`, "A proof that is cited is built". The Python places
  a part's view and leaves the renaming to the arena, so it has no view that is
  a functor in its inputs; in `Tea/` the law of the same fact is `row_update_at`
  and `row_update_other`, on the Python's own kinds.

## D-021 The traces are replayed by a fourth library and a test driver that runs

- **Status:** accepted
- **Decision:** `TeaTrace` holds the wire, the records, replay and the programs
  under `/spec/`, and alone may import `Lean.Data.Json`. The test driver is an
  executable, `mealy_test` (`MealyTestMain.lean`): building it checks the laws
  of `MealyTest.lean`, and running it replays every file under
  `/spec/*/traces/`. `lake test -- DIR` replays the traces under `DIR`.
- **Why:** rule 5 keeps the core free of what it does not need. Lake does not
  track the traces, so a replay at elaboration reran only when Lean code
  changed; a driver that runs replays a trace changed alone. `DIR` is for a
  commit's export while the working tree's `/spec/` is being changed.
- **Not done:** nothing of the replay is proved, and TRACE_IS_RUN is not stated.
  The generated traces are not in `lake test`: they are not in the repository.

## Open questions

These are not decided. Each needs an entry above once it is.

- **O-001 Delay-shifted equivalence.** D-018 (`[!DRAFT]`) defines the relation
  on records. Still open:
  - The Moore/Mealy conversion laws. `Term.registered_delayed` is the only
    term-level form so far.
  - Testing it: `MealyTest.lean` has no `Delayed` check.
  - Composing machines delayed by different amounts, under `par` or before a
    stateful machine, by padding the faster side with registers.
  - Whether a delayed body has any loop-level statement, such as a loop with a
    retimed register.
- **O-003 The Lean module system.** Opting in with `module` gives enforced
  private/public boundaries. Check whether the pinned toolchain still labels it
  experimental.
- **O-004 A `vec n a` type code.** Sugar for nested `prod`, or a real
  constructor?
- **O-006 Generators and shrinking for `Term`.** Type-indexed generation and a
  shrinker that returns small machines are both undesigned.
- **O-007 Enforcing the dependency-free core.** Convention, or separate
  packages? (See the caveat on D-012.)
