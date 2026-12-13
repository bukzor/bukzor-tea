---
standing: open
cites:
  - measure/goals.md
  - measure/.claude/cost-of-change.md
  - measure/formalization.cost-of-change.plan.md
  - measure/clean-room/procedure.md
  - measure/clean-room/compare.md
  - measure/CLAUDE.md
  - measure/simpler.md#COST_OF_CHANGE
  - measure/simpler.md#ENABLES_FURTHER
  - audit.kb/judgments.kb/does-the-clean-room-adoption-hold.md
  - audit.kb/judgments.kb/what-is-this-for-and-when-is-it-done.md
---

# What is this for, and when is it done?

What it is for, you restated on 2026-12-12: a measure that guides
refactoring and redesign, used by unsupervised agents among others. Among
versions that all behave acceptably, the one with lower *cost of change*
is better (question 010).

When it is done is stated in both agents' plans, rewritten that night and
accepted by the coordinator. You have not ruled on the finish lines, so
this stays open.

- The scorer's: the share of refactors guided by the measure that lower
  the cost of change an agent then pays, on a benchmark the measure was
  not tuned on, with almost no case where one version *dominates* and the
  measure ranks it worse.
- The formalization's: the cost model stated, with three results you
  asked be made precise certified by test; every price explained as a
  cost of change, derived or measured, none fitted to verdicts; and each
  of your 28 verdicts re-read as a dominance or as a trade with a named
  weight.

## The route

The clean room's procedure, in five stages: definitions on paper; a
harness that measures an agent making changes, and its noise; a benchmark
of pairs and changes; the cheap measure, checked against the harness; then
letting an agent game the measure and adding each trick to the benchmark.

The coordinator's three conditions: the harness is piloted on a few pairs
before anything runs at scale, and its size and the choice of agent are
put to you as one question; the judged pairs are not altered; and where
agents contradict a verdict of yours, the pair is shown to you again in
disguise before anyone asks whether a goal is missing.

## What you will be asked

- Which agent, prompt and tools define the measuring, and how many runs.
- To judge the sealed packet of eleven pairs (question 078). No plan names
  a decision that turns on it.
- To re-read any pair where agents contradict you.
- To rule on each behaviour proposed as one you do not care about.

## Whether the adoption holds

The auditor's judgment, in its own record: mostly. The new goal gives the
prices a source, which is what your ruling on theory asked for. It finds
four faults in the route (question 050 has each):

- "No likely changes" fails for a whole against a split, and you have not
  been told, though you asked to be.
- The width weight would be measured from changes the procedure itself
  proposes.
- Your verdicts on trades cannot fail unless one weight is committed for
  all of them.
- The only check of the ground truth against you runs on the pairs most
  likely to fall below its noise.

It also finds that nothing turns on the sealed packet yet, and that it
loses nothing by waiting. Its brief on these is with the coordinator.

## What the auditor found before the goal changed

Its judgment predates the new plans. Of what it listed as held by no
plan, these still are: anything that derives a verdict from your remark
that simplifying moves make further ones easier, and a use of the measure
on a design in this repository.

## What would change it

Your ruling on the finish lines, or the pilot's result.
