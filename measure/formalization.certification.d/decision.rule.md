# What counts as one decision

> [!DRAFT] agent-authored 2026-12-12 by `simple-f11n`, vetoable. Fixed
> before any pair is scored by agents, as the owner's condition on unruled
> 010 asks (`../goals.md`, 2025491). The measure weighs every single-decision
> change equally (the owner, of 010: "yes, equal weight counts, pretty
> sure"), so the grain of a decision sets the weight, and is fixed here
> once, for every pair, from its requirements and not from either side's
> code.

A **decision** is one way the required behaviour could be otherwise, read
from the pair's requirements: its `spec.md` (written by `design-scorer`),
or, for a pair without one, the behaviour both sides share, stated the same
way. One decision is each of:

- **a value:** one constant the requirements state (a rate, a limit, a
  threshold, a width, a fixed text or format string, a separator). A value
  the requirements state once is one decision wherever either side uses it,
  so a change to it binds every public function whose required behaviour
  includes it;
- **a case:** one case the requirements tell apart, as its condition and as
  its outcome (two decisions), and the presence of a further case beside
  it (one decision per case analysis: "add a case");
- **an output:** the form of each result a public function must give, as a
  whole (one decision per function);
- **an input:** the form of each argument a public function must take (one
  decision per argument).

A **single-decision change** sets one decision to some other value and
leaves every other decision as it was. The changes of a pair are all of
its decisions, each changed once; the measure's weight is equal over them.

Not decisions:

- whatever the requirements leave open (a don't-care axis): how the code
  is laid out, which helper computes what, names not in the requirements;
- `spec.md`'s differences between the sides (its "Where the sides differ"):
  they are outside the comparison, which is under the shared requirements.
  Code that serves them still counts toward what a change must read or edit
  on the side that has it.

Where two readings of a requirement give different decisions, the finer
one holds (two decisions, not one), and the pair's notes say so.
