---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/test/examples/README.md
  - measure/test/examples/unjudged/README.md
  - measure/test/examples/unjudged/VERDICTS.md
  - measure/test/examples/unjudged/PACKET.md
  - measure/src/moves.test.ts
---

# `file-the-owners-pairs`: the twelve judged pairs join the moves

**Parent:** <https:../moves.md> (Pairs at thresholds)

## Problem Statement

The owner judged the twelve pairs under `measure/test/examples/unjudged/`
(their verdicts in `PACKET.md`, unblinded in `VERDICTS.md`) and called the
quality check complete (2026-12-11). File each as a judged pair under
`measure/test/examples/moves/`, so that `moves.test.ts` ranks it:

- Frame each pair as a move from one side to the other, in the move
  directory that names it (`cut/`, `fold/`, `generalize/`, `lift-or-lower/`,
  `drop-or-defer/`, ...), `before/` and `after/` as the existing pairs are,
  named `good-` or `bad-` by the owner's verdict; a tie goes under `equal/`.
  Move the directories with `git mv`, so their history follows.
- Each label is the owner's verdict as they gave it, with whether it was
  plain, on the first line of `before/pyproject.toml` as the other pairs
  carry theirs. At the two two-instance ties (`restated-or-shared--2-users`,
  `special-or-general--2-rules`) the label is the owner's tie, and the line
  adds their note that the rule of three would decide against the
  generalization ("my bad habits may be leaking in").
- Every pair the scorer ranks wrongly goes into `DISAGREE` with the
  scorer's reason, as the existing entries are written. Expect most of
  them: `VERDICTS.md` has the scorer right on one.
- The record of the judging (`PACKET.md`, `KEY.md`, `VERDICTS.md`, the
  table in `README.md`) keeps its content but no longer sits in a
  directory named for a state that is over: move it to a directory named
  for what it is, and fix its links, the slugs in its table now pointing
  at the filed pairs. Report the new path, since another session's
  `formalization.unjudged-predictions.md` cites the old ones.
- Add the pairs to `measure/test/examples/README.md` as the other moves
  pairs are listed.

The pairs' code is not changed. Re-record with `pnpm run
record:examples`; `pnpm run check` clean but `checker/excluded-file` and
the new todos. Run `recertify measure/formalization.md` and report what
changed; edit nothing of it.

Scope: `measure/test/examples/` (the moved pairs, the judging's record,
its README), `DISAGREE` in `measure/src/moves.test.ts`, and this file.
