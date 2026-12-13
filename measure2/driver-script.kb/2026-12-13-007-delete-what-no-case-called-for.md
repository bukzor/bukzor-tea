---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - driver-script.kb/CLAUDE.md
  - process-trials.kb/what-the-failures-share.md
  - process-cases.md
  - packages/ratchet/src/ratchet/drive.py
  - packages/ratchet/src/ratchet/lint.py
---

# Delete what no case called for

**Parent:** [the plan](../driver-script.md)

## Problem Statement

`process-trials.kb/what-the-failures-share.md` ranks its changes; its
first and third are deletions, and this unit makes them. You work in a
git worktree of your own, on a branch, because another unit is editing
`packages/ratchet/` and adding `cases/` on `main` at the same time:
keep each deletion a separate small commit so the merge is easy, and
do not reformat what you do not delete.

1. `drive`'s tripwire step, and the register's `checks` row, as the
   finding's change 1 says. The register stays, read by whoever sits
   (`uv run tripwires`), not by every turn. `stop: tripwire` goes from
   the code, the tests and the driving procedure.
2. The rules the finding's change 3 names: the stop on
   `permission_denials`, lint's closed sets of file and directory
   names, and the "never launched as a sub-agent" clause in
   `.claude/agents/sitting-psp-design.md` (its sibling clause in the
   manager's definition was already replaced; match that wording).
3. For each deletion, first a test that shows the failure the finding
   predicted from it (it gives the trees it used under repo-root
   `trash/failures-share/`), then the deletion, then the test showing
   it gone. Where a deleted rule guarded something real, say in
   Decisions what, and what now guards it or that nothing does.

Where you read the finding's reasoning and disagree with a deletion,
do not make it: say why in Open Questions. The design sitting did not
check the finding's reasoning line by line; you are the check.

**Scope (only these paths, in your worktree):** `packages/ratchet/`,
`questions/tripwires.yaml`, `trials/tripwires.yaml`,
`.claude/must-read.kb/when/driving-the-questions-tree.md`,
`.claude/agents/sitting-psp-design.md`, and this file. Commit on your
branch; do not merge, do not push. Report the branch name.

## Steps

- [x] 1. Tripwire step: red test, delete step 8 and `stop: tripwire`, the
      `checks` row in both registers, the procedure's "granting an upgrade"
- [x] 2. `permission_denials` stop: red test, delete
- [x] 3. Lint's closed sets (unknown `q=` files, stray directories): red
      tests, delete
- [x] 4. The sub-agent clause in `sitting-psp-design.md`
- [x] 5. Checks, final report

## Decisions

- I checked each deletion against the code and agree with all four; none
  declined.
- Tripwire step. Guarded: a finding whose check no longer reproduces
  after acceptance (the row's `ratchet checks` half). Nothing guards that
  automatically now; `ratchet checks` remains for a sitting or a scorer to
  run. The row's other half is `verdict-runs`, which still stops a turn
  before launch. In the procedure, only "granting an upgrade" named the
  tripwire stop, so that is the only phrase deleted. The paragraph is not
  rewrapped.
- `permission_denials`. Guarded: a run that lost work to a denial and
  still left valid records. I did not add a record field, which the finding
  suggests: the denials are in the run's session transcript, which `agent`
  names, and adding the field would mean a schema change. Nothing else
  guards this; the acceptor judges what the run left.
- Closed sets. Guarded: a misnamed record or directory (`need.yml`,
  `q-foo/`, `a=y/subq/`), which is now silently unread. `question.yaml`
  and `answer.yaml` are still required, so a misnamed one of those still
  fails. A misnamed answer or sub-question leaves its parent without
  progress, so `next` offers the run again (the finding's one duplicate
  run, about $0.1). Run records of a role their directory does not hold
  are still rejected. Unknown root files were already skipped. `Node.strays`
  was deleted with the rule, since nothing else read it.
- Sub-agent clause: given the manager's wording, minus "such as driving a
  tree". No test, because the failure it predicts (P12) costs the owner's
  attention and is not machine-checkable; a grep shows the clause is gone.
- Each red test is committed with its deletion, so that every commit
  passes. The red runs are in the clone's `trash/red-{1-tripwire,2-denials,
  3-closed-sets}.out`.

## Open Questions

- These are stale but outside this unit's scope:
  `.claude/agents/sitting-psp-manager.md:43` ("a fired tripwire" as a stop
  of the driver), and
  `problem-solving-process.kb/design.kb/architecture.kb/the-driver-is-a-program.md:36`.

## Final report

Branch `delete-uncalled-for`, four commits, one per deletion; not pushed.
From `measure2/`: `pytest packages` passed 81. `black --check` was clean.
`basedpyright` reported 0 errors and 141 warnings. Each new test failed
before its deletion as the finding predicted: (1, 2) lines where (0, 1)
was expected for the tripwire and denial cases, and `{record, shape}`
where none was expected for the closed sets. Each passes after.
`uv run tripwires questions/tripwires.yaml` lists 7 rows and none has
fired.
