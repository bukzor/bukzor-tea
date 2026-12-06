---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, and "For the owner"
  - python/tea/host.py
  - python/tea/loop.py
  - python/tea/pump.py
  - python/tea/sampling.py # built on a command with a reply; to be rebuilt on this
  - python/ask.py
  - python/canvas.py
  - python/.claude/rationalize.kb/2026-12-06-011-sampled-an-edge-configuration.md # its Decisions and Open Questions
---

# A command only causes; a result is an event

**Parent:** [the plan](../rationalize.md) (twelfth)

## Problem Statement

The owner, 2026-12-06, on `Event(subscription, value)` beside
`Reply(command, outcome)`: "These look suspiciously similar, to me." Then: "I
suspect that a command is doing double-duty: causing an event plus a one-time
subscription to its result. In other words, subscriptions are 'for commands'
that we don't request. If we split these duties ... we don';t need to
(necessarily) subscribe to seeing the result of an event we caused."

Split the duties.

- A command causes something, and that is all. It is never answered, and it
  is not typed by an outcome.
- A subscription listens. A program that wants the result of something it
  caused holds a subscription to it, as it would to anything it did not cause.
  So what reaches a program is always an event.
- What then has no reason to exist goes: `Reply`, `Response`, the number on
  each command sent, the loop's record of unanswered commands, the rule that
  every command is answered, and `Respond`. If that leaves the loop's state as
  the program's state, or leaves `loop.py` with nothing worth a module, follow
  it through and say what `step` became.
- `ask.py`: the asker sends `Double(n)` and `Log(n)`, and holds a
  subscription to doublings' results beside `Asks()`. It no longer mentions a
  reply to `Hello` or `Log`.

What the split costs, as understood so far; build for each and report:

- Results are matched by what they carry, not by which sending they answer.
  The result of a doubling must say what was doubled. Settle the value's type;
  `gives` checks only scalars today.
- Order: a handler may answer at once, before the program's new subscription
  is in place. The host puts subscriptions in place before it performs
  commands. Test it.
- That a command and the source of its results belong together is now a fact
  about the host module that offers both. Show what such a module looks like
  in the test host, since the owner's goal is a generic host made of reusable
  modules.
- The time. `Now()` was a command with a reply; it cannot be one now. The
  clock's time is a dense source, held only under `Sampled`. A starting point
  for the reference machine, yours to better: a command that causes one
  reading of a source, and the source's events are its readings; the wrapper
  sends that command at each trigger and pairs readings with waiting triggers
  in order. `canvas.py` should read no worse than it does now, and keep a
  pause freezing at the key.

Unit 011's two Open Questions are yours as well, since both sit in what you
are rebuilding.

Commits a reviewer can read one at a time: the library and `ask.py`, then
`Sampled` and the canvas, then the record.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

## Decisions

## Open Questions

## Final report
