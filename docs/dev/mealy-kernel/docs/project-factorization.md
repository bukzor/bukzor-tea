# Project Factorization

The plan: one Lake package, with the core split into files that follow the
dependency order of the layers, and a test library beside it. A third library
for exporters is deferred (decisions.md, D-012, D-013). Lean rejects circular
imports, so the compiler enforces the layering.

## Built so far

The `Mealy` library is one file per layer, with the root `Mealy.lean` importing
them all:

- `Mealy/Machine.lean`, `Mealy/MachineLaws.lean`, `Mealy/Timing.lean`,
  `Mealy/Ty.lean`, `Mealy/Fn.lean`, `Mealy/Term.lean`, `Mealy/Derived.lean`,
  `Mealy/Semantics.lean`, `Mealy/Equiv.lean`, `Mealy/Laws.lean`,
  `Mealy/Normalize.lean`, `Mealy/Opt.lean`, `Mealy/Export.lean` (the JSON trace
  exporter)
- `Mealy/Example.lean`: the running example `Term.twoOnes`, with its traces. It
  is imported by the root, so the build prints the trace twice.
- `Mealy/Opt.lean` also holds the netlist-exporter stubs, as a comment.

The test library `MealyTest` is one file, `MealyTest.lean`: the generators, the
harness, and one test per law of `Mealy/Laws.lean`. `lake test` builds it, and
it is the only code that imports Plausible.

The `Tea` library, built by default, is the spec's programs on the record
(`docs/tea.md`). Its root `Tea.lean` imports `Tea/Ports.lean`,
`Tea/Program.lean`, `Tea/Loop.lean`, `Tea/LoopLaws.lean`, `Tea/Canvas.lean`,
`Tea/Ask.lean`, `Tea/Data.lean`, `Tea/Wire.lean`, `Tea/Trace.lean` and
`Tea/TraceGen.lean`. Of the kernel it imports only `Mealy.Machine` and
`Mealy.MachineLaws`, since its programs have host types and nothing finite
applies.

The executable `TeaTrace` (`TeaTrace.lean`) is the package's test driver. It
needs `MealyTest`, so `lake test` builds the law tests first, then runs it to
check the generated traces and replay every trace under `/spec/`. It is the only
code that imports core's `Lean.Data.Json`.

The tree below is the target, where each of these files splits further.

## Layout

The namespace is `Mealy`.

```
mealy/
├── lakefile.toml
├── lean-toolchain
│
├── Mealy.lean              root file: imports only, no definitions
├── Mealy/
│   ├── Machine.lean        the record: State, init, step; run, TraceEq, Bisim,
│   │                       arr, seq, par, loopD and their congruences
│   ├── MachineLaws.lean    the rewrite laws on the record; delay, mealy
│   ├── Timing.lean         Delayed: timing-tolerant equivalence on the record
│   ├── Ty.lean             type codes, denote, elems, card
│   ├── Fn/
│   │   ├── Defs.lean       Fn, eval
│   │   ├── Derived.lean    swap, prodMap, assocL, assocR
│   │   └── Complete.lean   const, tab, ofFun, beq
│   ├── Term.lean           Term: the four constructors and notation, nothing else
│   ├── Derived.lean        delay, mealy, moore, registered,
│   │                       withInput, cascade
│   ├── Semantics.lean      stateTy, init, step, denote, run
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
│       ├── Pass.lean       Pass, andThen, Term.cost
│       ├── FuseArr.lean    one file per pass
│       ├── DropDeadReg.lean
│       └── Minimize.lean
│
├── MealyTest.lean
├── MealyTest/              second library; the only one that imports Plausible
│   ├── Gen.lean            generators, shrinking
│   ├── Harness.lean        checkLaw, agreeUpTo
│   └── Laws.lean           one test per stated law
│
├── Tea.lean                root of the third library: the spec's programs
├── Tea/                    imports only Mealy.Machine and Mealy.MachineLaws
│   ├── Ports.lean          Ports, toMachine
│   ├── Program.lean        Cmd, Program, toPorts
│   ├── Loop.lean           the spec's loop: Arrival, Loop, step, machine
│   ├── LoopLaws.lean       the loop's invariants; around, congruence
│   ├── Canvas.lean         the pausable canvas, and its wire
│   ├── Ask.lean            the asker, and its wire
│   ├── Data.lean           Data with sorted keys; the JSON printer
│   ├── Wire.lean           Wire, the loop over Data
│   ├── Trace.lean          trace lines, replay, generate
│   └── TraceGen.lean       the generated traces' generators and seeds
├── TeaTrace.lean           executable and test driver: replay, generate, test
│
└── MealyExamples/          detectors, counters; imports only the root `Mealy`
```

The first stage is about eight files (`Fn/`, `Equiv/`, `Laws/`, and `Opt/` each
one file); a file splits when it gains a second reason to change. Exporters
(`MealyExport/`) are not part of it.

## Rules that keep it from becoming a monolith

- **Imports only point downward:**
  `Ty → Fn → Term → Semantics → Equiv → Laws → Normalize → Opt`, with
  `Machine → MachineLaws → Timing` importing nothing from the term layers:
  `Semantics` imports `Machine`, and `Laws` imports `MachineLaws` and `Timing`.
  Test, export, and example code import the core; the core never imports them.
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

- **`vec` types (decisions.md, O-004):** `Ty.lean` and `Fn/` only; everything
  above is generic.
- **Delay-shifted equivalence (Moore conversion):** the relation is
  `Mealy/Timing.lean`; the term-level conversion laws go in `Laws/`.
- **New optimizations:** a new file in `Opt/`.
- **Custom proof automation:** `Mealy/Tactic.lean`, imported by `Laws/`.
- **Nondeterminism:** a sibling library with its own term type and a
  `determinize` function into the core.
- **Netlist exporters (AIGER, Alloy, egg), once a need appears:** a new library,
  `MealyExport/`, declared in `lakefile.toml` when it has files.

## Lean idioms this relies on

- **A file is a module, and its path is its import name.** Namespaces are
  independent of files; the convention is to make them match.
- **Several libraries per package is normal.** One Lake package can hold
  multiple libraries and executables, so the separation needs no extra
  repositories.
- **A root file that only imports** gives users a single `import Mealy`.
- **Definitions and proofs are split** (`Defs.lean` beside the lemma files), so
  proof churn stays out of the files everything depends on.
- **The newer module system can enforce the API boundary.** A file that opts in
  with `module` is private by default, and `public` marks what importers may
  see. Adopting it is open (decisions.md, O-003); check whether the pinned
  toolchain still labels it experimental, as the 4.23 reference did.

`lakefile.toml` declares the three libraries, `Mealy` and `Tea` as default
targets, Plausible pinned to the toolchain's tag, and the executable `TeaTrace`,
which needs `MealyTest`, as the test driver, with the arguments
`test ../../../spec`.
