# Project Factorization

Use one Lake package containing three small libraries, with the core split into
files that follow the dependency order of the skeleton. Lean rejects circular
imports, so once the layers are separate files the compiler enforces the
layering.

## Layout

I shortened the name from `MealyKernel` to `Mealy` so the import paths read
better.

```
mealy/
├── lakefile.toml
├── lean-toolchain
│
├── Mealy.lean              root file: imports only, no definitions
├── Mealy/
│   ├── Ty.lean             type codes, denote, elems, bits
│   ├── Fn/
│   │   ├── Defs.lean       Fn, eval
│   │   ├── Derived.lean    swap, prodMap, assoc
│   │   └── Complete.lean   ofFun, beq
│   ├── Term.lean           M: the four constructors and notation, nothing else
│   ├── Derived.lean        delay, mealy, moore, cascade
│   ├── Semantics.lean      stateTy, init, step, run
│   ├── Equiv/
│   │   ├── Defs.lean       TraceEq, Bisim
│   │   ├── Congr.lean      congruence lemmas
│   │   └── Decide.lean     decEq
│   ├── Laws/
│   │   ├── Category.lean
│   │   ├── Feedback.lean
│   │   └── Register.lean
│   ├── Normalize.lean      stepFn, normalize, correctness
│   └── Opt/
│       ├── Pass.lean       Pass, andThen, cost
│       ├── FuseArr.lean    one file per pass
│       └── Minimize.lean
│
├── MealyTest.lean
├── MealyTest/              second library; the only one that imports Plausible
│   ├── Gen.lean            generators, shrinking
│   ├── Harness.lean        checkLaw, agreeUpTo
│   └── Laws.lean           one test per stated law
│
├── MealyExport/            third library, later: Aiger.lean, Alloy.lean
└── MealyExamples/          detectors, counters; imports only the root `Mealy`
```

Start with about eight files (collapse `Fn/`, `Equiv/`, `Laws/`, and `Opt/` to
one file each) and split a file when it gains a second reason to change.

## Rules that keep it from becoming a monolith

- **Imports only point downward:**
  `Ty → Fn → Term → Semantics → Equiv → Laws → Normalize → Opt`. Test, export,
  and example code import the core; the core never imports them.
- **`Term.lean` is frozen by default.** Adding a constructor forces every
  `match` in semantics, normalization, and generators to grow, so new features
  start in `Derived.lean` and are promoted only if they cannot be derived.
- **The core imports nothing external.** Plausible belongs to the test library.
  This is a convention: Lake declares dependencies per package, so only separate
  packages would enforce it.
- **One optimizer pass per file, and each exports a `Pass`.** The soundness
  field means nothing joins the pipeline without a proof (or a visible `sorry`).
- **Examples use only the public root.** If an example needs an internal import,
  the API is missing something.

## Where future work goes

| Development                                            | Home                                                                                |
| ------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| `fin n` or `vec` types                                 | `Ty.lean` and `Fn/` only; everything above is generic                               |
| Delay-shifted equivalence (Moore conversion, retiming) | `Equiv/Delayed.lean` and `Laws/Timing.lean`                                         |
| New optimizations                                      | A new file in `Opt/`                                                                |
| Custom proof automation                                | `Mealy/Tactic.lean`, imported by `Laws/`                                            |
| Nondeterminism                                         | A sibling library with its own term type and a `determinize` function into the core |
| AIGER, Alloy, egg output                               | `MealyExport/`                                                                      |

## Lean idioms this relies on

- **A file is a module, and its path is its import name.** Namespaces are
  independent of files; the convention is to make them match.
- **Several libraries per package is normal.** One Lake package can hold
  multiple libraries and executables, so you get the separation without managing
  three repositories.
- **A root file that only imports** gives users a single `import Mealy`.
- **Definitions and proofs are split** (`Defs.lean` beside the lemma files), so
  proof churn stays out of the files everything depends on.
- **The newer module system can enforce the API boundary.** A file that opts in
  with `module` is private by default, and `public` marks what importers may
  see. I would adopt it after the skeleton compiles, and check first whether
  your toolchain still labels it experimental, as the 4.23 reference did.

A minimal `lakefile.toml` for this, not yet run against Lake:

```toml
name = "mealy"
defaultTargets = ["Mealy"]
testDriver = "MealyTest"

[[require]]
name = "plausible"
scope = "leanprover-community"

[[lean_lib]]
name = "Mealy"

[[lean_lib]]
name = "MealyTest"

[[lean_lib]]
name = "MealyExport"
```
