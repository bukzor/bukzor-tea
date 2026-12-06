---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Library and `ask.py`: `Command` untyped; `Reply`, `Response`,
      `CommandNumber`, `Sent`, `LoopState`, `Arrival`, `Respond`, `Now` and
      `gives` gone; the pump reconciles before it performs; the test host's
      modules
- [x] `Sampled(source, at)` over a dense source, `tea.Time` and `tea.Read`; the
      canvas against it
- [x] Record

## Decisions

- `step(program, state, event)`: the loop's state is the program's. `loop.py`
  keeps `step` and `Output(commands, subscriptions, view)`. Before the first
  call the state is `tea.UNSTARTED`, not None: a test program whose state is
  None broke the None sentinel.
- `step` drops an event whose subscription the program does not hold: the
  successor of dropping a response nobody is owed. `Sampling` already dropped,
  so 011's first Open Question closes with both dropping.
- A doubling is `ask.Doubling(n, double)`, seen at `ask.Doublings()`. A host
  gives typed values; the loop checks the value's class exactly (`is_of`, via
  `tea.value_type`). `Data` and its `decode` move to `replay.py`, the wire.
- Order: the pump reconciles, then performs (spec rules 3 and 4 swap). Tested
  with `FirstDoubling`, which holds `Doublings` only until its first result.
- A host module, in `pump_test.py`: `perform(command, give)` plus the sources
  it gives at. `Clock` offers `Time` and `Read(Time())`; `double` offers
  `Double` and `Doublings`. `Host` is generic and knows no program.
- The time: `tea.Time()`, a source (`Now` was a command; `Sampled.what` is now
  `source`), gives an event only when read, by `tea.Read(source)`. `Sampling`
  holds `at` and `source`, sends `Read(source)` at each event of `at`, and
  gives each reading to the first event waiting on that source: the earliest
  reading taken after the event happened, since a dense source gives at once.
  It keeps no record of what it sent.
- 011's second Open Question: `Sampling`'s commands are `Command | Read`, so
  the canvas's interpreter takes `tea.Read`, with no `case _`.

## Open Questions

- The value check is shallow: a record's fields are checked neither by `step`
  nor by `decode`.
- `step` has two start signals that must agree (`UNSTARTED`, a None event),
  asserted. One would need a `start` beside `step`, which the owner ruled out.
- A program that holds `Time()` itself sees every reading, `Sampling`'s too,
  and its own `Read` may serve a waiting event. That is correct by the rule
  above, but no example needs it, and it is untested.
- "For the owner" 2, 4 and 5 are moot; 3 stands, for events only.

## Final report

Checks: pyright, ruff check and ruff format are clean. pytest: 10 failed, 11
passed, the same ten stale replay tests. I watched each new test fail under a
mutation: perform before reconcile, no drop, the last waiting event served, and
`source` not held. Commit 1 alone does not import: `tea.py` re-exports the old
`sampling.py`, which names `Reply`, until commit 2.

Wire: `edge_out` is a list of tagged commands, with no numbers. `edge_in` is an
event or null, and `response` is gone. The asker holds `["Asks", "Doublings"]`,
and a doubling event's value is `{"n": 5, "double": 10}`. The canvas holds
`["KeyDowns", "Time"]`, plus `"Frames"` while it runs. A key or a frame sends
`{"Read": "Time"}`, and the reading comes back as an event of `"Time"`. `spec/`
owes this, the pump's rule order, and a loop without `Sent` or `unanswered`.
