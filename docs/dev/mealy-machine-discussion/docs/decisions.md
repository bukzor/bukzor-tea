# Design decisions

One entry per decision. **Append-only:** to change a decision, add a new entry
that supersedes the old one (set the old one's status to `Superseded by Dn`) and
record what was rejected and why.

Status values: `Accepted` (chosen, not yet validated by a compiling build),
`Validated` (survived a real build and use), `Superseded by Dn`, `Open`.

As of 2026-12-02 nothing has been compiled, so every entry is `Accepted`, not
`Validated`.

Entry format: **Context** (why it came up) · **Decision** · **Rejected** ·
**Consequences** · **Revisit when**.

---

## D1 — Four-element basis; feedback only through a delay

- **Status:** Accepted
- **Context:** We want a handful of primitives from which Mealy/Moore machines,
  products, cascades, counters and extended variants can be built, while keeping
  equational reasoning easy enough for automatic optimization.
- **Decision:** Finite types (unit/sum/product); total combinational functions
  (`Comb`); one stateful primitive `fb s c body`; wiring `seq` and `par`. `fb`
  feeds the state wire back with one step of delay starting from `c`. `delay`
  and `mealy` are derived (`delay c = fb c (lift swap)`,
  `mealy f s₀ = fb s₀ (lift f)`).
- **Rejected:** Separate `delay` + `loop` with a causality side condition (every
  proof would carry a guardedness obligation); a general Mealy-step primitive
  with abstract state (hides structure the optimizer needs); a Turing-complete
  host language (loses decidability).
- **Consequences:** Combinational loops cannot be written. Hierarchical machines
  are free (`fb` over a stateful body). Every added constructor multiplies every
  proof, so additions need a strong reason.
- **Revisit when:** a needed behaviour cannot be expressed (e.g. multi-rate
  clocks), or the `fb` body convention (state on the second wire) makes wiring
  too painful in practice.

## D2 — Types are codes; `Ty` is closed

- **Status:** Accepted
- **Context:** We need to enumerate state spaces, generate random machines, and
  emit C/hardware.
- **Decision:** `Ty` is an inductive of codes (`unit`, `sum`, `prod`) with a
  `denote` function. `bool` and `bits n` are derived codes. No new `Ty`
  constructors.
- **Rejected:** Using Lean types directly (no enumeration or emission without
  instances everywhere); an open or extensible `Ty` (a new constructor breaks
  every `match`).
- **Consequences:** Finiteness and decidable equality are defined by recursion
  on `Ty`. Enums and bit-vectors are encoded, not native.
- **Revisit when:** encodings of enums or wide bit-vectors cause real code-size
  or proof-size problems.

## D3 — `Comb` is deep syntax, planned to be parametric over a signature

- **Status:** Accepted (the `Sig` parametrization is planned, not yet in the
  skeleton)
- **Context:** BDD, SMT and code generators must read combinational logic; users
  will want arithmetic and custom gates.
- **Decision:** `Comb` is an inductive of syntax with an `eval`. Plan:
  `Comb (Σ : Sig)` with an `op` constructor, so new primitive operations are a
  new `Sig`, not an edit to core.
- **Rejected:** Shallow embedding (Lean functions): easy proofs but opaque to
  backends. Hard-coding gate sets in `Comb`.
- **Consequences:** Laws must hold for any `Sig` whose `eval` is total. `M` and
  `Flat` take `Σ` as a parameter once introduced.
- **Revisit when:** the extra parameter makes proofs noticeably heavier than the
  extensibility is worth. Decide the timing before the first backend is written.

## D4 — The core is finite-state; unbounded features are fenced off

- **Status:** Accepted
- **Context:** Equivalence checking, minimization and BDDs all depend on
  finiteness. Real protocols sometimes need counters or nesting.
- **Decision:** The core admits only finite types. Counters, stacks and
  nondeterminism go in `MealyExt/` and are opaque boundaries to the optimizer.
- **Rejected:** Adding an unbounded counter to the core (equivalence becomes
  hard or undecidable, minimization fails); no extension story at all.
- **Consequences:** Extended machines get weaker guarantees, and the optimizer
  must not look inside them.
- **Revisit when:** a concrete workload needs unbounded state and can't be
  handled by bounded `bits n`.

## D5 — Two semantics; behavioural equivalence on finite prefixes; bisimulation for congruence

- **Status:** Accepted
- **Context:** We need something to execute and something to prove laws against.
- **Decision:** Operational semantics (`State`, `init`, `step`, `run`) is what
  we execute and compile. Behavioural equivalence `≋` means equal `run` on every
  finite input list; it needs no coinduction. Congruence for `fb` is proved
  through a bisimulation (`Bisim`), because trace equivalence from the initial
  state alone gives an induction that is too weak.
- **Rejected:** Causal stream functions `(ℕ → I) → (ℕ → O)` as the primary
  semantics (extensional via `funext`, but the skeleton chose prefix functions
  to avoid coinduction); defining equivalence structurally (too fine; many equal
  machines differ in shape).
- **Consequences:** Laws are proved by induction on the input list, generalizing
  over states. For deterministic machines, trace equivalence and bisimilarity
  coincide, so `Bisim.sound` suffices.
- **Revisit when:** stream-function semantics turn out to make the laws markedly
  easier, or nondeterminism is added (trace equivalence then stops being
  enough).

## D6 — Narrow waist `Flat`; flatten lazily

- **Status:** Accepted
- **Context:** Many activities (minimization, re-encoding, codegen, parallel
  execution) want one canonical object.
- **Decision:** Every machine has a normal form `Flat` = (state type, initial
  value, one combinational transition function). `flatten` plus
  `flatten_correct` is the main theorem. Structural rewriting happens on
  unflattened terms; flattening is done lazily or symbolically, because it is
  where state explosion occurs.
- **Rejected:** Always flatten first (explosion); never flatten (no canonical
  form to minimize or compile).
- **Consequences:** `Flat` and `Comb` are a stability boundary: everything above
  produces them, everything below consumes them. Changing them is expensive and
  needs a decision entry.
- **Revisit when:** a backend needs hierarchy preserved (then it consumes
  `Machine` directly, by exception).

## D7 — Untrusted optimizer, trusted certificate checker

- **Status:** Accepted
- **Context:** Verifying an optimizer up front is expensive; optimizers will
  change often.
- **Decision:** Optimizers return `Opt m` (a new machine plus a `Bisim`
  certificate). Only the checker and the certificate soundness theorem are
  trusted. Optimizers may be arbitrary code, including external tools.
- **Rejected:** Verified-by-construction optimizers as the default (high cost
  per optimization); trusting optimizer output (defeats the correctness story).
- **Consequences:** Certificates for finite machines should be decidable,
  checked by enumeration. Structural rewrites need their own certificate shape
  (a rule plus its law).
- **Revisit when:** certificate size or checking time becomes the bottleneck;
  then verify the hottest optimizations directly.

## D8 — Lean 4 is the host

- **Status:** Accepted
- **Context:** We want proofs, an executable, and one source of truth.
- **Decision:** Lean 4 holds the semantics, laws, certificate checker and
  codegen. Other tools are oracles or backends (see `tooling.md`).
- **Rejected:** Rocq (Coq) and Isabelle: roughly a tie on capability, with Rocq
  having more mature hardware-verification work. Chosen for Lean's tactic story
  on finite and bit-vector goals (`bv_decide`) and for programming ergonomics.
  TLA+ or Alloy as host: they can't be compilers.
- **Consequences:** Lean's lack of native codata pushes us toward prefix-based
  semantics (D5). Kernel `decide` is slow on large finite spaces, so use
  reflection and avoid `native_decide` in trusted code.
- **Revisit when:** a required library or verified toolchain exists only in
  Rocq.

## D9 — State, test, then prove; property testing only in the test library

- **Status:** Accepted
- **Context:** Most wrong laws die cheaply under random testing; proofs are
  expensive.
- **Decision:** Each law is first stated with `sorry`, then property-tested,
  then proved. Testing uses `plausible` and lives only in `MealyTests`.
- **Rejected:** Prove-first; testing in the core (adds a dependency).
- **Consequences:** Generators for typed, total, well-wired machines are real
  work and a prerequisite.
- **Revisit when:** generators for `fb` bodies prove too hard to make
  productive; then fall back to hand-written cases and SMT.

## D10 — SMT and symbolic model checking over Alloy and explicit-state TLC

- **Status:** Accepted
- **Context:** We compared Lean, Alloy 6, TLA+/TLC, Yosys/ABC, SMT solvers,
  CIRCT.
- **Decision:** Law refutation uses Lean property tests plus SMT. Scalable
  equivalence and safety checking uses ABC (and SymbiYosys). Alloy is for early
  exploration only. TLC is demoted; TLA+ as a language stays available for
  temporal specs and cross-level refinement. Rationale and ranking:
  `tooling.md`.
- **Rejected:** Alloy in the pipeline (dominated by in-language tests and SMT on
  this project's types); TLC as the equivalence oracle (explicit-state suffers
  the worst state explosion).
- **Consequences:** Backends to ABC/Yosys and CIRCT come after the core works.
- **Revisit when:** the project adds nondeterminism or multi-level refinement,
  where TLA+ regains an edge.

## D11 — One Lake package, several libraries, plus an import linter

- **Status:** Accepted
- **Context:** We want layering that prevents a monolith.
- **Decision:** A single package with libraries `Mealy` (trusted: Core, Laws,
  Norm, Cert), `MealyOpt`, `MealyBackend`, `MealyExt`, `MealyTests`, plus
  executables. Imports point upward only; siblings never import each other. A
  small script enforces this, because Lean forbids cycles but not upward
  imports.
- **Rejected:** Separate packages for every layer (heavy for one author); a flat
  directory (no enforcement).
- **Consequences:** Directory names are the trust boundary. Details:
  `project-factorization.md`.
- **Revisit when:** a part gains a heavy dependency that would slow the rest;
  split that part into its own package.

## D12 — The core has no dependencies

- **Status:** Accepted
- **Context:** Mathlib makes builds slow and enlarges the trusted surface.
- **Decision:** No Mathlib and no `plausible` in `Mealy/`. Replace `Fintype`
  with an in-core `Enum`-style class. A Mathlib bridge, if ever wanted, is a
  separate library (`MealyMathlib`).
- **Rejected:** Using Mathlib's `Fintype`, `DFA` and category theory directly.
- **Consequences:** We re-implement a little finite-type machinery.
- **Revisit when:** the in-core replacement becomes a significant maintenance
  cost.

## D13 — Backends consume `Flat` and `Comb`; emitters are pure, runners do IO

- **Status:** Accepted
- **Context:** Backends should be addable without touching each other or the
  optimizer.
- **Decision:** Each backend is `Flat → output` as a pure function (`Emit`),
  with any shelling-out in a separate `Run` module. Backends don't import the
  optimizer or each other.
- **Rejected:** Backends operating on the raw machine syntax by default; mixing
  emission and process control.
- **Consequences:** Emitters are unit-testable without external tools.
- **Revisit when:** a backend needs hierarchy (see D6).

## D14 — Compare machines by behaviour

- **Status:** Accepted
- **Decision:** Tests and specs compare `run` outputs on inputs, never
  structure. Structural equality falsifies laws that are semantically true.
- **Consequences:** Property tests need input-list generators, not just machine
  generators.

## D15 — No speculative scaffolding

- **Status:** Accepted
- **Decision:** Don't create empty directories or stub libraries. Start with
  Core, Laws and MealyTests; add a layer when its first real file arrives. Room
  for growth comes from naming and dependency rules.

## D16 — Public naming and notation

- **Status:** Accepted (rename not yet done)
- **Decision:** Public API uses readable names (`Machine`, not `M`). Use local
  `notation` inside proofs. Avoid `⋙`, which Mathlib uses for functor
  composition.
- **Revisit when:** a Mathlib bridge is built (then the clash matters in
  practice).

---

## Open questions

- **Q1.** Design of the in-core finite-type class (`Enum`: list-based vs.
  `Fin`-indexed) — affects every enumeration and the decidable bisimulation
  checker.
- **Q2.** When to introduce `Sig` (before or after the first backend).
  Introducing it late means touching every file.
- **Q3.** Which BDD/SAT engine to use for the combinational layer, and how its
  answers are certified (external engine plus a checked certificate, or a
  verified in-Lean implementation).
- **Q4.** Certificate format for decidable bisimulation (a `Finset` of state
  pairs vs. a function into a quotient) and how `Fintype`-free enumeration
  affects it.
- **Q5.** Whether `Optimizer` needs to be indexed by a signature or
  universe-polymorphic.
- **Q6.** Whether to add stream-function semantics alongside prefix-based `run`
  (D5) to simplify the algebraic laws.
