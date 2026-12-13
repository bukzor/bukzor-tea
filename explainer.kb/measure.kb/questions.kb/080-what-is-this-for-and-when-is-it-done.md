---
standing: open
cites:
  - measure/goals.md
  - measure/.claude/cost-of-change.md
  - measure/formalization.cost-of-change.plan.md
  - measure/clean-room/procedure.md
  - measure/harness/PILOT.md
  - measure/formalization.md#OWNER_LOG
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
of pairs and changes; the cheap measure, computed by the scorer from the
code and checked against the harness; then letting an agent game the
measure and adding each trick to the benchmark.

Where it stands:

- The harness exists and its pilot ran, for under a dollar. Your small
  pairs sit below the size it can measure (question 050).
- The baseline measure is specified, for the scorer to compute.
- Your 28 verdicts are classed on paper, by agents, as dominance or
  trade. The classes agree with you on about half.
- Agents that counted or wrote specs and tests were stopped at your word.
- Nothing more runs until you answer one question, which the coordinator
  is to put to you: the agent that defines the measuring, the unit, and
  the size of the benchmark. The pilot's estimate for the benchmark is
  $460 at five repetitions.

## What you will be asked

- The one question above.
- To judge a packet of larger pairs, if the plan's answer to the noise
  stands.
- To re-read any pair where agents contradict you.
- To rule on each behaviour proposed as one you do not care about.

The sealed packet of eleven pairs still waits (question 078). No plan
names a decision that turns on it.

## Whether the adoption holds

The auditor's judgment, in its own record: mostly. The new goal gives the
prices a source, which is what your ruling on theory asked for. Of the
faults it found, three were settled in principle within the hour: you
ruled the equal weight, changes are to be listed and not proposed, and
one weight is fixed for all your trades before they meet your verdicts.
The fourth has since come true: the only check of the ground truth
against you sat on pairs below the noise.

## What the auditor found before the goal changed

Its judgment predates the new plans. Of what it listed as held by no
plan, these still are: anything that derives a verdict from your remark
that simplifying moves make further ones easier, and a use of the measure
on a design in this repository.

## What would change it

Your ruling on the finish lines, or the pilot's result.
