---
label: DECISIONS
standing: agent
why:
  - ../claims.md
  - findings.md
stale-when: >-
  a decision is ruled; its file is then rewritten to state the answer.
---

# Decisions: the questions the user rules on

A **decision** is a question with at least two contending answers. Each
answer is a **candidate**, one file in the decision's own collection. A
candidate the agents recommend is the **front-runner**: it alone is
signed `agent`, and every other candidate is `open`. A decision with no
front-runner says what evidence would produce one.

> [!DRAFT] agent-authored 2026-11-27, vetoable

Every decision is `open` until the user rules. To rule, the user edits
only the decision's file: a `> [!@bukzor]` quote in its Ruling section,
in any words. A later agent then makes the files agree with the ruling:

- the decision's `standing:` becomes `user`, and its body is rewritten
  to state the answer and why;
- the chosen candidate becomes `standing: user`;
- each other candidate gains `verdict: rejected` and `standing: user`,
  and stays on file, so that nobody proposes it again without the
  evidence that it lost.

The spec's D1 to D4 are decisions here, under names that say what they
decide. So are the questions the spikes raised that the spec does not
ask. A question that turned out to have only one live answer is not a
decision; it is a spec amendment.

The decisions are not independent. Reply routing (the spec's D1) fixes
the message envelope and what subscription identity can compare, so it
is the one to rule first. Each decision's `why:` names the decisions it
waits on.
