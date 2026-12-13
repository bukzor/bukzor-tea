---
standing: supported
cites:
  - measure/goals.md
  - measure/CLAUDE.md
  - measure/simpler.md#COST_OF_CHANGE
  - measure/simpler.md#SIMPLER
  - measure/simpler.md#WAIST_OVERFIT
  - measure/simpler.md#CALLERS_UNKNOWN
  - measure/simpler.md#TESTS_READ
  - measure/simpler.md#ENTROPY_SERVES
  - measure/simpler.md#ENABLES_FURTHER
  - measure/formalization.md#COST_OF_CHANGE
  - measure/formalization.md#FOUNDATION
  - measure/formalization.cost-of-change.plan.md
  - measure/clean-room/design.md
  - measure/clean-room/procedure.md
---

# What does "simpler" mean here?

Since 2026-12-12 it means lower *cost of change*, by your ruling: "the
goal's name moves from 'simple' to lower cost of change". Among versions
that all behave acceptably, lower is better. Reading counts: a longer
codebase that is easier to read, understand and reason about is "simpler,
unquestionably".

What you ruled with it:

- Callers are always presumed unknown, so the measure must not depend on
  listing them.
- The measure must be computable with no human judge, cheaply, from the
  code. An agent actually making changes is the ground truth, and cheap
  counts are checked against it.
- No "likely changes" in its terms. You ruled this held by an equal
  weight over every single change of one decision, listed in advance:
  "yes, equal weight counts, pretty sure". Your reason for the
  requirement was cost: estimating likely changes "would be terribly
  complex".
- Every count comes from code, from the type checker and the syntax
  tree, and never from agents reading a prose rule. Until 2026-12-12 the
  formalization's counts were agents'. Those tables are now kept as test
  data for the code that replaces them.
- A function can justify itself by hiding its body, whatever its number
  of callers.
- Tests are read as both an assertion and a caller.
- Entropy measures stay only where they serve the goal.

Your earlier picture, sections joined by thin *waists*, you withdrew as
"an offhand comment" that had been "vastly overfit". Your remark that
simplifying moves make further ones easier stands in the scorer's ledger.

## What it meant in countable terms before

A model: a design's cost as a sum of *seven counts*, each at a *price*
fitted to 55 verdicts. It is a fit, and it failed its first test
(questions 020 and 075). The formalization now restates its ledger on the
new goal, and retracts what rested on the whole-codebase *premise*, on
thin waists, or on an entropy term that serves nothing.

## Why it stands as supported

The goal and each requirement are your rulings, taken down by the
clean-room session and filed in `measure/goals.md`. The cost model beneath
them is that session's draft, and nothing has been measured.

## What would change it

One of your verdicts on a pair where one side *dominates*, contradicted by
agents making the changes. The plan reads that as either a goal you hold
that cost of change leaves out, or a cost the measuring misses.
