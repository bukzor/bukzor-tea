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
  - audit.kb/judgments.kb/does-the-clean-room-adoption-hold.md
  - measure/clean-room/procedure.md
  - measure/clean-room/split-test.md
  - measure/.claude/moves.md
---

# What is not known?

- Whether "no likely changes" can be kept. The auditor judges that it
  already fails for the question most of your verdicts ask, a whole
  against a split. The clean room's own example makes that "a bet on how
  wide changes tend to be", which is a distribution over likely changes.
  You asked to be told if it could not be kept. `measure/goals.md` still
  lists it as open, and no plan has reported it to you.
- What the width weight would measure. Changes are to be sampled partly
  by a model proposing them, and the weight read from agents' rankings
  over that sample. For a trade, the auditor finds, that measures the
  proposer's taste in changes.
- Whether your verdicts can test the new model outside dominance. Each is
  to be re-read as a dominance or as a trade with a stated weight. If
  each trade gets its own weight, none can fail. The auditor's remedy is
  one weight fitted across all of them and committed before any agent
  run.
- Whether measured cost of change can tell small programs apart. The
  clean room puts at about 40% the chance that noise leaves the measure
  defined only above some size. Your 28 pairs are 8 to 16 lines, and
  re-reading them against agents is the one place the route checks its
  ground truth against you. If the floor lies above them, nothing does.
  A pilot is to find out first.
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
