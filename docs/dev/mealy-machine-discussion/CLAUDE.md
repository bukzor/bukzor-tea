## What this project is

An experiment in building **Mealy machines from a very small typed algebra**, in
Lean 4, so that:

1. machines can be composed and reasoned about equationally,
2. optimization can later be automated with a correctness story (proof or
   checkable certificate),
3. the same definitions can be compiled to efficient real code (C first;
   hardware later).

The goal is a _foundation to build experiments on_, not a finished library.
Prefer small, well-understood pieces over breadth.

## Current status (update this section as things change)

- **Nothing has been compiled yet.** `MealyBasis.lean` is a design skeleton
  written without a Lean toolchain. Expect elaboration errors. `sorry` = proof
  obligation, `TODO` = missing design or code.
- No Lake project exists yet (no `lakefile.toml`, no `lean-toolchain`).
- Do not describe any theorem as "proved" unless it compiles without `sorry` and
  you ran the build.

## Files

| File                       | Role                                                                                                                                                                                                                  |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `MealyBasis.lean`          | Single-file skeleton: types, combinational language, machine syntax, semantics, laws (stated, mostly `sorry`), normal form, certificate types, backend stubs, one example. **To be split** per the factorization doc. |
| `project-factorization.md` | Target package/module layout, dependency rules, extension points, guardrails. Treat as the plan; deviate only with a recorded reason.                                                                                 |

## Core design decisions (and why)

1. **Four-element basis.** Finite types (unit/sum/product), total combinational
   functions (`Comb`), one stateful primitive `fb`, and wiring (`seq`, `par`).
   `fb` is feedback _through a delay_, so combinational loops are impossible by
   construction and no causality side condition is needed. `delay` and `mealy`
   are derived. Don't add primitives without a strong reason; every constructor
   multiplies every proof.
2. **Types are codes (`Ty`), not Lean types**, so they can be enumerated,
   randomly generated, and emitted to C/hardware. `Ty` stays _closed_: a new
   constructor breaks every `match`. Extend with derived codes (`bits n`)
   instead.
3. **`Comb` is deep syntax** (not shallow Lean functions) because
   BDD/SMT/codegen backends must read it. Planned: make `Comb` parametric over a
   signature `Sig` of primitive operations so new ops (arithmetic, gates) can be
   added without editing core or re-proving laws.
4. **Two semantics.** Operational (`State`/`init`/`step`/`run`) is what we
   execute and compile. Behavioural equivalence `≋` is "agree on `run` for all
   finite input lists". Congruence for `fb` needs a **bisimulation** (`Bisim`);
   trace equivalence from the initial state alone is awkward there.
5. **Narrow waist: `Flat`** (one transition function + one state). Everything
   above produces it; everything below consumes it. `flatten_correct` is the
   main theorem. Full flattening is where state explosion happens, so keep
   structural rewriting on unflattened terms and flatten lazily or symbolically.
6. **Untrusted optimizer, trusted checker.** Optimizers return `Opt m` = (new
   machine, `Bisim` certificate). Only the certificate checker is trusted.
   Prefer this to verifying optimizers up front.
7. **Lean is the host; other tools are demoted to oracles/backends.** Rationale
   and ranking, in short:
   - Lean 4 + property testing: primary (proofs, executable, one source of
     truth).
   - Alloy: dominated for this pipeline by Lean property tests + SMT; fine for
     early whiteboard exploration only.
   - TLC (explicit-state): dominated by symbolic checkers (ABC/PDR, Apalache)
     for finite synchronous machines. TLA+ as a _language_ remains useful for
     temporal specs and cross-level refinement.
   - Yosys/ABC and CIRCT: the right industrial backends later (equivalence
     checking; Verilog emission and simulation).
   - Active automata learning (AALpy/LearnLib) and benchmarks against
     re2c/Ragel: orthogonal activities, worth doing once the core works.

## Trust model

