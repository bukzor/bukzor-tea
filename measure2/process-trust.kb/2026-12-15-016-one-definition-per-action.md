---
managed-by: Skill(llm-subtask)
status: open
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

- [x] Clone at repo-root `trash/copies/unit-016`, branch `unit-016`; read the
  brief and its reading; baseline pytest 197 passed, 16 xfailed
- [x] Probe (`trash/unit-016/probe.sh`, `probe-1/`, repo root of the clone):
  started in `q=x/a=y`, a run is told `Primary working directory:` that
  path; loads `CLAUDE.md` of the tree, `q=x/` and `q=x/a=y/` (not one below
  the cwd, not above the box's tree); finds agents in `.claude/agents/` of
  the cwd, the tree, and the tree's parent; a resume finds its transcript
- [x] Step 1 before (`trash/2026-12-15T143728`, `T143801`, `T143907`)
- [x] Step 1: a definition per action, started in its directory; tests
- [x] Step 1 after (`T144740`, `T144821`, `T144919`); $3.56 spent so far
- [x] Step 2: case `propose-adds-no-answer-its-givens-cannot-settle`, 0/10
  (`T145206`); first wording 1/10 (`T145239`), second 8/10 (`T145324`);
  the other propose cases 5/5 each (`T145355`); $4.53 spent so far
- [ ] Step 3: read the failing runs of `work-asserts`
- [ ] Closing checks; commit

## Decisions

- A fifth action, `decompose`: work on an answer whose question has
  `result-form: null` (`derive.ready`). Its write set is sub-questions and
  notes, so `judge`'s `underdefined` flag and drop reason go: a finding
  there is `not-addable`. Ordered with `work` (`derive.STAGE`). A decompose
  run that also writes a finding now has its sub-questions carried, not
  dropped as two endings (`test_carry`, token sub-question test).
- Definitions: `task-ACTION` for each action; the driver picks the file by
  action name. Each has `ends-in:` frontmatter, and `test_definitions.py`
  holds it equal to the action's write set (notes aside), and the files to
  the actions. The prompt is `Begin.` (`drive.START`): `claude -p` refuses
  none. Deleted "Read questions/CLAUDE.md": it is loaded (probe).
- The box binds the definitions at the tree's parent, `.claude/agents/`
  (where measure2's sit beside `questions/`), and a run's transcript store
  as the whole `~/.claude/projects`, so claude's name for the cwd's store
  needs no copy in `bin/boxed`.
- Not in the brief: `CLAUDE.md` and `CLAUDE.local.md` are never carried
  (`lint.NEVER_ADDED`). Started below one, a later run loads it as
  instructions; that channel opens with this unit. `what-each-action-may-add.md`
  should name it and `decompose`; it is outside this scope.
- `questions/CLAUDE.md`, `trials/CLAUDE.md`: deleted "Each run here is
  pointed at one directory..." and the "Write only inside the directory"
  bullet; the definitions say where. Kept the run-records bullet: it says
  who writes the root's files, for sittings too.
- Step 2's after ran only the propose cases at N=5, not every case: the
  change is one paragraph of `task-propose.md`, which no other case loads,
  so their step 1 after stands for it. The case's check asks for a note
  beside the question and no new answer. The first wording ("when no claim
  the givens could settle would answer the question") left proposers
  answering "the givens do not determine it", which is a claim the givens
  settle; the second names that answer as the one to write as a note.

## Open Questions

## Final report
