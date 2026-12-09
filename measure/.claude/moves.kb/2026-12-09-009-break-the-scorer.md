---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/claims.md
  - measure/README.md
  - measure/test/examples/README.md
  - measure/src/moves.test.ts
---

# `break-the-scorer`: pairs built so the scorer gets them wrong

**Parent:** <https:../moves.md>

## Problem Statement

The owner, 2026-12-09: "i'm more concerned if you can build a 'clearly
wrong' move that scores well or vice versa" (the design ledger,
`measure/claims.md`: REAL_MOVES_DEMOTED, ADVERSARIAL). You are the red
team. Build small labelled pairs, in the form of the existing moves
examples (`measure/test/examples/moves/<move>/<slug>/{before,after}`, the
label on the first line of each case's `pyproject.toml`), of three kinds:

- a move a knowledgeable Python reader calls **clearly worse** at a glance,
  that the scorer scores lower (better);
- a move such a reader calls **clearly better**, that it scores higher;
- two versions such a reader calls **equal**, that it scores unequal
  (under `moves/equal/`).

"Clearly" is the bar: a pair needing an argument is no evidence, and a
judge will label each blind before the pairs are kept (a later unit).
Read the scorer's model and claims to find its blind spots, and attack
them. Some to start from, not to stop at: what costs nothing today (types
and classes, constants, comments, outside calls until LOOKUPS lands);
names hidden from the checker (`getattr`, strings, dicts of callables);
branches hidden in data (a table of lambdas); removability, which has no
term; what a function hands back (output), which nobody pays for; a
needless indirection the scorer may reward as a split.

Aim for 10 to 15 attempts across the moves. Keep every attempt whose label
you would defend at a glance, whichever way the scorer goes: a pair it
gets right is evidence too. Each case is as small as makes the point.

Scope: new case directories under `measure/test/examples/moves/` (never an
existing one), recorded by `pnpm run record:examples`; the "Moves" table of
`measure/test/examples/README.md`; `DISAGREE` in `measure/src/moves.test.ts`
(a miss enters with a one-line reason); and this file. Not the scorer, the
claims, or another unit's files. Unit 008 may change the scorer while you
work: before your final report, rebase on the latest, re-record, and report
agreement against the scorer at that commit.

## Steps

## Decisions

## Open Questions

## Final report

Per attempt: the case, the label, the scores, hit or miss, and in a phrase
the blind spot it aimed at. Then the totals, and which blind spots no
attempt could break.
