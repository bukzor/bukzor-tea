---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
