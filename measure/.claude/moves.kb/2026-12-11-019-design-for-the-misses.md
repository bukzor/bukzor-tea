---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/simpler.md
  - measure/claims.md
  - measure/README.md
  - measure/test/examples/threshold-judging/VERDICTS.md
  - measure/src/moves.test.ts
  - measure/formalization.md
---

# `design-for-the-misses`: the smallest change that ranks the owner's pairs

**Parent:** <https:../moves.md> (the new gate)

## Problem Statement

A design, not code. The scorer agrees on 39 of 55 judged pairs; the 16
misses are `DISAGREE` in `measure/src/moves.test.ts`, 11 of them the
owner's own pairs (`test/examples/threshold-judging/VERDICTS.md`, with the
principles the owner's verdicts indicate, checked by the owner). The
largest group: every split of entangled cases (2x2, 2x3, 3x3) and every
separation of two concerns sharing nothing was plainly simpler, while the
scorer prices the parts and uses a split adds above the tangle it removes.
Next: reading a field of an unannotated parameter costs nothing, so an
annotation scores worse. The formalization finds that the judged pairs
force a price on a bundle above a part's, and leave open whether a
split's uses cost anything (`formalization.md`, BUNDLE_FORCED,
SEPARATION_ALWAYS, UNTANGLED_UNRANKED; `simpler.md`, FIXED_BUNDLE_PRICE).

Find the smallest change to the scorer's model that ranks these rightly
without losing an agreement, keeping PROPERTIES and INVERSES
(`simpler.md`). The owner prefers removal and reduction to addition, and
"a smaller, more careful adjustment" to a change of aim: the scorer prices
a design as it stands, and ENABLES_FURTHER is served by that so long as no
move's gain is hidden (THIRD_DESIGN). Say for each proposed change which
principle it follows, and check it does not hide a move's gain.

Use the recorded `rows.json` of every moves pair to compute what each
candidate would score: which pairs it fixes, which it breaks, and the
window of any price it sets. A price chosen only because it lands in a
window is tuning: say so. Name the misses no candidate reaches, and why.

Write the design in this file, under Final report: the change, its
claims for `claims.md` in the ledger's notation (signed `+`, `(todo)`),
the pairs it ranks, and what a build unit would touch. Edit no ledger and
no scorer code.

Scope: this file, and scratch in the repository's `trash/019/`.
