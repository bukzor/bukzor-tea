# Background: the theory

Reference material for the project. It records _what is true_ about Mealy
machines and the algebra used here; the design choices that follow from it are
in `decisions.md`. Citations at the end are from memory and **must be verified**
before being quoted.

## 1. Definitions

A **Mealy machine** is a 6-tuple **(S, s₀, Σ, Λ, T, G)**:

- `S` finite set of states, `s₀ ∈ S` initial state
- `Σ` input alphabet, `Λ` output alphabet
- `T : S × Σ → S` transition function
- `G : S × Σ → Λ` output function

On each input symbol the machine emits an output and moves to a new state.
Output is attached to _transitions_.

A **Moore machine** has `G : S → Λ`: output depends on the state only.

Properties that matter here:

- **Deterministic and total:** exactly one transition per (state, input).
- **Length-preserving:** one output symbol per input symbol.
- **A transducer, not an acceptor:** it translates input strings to output
  strings. It is a DFA with an output function.

## 2. Mealy versus Moore

|                   | Mealy                                        | Moore                              |
| ----------------- | -------------------------------------------- | ---------------------------------- |
| Output depends on | state and input                              | state only                         |
| Number of states  | usually fewer                                | usually more                       |
| Reaction to input | same cycle                                   | one cycle later                    |
| Hardware glitches | outputs follow input changes combinationally | outputs stable between clock edges |

They are **equivalent in power**. Mealy → Moore splits each state into (state,
output) pairs, so the Moore machine can have up to `|S| · |Λ|` states, and its
outputs lag by one step. Moore → Mealy is immediate.

## 3. Equivalence, minimization, and state bits

- Two states are **equivalent** if they produce the same output sequence for
  every input sequence. The minimal machine's states are exactly the equivalence
  classes of input histories (a Myhill–Nerode-style argument adapted to
  transducers).
- **Minimization** is partition refinement (Hopcroft-style, O(n log n) for a
  fixed alphabet), starting from a partition by immediate outputs.
- **Minimum state bits** for a machine with `n` minimal states is ⌈log₂ n⌉. You
  cannot go below it.
- For **deterministic** machines, trace equivalence and bisimilarity coincide,
  so a bisimulation relation is a valid certificate of behavioural equality.

## 4. Expressive limits

A finite Mealy machine computes exactly the **sequential** (length-preserving,
finite-state) functions. It cannot do anything requiring unbounded memory:
counting arbitrarily high, matching nested brackets, unbounded lookbehind. For
those you need a _stronger_ model (counter or pushdown machine), not a
reduction.

- With unbounded counters, equivalence becomes hard; with two counters,
  halting-style undecidability appears.
- This is why the core is finite-only (D4) and unbounded features are fenced
  off.

## 5. Reductions: Mealy in terms of simpler things

| Reduces to                      | How                                                                                                                                              | Limit                                                                                   |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| **DFA**                         | Encode (input, output) pairs as one symbol over Σ × Λ; the DFA accepts valid traces. Or one DFA per output bit sharing the transition structure. | A DFA accepts, it doesn't generate; this is an encoding, not an elimination of outputs. |
| **Gates and flip-flops**        | `⌈log₂                                                                                                                                           | S                                                                                       | ⌉`flip-flops hold the state; combinational logic computes`T`and`G`. Moore vs Mealy is whether the output logic sees the input. | None in power for finite machines; this is what synthesis does. |
| **Moore machine**               | State splitting (see §2).                                                                                                                        | Up to `                                                                                 | S                                                                                                                              | ·                                                               | Λ   | ` blow-up; one cycle of output delay. |
| **Cascades of simple machines** | Krohn–Rhodes: every finite-state machine decomposes into a cascade of permutation (group-like) and reset components.                             | The decomposition can be large; no efficient general algorithm for an optimal one.      |
| **Turing machine or RAM**       | Simulation.                                                                                                                                      | Reduction to a _more_ powerful model; says nothing about minimality.                    |

Everything above stays finite-state. The floor is: finite state register plus
combinational logic.

## 6. The algebra used in this project

Data are finite types (unit, sum, product). A machine is built from:

- `lift f` — stateless, for a total combinational `f`
- `seq m n` — feed `m`'s output into `n`
- `par m n` — run side by side on product types
- `fb s c body` — feedback of a state wire through a one-step delay, starting
  from `c`

Derived: `delay c`, `mealy`, `moore`, counters, registers.

**Why this shape.** Mealy machines under sequential composition, parallel
composition and feedback form a **traced symmetric monoidal category**: `seq` is
composition, `par` is the tensor, and feedback is the trace. `fb` is the trace
restricted to feedback _through a delay_ (guarded), which rules out
combinational loops. The same core underlies synchronous dataflow languages such
as Lustre.

**Normal form.** Every closed machine is behaviourally equal to `mealy f s₀` for
a _single_ combinational `f`, whose state is the product of all the delays
inside. This is `flatten` and `flatten_correct` (D6). It is the canonical object
for minimization, state re-encoding, code generation and parallel execution.

