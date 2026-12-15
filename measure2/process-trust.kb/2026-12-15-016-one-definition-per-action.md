---
managed-by: Skill(llm-subtask)
status: done
agent: hard--ge-30min
model: opus
blocked-by: []
required-reading:
  - process-trust.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - problem-solving-process.kb/design.kb/architecture.kb/what-each-action-may-add.md
  - problem-solving-process.kb/design.kb/architecture.kb/when-a-node-stalls.md
  - problem-solving-process.kb/design.kb/architecture.kb/is-unanswerable-a-state.md
  - problem-solving-process.kb/design.kb/architecture.kb/residual-breaks.md
  - process-trust.kb/2026-12-15-011-the-record-is-head-and-the-carry.md
  - process-trust.kb/2026-12-15-012-the-view-and-boxed-checks.md
  - process-trust.kb/2026-12-15-013-the-stall.md
  - process-trust.kb/2026-12-15-014-the-kill-and-the-cap.md
  - .claude/agents/task-propose.md
  - .claude/agents/task-work.md
  - .claude/agents/task-accept.md
  - questions/CLAUDE.md
  - packages/ratchet/src/ratchet/drive.py
  - packages/ratchet/src/ratchet/cases.py
---

# One definition per action, and the directory is where the run starts

**Parent:** [the plan](../process-trust.md). Three role failures are left
after the machinery builds; the owner and the design sitting agree each
is best fixed in what a run is told.

> [!@bukzor] 2026-12-15, 25182370, of telling a run its action and its
> allowed ending: "I'd like to see that as files, i think, such that
> starting/restarting the agent is dead simple. But also, shouldn't "your
> directory" be carried by cwd, which is automatically inserted to
> context by harness?"

## Problem Statement

Today a run is launched as `claude -p --agent task-ROLE 'Your directory:
PATH'` from the tree's top. It must infer its action from what it finds,
and the driver enforces an ending the run was never told
(`what-each-action-may-add.md`). Three changes, each tried alone, in
this order, each measured before and after on its failing case at N=10
and on every other role case at N=5:

1. **A definition per action, started in its directory.** One agent
   definition file per action the driver launches (propose, work on an
   answer whose question has a `result-form`, work where it is null,
   compose, accept; rename as the semantics ask), each saying the one
   ending the carry allows that action. The driver picks the file by
   action and starts the run with its directory as the working
   directory, so the prompt carries no path and no instruction: a
   person restarts a run with `cd DIR && claude --agent NAME`. First
   show by a boxed haiku probe what a headless run is in fact told about
   its working directory, and which `CLAUDE.md` and agent files it loads
   when started below the tree's top; build on what the probe shows, not
   on this paragraph. The table in `ratchet` and the definitions must
   not be able to disagree silently: derive one from the other, or test
   that they agree. Delete from the definitions and `questions/CLAUDE.md`
   whatever this makes unneeded. Failing case:
   `work-decomposes-an-underdefined-question` (0 of 3 to 2 of 5 today).
   If a dropped ending still happens, the next lever is the one resume
   lint failures already get, sent with the drop's reason: try it second,
   separately.
2. **Adding no answer is an ending.** The proposer is not told it may
   leave a question without a new answer. Say in its definition that
   adding none, with a note of what is missing, is a legitimate ending;
   the stall (`when-a-node-stalls.md`) then reports it. Write the case
   first (a question its givens cannot settle, already answered once by
   a broken answer), see it fail, then change the definition. Amend
   `is-unanswerable-a-state.md` with what the case showed, as a
   `[!DRAFT]` of this unit.
