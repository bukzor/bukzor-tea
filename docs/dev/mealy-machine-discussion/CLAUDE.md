## What this is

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
- Every decision in `docs/decisions.md` is therefore **accepted but
  unvalidated**.
- Do not describe any theorem as "proved" unless it compiles without `sorry` and
  you ran the build. Status words are precise here: _stated_ (in the file,
  `sorry`), _tested_ (property test passes), _proved_ (compiles, no `sorry`).

## Where things live

| File                       | Role                                                                                                                                                                                                                  |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `MealyBasis.lean`          | Single-file skeleton: types, combinational language, machine syntax, semantics, laws (stated, mostly `sorry`), normal form, certificate types, backend stubs, one example. **To be split** per the factorization doc. |
| `project-factorization.md` | Target package/module layout, dependency rules, extension points, guardrails. Treat as the plan; deviate only with a recorded reason.                                                                                 |
| `docs/decisions.md`        | One entry per design decision: context, choice, rejected alternatives, when to revisit. **Read before changing a design choice.**                                                                                     |
| `docs/background.md`       | The theory as reference: Mealy/Moore, equivalence, limits, reductions, the algebra, compilation concerns.                                                                                                             |
| `docs/laws.md`             | Catalog of algebraic laws with status (stated / tested / proved), Lean names, and rewrite orientation.                                                                                                                |
| `docs/tooling.md`          | Tool landscape (Lean, SMT, ABC, CIRCT, TLA+, Alloy, ...) and the dominance ranking, with claims still to verify.                                                                                                      |

Rule of thumb: _what and why_ → `decisions.md`; _what is true_ →
`background.md`; _what we can rewrite with_ → `laws.md`; _what to run_ →
`tooling.md`.

## Design decisions, one line each (details and rejected alternatives: `docs/decisions.md`)

- **D1** Four-element basis: finite types, total combinational `Comb`, one
  stateful primitive `fb` (feedback through a delay, so loops are guarded by
  construction), and wiring (`seq`, `par`). `delay` and `mealy` are derived.
  Every new constructor multiplies every proof.
- **D2** Types are codes (`Ty`), not Lean types; `Ty` stays closed.
- **D3** `Comb` is deep syntax; planned: parametric over a signature `Sig` of
  primitive operations.
- **D4** The core is finite-state only; anything unbounded lives in `MealyExt/`.
- **D5** Two semantics: operational `State/init/step/run`, and behavioural `≋`
  (agree on `run` for all finite inputs). `fb` congruence goes through
  bisimulation.
- **D6** Narrow waist `Flat`. Flatten lazily; structural rewriting stays on
  unflattened terms.
- **D7** Untrusted optimizer, trusted certificate checker (`Opt m` = machine +
  `Bisim`).
- **D8** Lean 4 is the host; other tools are oracles or backends.
- **D9** State a law, property-test it, then prove it.
- **D10** SMT and ABC-style symbolic checking over Alloy and explicit-state TLC.
- **D11** One Lake package, several libraries, plus an import linter.
- **D12** The core has no dependencies (no Mathlib, no `plausible`).
- **D13** Backends consume `Flat` and `Comb`; pure emitters are separate from IO
  runners.
- **D14** Compare machines by behaviour, never by structure.
- **D15** No speculative scaffolding: add a layer when its first real file
  arrives.
- **D16** Public names are readable (`Machine`, not `M`); avoid notation that
  clashes with Mathlib.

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

- **Dependency direction is one-way** (diagram in `project-factorization.md`).
  Lower layers never import higher ones; sibling libraries never import each
  other. Lean forbids import _cycles_ but not upward imports, so this needs a
  lint script (not yet written).
- **The core has no dependencies.** Property testing lives only in `MealyTests`.
- **Laws workflow:** state the theorem with `sorry` → property test → prove. Tag
  proved laws `@[simp]` (or a custom simp set) so they become the structural
  optimizer's rewrite rules. Record each law's status in `docs/laws.md` in the
  same change.
- **Compare machines by behaviour** (`run` on inputs), never by structural
  equality, in tests and specs.
- Don't create empty directories or stub libraries for the future.

## Known issues in the current skeleton

Fix these before building on it:

1. **`Fintype` is a Mathlib class** (to my knowledge), but the core is meant to
   be dependency-free. `Ty.fintype` and `Ty.decEq` need a small in-core
   replacement (e.g. an `Enum` class with `all : List α` and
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
- **Keep the docs honest.**
  - `docs/decisions.md` is append-only: to change a decision, add a new entry
    that supersedes the old one and say what was rejected and why. Don't
    silently edit history.
  - Update `docs/laws.md` in the same change that adds, tests, proves or renames
    a law.
  - Claims in `docs/tooling.md` and citations in `docs/background.md` came from
    the design discussion and from memory. Treat them as unverified until
    checked, and mark them verified when they are.
  - If code and docs disagree, fix whichever is wrong in the same change; don't
    leave both.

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
- **Signature (`Sig`):** a set of primitive combinational operations with their
  evaluation, planned as a parameter of `Comb`.
- **Oracle:** an external tool used to check or refute claims (SMT solver, ABC,
  TLC); never trusted without a certificate or a re-check.
