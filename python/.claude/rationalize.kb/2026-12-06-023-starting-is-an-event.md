---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings: no `start` beside `step`; starting as an event
  - python/tea/machine.py
  - python/tea/loop.py # UNSTARTED, and what `step` does with it
  - python/tea/pump.py
  - python/tea/reference.py
  - python/tea/monitor.py
  - python/ask.py # causes at `init`
  - python/canvas.py
  - python/README.md
---

# Starting is an event

**Parent:** [the plan](../rationalize.md) (twenty-third)

## Problem Statement

A mealy machine has a first state and nothing else. A tea machine's `init`
also causes things, and `tea.loop.UNSTARTED` exists only so that the loop can
fit that in: a second place where things are caused, and a state that is not
the program's. The owner rejected a `start` beside `step` ("It seems to me it
can't be minimal"), and agreed that this differs from it ("I do agree, yes"):
it removes a case where that added one.

- `init` gives a state, and causes nothing.
- A program that does something when it starts subscribes to an event that
  says so, as it subscribes to any other, and causes what it causes in
  `update`. A host gives that event once, first. Name it where a program
  reads it (`tea.Each(tea.Started)` is a placeholder).
- `UNSTARTED` goes, with whatever in `step`, the pump, the reference and the
  monitor exists for it. The loop's state is the program's state from the
  first moment.
- The reference and the relation between it and the pump hold as before, with
  the new event one more event; if a premise changes, say so in the
  reference's docstring.

Settle, and record under Decisions:

1. Whether the starting event is a source like any other (the host gives it;
   a program that does not hold it is not given it), or the one thing every
   program is given. The first is the fold; take the second only with a
   reason.
2. Order at the start: the host must know what the program holds in its first
   state before it can give the event.
3. What a monitor records for `init` now.

Judge by how `ask.py` reads. A program with nothing to do at the start should
say nothing about starting.

Commits that each pass the checks. The record last, with what the trace's
JSON became, for `spec/`.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

## Decisions

## Open Questions

## Final report
