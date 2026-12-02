# Background

The theory the kernel rests on, written as reference. It explains terms used in
`MealyKernel.lean` and the other docs. It records standard material from general
knowledge; the citations at the end were not re-read while writing.

## 1. Mealy machines

A Mealy machine is a finite-state machine whose output depends on its current
state and its current input. Formally it is a 6-tuple (S, s0, Σ, Λ, δ, ω):

| Symbol        | Meaning              |
| ------------- | -------------------- |
| S             | finite set of states |
| s0 ∈ S        | start state          |
| Σ             | input alphabet       |
| Λ             | output alphabet      |
| δ : S × Σ → S | transition function  |
| ω : S × Σ → Λ | output function      |

There are no accepting states. The machine translates an input string into an
output string of the same length.

### Running example: detect two consecutive ones

| State                 | Input | Next state | Output |
| --------------------- | ----- | ---------- | ------ |
| S0 (last input was 0) | 0     | S0         | 0      |
| S0                    | 1     | S1         | 0      |
| S1 (last input was 1) | 0     | S0         | 0      |
| S1                    | 1     | S1         | 1      |

Input `0 1 1 0 1 1 1` produces `0 0 1 0 0 1 1`.

In kernel terms this is `M.mealy` with a one-bit state: the output is
`input AND state`, and the next state is `input`.

## 2. Moore machines and the relationship

A Moore machine's output depends on the state alone (ω : S → Λ).

|                      | Mealy           | Moore          |
| -------------------- | --------------- | -------------- |
| Output depends on    | state and input | state only     |
| Output attached to   | transitions     | states         |
| Outputs for n inputs | n               | n + 1          |
| Reaction             | same step       | one step later |
| State count          | often fewer     | often more     |

The two are equally expressive up to that initial output and one-step delay.

- **Moore to Mealy:** copy each state's output onto its incoming transitions.
  The state count is unchanged.
- **Mealy to Moore:** split each state by the outputs on its incoming
  transitions. This can need up to |S| × |Λ| states.

The running example needs two states as a Mealy machine and three as a Moore
machine. Because the conversion shifts timing, it is not a trace equivalence
(decisions.md, O-001).

## 3. What a Mealy machine reduces to

A Mealy machine is not a primitive. It decomposes along several axes.

- **A register plus a pure function.** A memoryless function
  `(input, state) → (output, state)` with its state fed back through a storage
  element. This is exactly the kernel's `loopD` around an `arr`.
- **Gates plus feedback.** Registers are built from cross-coupled gates, so
  everything reduces to NAND gates and feedback paths.
- **Acceptors.** For each output bit, the set of input strings that make that
  bit 1 on the last step is a regular language. A machine with k output bits is
  k DFAs running side by side.
- **Algebraic primes (Krohn–Rhodes).** Any finite-state machine can be simulated
  by a feedforward cascade of two kinds of component: one-bit set/reset
  flip-flops, and machines that permute their states, whose groups are simple
  groups. `M.cascade` has the shape of one cascade stage.

## 4. Limits

- **Memory floor.** Combinational logic cannot depend on history. The
  irreducible minimum is a universal gate plus one feedback path.
- **State count (Myhill–Nerode).** A machine needs at least one state per
  distinguishable input history, so a minimal machine with n states needs at
  least ⌈log2 n⌉ bits of storage.
- **Irreducible components.** The flip-flop and the simple-group machines do not
  decompose further. Machines with no cyclic counting behavior need only
  flip-flops.
- **Cost of decomposition.** A Krohn–Rhodes cascade can be exponentially larger
  than the machine it simulates. It is a structural result, not a compilation
  strategy.
- **Expressive power.** Memory is finite. Nesting and unbounded counting are out
  of reach.

## 5. Equivalence and minimization

- **Trace equivalence:** two machines produce the same output string for every
  input string. This is the kernel's `≈`.
- **Bisimulation:** a relation on states that contains the two start states and
  is preserved by every step, with equal outputs. For deterministic machines it
  coincides with trace equivalence (`bisim_iff_traceEq`).
- **Minimization:** every Mealy machine has a unique minimal equivalent, found
  by partition refinement: start with all states in one block and split blocks
  until states in a block agree on outputs and on the blocks of their
  successors.
- **Deciding equivalence:** explore the reachable pairs of states of the two
  machines. There are finitely many (`M.decEq`).

