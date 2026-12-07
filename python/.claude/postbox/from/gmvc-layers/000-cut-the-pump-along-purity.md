# Cut the pump along purity

> [!DRAFT] agent-authored 2026-12-07 by the session `gmvc-layers`, sent at the
> owner's word: "please write a brief and send it to generalized-mvc-boss for
> consideration". A suggestion; nothing here is ruled, and nothing is built.
> Read at `1a870c7`.

## The owner's question

> Do we have an implementation of the formally-defined pump? That's the thing
> to measure, i'd think, as long as we have some confidence the optimized,
> less-formal pump is comparable (wanted: proof, or something, probably later)

It follows their statement of 2026-12-06, which the plan's peer notes record:
"at the formal desciption, yes, the state is fully in the program, if you
include any/all subscription machines. the state held by the pump is an
optimization to simulate those machines that 'would be' part of the program".

## What the tree holds

No such implementation. `tea/reference.py` (`Reference(P)`, a pure tea machine
over raw events) was that, from unit 022 until unit 031 deleted it, since the
pump then stepped the subscriptions' machines itself. So `Pump.take` is the
definition today, and it is written between four other jobs of the same
class: the queue and its re-entry, failure, the change of a level into a cause
(`apply`), and performing. `loop.step`, the function the spec calls pure, is
three lines that no rule of the pump lives in.

So there is one implementation, and it cannot be read, tested or measured as
a definition: `pump_test.py` (581 lines) reaches each rule through a host.

## The suggestion

Keep one implementation, and cut it where it stops being pure.

- A pure turn: handed the program's state, the machine of each subscription
  held, and one event, it gives the next state and machines, and one output
  per message the program was given (what was caused, held and shown). Rules
  2 and 5 of the pump, and "held is one rule", live here and nowhere else.
- A shell: the queue, a drain's re-entry, failure, and the performing of each
  output in order. It knows a turn, and no program or subscription.

Then the shell is comparable to the definition by calling it, and nothing is
owed a proof until the shell does something the turn does not (skipping a
machine at an event of none of its sources, say). At that point a
differential test over generated scripts is the "something", and a proof
later.

## Why I believe it separates

By reading, unbuilt. In `take`, every subscription's machine is stepped
before any message is given. Between messages the pump calls `apply` and
`perform`, and through a `Host` a performer reaches the pump only by
`append`: a drain asked for during a drain returns. So nothing performed
within a turn changes what the rest of the turn computes.

The strongest disconfirmer: unit 038's rule, that a failed pump's state "stays
what the last `step` that returned gave". A turn computed whole before
anything is performed would lose it. So the turn's grain is the message: the
shell takes each (state, output) as it comes, and performs it before asking
for the next. A probe that cannot keep that rule's test passing refutes this.

## What the owner would rule

- What the turn is: a function, or a tea machine over raw events as
  `Reference` was, which a monitor then wraps like any other.
- Where a level's change becomes a cause (`Hold`, `Show`): the shell, or a
  small machine of its own between the turn and the shell. It is the mirror
  of `Sampled`, which makes a level of edges.
- Whether `loop.step` survives the turn.

## How I would run it

A probe in `trash/`, as 030 and 040 were: the cut built, `pump_test.py`
split into the tests that need a host and those that do not, the traces
under `spec/` unchanged. Kept only if the tests of the pump's rules run with
no host, and `canvas.py` and `ask.py` read no worse.

## Why now

The owner's working measure of the design, since 2026-12-07, is what a reader
must resolve per part: what the part can tell apart of what it is handed,
times what it may give, with its state on both sides. A crude syntactic
scorer (`trash/measure/score.py`) rates `Pump` the heaviest part of
`python/tea` at every commit sampled since unit 010; it fell at units 012,
031 and 033 and rose at 036 to 038. The scorer is unvalidated beyond that,
and the owner is taking it up as a separate sprint.

It also bears on the composition ruling (040's `Par` adds a rule that a
result follows its cause's place): whether that rule is the turn's or the
shell's is a question this cut makes askable.
