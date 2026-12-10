# The `Tea` library, in the spec's words

> [!DRAFT] agent-authored 2026-12-08 by the kernel session, vetoable.

`Tea/` says in Lean what `/python/tea/core/` means, so that its laws can be
proved. The account it follows is `/docs/dev/formalization.md`; each heading
below names the claim of that account it states. For each definition: the Python
it formalizes. For each theorem: its statement as a sentence, its file and name,
and the axioms Lean reports for it. The plan is `../tea-port.md`.

Read against `/python/tea/core/` and `/spec/` at `7876410`; stages 1 and 2 were
first written against `2bf970c` and `aabeb8b`, and their checks against the
Python were rerun at `7876410`.

## What differs from the Python on purpose

- **Equality is Lean's.** The Lean has one equality, which tells apart
  everything that differs. The Python's run compares by `key`
  (`/python/tea/core/machine.py`, since `8329ddb`), which does the same of every
  value the Lean has. Of values it has not, `key` holds a tuple and a list of
  equal items one sequence, and `0.0` equal to `-0.0`: the Lean has the list
  alone, and no float. The account's premise FAITHFUL_EQ is not a hypothesis of
  any theorem here: it is what it costs to read a theorem as a statement about
  the Python.
- **Functions are pure and total** by construction (the account's PURE).
- **A class of events is a test.** Where the Python names a class (`Tick`), the
  Lean takes a function that says of each event whether it is of the class.
- **A subscription and its machine are two things.** The Python's subscription
  is its own machine at its first state. The Lean gives a type of subscriptions
  a meaning (`Tea.Subscription`): for each one, its machine from its first
  state, and the sources it names.
- **A run keeps a state for every subscription**, and reads it only of those
  held. The Python keeps a machine only for those held. What a run gives is the
  same: a subscription newly held starts at its first state in both, and so does
  one dropped and taken up again within an event (rule 5, as of `7876410`).
- **A place is typed.** The Python's `Placed(i, x)` is the pair `⟨i, x⟩`, whose
  type says that `i` is an index of the row and `x` is of part `i`'s type. So
  what the Python's run asserts of a row (a message's place is a part's index; a
  state has one for each part) cannot be written wrong here, and a row of any
  length holds parts of any types, where the Python's checker knows the places
  of two or three.
- **What an event's place is, the events say.** `Places.un i e` is `e` as the
  part at index `i` is given it: itself if it is in no place, what it places if
  it is at `i`, nothing if it is at another index. The Python asks
  `isinstance(event, Placed)`. An event at an index past the row's end is
  nothing to every part, and so is dropped, as in the Python.

## Definitions

