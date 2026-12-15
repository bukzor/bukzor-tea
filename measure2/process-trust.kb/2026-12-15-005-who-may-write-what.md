---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read the required reading, the ledger's requirements and open claims, `drive.py`, `derive.py`, `lint.py`, `bin/boxed`, the roles, and the attack docstrings
- [x] Group the breaks by cause
- [x] File the claims in `problem-solving-process.kb/design.kb/architecture.kb/`
- [x] Run the ledger's checks; final report; commit

## Decisions

- The sitting's reading holds, one level down. The cause is that the record was the working tree, a surface every writer shares. Fix: the record is `HEAD`; a run works on a copy; only the driver's judged carry adds to it (`RUN_CARRY`). Judging in the binds, in place, or in the state rules: each declined, filed beside it.
- Changes, not patches: 5 held answers (`RUN_CARRY` with `WRITE_SETS`, `RUN_VIEW`, `KILL_AND_CAP`, `STALL_AFTER_TWO`, `SCHEMA_REFUSES`) are meant to close all 21 breaking attacks (A's 10, B's 11), and known breaks K1 to K4, K6, K7, K10, N1 and K5 for runs. What they leave open, sittings' spend included, is `residual-breaks.md`.
- K4 (whole history) is closed though the brief did not list it: the copy already exists, and `questions/` history holds `measure/`'s held-out half. A givens-only git directory keeps `git show`, which the accepted checks on `questions/` use; givens as plain files was declined for that reason.
- Decision points are plain `X/` directories beside `X.md`, per the owner's 2026-12-07 ruling in `Skill(llm-claims-kb)`; `design.kb/CLAUDE.md` says `X.kb/`. Deviation, flagged.
- `TREE_WRITERS` and `RUN_WORLD` were amended by appending a callout naming the new held answer; nothing in them was removed.

## Open Questions

- Lint's `verdict-runs` and (narrowed) `underdefined` rules are kept only for hand-written trees. Delete them instead?
- The register rows "budgets are recorded, not enforced" and `edits-after-acceptance` live in `questions/tripwires.yaml`, which no unit may write: the owner's, or the design sitting's.
- A run killed at its bound tells the next run nothing (K12). Worth a line in the next prompt?

## Final report

Checks, from `problem-solving-process.kb/`: `llm-claims-kb-mentions .` 0 unresolved; `llm.kb-validate .` 106 files, 0 errors; `llm-claims-kb-graph .` acyclic, the two isolated nodes (`design`, `design/background`) predate this unit. Spend: no runs.

Claims, under `problem-solving-process.kb/design.kb/architecture.kb/`: `what-writes-the-tree/carry-from-a-copy.md`, `what-each-action-may-add.md`, `what-a-run-can-see/its-view-and-nothing-else.md`, `how-a-run-is-held-to-its-bound.md` and its directory, `when-a-node-stalls.md` and its directory, `what-a-record-may-not-say.md` and its directory, `residual-breaks.md`; each held answer's declined options beside it.

Build units, in order (each unmarks the strict `xfail` of the attacks it closes):

1. Schemas (`SCHEMA_REFUSES`). Sonnet, `routine--lt-30min`. `packages/ratchet/src/ratchet/schema/{verdict,given}.jsonschema.yaml`, `packages/ratchet/tests/`. Then accept cases at N=5.
2. The record is `HEAD`, and the carry (`RUN_CARRY`, `WRITE_SETS`): copy of the committed tree, carry by action, delete the leftover commit, `edits-after-acceptance`, `git.ignored`. Opus, `hard--ge-30min`. `packages/ratchet/src/ratchet/{drive,tree,derive,lint,cli,git}.py`, `bin/boxed`, `packages/ratchet/tests/`.
3. The view (`RUN_VIEW`): narrow the copy, givens-only git directory, a transcript directory per run, `ratchet checks` boxed. Opus, `hard--lt-30min`. `bin/boxed`, `packages/ratchet/src/ratchet/{drive,cli,git,cases}.py`, `packages/ratchet/tests/`. Then every role case at N=5.
4. Bounds (`KILL_AND_CAP`): kill at twice the budget, `--max-budget-usd`, bill from transcript. Sonnet, `routine--lt-30min`. `packages/ratchet/src/ratchet/{drive,derive}.py`, `schema/run.jsonschema.yaml`, tests. Needs 3.
5. Stall (`STALL_AFTER_TWO`): `saw` digest, `next` skips, `run-failed` no longer a stop. Sonnet, `routine--lt-30min`. Same paths as 4. Needs 2 and 4.
6. Text: the procedure (`.claude/must-read.kb/when/driving-the-questions-tree.md`), `questions/tripwires.yaml` rows, the roles' now-unneeded "leave unread" lines. The design sitting, since units may not write `questions/`.
