---
standing: supported
cites:
  - measure/formalization.md#BUNDLE_FORCED
  - measure/formalization.md#GRAIN_UNMODELLED
  - measure/formalization.md#GLUE
  - measure/formalization.md#SEPARATION_ALWAYS
  - measure/formalization.md#THREE_REFUTED
  - measure/simpler.md#NAME_TELLS
  - measure/simpler.md#NAME_FLOOR
  - measure/simpler.md#TOLD_READABLE
  - measure/simpler.md#TIE_UNCLEAR
  - measure/formalization.md#PRICE_CONE
  - measure/simpler.md#SPLIT_SEPARABLE
  - measure/formalization.role.kb/state.md
  - measure/test/examples/held-out/VERDICTS.md
  - measure/test/examples/held-out/packet/verdicts.md
  - measure/simpler.md#JUDGED_WITH_CALLERS
  - measure/formalization.md#EIGHT_PREDICTED
  - measure/formalization.md#UNSEEN_CALLERS
  - measure/simpler.md#AGENTS_READ_WHOLE
  - measure/simpler.md#READ_FOR_ONE
  - measure/simpler.md#WORLD_PREMISE
  - measure/goals.md
  - measure/harness/PILOT.md
  - measure/formalization.md#OWNER_LOG
  - audit.kb/judgments.kb/does-the-clean-room-adoption-hold.md
  - measure/clean-room/procedure.md
  - measure/clean-room/split-test.md
  - measure/.claude/moves.md
---

# What is not known?

- What the ground truth is to be. The harness took the tokens an agent
  reads and writes as the cost of a change. Two pilots found that mostly
  noise: larger programs did not help, since the noise grew with the
  code, and only more repetitions did. On 2026-12-12 you called the
  process "bunk, ill-conceived", to be rethought. Your own proposal is to
  ask for the same change on several versions and measure how much change
  occurred, in tokens, lines and names. On the first pilot's runs that
  measure has almost no noise and shows no difference between the sides
  of any pair, so by itself it would not see what must be read to make a
  change safely.
- Whether your small wholes hold a goal the cost model lacks. On paper,
  every small whole you chose as the whole codebase is cheaper to change
  split, by both classifiers. Either KISS values something an equal
  weight over changes leaves out, or the paper estimates are wrong. Only
  agent runs can tell, and at that size they cannot.
- What one number of callers fits your trades. On paper none ranks every
  trade you judged with callers unknown.
- How your verdicts given as the whole codebase now count: the eight, and
  one of the six. The goal drops their *premise*.
- Why any price is what it is. Two explanations failed their tests, and
  the third, cost of change, is unmeasured (question 020).
- Whether you agree with the first 43 verdicts. They are agents', and
  most of what the model's prices rest on.
- What the amended rule for counting bundles is worth. It says a step
  that only combines finished results joins nothing. It was written after
  your verdicts on the two splits it ranks, and both verdicts it then
  forced on new separations were wrong (question 075).
- When separation pays. You suspected always. As the whole codebase you
  have now judged one separation narrowly worse and one, at three users
  needing both, no clear difference. In the model "always" needs a use to
  cost nothing, and then a *waist* is free whatever crosses it, which is
  against your picture of thin waists.
- Whether a part in itself costs.
- What your two "unclear" ties mean. You ruled that a tie means "no clear
  difference" and not an equal score. The formalization now reads a tie
  as a difference smaller than the least clear one. Read so, those two
  ties still fit no prices under one of the two structure counts, and
  they stay left out.
- Names. Code with its names replaced by letters differs in nothing
  counted, and you judged it worse. The scorer's ledger now holds that a
  name too short to pick out what it names is an untold fact at each use,
  and that nothing countable shows a name does tell. You hold, as a
  working hypothesis, that "told" means readable in place; the scorer
  today counts a fact as told only where the type checker certifies it.
  Nothing yet counts "readable in place", and pairs of names judged blind
  are owed to test it.
- Sections. Every count is made per function, and your picture is of
  sections that may hold many. Nothing models how functions group, and
  every judged pair is a single module.
- Whether the finish line the formalization's agent now names is the one
  you want (question 080).

## Why it stands as supported

Each item is stated in a ledger, in the formalization agent's state, or
in the record of the eight pairs.

## What would change it

Any of these closed by a ruling of yours, a judged pair, or a principle.