## 6. Composition, and why the kernel looks the way it does

The kernel follows causal commutative arrows (Liu, Cheng, and Hudak):
synchronous stream functions built from pure functions, sequential composition,
parallel composition, a unit delay, and feedback. Two facts make that system
suitable here.

- **Equational laws.** The combinators satisfy a small set of algebraic laws, so
  optimization is rewriting (`laws.md`).
- **Normal form.** Every term reduces to a single feedback loop around a pure
  function and one delay. That normal form is a Mealy machine.

The kernel differs from the textbook presentation in three ways, each recorded
in `decisions.md`: delay and feedback are one constructor (D-003), types come
from a closed finite universe (D-004), and pure functions are data (D-005).

### How familiar objects are built

| Object                         | Construction                                               |
| ------------------------------ | ---------------------------------------------------------- |
| Mealy machine                  | `loopD s init (arr step)`                                  |
| Moore machine                  | a Mealy machine whose output function reads the state only |
| Unit delay                     | `loopD s init (arr swap)`                                  |
| DFA                            | a machine with output type `bit`                           |
| Several DFAs                   | parallel composition with the input duplicated             |
| Registered output              | the machine followed by a delay                            |
| Cascade stage                  | the input forwarded alongside the first machine's output   |
| Zero-or-many outputs per input | an output type with a "nothing" value                      |
| Extended FSM (counters, data)  | a product state type                                       |
| Multi-symbol stride            | the step function composed with itself                     |

## 7. Practical impediments and standard mitigations

| Impediment                | Why it hurts                                                                         | Standard mitigation                                                                                                     |
| ------------------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| State explosion           | Composition multiplies state counts; determinization and counters can be exponential | Keep machines factored, build states lazily, minimize, add data registers                                               |
| Table size                | The table is states × alphabet                                                       | Work on bytes, merge equivalent symbols, compress rows, use predicates on edges                                         |
| Sequential dependency     | Each step needs the previous state                                                   | Multi-symbol transitions, SIMD, skip-ahead prefilters, chunked parallelism (transition functions compose associatively) |
| Combinational output path | Inputs reach outputs with no register between; glitches and long critical paths      | Register the outputs; use Moore-style outputs at module boundaries                                                      |
| Combinational loops       | Two Mealy machines feeding each other in one cycle have no well-defined value        | Interface rules, buffering stages, causality checks                                                                     |
| One output per input      | Real transducers emit zero or many                                                   | A "no output" symbol, or output strings on edges                                                                        |
| Finite memory             | Nesting and unbounded counts do not fit                                              | Pair the machine with a datapath, stack, or counters                                                                    |

The two rows about combinational paths are specific to Mealy machines. In the
kernel, combinational loops are ruled out by construction (D-003).

## 8. Glossary

- **Causal:** the first k outputs depend only on the first k inputs
  (`run_causal`).
- **Combinational:** memoryless; output is a function of the current input.
- **Finite-state transducer:** a generalization that may be nondeterministic and
  may emit strings. A Mealy machine is the deterministic, one-symbol-out case.
- **Retiming:** moving registers across combinational logic. Behavior is
  unchanged when each moved register's initial value moves with it (`retime`).
  Outputs shift only if a register is added or removed at the machine's
  boundary.
- **Sequential equivalence checking:** deciding whether two clocked circuits
  have the same input/output behavior.
- **State encoding:** the choice of bit patterns for states (binary, one-hot,
  Gray).

## 9. References

- G. H. Mealy, "A Method for Synthesizing Sequential Circuits," Bell System
  Technical Journal, 1955.
- E. F. Moore, "Gedanken-experiments on Sequential Machines," in Automata
  Studies, 1956.
- K. Krohn and J. Rhodes, "Algebraic Theory of Machines. I. Prime Decomposition
  Theorem for Finite Semigroups and Machines," Transactions of the AMS, 1965.
- J. Hopcroft, "An n log n Algorithm for Minimizing States in a Finite
  Automaton," 1971.
- H. Liu, E. Cheng, and P. Hudak, "Causal Commutative Arrows and Their
  Optimization," ICFP 2009.
- T. Mytkowicz, M. Musuvathi, and W. Schulte, "Data-Parallel Finite-State
  Machines," ASPLOS 2014.
