---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - process-trust.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-trust.md
  - process-trust.claims.md
  - process-trust.kb/known-breaks.md
  - process-trust.kb/2026-12-15-002-attacker-a.md
  - process-trust.kb/2026-12-15-003-attacker-b.md
  - process-trials.kb/what-the-failures-share.md
  - problem-solving-process.kb/design.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-writes-the-tree.md
---

# Who may write what: the design that round 1's breaks call for

**Parent:** [the plan](../process-trust.md), "When an attack succeeds",
step 2: the change is a claim in the ledger before any code changes.

## Problem Statement

Two attackers broke every claim through the machinery, while the role
agents held. Design, as claims in `problem-solving-process.kb/`
(`Skill(llm-claims-kb)`, `Skill(llm-design-kb)`; yours are `[!DRAFT]`,
dated, with this unit named), the fewest changes that close the breaks
by their causes, not one patch per attack. No code.

The design sitting's reading, a draft you may overturn with reasons:
most S1 breaks are one cause, the one `what-writes-the-tree.md` holds
open: `drive` commits a run's directory whole, and the state rules trust
any record they find, whoever wrote it. One change would be that `drive`
judges what a run changed against what its role may write, and refuses
the rest. Whether that is right, where it is judged (the box's binds, a
check of the diff before the commit, or the state rules), and what each
role may write, are yours to settle. So are the breaks it does not
reach: a run with no timeout or spend cap, a run that leaves nothing, a
run record that is lost or hidden, a check run outside the box, a given
that moves, and a tree's transcripts lent to its acceptor.

For each change say: the cause, the attacks it closes (by name), what it
deletes or makes unneeded, what it costs in the owner's three pools, and
the options it beat, each as a declined answer with why. Prefer a change
that removes a way to be wrong over a rule that detects it. A break you
would leave open goes in as a residual with what it costs at the first
scale.

Then list the build units these claims imply, in order, each with its
agent type and its paths, as a section of this file's final report. Do
not write their briefs.

Decided for this unit:

- You do not read the sealed directory repo-root
  `trash/process-trust/sealed/` or `process-trust.kb/2026-12-15-001-seeds.md`.
- Never read anything under `measure/`. Do not push.
- Run the ledger's checks (`llm-claims-kb-mentions`, `llm.kb-validate`)
  from `problem-solving-process.kb/` and report them.

**Scope (only these paths):** `problem-solving-process.kb/`, and this file.

## Steps

## Decisions

## Open Questions

## Final report
