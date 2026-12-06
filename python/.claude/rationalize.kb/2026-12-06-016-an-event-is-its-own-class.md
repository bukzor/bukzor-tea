---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - python/.claude/rationalize.kb/2026-12-06-015-a-trace-names-no-module.md
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last of them especially
  - python/.claude/rationalize.kb/2026-12-06-014-probe-an-event-is-its-own-class.md # the probe's record: what it found and what it cost
  - trash/event-class-probe/ # the probe: the library, ask.py, canvas.py, its tests. Port this.
  - python/tea/monitor.py # built since the probe; the probe knows nothing of it
  - python/tea/wire.py # as unit 015 leaves it: a trace is read against a closed set of classes
---

# An event is an instance of its own class

**Parent:** [the plan](../rationalize.md) (sixteenth)

## Problem Statement

The owner has ruled for the form the probe (unit 014) built: "we could have
subscriptions be classes invariantly, and check subscriptions with isinstance
invariantly", and "using classes for subscriptions, encoded to an
idnetifier-string" is the design now. Bring the probe into `python/`.

- An event is a frozen dataclass instance. `update` returns the events it
  causes and is given events of the classes it holds. `subscriptions` returns
  classes. `tea.Event`, `tea.Subscription` and `tea.Command` go.
- `step` gives a program an event only if it is an instance of a class the
  program holds, checked with `isinstance`, and that check is what narrows the
  event to the program's message type. `is_message_by_assumption` goes.
- In a record, a class is written as its bare name, a string; an instance as
  unit 015 writes one. Reading a trace back still builds nothing outside the
  closed set its caller gives.
- The probe was cut from commit `fae2cef`, before monitors. Monitors, their
  records and `tea.replay` must keep working on the new form, with their tests.

Held as future improvements, by the owner's word, and not to be built: a
subscription with a predicate (a class whose `__instancecheck__` tests a
field), and a structured encoding for one. The class form is chosen because it
leaves room for them. The probe's known cost, that a configured source such as
"a tick every 16 ms" has no form yet, is the same future improvement: leave it,
and name it in Open Questions only if a program here needs one.

When you finish, read both programs top to bottom as their first reader. The
probe noted that some names are both a type and a value (`TimeAtFrame`); if a
line reads falsely because of it, say so in Open Questions.

Commits a reviewer can read one at a time: the library and `ask.py`; sampling
and the canvas; the record.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

## Decisions

## Open Questions

## Final report
