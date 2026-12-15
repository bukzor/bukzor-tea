---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - process-cases.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-cases.md
  - process-cases.kb/2026-12-13-000-the-harness.md
  - process-cases.kb/2026-12-13-001-the-box.md
  - bin/boxed
  - packages/ratchet/src/ratchet/drive.py
  - packages/ratchet/src/ratchet/cases.py
---

# One launch, in the box

**Parent:** [the plan](../process-cases.md)

## Problem Statement

Three finished units meet here: the harness (`uv run cases`), the box
(`bin/boxed`), and the deletions, which wait on the branch
`delete-uncalled-for` in the clone at repo-root
`trash/copies/delete-007` (its record is
`driver-script.kb/2026-12-13-007-*.md` on that branch).

1. **Bring the deletions in.** Fetch that branch from the clone and
   merge it into `main` here (a merge commit; resolve conflicts in
   favour of both intents: the harness's stand-in and cases stay, the
   deleted rules stay deleted). Then the two stale mentions its report
   names: `.claude/agents/sitting-psp-manager.md` and
   `problem-solving-process.kb/design.kb/architecture.kb/the-driver-is-a-program.md`
   no longer call a fired tripwire a stop.
2. **One launch function, in the box.** `ratchet drive` and
   `uv run cases` launch a role the same way, through `bin/boxed`:
   the tree root read-only, the run's directory writable (for a
   propose run, the question's directory; say what each role needs),
   and a transcript directory of its own per tree, so a resume finds
   its run and no run sees another tree's transcripts. The resume
   goes through the box too. The stand-in model of the machinery
   cases still works (the box wraps whatever `claude` is on the path,
   or the stand-in bypasses the box: choose, say why).
3. **Not `--dangerously-skip-permissions`.** The box's builder found
   haiku runs needed it for the box, not Claude's own permission
   check, to be the thing that refuses. That flag also switches off
   the owner's own deny rules, and is the owner's to grant, not ours:
   launch without it, as `drive` does today, and report what then
   differs (which refusals come from the permission check, and whether
   any role case is hurt by them).
4. **Cases run where there is nothing else to see.** With the box,
   the harness's doubt (scratch repositories inherit this repository's
   `CLAUDE.md`; runs listed `cases/`, the trial trees and sibling
   scratch) should be gone: add a role case, or a check run in every
   role case, that fails if the run could list anything outside its
   tree. Fixtures built from states the process really produced
   (`trials-1-sonnet/`, `trials-2-haiku/`) are preferred over
   hand-written ones where a case's fixture is touched anyway.
5. **Run it.** `uv run cases` whole, once at N=3 on sonnet (about 2
   dollars), and report the table beside the harness's first one, with
   wall time. Memory bounded the first run to waves of six; say
   whether the box changes that. Two cases were 2/3: report them
   again, change no role definition.

Decided for this unit:

- A failure of the box to start is early and clear, naming the path
  (the owner's ruling, in the box's brief). Do not add fallbacks that
  launch unboxed.
- Delete what the box makes unneeded and say what: instructions to a
  role not to read elsewhere, lint rules about strays outside a run's
  directory, the harness's scratch-repository isolation.

**Scope (only these paths):** `packages/ratchet/`, `cases/`,
`bin/boxed`, the driving procedure, the two stale mentions in step 1,
`.claude/agents/task-*.md` only for deletions under the last bullet,
the merge itself, and this file.

## Steps

## Decisions

## Open Questions

## Final report
