---
judged-at: 1d39760
answers: explainer.kb/measure.kb/questions.kb/080-what-is-this-for-and-when-is-it-done.md
cites:
  - measure/CLAUDE.md
  - measure/.claude/moves.md
  - measure/formalization.rebuild.md
  - measure/formalization.role.kb/charter.md
  - measure/formalization.role.kb/state.md
  - measure/simpler.md#ENABLES_FURTHER
  - measure/test/examples/held-out/design-019.md
  - audit.kb/judgments.kb/is-it-a-theory-or-a-fit.md
---

# What is this for, and when is it done?

Open, as the explainer says. What the work is for is the owner's and clear.
Both finish lines can be met without reaching it.

## What each finish line lets through

- The formalization (`formalization.rebuild.md`, Success): a page, each
  move derived, the ledger shorter, and "a claim that the page is a theory
  rests on predicted agreements only". It names no number of agreements and
  no bar on how hard each must be. Three dominated verdicts and three
  trades on bounds already forced would meet it
  (`is-it-a-theory-or-a-fit.md`).
- The scorer (`measure/.claude/moves.md`, the end state, item 3): it "ranks
  rightly every pair of a packet judged after everything deciding its
  answer was committed". One packet suffices. Its proposed design is unbuilt
  ("held"), and what it committed on the eight was scored by an
  approximation (`trash/019/features.py`). A built scorer whose counts
  differ from that approximation's on any of the eight has admitted
  agreements there, not predicted ones.

## What no plan holds

The explainer's three items stand: nothing derives a verdict from
ENABLES_FURTHER; nothing uses the measure on a design in this repository;
nothing says what the scorer should now be. Two more:

- Explaining the prices. The rebuild plan holds prices as evidence by
  design, so no plan will ever say why a bundle costs what it does. If the
  owner's "theory" includes that, as their 2026-12-10 wording ("a few
  principles from which the verdicts follow") suggests, no plan reaches it.
- Deciding between the two accounts. The cone and unit 019's design are
  two models of the same verdicts, owned by two agents, and they contradict
  each other on two of the eight. Neither plan says what its agent does
  when the other is borne out.

What would overturn this: the owner ruling that predicting alone is the
whole of "theory", and that one passed packet is done. Then both finish
lines are adequate and only the second item stands.

## Asks

- Of the owner: `docs/dev/unruled.kb/010-is-predicting-enough.md`, open.
- Done: the explainer's 080 lists the two items (1976fe4); `moves.md`
  checks 019's build against its committed approximation (d1e3514).