**Retiming.** A register may move across pure logic if its initial value moves
too: `lift f ⋙ delay (f c) ≋ delay c ⋙ lift f`. This is the law that lets an
optimizer re-time logic. Law catalog: `laws.md`.

**Two semantics** (D5): operational (`State`, `init`, `step`, `run`) for
execution; behavioural equivalence `≋` (equal `run` on every finite input list)
for laws. `fb` congruence needs a bisimulation, because trace equivalence from
the initial state alone gives an induction hypothesis that is too weak.

## 7. Execution and parallelism

A step is inherently sequential: the next state depends on all previous input.
Ways around it:

- **Many independent streams:** interleave or thread them. Trivial and
  effective.
- **Speculative chunking:** split one input; run each chunk from all (or likely)
  start states; stitch using the true end state of the previous chunk. Costs
  O(|S|) work per chunk, so it pays only for few states or when many start
  states quickly _converge_ to the same state.
- **Prefix-sum formulation:** each input symbol `x` induces a map `Tₓ : S → S`;
  composition of such maps is associative, so a scan computes all states in
  parallel. Memory traffic grows by about |S|×. Works well on GPUs and wide SIMD
  for small |S|.
- **SIMD shuffles:** apply a small transition table to many lanes at once (used
  in fast UTF-8 validation and parsers).

## 8. Compiling to efficient code: impediments and standard mitigations

| Impediment                                                                       | Severity                         | Standard mitigation                                                                                                                                                                          |
| -------------------------------------------------------------------------------- | -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **State explosion** (products give nᵏ states; determinization blows up)          | High, at design/composition time | Minimization; symbolic (BDD) representation; lazy/on-the-fly construction; keep components separate instead of taking products; per-target state encoding (one-hot, Gray, minimal)           |
| **Transition-table size and cache misses**                                       | Medium–high                      | Alphabet equivalence classes; table compaction (row displacement, default chaining); hot/cold layout; **direct-coded states** (state in the program counter, as emitted by `re2c` and Ragel) |
| **Branch misprediction** on the indirect jump                                    | Medium                           | Direct-coded states; branchless table lookups                                                                                                                                                |
| **Serial dependency** limits SIMD and multicore                                  | Medium (only at high throughput) | See §7                                                                                                                                                                                       |
| **Output handling** (a write per step)                                           | Low–medium                       | Emit only on non-empty output; batch writes; register outputs in hardware                                                                                                                    |
| **Hardware timing:** combinational input-to-output paths, glitches, async inputs | Medium (hardware only)           | Register outputs; double-flop input synchronizers; Moore at module boundaries, Mealy inside; static timing analysis and retiming                                                             |
| **Not expressive enough** (nesting, counters, length-prefixed fields)            | Depends on workload              | Extended FSMs (counters with guards); hierarchical statecharts; hand off to a pushdown parser                                                                                                |

None of these is a blocker. State explosion (a _design-time_ cost) and
cache/branch behaviour (a _run-time_ cost) are the serious ones, and both have
mature mitigations. The finite-memory ceiling is the one limit engineering can't
remove.

## 9. Worked example: the "11" detector

Output 1 whenever the last two input bits were both 1. State = previous bit.

| State                        | Input 0 | Input 1 |
| ---------------------------- | ------- | ------- |
| **A** (previous 0, or start) | A / 0   | B / 0   |
| **B** (previous 1)           | A / 0   | B / 1   |

Cells are `next state / output`. Input `0110111` gives output `0010011`. In the
skeleton this is `detect11 = mealy bool ff (dup ; (and ⊗ fst))`, with expected
output on `[tt,tt,ff,tt,tt,tt]` of `[ff,tt,ff,ff,tt,tt]`.

## 10. References (from memory; verify before citing)

- G. H. Mealy, "A method for synthesizing sequential circuits," _Bell System
  Technical Journal_, 1955.
- E. F. Moore, "Gedanken-experiments on sequential machines," 1956.
- J. Hopcroft, "An n log n algorithm for minimizing states in a finite
  automaton," 1971.
- K. Krohn and J. Rhodes, "Algebraic theory of machines. I," _Trans. AMS_, 1965.
- A. Joyal, R. Street, D. Verity, "Traced monoidal categories," 1996.
- P. Katis, N. Sabadini, R. Walters, "Span(Graph): a categorical algebra of
  transition systems," 1997.
- N. Halbwachs, P. Caspi, P. Raymond, D. Pilaud, "The synchronous data flow
  programming language LUSTRE," _Proc. IEEE_, 1991.
- D. Angluin, "Learning regular sets from queries and counterexamples," 1987
  (L*; Mealy-machine variants exist).
- T. Mytkowicz, M. Musuvathi, W. Schulte, "Data-parallel finite-state machines,"
  ASPLOS 2014.