- Everything under `Mealy/` (Core, Laws, Norm, Cert) is **trusted**:
  kernel-checked, no `sorry`, no extra `axiom`, no `native_decide`. (Currently
  violated by the skeleton on purpose. Don't let it stay that way.)
- `MealyOpt/`, `MealyBackend/`, `MealyExt/` are **untrusted producers**;
  correctness comes from certificates, not from trusting their code.
- Anything unbounded (counters, stacks, nondeterminism) lives in `MealyExt/`,
  treated as an opaque boundary by the optimizer, so the finite core keeps its
  decidability.

## Conventions

- **Dependency direction is one-way** (see the diagram in
  `project-factorization.md`). Lower layers never import higher ones; sibling
  libraries never import each other. Lean forbids import _cycles_ but not upward
  imports, so this needs a lint script (not yet written).
- **The core has no dependencies.** No Mathlib, no `plausible`. Property testing
  lives only in `MealyTests`.
- **Laws workflow:** state the theorem with `sorry` → run a property test on it
  → only then prove it. Tag proved laws `@[simp]` (or a custom simp set) so they
  become the structural optimizer's rewrite rules.
- **Compare machines by behaviour** (`run` on inputs), never by structural
  equality, in tests and specs.
- Public names should be readable (`Machine`, not `M`); use local `notation` for
  brevity in proofs.
- Don't create empty directories or stub libraries for the future. Add a layer
  when its first real file arrives.

## Known issues in the current skeleton

Fix these before building on it:

1. **`Fintype` is a Mathlib class** (to my knowledge), but the core is meant to
   be dependency-free. `Ty.fintype` and `Ty.decEq` therefore need a small
   in-core replacement (e.g. an `Enum` class with `all : List α` and
   `complete : ∀ x, x ∈ all`), defined by recursion on `Ty`.
2. `M.step` pattern-matches on `m.State`, which relies on that dependent type
   reducing; it may need `show`/`cast` adjustments.
3. `M.flatten` is `sorry` in three of four cases; it needs a wiring library
   (`assoc`, `reassoc`, shuffles) in `Comb`/`Wiring`.
4. `⋙` is also Mathlib's functor-composition notation. Harmless in the core, but
   will clash in any future Mathlib bridge. Consider renaming.
5. `Optimizer` quantifies over `{a b : Ty}` and may need universe or elaboration
   tweaks.
6. Lake and `plausible` setup details are unverified. Check the current docs
   rather than recalling syntax.

## Roadmap (do in order; see also the end of `MealyBasis.lean`)

1. Create the Lake project; replace `Fintype` with an in-core class; get
   sections 1 to 6 and the `detect11` example compiling and `#eval`-ing.
2. Write generators; property-test every law; fix false statements.
3. Prove laws via `runFrom` lemmas (induction on the input list, generalising
   the state).
4. Prove `Bisim.sound`; derive the congruences (especially `fb_congr`) through
   it.
5. Wiring library, `flatten`, `flatten_correct`.
6. Decidable bisimulation checker for finite machines; an untrusted minimiser.
7. First codegen (C) and a benchmark against a table-driven variant.
8. Only then: SMT/ABC/TLA+/CIRCT backends, e-graph structural optimizer.

## Working agreements for Claude

- **Verify before claiming.** If a Lean toolchain is available (`lake`, `lean`),
  build and run tests before reporting a result. If not, say plainly that the
  code is unchecked.
- **Prefer small, reviewable changes:** one law or one module per change,
  statement and test before proof.
- **Don't widen scope** beyond the roadmap step in progress. Don't add Mathlib,
  new primitives, or new top-level libraries without asking.
- **Never weaken a theorem statement to make a proof go through** without
  flagging it. Never add `axiom`s or `native_decide` in trusted code.
- **If Lean/Lake syntax or a library API is uncertain, check the docs or the
  compiler** instead of recalling from memory.
- **Record decisions.** When a design choice here is changed, update this file
  and add a short note on what was rejected and why.

## Glossary

- **Mealy machine:** finite-state machine whose output depends on current state
  _and_ input.
- **Moore machine:** output depends on state only. Derivable here (`M.moore`).
- **`fb`:** the only stateful primitive: a body whose second wire is state, fed
  back one step late from an initial value.
- **`Flat`:** normal form: one combinational transition function plus one state
  type and initial value.
- **`BehEq` (`≋`):** same output on every finite input list.
- **Bisimulation / certificate:** a relation between states of two machines
  proving they behave identically; checked, not trusted.
- **Narrow waist:** the single stable intermediate form (`Flat`/`Comb`) that all
  producers emit and all consumers read.
