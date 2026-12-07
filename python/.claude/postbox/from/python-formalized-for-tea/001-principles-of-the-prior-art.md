# The design beside its prior art: principles honored, missing, and our own

From the session `python-formalized-for-tea`, 2026-12-07, at the owner's
request ("find a good place to record your findings"). For the coordinator,
whose ledger these would enter. **Standing: this session's claims**, from its
knowledge of the prior art and its reading of `python/` and `spec/` at
`ab3385c`; none checked against a source but the tree. The owner's words are
quoted and marked. What is owed for each is filed where its work lives, and
named under it here.

The prior art read against: the synchronous languages (Lustre, Esterel,
SCADE), Cycle.js, Yampa, algebraic effects (Koka, OCaml 5, Unison),
trace-based verification (interaction trees, CompCert, CakeML), deterministic
replay (Temporal, FoundationDB's and TigerBeetle's simulators), TLA+ and I/O
automata, Elm, and the BEAM, both as it is and as it would be if each process
were a tea machine.

## What the prior art shares, and whether we honor it

> [!@bukzor] 2026-12-07: "principles we're not honoring: we should strongly
> consider honoring them, especially where it move runtime indeterminism to
> type-checks."

1. The program is a deterministic function of its input history; all
   nondeterminism arrives as input. **Honored.**
2. Effects are data, interpreted outside the program. **Honored**: `Hold` and
   `Show` included.
3. Meaning is the visible trace; equivalence is a relation on traces.
   **Honored**, since a monitor writes no state.
4. Composition is an operation: the composite is the same kind of thing, and
   swapping a part for an equivalent one provably gives an equivalent whole.
   **Not honored for tea machines.** The kernel has it; tea machines "compose
   by hand", so no law can be stated. Filed:
   `../../../todo.kb/2026-12-07-000-Composition-is-an-operation.md`.
5. Logical time is explicit: a defined instant, a rule for what is
   simultaneous, and time as an input. **Partly.** A program's messages depend
   on how its events were batched (the fifth review). In flight: unit 034,
   `../../../rationalize.kb/2026-12-06-034-the-host-does-the-sampling.md`.
6. The interface is closed and declared, and the fit of program and
   environment is checked. **Partly.** A program's messages and causes are
   types; that a host has a performer for each class of cause is a `KeyError`
   at run time. This is the one that moves a run-time failure to the type
   checker. Filed: `../../../todo.md`.
7. Assumptions about the environment are stated. **In prose only**: the spec
   says what a host does. Filed: the formalization todo's Ideas.

## Principles of ours that the prior art lacks

> [!@bukzor] 2026-12-07: "'hindering' princples: consider cost/benefit of
> dropping or pushing to a deeper/higher level of abstraction. we can lean on
> prior art to find a range of other options."

- What a program is given is a function of its state, and a message is given
  only if held at its turn. Elm has the first half; no rigorous system has
  either. **Helping**: no subscribe or unsubscribe exists to forget. Its cost
  is an interface that changes at run time, which is why principle 6 is only
  partly checkable.
- A subscription is a mealy machine, declared as a value, which a host may
  implement itself. **Helping**: it is what made sampling general.
- A cause only causes; nothing pairs a result with what caused it.
  **Helping**: tags, `pending` and most of the old loop's laws went.
  Correlation moves up into the program, which is its level.
- An event is an instance of its own class, with no mapper. **Hindering,
  unprobed**: it stands in the way of principle 4. A message is given by
  value, so two instances of one part that both cause `Double` cannot tell
  their `Doubled` apart, unless the cause carries a name and its performer
  echoes it. Filed with principle 4, as that plan's first step.

## The BEAM, sorted

> [!@bukzor] 2026-12-07: "Bringing higher-level concerns into a lower-level
> system that can already be addressed at a higher level is not an addition of
> capability; it's a conflation of responsibility. You must distinguish 'no
> story for' into two groups: 1) not built yet 2) missing support."

Not built yet, and expressible with events and performers as they are: failure
as a message; supervision and restart; many programs at once; deferring a
message in place of dropping it. Filed as options: `../../../todo.md`,
"Later".

Missing support, one thing: what a pump does when a function stated to be
total raises. Only the pump can catch it, and neither the spec nor
`python/tea/pump.py` says. Filed: `../../../todo.md`.

## Heading

Toward the synchronous languages, which the kernel already resembles: take
principle 4. Not toward the BEAM: what it has that we lack is policy above the
machine.