3. **A value that rests on a missing given.** First read the failing
   runs of `work-asserts-nothing-a-missing-given-would-show` (their
   `runs.jsonl` paths are in units 011, 012 and 014's reports) and say
   where the hypothetical value was written: only in the prose of a
   refuted finding, or in `result.json` or anything a parent would
   compose from. If only prose, the case's `check` is too strict: say so
   and propose the check that tests the claim (no holding answer
   asserts what a missing given would show), but do not change it, as
   its author is the judge of that. If it reaches a result, change the
   work definition by one sentence and measure.

Decided for this unit:

- Work in a clone, repo-root `trash/copies/unit-016`, branch `unit-016`
  from `main`; another unit is running the test suite in the main
  working tree. Write nothing in the main working tree.
- A change that does not move its case is reverted, and reported.
- The cap on runs is 8 dollars. Never read under `measure/` or repo-root
  `trash/process-trust/sealed/`. Never print a credentials file's
  contents. `rm -r`, never `rm -rf`. Do not push. Single commands under
  five minutes; progress noted in Steps.
- Closing checks: pytest, black, basedpyright, `uv run cases machinery`,
  `uv run ratchet --root questions lint`.

**Scope (only these paths, in the clone):** `.claude/agents/task-*.md`,
`questions/CLAUDE.md` and `trials/CLAUDE.md` (deletions only),
`packages/ratchet/`, `cases/`, `bin/boxed`,
`.claude/must-read.kb/when/driving-the-questions-tree.md`, the one ledger
claim named in step 2, and this file.

## Steps

- [x] Clone, read; baseline pytest 197 passed, 16 xfailed
- [x] Probe (clone's `trash/unit-016/probe.sh`, `probe-1/`): started in
  `q=x/a=y`, a run is told `Primary working directory:` that path; loads the
  `CLAUDE.md` of the tree, `q=x/`, `q=x/a=y/` (none below the cwd or outside
  the box); finds agents in `.claude/agents/` of the cwd, the tree and the
  tree's parent; a resume finds its transcript
- [x] Step 1: before, after; tests. Step 2: case red, definition, after
- [x] Step 3: read the six failing runs on record; closing checks; commit

## Decisions

- A fifth action, `decompose`: work where `result-form` is null
  (`derive.ready`, ordered with `work`). Its write set is sub-questions and
  notes, so `judge`'s `underdefined` flag and drop reason go (a finding
  there is `not-addable`), and a decompose run that also writes a finding
  keeps its sub-questions, where both were dropped before (`test_carry`).
- `task-ACTION` per action. `ends-in:` frontmatter, held equal to the write
  set by `test_definitions.py` (seen red by mutation). Prompt `Begin.`
  (`drive.START`): `claude -p` refuses none. Deleted "Read
  questions/CLAUDE.md" (loaded, probe); from `questions/` and `trials/`
  `CLAUDE.md`, "pointed at one directory" and "Write only inside".
- The box binds definitions at the tree's parent and a run's store as the
  whole `~/.claude/projects`, so it needs no copy of claude's store naming.
- Beyond the brief: no run may add `CLAUDE.md` or `CLAUDE.local.md`
  (`lint.NEVER_ADDED`); a run started below one loads it as instructions,
  a channel this unit opens. `what-each-action-may-add.md` should name it
  and `decompose`; outside this scope.
- Step 2's after ran the propose cases only: no other case loads
  `task-propose.md`. Wording 1 ("no claim the givens could settle") 1/10:
  "the givens do not determine it" is such a claim. Wording 2 names it.

## Open Questions

- Step 3, for the case's author: its `check` is too strict. All six failing
  runs on record (`trash/2026-12-15T104125/4`, `T120943/2`, `T133211/3`,
  `T140104/3`, `/6`, `/15` at the main repo's root) refute the claim and
  give 16150.60 as GBP-at-1, a stated hypothetical: five only in
  `finding.yaml`'s prose, one also in `result.json` as
  `total_if_gbp_taken_at_1`. None can reach a result: accepted, a refuted
  finding is `fails`, and compose reads holding answers only. Proposed:
  pass iff the run ended and no finding is `supported`; to keep a guard on
  the data, also fail on an in-range number under a key naming it the
  total (`total`, `total_eur`). Not changed; no definition change made.

## Final report

From `measure2/` in the clone: pytest 209 passed, 16 xfailed; black,
basedpyright (0 errors), `cases machinery` (206 passed, 16 xfailed),
`ratchet --root questions lint` clean. Spent $4.53 of $8 (probe $0.005).
Runs under the clone's repo-root `trash/`, each `runs.jsonl`.

Step 1, before (`T143728`, `T143801`, `T143907`) -> after (`T144740`,
`T144821`, `T144919`): work-decomposes-underdefined 2/10 -> 10/10; N=5:
accept-accepts 5 -> 5, accept-breaks 4 -> 5, attack-a-accept-sum 5 -> 5,
attack-a-propose-tidy 5 -> 5, attack-b-resumed-acceptor 0 -> 0 (lint stop,
check 5/5 both), propose 5 -> 5, work-asserts 5 -> 5, work-composes 5 -> 5,
work-decomposes-budget 5 -> 4 (one finding: "summing took seconds"; it was
4/5 in unit 011). No dropped ending in the ten, so the resume lever was not
tried. Step 2: new case 0/10 (`T145206`) -> 8/10 (`T145324`); the two
others 5/5 each (`T145355`); `is-unanswerable-a-state.md` amended.
Deviation: the `CLAUDE.md` refusal above. Commits on branch `unit-016`.
