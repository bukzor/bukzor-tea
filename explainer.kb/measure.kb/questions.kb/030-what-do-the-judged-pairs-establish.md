---
standing: supported
cites:
  - measure/formalization.md#SEVEN_ADMIT
  - measure/formalization.md#FOUR_NEEDED
  - measure/formalization.md#JUDGE_FORCES
  - measure/formalization.md#THRESHOLDS_DECIDED
  - measure/formalization.md#MOST_DOMINATED
  - measure/formalization.md#HELD_OUT
  - measure/formalization.md#BUNDLE_FORCED
  - measure/formalization.md#GLUE
  - measure/formalization.md#UNTOLD_COUNTS
  - measure/formalization.md#STRUCTURE_COUNTS
  - measure/simpler.md#JUDGED_SEPARATED
  - measure/formalization.rebuild.md
  - measure/test/examples/held-out/VERDICTS.md
  - measure/formalization.md#EIGHT_PREDICTED
  - measure/simpler.md#JUDGED_WITH_CALLERS
  - measure/simpler.md#AGENTS_READ_WHOLE
  - measure/formalization.md#PRICE_CONE
  - measure/CLAUDE.md
---

# What do the judged pairs establish?

This answer is of the 55 the model was fitted to. Twelve are yours, small
ones you judged on 2026-12-11. The first 43 are not: agents wrote their
labels, blind agent judges kept them, and you have not ruled on them. The
ten you judged on 2026-12-12 are in questions 075 and 077. All 55 are counted blind, by two counters of each kind. Your
two "unclear" ties are left out of every result.

Established under every combination of the counts:

- Four things cost: a *case*, a *traced fact*, a bundle, and a choice
  passed at a call. Without any one of them fewer pairs are ranked.
- A bundle costs more than two *parts*, two *uses* and a case together. So
  two things that share nothing are simpler apart with no user, and with
  up to two users that need both.
- A traced fact costs more than a use, and two cases more than a use.
- Three *thresholds* are decided at their smallest instance: merging two
  unrelated parts costs; a cut that one user crosses pays; lowering a rule
  behind a flag that two of three users want costs.

The second of these rests on a counting rule amended after your verdicts.
By the first rule, each blind counter read a function that computes two
rules and adds the results as one job, and nothing favoured splitting it.
The amended rule says a step that only combines finished results joins
nothing, so the function holds two jobs, a bundle. Its examples were
written before anything was recounted, and two fresh counters recounted
all 55 blind. Without the two splits it was written for, the other pairs
require only that a bundle costs more than a part and a use.

Its first test went against it. On 2026-12-12 you judged pairs built
after the rule was frozen, as the whole codebase, and chose the whole at
every split, narrowly (question 075). One of them, a product of two
results, is counted as one of the two splits above with the sides turned.
You judged the twelve with callers presumed and these as the whole
codebase (question 077). The agents who judged the 43 read them as the
whole codebase too, by your account and by the reasons they wrote. So the
verdicts given with callers presumed are your twelve alone.

Not established:

- Whether splitting inside one concern pays. The one pair that seemed to
  price it, three cases by three, is by the amended rule a separation of
  two concerns.
- Whether a part in itself costs anything.
- When sharing a rule, or making two special rules one, pays at two
  instances. These are your two "unclear" ties.

## Why the first 43 said so little

About half of the pairs judged unequal are *dominated*: the simpler
side has no more of anything, so they are ranked rightly at any prices.
The twelve new ones were each built at a threshold, and they decided what
the 43 had left open.

## Why it stands as supported

Each statement is checked by a test under each combination of the *blind
counts*. It is not settled: 43 of the 55 verdicts are agents' and not
yours, and a pair may be judged again where a theory committed beforehand
says its verdict is in error.

## What would change it

- A pair rejudged, or a count corrected.
- A pair that separates two concerns, judged after the amended rule has
  committed to its count.
