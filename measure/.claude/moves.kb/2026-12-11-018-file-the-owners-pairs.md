---
managed-by: Skill(llm-subtask)
status: done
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

## Steps

- [x] `git mv` each pair to its move, the sides oriented by `KEY.md` and the coin column; each `before/` checked against the packet.
- [x] Labels (first line of both sides' `pyproject.toml`), written by a throwaway script in `trash/018/`.
- [x] `unjudged/` (now only the record) moved to `test/examples/threshold-judging/`; its table slugs link the filed pairs.
- [x] `DISAGREE`: 11 new entries; `README.md`: a table "Pairs at thresholds, judged by the owner".
- [x] `pnpm run record:examples`, `pnpm run check`, `recertify measure/formalization.md`.

## Decisions

- Moves: bundle-or-split as `cut/good-unbundled--*`; whole-or-split as `cut/good-untangled--*`; restated-or-shared at 4 as `degrees/good-restated-to-localized--4-users` (stated once, the rest derived); kept-or-lowered as `lift-or-lower/lower-bad-flag--2-of-3`; annotated-or-not as `drop-or-defer/drop-bad-annotation--*`, beside `drop-bad-annotations`; the ties `equal/<old slug>`, restated or special as `before/`. The `--threshold` suffix keeps each tied to its rung.
- The record's directory is `threshold-judging/`: what it is, the judging of pairs at thresholds. Its links were relative to a sibling, so unchanged; only the README's opening and its now-false "no moves test reads this" changed besides the table.
- The labels quote the owner where they gave words and say plainness as they did; the rule-of-three note says "may be leaking in" (f939d9d).

## Open Questions

- `cut/good-unbundled--user-needs-both`'s owner comment was "Same commentary as Pair 4" (inline the helpers); the label says only "plainly".

## Final report

- Pairs: `measure/test/examples/moves/{cut,degrees,equal,lift-or-lower,drop-or-defer}/…--*` (12). The scorer agrees on 1 (`cut/good-unbundled--users-need-one`, 11 → 7); the other 11 are `DISAGREE` todos in `measure/src/moves.test.ts`. Moves now 39 of 55.
- The judging's record: `measure/test/examples/threshold-judging/` (`README.md`, `PACKET.md`, `KEY.md`, `VERDICTS.md`). Outside scope and still citing `test/examples/unjudged/`: `measure/formalization.unjudged-predictions.md` (lines 4, 110), `measure/formalization.md:78`, `measure/simpler.md:64,67`, `explainer.kb/measure.kb/` (glossary `held-out-test.md`; questions 040, 060, 070).
- `record:examples`: no `rows.json` or `diagnostics.json` changed. `pnpm run check`: 0 failures, 17 todos (`checker/excluded-file`, the 5 known moves, the 11 new).
- `recertify measure/formalization.md`: unchanged, 50 of 84 certified, all passing. `formalization.certification.d/snapshot_judged.py` lists every pair under `moves/`, so a re-snapshot would take in the 12 (its counts would then be 55, not 43); not run.
- Deviation: none from the brief's scope.
