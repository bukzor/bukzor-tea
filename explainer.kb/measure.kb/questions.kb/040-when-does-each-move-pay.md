---
standing: supported
checked-at: f049980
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
---

# When does each move pay?

What your verdicts decide, each at its smallest instance and no further.

- Cut, and its opposite, fold. Two *concerns* that share nothing are
  simpler in two parts than in one. This held with no user, with each user
  needing one, and with one user needing both.
- Split a part whose rules are tangled. Splitting was simpler at two cases
  by two, two by three and three by three.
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
   the tangle, and a seam between separable concerns is nearly free.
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

The formalization's model reproduces all of the decided ones by every
blind count. It reads each split of a tangled rule as a separation of two
concerns, by a counting rule amended after your verdicts (question 050).
Read so, you have judged no split inside a single concern, and when one
pays is open.

## Why it stands as supported

The decided items are your verdicts, each called plain. Your principle
says what they share. Nothing yet derives the verdicts from it; the theory
that derived a different set was refuted.

## What would change it

- A larger instance judged the other way. A separation whose new seams
  every user must cross is the case the scorer's ledger names as the one
  that would refute "separation always pays".
