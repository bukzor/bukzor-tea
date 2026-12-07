---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read the brief's reading. Checks clean at the start: 39 passed.
- [x] Commit 1: "held" is one rule; `match` goes; most of finding 6 with it.
      Red first (the probe's case).
- [x] Commit 2: words (findings 6, 9, 10, `Sample`). Red first (host dispatch).
- [x] Commit 3: tests (findings 7, 8, test homes). New pins seen failing
      under mutants of `Latest.step` and the pump's drop rule.
- [x] The record, committed.

## Decisions

- `loop.step` stays, as the program's pure transition: `update`, then its
  level-outputs at the next state. It decides nothing; "held" is one rule,
  the pump's rule 2. It has two callers (the pump, `testing.records`), so it
  is not inlined. So the fold is taken as one rule, not one function.
- A message several subscriptions give is given once, if any is still held.
- The traces lose the `Held` before each `Updated`. It repeated the `Held`
  after the call before (subscriptions are a function of state), so a trace
  still says what was held at each message: the latest `Held` before it. A
  binding conforms with `Began`, `Held`, `Showed`, then per message `Updated`,
  `Held`, `Showed`.
- Obligation 4 goes with nothing in its place: it only made two checks agree.
- Finding 9: stepped at every event the pump takes (the code, and the simpler
  statement). A subscription's machine gives nothing and keeps its state at an
  event of no source it names, so stepping at its sources alone gives the
  same. `sources` is read by the host's performer of `Hold`.
- Finding 10: the host performs by the first class in a cause's MRO that has a
  performer, as `Performer`'s `isinstance` and `Each` already read "of the
  class"; `tea/host_test.py` pins it.
- `given` gives messages, not `list[Updated]` as the review's fold said: no
  test read `caused`. It stays in `testing.py`, though only `pump_test.py`
  uses it now.

## Open Questions

- Criterion 4 (the plan's) still says a subscription "says which events it
  matches" and a program "is given only events a subscription it holds
  matches". Proposed: "a program is given only what a subscription it holds
  gives, while it is held".
- Finding 9 the other way: the pump steps a machine only at its sources'
  events (one line), which makes the "keeps its state" rule the pump's, not
  each subscription's. Not taken: no subscription tells them apart.
- The pump case "a sample taken at every event" pins `Time(0)` before
  `Started()` (finding 4); unit 034 changes it.

## Final report

Checks at the end: pyright 0, ruff, format, 36 passed (39, less `loop_test`,
two `match` tests and the canvas's two count twins; plus the probe's case
and a host test).

The wire: each trace loses the `Held` before each `Updated` (asked-twice -5
lines, run-pause-step -7, key-and-frame-together -5), byte-equal to the
probe's `trash/032/nomatch/`. Nothing else changed.

Deviations: `given`'s shape (above); a new `tea/host_test.py`. Owed
elsewhere: the plan's criterion 4 (above). The formalization todo: obligation 4
is gone; the thinning statement gained a start place; a trace's record order
changed; a subscription's machine is stepped at every event.
