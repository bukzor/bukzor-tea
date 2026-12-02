# Project factorization

The two ideas that matter are **a one-way dependency order** (so nothing grows
into a tangle) and **a narrow waist** (one stable intermediate form that
everything above produces and everything below consumes). The directory tree
follows from them.

## Lean idioms you'll need

- **A module is a file.** `Mealy/Core/Ty.lean` is imported as `Mealy.Core.Ty`.
  Imports cannot be cyclic, so Lean enforces "no loops" for you.
- **Lean does not enforce "no upward imports."** A low-level file can still
  import a high-level one. As far as I know, Lake won't stop that either, so you
  add a small lint script (below).
- **One Lake package, several `lean_lib` targets.** Separate packages are only
  worth it for dependencies that would slow everything else (e.g. Mathlib).
- **Keep the core dependency-free.** No Mathlib, no `plausible`. It keeps builds
  fast and keeps the trusted part small.
- **Tag laws `@[simp]`** (or in a custom simp set you register yourself). Then
  Lean's `simp` becomes your first structural optimizer, and the laws you proved
  are the rewrite rules.

## Layout

```
mealy/
  lean-toolchain  lakefile.toml  lake-manifest.json
  Mealy.lean                     -- root: imports only, no code

  Mealy/                         -- TRUSTED: no `sorry`, no extra axioms (enforced in CI)
    Core/   Ty.lean  Comb.lean  Wiring.lean  Machine.lean  Semantics.lean  Equiv.lean  Derived.lean
    Laws/   Comb.lean  Seq.lean  Par.lean  Delay.lean  Fb.lean  Congruence.lean
    Norm/   Flat.lean  Flatten.lean  FlattenCorrect.lean      -- the narrow waist
    Cert/   Bisim.lean  Opt.lean  Check.lean

  MealyOpt/      Rewrite.lean  Minimize.lean  Encode.lean     -- UNTRUSTED producers of certificates
  MealyBackend/  C/Emit.lean  Verilog/Emit.lean  Tla/Emit.lean  Alloy/Emit.lean  Run/*.lean
  MealyExt/      Nondet.lean  Counters.lean                   -- beyond the finite core, fenced off
  MealyTests/    Gen.lean  Laws.lean  Smoke.lean              -- plausible lives here only
  App/           Cli.lean  Bench.lean                         -- executables, pipeline wiring
```

## Dependency order

```
Mealy (Core → Laws → Norm → Cert)         trusted, depends on nothing
   ↑            ↑           ↑
MealyOpt   MealyBackend   MealyExt        siblings; none imports another
   ↑            ↑           ↑
        MealyTests   App                  see everything
```

Rules that keep it from becoming a monolith:

1. **Arrows point up only.** `Mealy` never imports anything above it, and
   siblings never import each other. `MealyOpt` and `MealyBackend` meet only in
   `App`.
2. **Backends consume `Flat` and `Comb`**, not each other and not the optimizer.
   `Flat` is the narrow waist: everything produces it, everything consumes it.
   Adding a backend never touches existing code.
3. **Trusted vs. untrusted is a directory boundary.** Anything in `Mealy/` is
   kernel-checked. Anything in `MealyOpt/` or `MealyBackend/` can be arbitrary
   code, because the `Cert` types check its answers.
4. **Pure emitters and IO runners stay separate.** `Verilog/Emit.lean` is a pure
   `Flat → String`. `Run/Yosys.lean` is the part that shells out. The emitters
   stay testable and the IO stays isolated.

## Where the "room" is

- **Make `Comb` parametric over a signature of primitive operations**, rather
  than hard-coding them:

  ```lean
  structure Sig where
    Op   : Ty → Ty → Type
    eval : Op a b → a.denote → b.denote

  inductive Comb (Σ : Sig) : Ty → Ty → Type
    | op : Σ.Op a b → Comb Σ a b
    | ... -- id, comp, par, dup, case, ...
  ```

  Adding bit-vector arithmetic, enums or custom gates is then a new `Sig` in a
  new file, with no edits to `Core` and no re-proving of the laws. This is the
  single most useful extension point. `M` and `Flat` take `Σ` as a parameter
  too.

- **Keep `Ty` closed.** A new `Ty` constructor breaks every `match` in the
  codebase. Provide `bits n` and enums as derived codes instead.
- **Fence off anything unbounded.** Counters, stacks and nondeterminism go in
  `MealyExt`, treated as opaque boundaries by the optimizer, so the finite core
  keeps its decidability guarantees.
- **Add a Mathlib bridge as its own library** (`MealyMathlib`) if you ever want
  Mathlib's automata or category theory. The core stays light.

## Guardrails to set up on day one

- **Import linter:** a ~20-line script that parses `import` lines and fails if a
  lower layer imports a higher one or a sibling.
- **Trust check:** a CI file that runs `#print axioms` on the main theorems and
  greps `Mealy/` for `sorry` and `native_decide`. Keep `sorry` allowed only on a
  `wip` branch or in `MealyTests`.
- **`lake test`:** register `MealyTests` as the test driver so one command runs
  the property tests.
- **Public names:** rename `M` to `Machine` in the public API, since short names
  collide with downstream code. Use a local `notation` for brevity inside
  proofs.

## Mapping from the skeleton

| Skeleton section        | Goes to                                                         |
| ----------------------- | --------------------------------------------------------------- |
| 1 Finite types          | `Core/Ty`                                                       |
| 2 `Comb`                | `Core/Comb`, `Core/Wiring` (assoc/swaps, the `flatten` helpers) |
| 3 Machine syntax        | `Core/Machine`                                                  |
| 4 Operational semantics | `Core/Semantics`                                                |
| 5 `BehEq`               | `Core/Equiv`                                                    |
| 6 Derived forms         | `Core/Derived`                                                  |
| 7 Laws                  | `Laws/*` (split by operator)                                    |
| 8 `Flat`, `flatten`     | `Norm/*`                                                        |
| 9 `Bisim`, `Opt`        | `Cert/*`                                                        |
| 10 Backends             | `MealyBackend/*`                                                |
| 11 Examples             | `MealyTests/Smoke`                                              |
| 12 Property testing     | `MealyTests/Gen`, `MealyTests/Laws`                             |

## What not to do yet

Don't create empty directories "for the future." Start with `Core`, `Laws` and
`MealyTests`, and add a layer when its first real file arrives. The room comes
from the naming and the dependency rules, not from placeholders.

Check the exact `lakefile.toml` glob and `testDriver` syntax against the current
Lake docs before copying anything. It has changed across versions, and I'm not
confident of the details.

I can write the `lakefile.toml`, the import-lint script and the `Sig`-parametric
version of `Comb` next, if you'd like.
