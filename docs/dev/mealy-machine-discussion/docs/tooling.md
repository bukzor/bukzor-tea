# Tooling

The external tools considered for this project, the role each would play, and
which dominate which. Only the first row is in use (decisions.md, D-001 and
D-013).

Two cautions apply to this whole file.

- **The fit and dominance judgments are reasoning from how each tool works.**
  Nothing was benchmarked on this kernel.
- **Tool facts go stale.** Each factual claim in the check log at the end
  carries the date it was checked. Recheck before relying on one.

## Summary

| Tool               | Activity it would serve                                        | Fit for the combinator kernel              | Status here |
| ------------------ | -------------------------------------------------------------- | ------------------------------------------ | ----------- |
| Lean 4 + Plausible | Semantics, laws, verified optimizer; random testing of laws    | Good                                       | **Adopted** |
| ABC (AIGER format) | Gate-level optimization; sequential equivalence checking       | Good, after lowering to gates              | Deferred    |
| egg / egglog       | Equality saturation: search over rewrite laws                  | Good, at the combinator level              | Deferred    |
| Alloy 6            | Exhaustive search for counterexamples over all small machines  | Poor for terms; good for flat machines     | Deferred    |
| ltlsynt / Strix    | Reactive synthesis: a Mealy machine from a temporal-logic spec | Feeds the kernel; does not host it         | Deferred    |
| AALpy / LearnLib   | Automata learning: a Mealy machine from a black box            | Checks artifacts; does not host the kernel | Deferred    |
| TLC (TLA+)         | Model checking one concrete machine                            | Poor to fair                               | **Dropped** |

## Per tool

### Lean 4 and Plausible (adopted)

- The term language is an ordinary inductive type. Laws are proved once for all
  types, and the optimizer runs as compiled code.
- Plausible works on theorem statements, so a law can be attacked before it is
  proved. It can derive generators for inductive types.
- Weak spots: no native coinductive data, which is why the semantics avoids
  streams (D-006); no model checker, so counterexample search beyond random
  testing and liveness arguments are manual; random testing handles existential
  statements badly (D-007).

### ABC with AIGER

- Its input is the kernel after lowering: AND gates, inverters, and latches.
- It covers synthesis and verification of synchronous sequential logic,
  including combinational and sequential equivalence checking.
- Use: optimize a normalized machine at gate level, then check the result
  against the original. It also searches for retimings and state encodings; the
  kernel can state each result (`retime`, `loop_reencode`) but has no search.
- Needs: the `toAiger` exporter.

### egg and egglog

- Equality saturation applies all rewrite laws at once and extracts the cheapest
  result, so no rewrite order has to be chosen.
- Use: a standalone optimizer whose rules are laws proved in Lean. The search is
  untrusted; the result should be checked (by `decEq` or a replayed proof).
- Do not plan on the Lean integration: the lean-egg tactic is deprecated and its
  authors recommend Lean's `grind`.

### Alloy 6

- It has no higher-order functions, so the combinators cannot be terms. A
  machine is modeled as signatures for states, inputs, and outputs with
  transition and output relations.
- Distinctive strength: quantifying over machines. "Does this transformation
  preserve behavior for every machine with up to N states?" is one command, and
  a failure comes back as a concrete machine and trace.
- Mutable state and linear temporal logic are native. Analysis is bounded by
  default; complete model checking is available and depends on an installed
  nuXmv or NuSMV.

### ltlsynt and Strix

- Reactive synthesis: given an LTL specification over inputs and outputs,
  produce a Mealy machine that satisfies it, or report that none exists.
- Both can emit a Mealy machine or an AIGER circuit.
- Use: a source of machines that were not written by hand, each correct by
  construction against its spec.

### AALpy and LearnLib

- Active automata learning: infer a Mealy machine from a black box by querying
  it, with conformance testing as the equivalence check.
- Use: test a compiled artifact against its source machine, or model a system
  with no source.

### TLC and the TLA+ tools (dropped)

- A flat machine maps cleanly to `Init` and `Next`, with the input chosen
  nondeterministically at each step.
- TLC checks one concrete instance with all parameters fixed. It cannot validate
  a law.
- TLA+ ignores stuttering steps, while the kernel's semantics counts steps.
  Timing-sensitive checks need an explicit tick or history variable.
- Apalache (symbolic, SMT-based) and TLAPS (proofs) exist alongside TLC.
- Reason for dropping: see dominance, below.

