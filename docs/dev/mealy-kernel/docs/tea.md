# The `Tea` library, in the spec's words

> [!DRAFT] agent-authored 2026-12-08 by the kernel session, vetoable.

`Tea/` says in Lean what `/python/tea/` means, so that its laws can be proved.
The account it follows is `/docs/dev/formalization.md`; each heading below names
the claim of that account it states. For each definition: the Python it
formalizes. For each theorem: its statement as a sentence, its file and name,
and the axioms Lean reports for it. The plan is `../tea-port.md`.

Read against `/python/` and `/spec/` at `2bf970c`.

## What differs from the Python on purpose

- **Equality is Lean's.** Where the Python compares by `==` and hashing, the
  Lean has one equality, which tells apart everything that differs. So the
  account's premise FAITHFUL_EQ ("nothing tells apart what `==` holds equal") is
  not a hypothesis of any theorem here: it is what it costs to read a theorem as
  a statement about the Python.
- **Functions are pure and total** by construction (the account's PURE).
- **A class of events is a test.** Where the Python names a class (`Tick`), the
  Lean takes a function that says of each event whether it is of the class.
- **A subscription and its machine are two things.** The Python's subscription
  is its own machine at its first state. The Lean gives a type of subscriptions
  a meaning (`Tea.Subscription`): for each one, its machine from its first
  state, and the sources it names.
- **A run keeps a state for every subscription**, and reads it only of those
  held. The Python keeps a machine only for those held. What a run gives is the
  same: a subscription newly held starts at its first state in both.

## Definitions

| Lean                                              | Python                                     | What it is                                                                                            |
| ------------------------------------------------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------- |
| `Tea.Machine` (`Tea/Machine.lean`)                | `tea.Machine`                              | A tea machine: `init`, `update`, `view`, `subscriptions`                                              |
| `Tea.Output`                                      | `loop.Output`                              | What one call gives: what it caused, and what the state it left holds and shows                       |
| `Machine.step`                                    | `loop.step`                                | One call: a message in, the next state and an output out                                              |
| `Machine.first`                                   | the output `run.begin` gives               | What the first state holds and shows, having caused nothing                                           |
| `Machine.calls`                                   | `loop.step`, down a list                   | The outputs of calling `step` at each of a list of messages                                           |
| `Machine.obs`                                     | none: `step` and `begin` as one            | The program as one mealy machine: at a message, `step`; at nothing, what its state holds and shows    |
| `a ≈ b` on tea machines                           | the spec's `≈`                             | `obs a ≈ obs b` in the kernel's sense                                                                 |
| `Tea.Subscription` (`Tea/Subscription.lean`)      | `machine.Subscription`                     | What a type of subscriptions means                                                                    |
| `eachOf C`                                        | `Each(C)`                                  | Each event of the class, as itself                                                                    |
| `sampled D X`                                     | `Sampled(D, at=X)`                         | The latest event of `D`, at each event of `X`                                                         |
| `Tea.Run P` (`Tea/Run.lean`)                      | `run.Run`, `run.begin`                     | The program with its subscriptions' machines, over events                                             |
| `offers`, `turn`                                  | rule 2 in `Run.step`                       | The messages given at an event, each once with its givers; and one message's turn                     |
| `changes`, `effects` (`Tea/Changes.lean`)         | `changes.Changes`; what `pump.py` performs | `Hold` and `Show` at each output; then what it caused                                                 |
| `Machine.opt`, `Machine.each` (`Mealy/Each.lean`) | none                                       | A machine with one more input at which nothing happens; a machine stepped down a list within one tick |

## Theorems

Each is in the build, with no `sorry`. `lake build` passes on Lean 4.36.0, run
2026-12-08. The axioms are what `#print axioms` reports; `propext` and
`Quot.sound` are Lean's own, and no theorem here adds one.

| Account's claim                        | Theorem                                           | File                        | Axioms                  |
| -------------------------------------- | ------------------------------------------------- | --------------------------- | ----------------------- |
| EQUIV                                  | `Tea.Machine.equiv_iff`                           | `Tea/Machine.lean`          | `propext`               |
| RUN_CONGR                              | `Tea.Run_congr`                                   | `Tea/RunLaws.lean`          | `propext`, `Quot.sound` |
| NOOP, of `Each` and `Sampled`          | `Tea.eachOf_noop`, `sampled_noop`, `builtin_noop` | `Tea/SubscriptionLaws.lean` | `propext`               |
| FILTER, at a run of those              | `Tea.Run_step_unheld_builtin`                     | `Tea/SubscriptionLaws.lean` | `propext`, `Quot.sound` |
| THINNING, in the spec's wording        | `Tea.thins_of_keepsLatest`, `sampled_keepsLatest` | `Tea/Thinning.lean`         | `propext`, `Quot.sound` |
| RUN_CONGR, first output                | `Tea.Machine.first_eq_of_equiv`                   | `Tea/RunLaws.lean`          | `propext`               |
| RUN_TERM                               | `Tea.Run_eq_runTerm`                              | `Tea/RunTerm.lean`          | `propext`, `Quot.sound` |
| RUN_TERM, congruence                   | `Tea.runTerm_congr`                               | `Tea/RunTerm.lean`          | `propext`               |
| FILTER                                 | `Mealy.Machine.run_filter`                        | `Mealy/Each.lean`           | `propext`               |
| FILTER, at a run                       | `Tea.Run_step_unheld`                             | `Tea/RunLaws.lean`          | `propext`, `Quot.sound` |
| THINNING                               | `Tea.sampled_thins`                               | `Tea/Thinning.lean`         | `propext`               |
| THINNING, a host that keeps the latest | `Tea.latestOnly_thins`                            | `Tea/Thinning.lean`         | `propext`               |
| `opt`, `each`                          | `Mealy.Machine.opt_congr`, `each_congr`           | `Mealy/Each.lean`           | `propext`               |
| `each`                                 | `Mealy.Machine.run_each`                          | `Mealy/Each.lean`           | none                    |

### EQUIV: the spec's two clauses say `≈`

`Tea.Machine.equiv_iff`, `Tea/Machine.lean`.

> Two tea machines are equivalent exactly when their first states hold equal
> subscriptions and show equal views, and, given any list of messages from their
> first states, each call of `step` gives an equal `Output`.

The spec defines `≈` by the two clauses; the account defines it as
`obs a ≈ obs b`. This says they are one definition.

### RUN_CONGR: equivalent programs have equivalent runs

`Tea.Run_congr` and `Tea.Machine.first_eq_of_equiv`, `Tea/RunLaws.lean`.

> If `a ≈ a'`, then `begin` gives an equal first output of both, and their runs
> give equal outputs at every list of events.

It needs nothing of the subscriptions' machines. It is not proved of runs
directly: it follows from RUN_TERM, below.

### RUN_TERM: a run is a kernel term around the program

`Tea.Run_eq_runTerm` and `Tea.runTerm_congr`, `Tea/RunTerm.lean`.

> The run is the program, in feedback with the machines of its subscriptions: at
> an event, the held machines are stepped; the program is handed each message
> they give, in order, only while a subscription that gave it is held; and the
> machines of what is then held are kept.

`runTerm` writes that with the kernel's four combinators and `each`, and the
theorem says a run is equivalent to it. So the congruence of a run also follows
from the kernel's own congruences (`runTerm_congr`), without a proof about runs.

### FILTER: an event nobody holds changes nothing

`Mealy.Machine.run_filter`, `Mealy/Each.lean`; `Tea.Run_step_unheld`,
`Tea/RunLaws.lean`.

> A machine that gives nothing and keeps its state at each event outside a set
> gives the same, stepped at the events inside it alone.

> At an event of no source that a held subscription names, a run gives nothing
> and keeps its state.

The second has one hypothesis, `noop`: at an event of none of its sources, a
subscription's machine gives nothing and keeps its state. It is the spec's
premise on an author's subscription (`Subscription.sources`, in
`/python/tea/machine.py`), which nothing in the Python checks (the account's
NOOP). For the library's own two it is proved (`eachOf_noop`, `sampled_noop`),
so of a program that holds only `Each` and `Sampled` the law has no hypothesis
left (`Run_step_unheld_builtin`). It stays a hypothesis of an author's own
subscription.

