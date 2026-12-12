---
standing: supported
cites:
  - measure/formalization.moves-derived.md
  - measure/formalization.md#BUNDLE_FORCED
  - measure/formalization.md#THRESHOLDS_DECIDED
  - measure/formalization.md#GLUE
  - measure/formalization.md#SEPARATION_ALWAYS
  - measure/simpler.md#JUDGED_SEPARATED
  - measure/simpler.md#SPLIT_SEPARABLE
  - measure/simpler.md#ENABLES_FURTHER
  - measure/simpler.md#THIRD_DESIGN
  - measure/test/examples/threshold-judging/VERDICTS.md
  - measure/test/examples/held-out/VERDICTS.md
  - measure/test/examples/premise-test/VERDICTS.md
  - measure/simpler.md#JUDGED_WITH_CALLERS
---

# When does each move pay?

What your verdicts decide, each at its smallest instance and no further.
The first two depend on the *premise* (question 077).

- Cut, and its opposite, fold. With callers presumed, two *concerns* that
  share nothing are simpler in two parts than in one. This held with no
  user, with each user needing one, and with one user needing both. As
  the whole codebase, with three users needing both, you found no clear
  difference.
- Split a part whose rules are tangled. With callers presumed or stated,
  splitting was plainly simpler at two cases by two, two by three and
  three by three. As the whole codebase the whole was simpler at two by
  two and three by three, narrowly, and once clearly.
- Name a value used at one site. The named side was simpler, narrowly.
- Tell a fact where it was left to trace. An annotation was plainly
  simpler, and worth more than three *uses*.
- Share a rule in place of restating it. For a rule of two cases, a tie at
  two users and plainly simpler at four.

What they leave open:

- Lower a rule behind a flag that two of three users want: you called
  keeping it in the two roughly equal, slightly ahead.
- Two special rules against one general rule: you called it a tie, and
  unclear.
- How any of these changes with size. Each verdict is one small instance.

## Principles read from your verdicts

These are the scorer agent's reading, in the same file as the verdicts,
and you have not ruled on them.

1. Untangling simplifies at any size and whatever users need. The cost is
   the tangle, and a seam between separable concerns is nearly free. Your
   verdicts of 2026-12-12 go against this where the code is the whole
   codebase.
2. Told beats inferred.
3. Abstraction pays from about three instances. At two you called ties,
   and then said of them "my bad habits may be leaking in": the rule of
   three would decide both against the generalization. The pairs stay
   filed as ties.
4. Mixing a concern in behind a flag is worse than restating it.
5. A part pays when it separates something. A part that wraps one
   expression for one user is indirection, and costs.
6. A verdict is relative to the whole program.

## The principle you gave for all of them

Yours, 2026-12-11, of the moves you judged simpler: "The deeper unifying
principle is that these moves all make further simplifications easier to
see, implement."

The scorer's ledger proposes, unruled, that this needs nothing new in a
measure, so long as no move's gain is hidden from it: the next
simplification is then found by trying moves.

## What the model makes of them

The formalization's model reproduces the ones decided by 2026-12-11, by
every blind count. It reads each split of a tangled rule as a separation
of two concerns, by a counting rule amended after your verdicts (question
050). It got both of its forced verdicts on a separation wrong on
2026-12-12 (question 075), and it does not see the premise.

## Why it stands as supported

The decided items are your verdicts, each called plain. Your principle
says what they share. Nothing yet derives the verdicts from it; the theory
that derived a different set was refuted.

## What would change it

- A larger instance judged the other way, or the same instance under the
  other premise.