## Dominance

- **ABC over TLC**, for concrete, bit-level, synchronous machines. ABC has
  clocked semantics with no stuttering workaround, symbolic search in place of
  state enumeration, and equivalence checking built in. TLC keeps a niche only
  for asynchronous protocols around the machines.
- **A hardware model checker over Alloy, for one fixed machine.** Alloy's
  complete model checking delegates to nuXmv. Alloy's value is solely the search
  over all small machines, which nothing else here does.
- **Lean is not dominated and does not dominate.** It can state and prove
  anything the others establish, and only it gives results for all machines. The
  push-button tools win on cost per answer.
- **ABC and egg are complementary.** ABC is stronger at gate level. egg works
  above that, where combinator structure is still visible.
- **Alloy and property-based testing overlap, with neither winning.** Alloy is
  exhaustive within a small bound and returns minimal counterexamples. Random
  testing reaches larger machines.
- **Synthesis and learning are orthogonal to everything else.** They create
  machines; the rest analyze or transform them.

## Adoption order, with triggers

This ranking is a judgment about return on effort for this project.

| Rank        | Tool               | Adopt when                                                                                                       |
| ----------- | ------------------ | ---------------------------------------------------------------------------------------------------------------- |
| 1           | Lean 4 + Plausible | Now                                                                                                              |
| 2           | ABC                | The optimizer produces machines worth comparing against a mature baseline, or equivalence checks outgrow `decEq` |
| 3           | egg / egglog       | Hand-ordered passes miss improvements that a different rewrite order would find                                  |
| 4           | Alloy 6            | A law passes random testing and still resists proof, and a small exhaustive search might refute it               |
| 5           | ltlsynt / Strix    | Machines are wanted from specifications                                                                          |
| 6           | AALpy / LearnLib   | Compiled artifacts or black-box systems need checking                                                            |
| not planned | TLC                | Only if asynchronous protocols around the machines need modeling                                                 |

Ranks 2 and later each need an exporter (`MealyExport/`), which is why none is
adopted before there is a working normal form to export.

## Pipeline position, if all were adopted

1. Lean: kernel, semantics, proved laws.
2. Property tests and Alloy: break candidate laws before proving them.
3. egg: search for the best rewrite at the combinator level.
4. ABC: gate-level optimization and an equivalence check against the original.
5. Optional: ltlsynt or Strix to generate machines; AALpy to check artifacts.

## Check log

Claims verified by web search on 2026-12-02.

| Claim                                                                                                                            | Source                                                                                                         |
| -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| Lean 4 core supports coinductive predicates; coinductive data is not native and needs a library encoding                         | https://leanprover-community.github.io/archive/stream/113488-general/topic/Coinduction.20in.20mathlib4.3F.html |
| Plausible is a property-testing framework for Lean 4 integrated with tactics, and can derive `Arbitrary`                         | https://reservoir.lean-lang.org/@leanprover-community/plausible                                                |
| The Lean module system makes declarations private by default with `public` to export; labeled experimental in the 4.23 reference | https://lean-lang.org/doc/reference/latest/The-Module-System/Visibility                                        |
| A Lake package may contain several libraries and executables                                                                     | https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/                                  |
| Alloy 6 adds `var` for mutable signatures and fields, temporal logic, and complete model checking                                | https://alloytools.org/alloy6.html                                                                             |
| TLC is explicit-state; Apalache is symbolic and SMT-based; TLAPS is a proof system                                               | https://arxiv.org/pdf/2211.07216                                                                               |
| ABC targets synthesis and verification of synchronous sequential circuits on AND-inverter graphs                                 | https://people.eecs.berkeley.edu/~alanmi/abc/abc.htm                                                           |
| ltlsynt synthesizes controllers from LTL, represented as Mealy machines                                                          | https://spot.lre.epita.fr/ltlsynt.html                                                                         |
| Strix outputs a Mealy machine or an AIGER circuit                                                                                | https://strix.model.in.tum.de/                                                                                 |
| The lean-egg tactic is deprecated in favor of `grind`                                                                            | https://github.com/marcusrossel/lean-egg                                                                       |
| AALpy learns DFAs, Moore machines, and Mealy machines                                                                            | https://pypi.org/project/aalpy/1.1.0/                                                                          |

Not verified by search, stated from general knowledge: the `bv_decide` and
`decide` tactics in Lean; nuXmv as a standalone tool; the `testDriver` key in
`lakefile.toml`.
