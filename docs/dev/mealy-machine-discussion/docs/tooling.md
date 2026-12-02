# Tool landscape and dominance ranking

Which tools are worth using for this project, what each is for, and which
dominate which. The ranking is a **judgment from the design phase, not a
measurement**; items under "Claims to verify" are unchecked. See `decisions.md`
D8 and D10 for the resulting decisions.

## Ranking criteria

A tool ranks higher when it (1) composes with the Lean core without translation
layers, (2) scales to realistic state spaces, (3) gives a checkable or
trustworthy answer, and (4) costs little effort to adopt. "Dominated" means
another tool does the same job in this project at least as well and at lower
cost, not that the tool is bad in general.

## Tiers

### Tier 1: the host (do now)

**Lean 4 with property testing (`plausible`).** Holds the semantics, laws,
certificate checker and code generation. Property tests catch false laws before
proofs. `bv_decide` (SAT-backed, kernel-checked certificate) covers bit-vector
combinational equivalence without leaving Lean. Lean compiles to C, so the model
is also the executable.

### Tier 2: backends and oracles (do after the core works, roadmap step 8)

| Tool                                 | Role                                                                                      | Why it earns a place                                                                                                                                                           |
| ------------------------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **SMT solvers** (Z3, cvc5, Bitwuzla) | Refute or check combinational laws and equivalences over bit-vectors and finite datatypes | Gives a counterexample on failure; also what Apalache and `bv_decide` rely on.                                                                                                 |
| **Yosys + ABC (+ SymbiYosys)**       | Scalable sequential equivalence checking and unbounded model checking (IC3/PDR)           | Our core is already a netlist in all but name; this is the strongest oracle for "optimized machine equals original" at real sizes.                                             |
| **CIRCT / MLIR**                     | Code generation and simulation target                                                     | Its `comb`, `seq` and `hw` dialects approximate our basis (`comb` ≈ `Comb`, registers ≈ `delay`, `hw` modules ≈ wiring). Gives Verilog output, simulation and existing passes. |

### Tier 3: optional, situational

| Tool                                                  | When it is worth it                                                                                                                                                          |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **TLA+ (Apalache; TLAPS)**                            | Temporal properties (safety, liveness) of designs built with the basis; refinement across abstraction levels; if nondeterminism is added. Prefer Apalache (symbolic) to TLC. |
| **Rocq (Coq) / Isabelle**                             | Only if a needed verified toolchain exists there but not in Lean (e.g. Kôika-style hardware verification).                                                                   |
| **Active automata learning** (AALpy, LearnLib)        | Turn real black-box systems into Mealy machines as realistic inputs for the pipeline. Orthogonal; worth doing once the core works.                                           |
| **Benchmarks against `re2c` and Ragel**               | The _only_ source of truth on whether an optimization is faster. No formal tool tells you this. Start a tiny harness at roadmap step 7.                                      |
| **String-diagram rewriting** (Catlab.jl, Quantomatic) | A graphical front end for the structural optimizer, since the algebra is a traced monoidal category.                                                                         |
| **Krohn–Rhodes tooling** (SgpDec for GAP)             | Experiments on decomposing machines into cascades.                                                                                                                           |
| **UPPAAL / PRISM / Storm**                            | Only if scope grows to timed or probabilistic machines.                                                                                                                      |

### Dominated or demoted for this project

| Tool                         | Status                                    | Dominated by                                                                       | Residual value                                                                 |
| ---------------------------- | ----------------------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| **Alloy 6**                  | Largely dominated                         | Lean property tests + SMT, which work on our actual types with no re-encoding      | Early whiteboard exploration with its visualizer; retire it from the pipeline. |
| **TLC (explicit-state)**     | Dominated for finite synchronous machines | Symbolic checkers (ABC/PDR, Apalache), which don't suffer explicit-state explosion | None in the pipeline.                                                          |
| **TLA+ as a language**       | Not dominated, but narrower               | —                                                                                  | Strongest for refinement mappings and genuinely nondeterministic specs.        |
| **Lean vs Rocq vs Isabelle** | Roughly a tie                             | —                                                                                  | Pick by ecosystem; Lean chosen (D8).                                           |

## Dominance summary

- **ABC beats TLC** for scalable equivalence and safety on finite synchronous
  machines.
- **Lean tests + SMT beat Alloy** for checking rewrite laws in this project.
- **Nothing beats benchmarking** for performance claims.
- **Tier 2 tools are complementary**, not competing: SMT for combinational
  questions, ABC for sequential ones, CIRCT for emission.

## How a tool plugs in

Each tool is a consumer of `Flat` and `Comb` (D13): an emitter produces its
input format, and a separate runner invokes it. Verdicts are either re-checked
or accepted as _oracle answers_ (never as proofs) unless they come with a
certificate Lean can check.

| Tool            | Input produced                                 | Answer used as                                     |
| --------------- | ---------------------------------------------- | -------------------------------------------------- |
| SMT             | combinational equations as bit-vector formulas | counterexample finder; certificate where supported |
| ABC / Yosys     | AIGER or Verilog from `Flat`                   | equivalence/safety verdict (oracle)                |
| CIRCT           | `comb`/`seq`/`hw` ops                          | simulation and Verilog output                      |
| TLA+ / Apalache | TLA+ module from `Flat`                        | temporal-property verdict (oracle)                 |

## Claims to verify before relying on them

- Maturity and status of an e-graph integration for Lean (`lean-egg`).
- Exact packaging of `plausible` (standalone package vs. via Mathlib) and its
  current generator API.
- Details of `bv_decide`: supported operations and certificate checking.
- Whether Alloy 6's external solvers provide unbounded temporal checking in the
  version in use.
- CIRCT dialect and operation names and which simulation path is current.
- Lake's current glob and `testDriver` syntax in `lakefile.toml`.
- Which ABC commands (`dsec`, `pdr`, `scorr`) and Yosys passes are the right
  ones for sequential equivalence.

Mark each item here as verified (with date and version) when checked.