| Lean                                                  | Python                                                           | What it is                                                                                            |
| ----------------------------------------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `Tea.Machine` (`Tea/Machine.lean`)                    | `tea.Machine`                                                    | A tea machine: `init`, `update`, `view`, `subscriptions`                                              |
| `Tea.Output`                                          | `loop.Output`                                                    | What one call gives: what it caused, and what the state it left holds and shows                       |
| `Machine.step`                                        | `loop.step`                                                      | One call: a message in, the next state and an output out                                              |
| `Machine.first`                                       | the output `run.begin` gives                                     | What the first state holds and shows, having caused nothing                                           |
| `Machine.calls`                                       | `loop.step`, down a list                                         | The outputs of calling `step` at each of a list of messages                                           |
| `Machine.obs`                                         | none: `step` and `begin` as one                                  | The program as one mealy machine: at a message, `step`; at nothing, what its state holds and shows    |
| `a ≈ b` on tea machines                               | the spec's `≈`                                                   | `obs a ≈ obs b` in the kernel's sense                                                                 |
| `Tea.Subscription` (`Tea/Subscription.lean`)          | `machine.Subscription`                                           | What a type of subscriptions means                                                                    |
| `eachOf C`                                            | `Each(C)`                                                        | Each event of the class, as itself                                                                    |
| `sampled D X`                                         | `Sampled(D, at=X)`                                               | The latest event of `D`, at each event of `X`                                                         |
| `Tea.Run P` (`Tea/Run.lean`)                          | `run.Run`, `run.begin`                                           | The program with its subscriptions' machines, over events                                             |
| `offers`, `turn`                                      | rule 2 in `Run.step`                                             | The messages given at an event, each once with its givers; and one message's turn                     |
| `changes`, `effects` (`Tea/Changes.lean`)             | `changes.Changes`; what `pump.py` performs                       | `Hold` and `Show` at each output; then what it caused                                                 |
| `Tea.row σ p` (`Tea/Row.lean`)                        | `MachineParallel(p0, ..., pn)`                                   | A row of parts side by side, as one tea machine                                                       |
| `Tea.pair a b`                                        | `MachinePair(a, b)`                                              | The row of two                                                                                        |
| `⟨i, x⟩`                                              | `Placed(i, x)`                                                   | `x`, in the place of the part at index `i`                                                            |
| `placing i machine`, and the subscriptions of a row   | `Placing`, `InPlace(i, s)`                                       | A part's subscription as its row holds it                                                             |
| `Places.un`, `Sources.isOf` (`Tea/Subscription.lean`) | `isinstance(event, Placed)`; an event's class                    | An event as the part at an index is given it; whether an event is of a source                         |
| `sideBySide σ p`, `beside` (`Tea/RowRun.lean`)        | `side_by_side`, `beside` in `par_test.py`                        | The parts' runs, each stepped at its share of an event, each output beside the others' latest         |
| `Placeable E`, `Unplaced U` (`Tea/Placed.lean`)       | `Placed(i, e)` as an event; `isinstance` in `Each` and `Sampled` | An event in no place or in places; a part's subscription, which takes no event in a place             |
| `running P` (`Tea/Running.lean`)                      | `Running(program)`                                               | A program's run, as a tea machine: its messages are events, and what it causes is the run's outputs   |
| `Machine.opt`, `Machine.each` (`Mealy/Each.lean`)     | none                                                             | A machine with one more input at which nothing happens; a machine stepped down a list within one tick |

## Theorems

Each is in the build, with no `sorry`. `lake build` passes on Lean 4.36.0, run
2026-12-08. The axioms are what `#print axioms` reports; `propext` and
`Quot.sound` are Lean's own, and no theorem here adds one.

