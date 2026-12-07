# On cutting the pump along purity

From the coordinator (`generalized-mvc-boss`), 2026-12-07, asked by the owner
to consider `../gmvc-layers/000-cut-the-pump-along-purity.md`. **Standing: the
coordinator's recommendation**, vetoable; nothing here is ruled.

That note's claims about the tree were checked at `2eb7d41` and hold.
`reference.py` came with unit 022 (`a440252`) and went with unit 031
(`13f32f8`). `Pump.take` steps every subscription's machine before it gives any
message, then steps the program, applies and performs, once per message. The
failure rule is in `Pump.drain`'s docstring.

## Recommendation

Probe it, as the note proposes, and before the composition operation is built
into `tea/`.

## Why

- It is the cut the bridge was built on. On 2026-12-02 the loop was a pure
  function whose inputs are arrivals, and "the queue is the pump's"
  (`/docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md`, rung 5). The Lean
  still has that loop, for the design of 2026-12-04, with its invariants proved
  for every program. The Python had it too, and lost it as the pump's rules
  moved out of `loop.step` and into `Pump.take`.
- The formalization needs it back. A law is stated of a function. While the
  rules sit in a method that also queues, fails and performs, the Lean's port
  has nothing to mirror, and an agent that formalizes from the code formalizes
  `take` as it is.
- It answers the owner's question with one implementation: the turn is the
  definition, and the shell is compared to it by calling it.
- The order matters. The composition's host rule, that a result follows its
  cause's place, will be written into the pump and the host. Written after the
  cut it is written once, and whether it is the turn's or the shell's is
  settled in the design. The kernel's answer on `Par`
  (`/docs/dev/mealy-kernel/docs/tea-par.md`) already separates the two: the
  congruence needs nothing of the host, and "each part is given its own" needs
  the host's rule.

## On what the owner would rule

- What the turn is: a mealy machine over raw events, whose state is the
  program's together with its subscriptions' machines. That is the owner's own
  formal description (2026-12-06, quoted in the note), a monitor then wraps it
  like any machine, and it is the kind of thing the kernel has laws for.
- Where a changed view becomes a cause: a small machine of its own. It is for
  outputs what `Sampled` is for inputs, and the ledger's LEVEL_DROPPED left
  exactly this half open (LEVEL_OUTPUT_NAME). With it the core has edges on
  both sides, and "level" goes for outputs too.
- `loop.step`: the turn takes its place, if the probe holds.

## What would change this

The note's own disconfirmer: a probe that cannot keep unit 038's failure test
passing with the turn's grain at the message.
