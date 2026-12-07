---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last block especially
  - python/.claude/postbox/from/python-formalized-for-tea/000-the-python-formalized.md # "Reductions": endpoint L
  - python/.claude/postbox/from/lean-vs-python/024-the-relation-and-what-a-monitor-writes.md # section 2
  - python/.claude/rationalize.kb/2026-12-06-024-the-host-knows-no-program.md # its Decisions (the three kinds) and Open Questions (folds B and C, in trash/024/)
  - python/tea/ # all of it
  - python/ask.py
  - python/canvas.py
  - spec/README.md
---

# Two endpoints, probed side by side

**Parent:** [the plan](../rationalize.md) (thirtieth)

## Problem Statement

A probe: nothing lands in `python/` or `spec/`. The owner rules from what it
shows. Three positions were argued today on what a dense source is, none
built first; this unit builds before anyone argues again.

The owner, 2026-12-06, on unit 024's result and the reductions proposed in
`python-formalized-for-tea`'s note:

- On "`Read` was a call disguised as a cause": "This smells of overfit.
  What's wrong with 'a call disguised as a cause'? The intent is to cause a
  call."
- On the host taking "a clock": "smells of treating time specially again.
  'clock' should be treated as just one of innumerable edge-sources. is it?"
  (It is not: `Host` takes `clock`, `Host.read` asserts `Time`, and the dense
  reader is a kind of module with one instance.)
- On whether an `Each` of a dense source means anything: "Yes. Why wouldn't
  it? ... all data on a computer is discretized, inherently, so there always
  exist 'a moment when' the value changes. It's just that they may be
  nanoseconds apart, much more frequent than we care to call into
  user-defined general-purpose code, is what's meant by 'dense'. It does have
  a meaning, just it may be infeasible to use."
- On the note's "six things go": "that sounds attractive."
- On deleting what units 022 and 028 built: "decision making should be done
  looking at incremental cost over incremental gain. Deleting code isn't much
  of a cost."

The coordinator's reading, [!DRAFT]: the first three point one way and the
fourth another. So build both ends.

**Endpoint L, the level beside the event** (the note's `LEVEL_BESIDE_EVENT`).
A subscription's meaning is stated over the pair (reading, event). The pump's
`serve` is the definition. The reference, the relation and its premise go.

**Endpoint E, edges only.** A dense source is an edge source whose host gives
only some of its events: for one that is sampled, the latest just before each
other event. Nothing else about it is special: no `clock` argument, no reader
kind of module, no `read`. The pump runs the mealy machine of each
subscription the program holds, as `Reference` does today, so the pump and
the reference are one thing and there is no second run to be equal to. An
`Each` of a dense source gives the program whatever the host gives of it. The
case behind today's last premise (a `Sampled` taken up at a reading of its
own source) is then just what the definition says happens; say what that is,
and whether `trash/024/c`'s repair makes it better.

For each endpoint, in `trash/030/L/` and `trash/030/E/` (each a copy of
`python/`, changed until its own tests pass, with tests rewritten or deleted
as the endpoint requires, and that list kept):

1. What goes and what stays, by name: modules, classes, tests, premises,
   statements in the spec. Lines are not the measure; pieces and special
   cases are.
2. How `ask.py` and `canvas.py` read. Neither should change.
3. Where time is still special, exactly: every place the code or a docstring
   names `Time`, a clock or "dense" outside the definition of the source
   itself.
4. What a program holding `Each(Time)` is given.
5. What the formalization would be owed: the statements, in a sentence each.
   For E, the owner's two layers ("a very formal layer and a less-formal but
   fast layer, with a (ideally, proven) equivalence relation between them")
   become the full stream and the thinned one; say what the equivalence is
   and for which subscriptions it holds. For L, say what remains of that
   ruling.
6. What a debounce (give after a quiet time) needs, in a few lines, not
   built.

**Then recount the host's kinds of module under each endpoint**, taking the
owner's point that a cause may cause a call. Unit 024 stopped at three
(performer, reconciler, dense reader) by refusing to mint causes. If the
library may mint a cause from a level-output's change ("show this view",
"these sources are held"), is a reconciler a performer? Under E, is there a
reader at all? Give the count each way and what `Pump.__init__` and
`Host.__init__` take. Build it in the probe only where it is cheap; otherwise
argue it from the code.

Also say what was wrong with `Read` as it stood before unit 024, precisely:
the coordinator's claim is that the fault was only that its answer was
needed within the turn and was popped back off the queue out of order, not
that a cause led to a call. Confirm or correct.

Report: a table of the two endpoints against items 1 to 6 and the count of
kinds; then which you would build and why, in at most ten lines; then what
you could not make work. At most 120 lines in all.

**Scope (only these files):** `trash/030/**` (untracked); this file.

## Steps

## Decisions

## Open Questions

## Final report