| Account's claim                                     | Theorem                                                                                                                   | File                        | Axioms                                      |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | --------------------------- | ------------------------------------------- |
| EQUIV                                               | `Tea.Machine.equiv_iff`                                                                                                   | `Tea/Machine.lean`          | `propext`                                   |
| RUN_CONGR                                           | `Tea.Run_congr`                                                                                                           | `Tea/RunLaws.lean`          | `propext`, `Quot.sound`                     |
| NOOP, of `Each` and `Sampled`                       | `Tea.eachOf_noop`, `sampled_noop`, `builtin_noop`                                                                         | `Tea/SubscriptionLaws.lean` | `propext`                                   |
| FILTER, at a run of those                           | `Tea.Run_step_unheld_builtin`                                                                                             | `Tea/SubscriptionLaws.lean` | `propext`, `Quot.sound`                     |
| THINNING, in the spec's wording                     | `Tea.thins_of_keepsLatest`, `sampled_keepsLatest`                                                                         | `Tea/Thinning.lean`         | `propext`, `Quot.sound`                     |
| RUN_CONGR, first output                             | `Tea.Machine.first_eq_of_equiv`                                                                                           | `Tea/RunLaws.lean`          | `propext`                                   |
| RUN_TERM                                            | `Tea.Run_eq_runTerm`                                                                                                      | `Tea/RunTerm.lean`          | `propext`, `Quot.sound`                     |
| RUN_TERM, congruence                                | `Tea.runTerm_congr`                                                                                                       | `Tea/RunTerm.lean`          | `propext`                                   |
| FILTER                                              | `Mealy.Machine.run_filter`                                                                                                | `Mealy/Each.lean`           | `propext`                                   |
| FILTER, at a run                                    | `Tea.Run_step_unheld`                                                                                                     | `Tea/RunLaws.lean`          | `propext`, `Quot.sound`                     |
| THINNING                                            | `Tea.sampled_thins`                                                                                                       | `Tea/Thinning.lean`         | `propext`                                   |
| THINNING, a host that keeps the latest              | `Tea.latestOnly_thins`                                                                                                    | `Tea/Thinning.lean`         | `propext`                                   |
| PAR_TERM                                            | `Tea.pair_term`                                                                                                           | `Tea/RowLaws.lean`          | `propext`, `Quot.sound`                     |
| PAR_CONGR                                           | `Tea.pair_congr`, `row_congr`                                                                                             | `Tea/RowLaws.lean`          | `propext`, `Quot.sound`                     |
| ROW_IS_TREE (the ledger's)                          | `Tea.row_succ`, `row_one`                                                                                                 | `Tea/RowLaws.lean`          | `propext`, `Quot.sound`                     |
| VIEWS_PLACED, in the library's kinds                | `Tea.row_update_at`, `row_update_other`                                                                                   | `Tea/RowLaws.lean`          | `propext`                                   |
| VIEW_MAP, of a pair and of a row                    | `click_first`; `click_at`, `click_other`                                                                                  | `Checks/ViewInputs.lean`    | none; `propext`                             |
| PAR_ASSOC, the law it follows from                  | `Tea.row_append`                                                                                                          | `Tea/RowAppend.lean`        | `propext`, `Quot.sound`                     |
| NOOP, in a place                                    | `Tea.placing_step_elsewhere`, `placing_noop`, `inPlace_step_elsewhere`                                                    | `Tea/PlacingLaws.lean`      | `propext`                                   |
| THINNING, in a place                                | `Tea.run_placing`, `placing_sampled_thins`                                                                                | `Tea/PlacingLaws.lean`      | `propext`                                   |
| NOOP and THINNING, at depth                         | `Tea.run_placing_within`                                                                                                  | `Tea/PlacingLaws.lean`      | `propext`                                   |
| `InPlace`'s congruence                              | `Tea.placing_congr`                                                                                                       | `Tea/PlacingLaws.lean`      | `propext`                                   |
| PAR_RUN                                             | `Tea.Run_row`                                                                                                             | `Tea/RowRunLaws.lean`       | `propext`, `Quot.sound`, `Classical.choice` |
| The spec's law 7 (HOLD_SOUND's last clause)         | `Tea.sampled_hostStream`, `hostStream_of_noop`, `eachOf_hostStream_differs`, `hostStream_rest`, `hostStream_rest_reading` | `Tea/HostStream.lean`       | `propext`                                   |
| A `Parent` keeps the law (the spec's "Composition") | `Tea.parent_congr`                                                                                                        | `Tea/Parent.lean`           | `propext`                                   |
| `opt`, `each`                                       | `Mealy.Machine.opt_congr`, `each_congr`                                                                                   | `Mealy/Each.lean`           | `propext`                                   |
| `each`                                              | `Mealy.Machine.run_each`                                                                                                  | `Mealy/Each.lean`           | none                                        |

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
`/python/tea/core/machine.py`), which nothing in the Python checks (the
account's NOOP). For the library's own two it is proved (`eachOf_noop`,
`sampled_noop`), so of a program that holds only `Each` and `Sampled` the law
has no hypothesis left (`Run_step_unheld_builtin`). It stays a hypothesis of an
author's own subscription.

### THINNING: a host may leave out all but the latest reading

`Tea.sampled_thins` and `Tea.latestOnly_thins`, `Tea/Thinning.lean`.

> `Sampled(D, at=X)` gives the same samples at a stream of events as at a
> thinning of it.

At depth it is the same law twice (`run_placing_within`): a subscription in a
place within a place gives what it gives down the events that reach it through
both.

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

### PAR_TERM, PAR_CONGR: a part may be replaced by an equivalent one

`Tea.pair_term`, `pair_congr`, `row_succ`, `row_one`, `row_congr`,
`Tea/RowLaws.lean`.

> `MachinePair(a, b)` is the kernel's `par` of its two parts, between two pure
> functions: one hands each part its message or nothing, the other places and
> joins what they caused and hold, and shows both views. So if `a ≈ a'` and
> `b ≈ b'` then `MachinePair(a, b) ≈ MachinePair(a', b')`.
>
> A row of `n + 1` parts is the pair of its first part and the row of the rest,
> with its places renamed; a row of one part is that part. So if each
> `pi ≈ pi'`, then
> `MachineParallel(p0, ..., pn) ≈ MachineParallel(p0', ..., pn')`.

The spec's law of rows is flattening: a row that holds a row at index `k` is the
row of all the parts, its places renamed. What is proved is the law it follows
from (`row_append`, `Tea/RowAppend.lean`):

> A row of `n + m` parts is the pair of the row of its first `n` and the row of
> its last `m`, with its places renamed.

Flattening at `k` is that law applied on each side until both are the kernel's
`par` of the same three rows (before `k`, the inner row, after it), nested
alike. It is not built as one theorem: its statement needs a cast at each part,
and would not read as a sentence
(`subagents.kb/2026-12-08-025-a-row-is-the-pair-of-two-rows.md`).

### VIEWS_PLACED: a message in a part's place steps that part alone

`Tea.row_update_at`, `row_update_other`, `Tea/RowLaws.lean`; `click_first`,
`Checks/ViewInputs.lean`.

> A message at index `i` leaves part `i` in the state its own `update` gives,
> and every other part where it was.

That whoever shows a part's view gives what follows it in that part's place is
asked of the arena, and is no theorem of the library. `click_first` proves what
it buys, on a view that names its inputs, a kind the Python does not have
(`decisions.md`, D-020); `click_at` and `click_other` prove it of a row of any
length.

### NOOP and THINNING, in a place

`Tea.placing_step_elsewhere`, `placing_noop`, `run_placing`,
`placing_sampled_thins`, `placing_congr`, `Tea/PlacingLaws.lean`.

> At an event at another index, `InPlace(i, s)` gives nothing and keeps its
> state. Down a list of events it gives what `s` gives down the events at `i`
> and in no place. So where `s` gives nothing at an event of none of its
> sources, so does `InPlace(i, s)`; and `InPlace(i, Sampled(D, at=X))` gives the
> same at a stream as at one whose events at `i` and in no place are a thinning
> of it.

### PAR_RUN: the run of a row is its parts' runs, side by side

`Tea.Run_row`, `Tea/RowRunLaws.lean`; the right side is `sideBySide`,
`Tea/RowRun.lean`.

> At each event, the run of `MachineParallel(p0, ..., pn)` gives what the runs
> of its parts give, in the parts' order: each part's run stepped at the event
> as that part is given it, if it is at its index or in no place; and each
> output with what it caused at that part's index, beside what every part then
> holds and shows.

It is the statement of the Python's test
(`par_test.py::it_is_its_parts_runs_side_by_side`), for a row of any length and
every stream of events. The account states it for a pair (`un First`,
`un Second`); a pair is the row of two. Its proof is the one here that uses
`Classical.choice`.

### A parent of a row keeps the law

`Tea.parent`, `Tea.parent_congr`, `Tea/Parent.lean`.
`parent parts holds handed shows` is `/python/tea/derived/parent.py`'s
`Parent(parts, holds=, handed=, shows=)`, tentative there: the Python's
`Own | PartMessage` is the sum `Own ⊕ PM`.

> Parents of rows that no messages tell apart are not told apart: a parent reads
> of its parts only what their four functions give.

It was false of the `Parent` of `bf40c3c`, whose `holds` was given the row's
state; the Python mended it at `2fce49f`, on that finding.

The canvas of `TeaTrace/Canvas.lean` is written with it, as the Python's is, and
its traces replay as before.

### Law 7: a fast implementation gives what the definition gives

`Tea.sampled_hostStream`, `hostStream_of_noop`, `eachOf_hostStream_differs`,
`hostStream_rest`, `Tea/HostStream.lean`. `hostStream D xs` is the stream a host
that reads `D` gives of `xs`: each event not of `D`, each just after the latest
event of `D` before it. `Dense D xs` is the spec's premise: an event of `D`
comes before the first other event and between each two.

> `Sampled(D, at=X)` gives the same samples at the stream a host that reads `D`
> gives as at the stream of every event. So does a machine that gives nothing
> and keeps its state at each event of `D`. `Each(D)` does not: of `D1, D2, A`
> the host gives `D2, A`, and it gives one reading where it gave two.
>
> Of a dense source's stream, the stream the host gives after an event not of
> `D` is the stream it gives of the rest. So a machine started at its first
> state just after the same event of both streams is a machine at the heads of
> two streams of which the law holds. The same of a start just after a reading
> the host kept, the one just before an event not of `D`
> (`hostStream_rest_reading`).

The first two hold of any stream, dense or not, at the heads. The start anywhere
needs the premise: with `D` the class of `1` and `X` of `4`, of `1, 4, 4` the
host gives `1, 4, 1, 4`, and a sample started just after the first `4` gives
nothing at `4` and `Sample(1, 4)` at `1, 4`. The spec took the premise at
`394500c`, on this finding. Without it, `sampled_readFrom` says what holds
mid-stream.

## Replayed: the traces

`TeaTrace/`, by `lake test`. A trace is the records of a monitor of a program's
run as a tea machine (`Tea.running P`, the Python's `Running(program)`): what it
first holds and shows, and at each event the output of each call the run made.
Each program under `/spec/` is transcribed in `TeaTrace/`, branch for branch,
the Python beside it; the replay gives the Lean machine each recorded event and
compares what it gives with the record, as written on the wire.

- All seven traces under `/spec/*/traces/` replay, every record agreeing: the
  asker (13) and two side by side (17), the canvas (21, 19), the counter beside
  the book (13), and the two of `held-again` (17, 17). The second of those is
  refused by the run as it was before rule 5 changed.
- Traces generated from the Python (`TeaTrace/generate.py`, seed 0): 200 for
  each of six programs, 1200 files, **66222 of 66222 records agree**
  (2026-12-08, the Python at `2fce49f`). Their events include ones a program
  does not hold, and for a row events at each index, past its end and two deep;
  most files reach the canvas running and its help open, the book failing, and a
  sample dropped and taken up again.
- Not covered: no `Time` is drawn but the host's own readings, and the generator
  draws no placed event for a program that is not a row.

Nothing of the replay is proved. It is the check that the Lean's `Run`, `row`
and `placing`, which the theorems above are about, give what the Python gives.

## Checked against the Python

Each is an example Lean checks when it builds, its expected values printed by a
script from the Python and transcribed.

- `Tea/RunExamples.lean`: the nine programs `/python/tea/core/run_test.py` pins.
  At each event, every output of `Run` (what the call caused, what is then held,
  the view) is the Python's, and so is `begin`'s first output.
- `Tea/ChangesExamples.lean`: both cases of `/python/tea/core/changes_test.py`,
  the order the pump performs in, and eight more that reach every branch of
  `changes`. Each gives the Python's `Hold`, `Show` and causes, in order.

- `Tea/RowExamples.lean`: thirteen cases of the run of a row, against
  `python/tea/core/` (first at `aabeb8b`, rerun at `7876410`): pairs, a row of
  three, and pairs within pairs, of the programs above; events in no place, at
  each index, past the row's end, and two deep. Every output is the Python's,
  each cause, subscription and view with its place.

The Python's two tests that a value that is no value is refused have no
counterpart, since every Lean type here has an equality. RUN_TERM holds as the
account writes it: nothing in it was found false.