### THINNING: a host may leave out all but the latest reading

`Tea.sampled_thins` and `Tea.latestOnly_thins`, `Tea/Thinning.lean`.

> `Sampled(D, at=X)` gives the same samples at a stream of events as at a
> thinning of it.

`Thins D X` is the thinning, as a rule applied one event at a time: an event of
`D` may be left out; once one is, an event of `D` must be kept before the next
event of `X`. The spec words it otherwise: keep every event that is not of `D`,
and of those of `D` at least the latest before each event of `X`. `KeepsLatest`
states that wording, and `thins_of_keepsLatest` proves that what it keeps is a
thinning by the rule; so `Sampled` gives the same there (`sampled_keepsLatest`).
`latestOnly` is the host that leaves out every reading but the latest before
each event of `X`, and the second theorem says what it gives is such a thinning:
so that host gives `Sampled` the same. This is the statement for a `Sampled` in
no place; the one in places is stage 2's.

### `opt` and `each`

`Mealy.Machine.opt_congr`, `each_congr`, `run_each`, `Mealy/Each.lean`.

> `opt` of equivalent machines is equivalent, and so is `each`. What `each M`
> gives at lists of inputs, joined, is what `M` gives at the lists joined.

## Checked against the Python

Each is an example Lean checks when it builds, its expected values printed by a
script from the Python and transcribed.

- `Tea/RunExamples.lean`: the eight programs `/python/tea/run_test.py` pins. At
  each event, every output of `Run` (what the call caused, what is then held,
  the view) is the Python's, and so is `begin`'s first output.
- `Tea/ChangesExamples.lean`: both cases of `/python/tea/changes_test.py`, the
  order the pump performs in, and eight more that reach every branch of
  `changes`. Each gives the Python's `Hold`, `Show` and causes, in order.

The Python's two tests that a value that is no value is refused have no
counterpart, since every Lean type here has an equality. RUN_TERM holds as the
account writes it: nothing in it was found false.
