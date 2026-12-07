---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md
  - python/.claude/rationalize.kb/2026-12-06-032-fifth-review.md # findings 3, 6 to 10, and "Folds"
  - trash/032/nomatch/ # the probe for finding 3
  - trash/032/ # match_case.out, thinning.out and the script that made it
  - python/ # every .py file
  - spec/ # all of it
---

# "Held" is one rule, and the fifth review's smaller findings

**Parent:** [the plan](../rationalize.md) (thirty-third)

## Problem Statement

The fifth review's findings that need no ruling from the owner. Its findings
1, 2, 4 and 5 (where the sampling is done) are a later unit's: do not touch
how readings reach the pump, `Started`'s order, or pump rule 3's order.

**Commit 1, finding 3: "held" is checked twice and the checks disagree.**
The pump steps the machines held at an event's turn; `loop.step` then gates
each message again by `match`, against what is held at the message's turn. A
message can be admitted by a subscription whose machine never gave it. Make
it one rule, as the review's probe does: a message is given to the program
if the subscription whose machine gave it is still held at the message's
turn. `match` goes, with what exists only for it. Build from the probe but
write it to be read cold. Decide, and say:

- what `loop.step` is now, and whether it is still a thing apart from the
  pump's taking of an event (the review's fold "the loop and the pump's two
  rules become one");
- what the traces lose (the probe: the `Held` before each `Updated`) and
  whether a trace still says enough for another binding to conform to;
- the spec's obligation 4 (a machine gives only what its `match` matches)
  goes with `match`; say what, if anything, replaces it.

**Commit 2, words (findings 6, 9, 10).** `step` is handed messages and says
events: fix the code, the spec and the plan's criterion wording you find in
the spec (the plan itself is the coordinator's). `Sample`'s docstring against
the canvas's use (027's sixth, still open). Finding 9: say in the spec and
`machine.py` which it is, a machine stepped at every event or only at events
of its sources, and make the pump and the words agree; if `sources` then has
no reader in the library, say who reads it. Finding 10's names, each.

**Commit 3, tests (findings 7, 8, and the fold "test homes").** The pump's
relation-turned-count tests assert their messages, not how many. The
canvas's count twins that repeat the traces go. `Given`'s unread element
goes. The thinning statement gets the test the review's exhaustive probe
suggests, sized to run in the suite, and the statement gains the case the
review says it leaves out. The doubler and its events move to `fixtures.py`.

Each commit passes the checks; the spec and regenerated traces go in the
commit that changes them. The record last, with what a trace's JSON became.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

## Decisions

## Open Questions

## Final report
