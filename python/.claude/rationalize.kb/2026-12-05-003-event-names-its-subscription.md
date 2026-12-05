---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the acceptance criteria
  - python/tea/sources/sources.py # Command, Reply, is_outcome: the pattern to follow
  - python/tea/sources/browser.py # KeyDowns
  - python/tea/loop.py
  - python/tea/wire.py # Kind, decode, encode's class branch: what should go
  - python/replay.py # Wire.kinds
  - python/canvas.py # the program with subscriptions, and parts that hand theirs up
  - python/ask.py
  - python/.claude/rationalize.kb/2026-12-05-002-reply-names-its-command.md # its Decisions, Open Questions, and "Next unit"
---

# An event names the subscription it came from

**Parent:** [the plan](../rationalize.md) (third)

## Problem Statement

Unit 002 removed one function passed as data: a reply now names its command.
The same thing remains on the other side. A subscription carries the class its
messages should be wrapped in (`KeyDowns(KeyDown)`, `Inbox(Ask)`), the trace
writes that class as its name (`{"KeyDowns": "KeyDown"}`), and to read a trace
the harness looks classes up by name (`replay.Wire.kinds`). The owner on this:
"I'm concerned about our encoding of classes as names of classes. It smells a
bit too much of `pickle.dumps` to me."

Make a subscription to its events what a command is to its reply:

- A subscription is typed by the value its events carry, as a command is by
  its outcome.
- What reaches the program from a source is the subscription and a value:
  "every event has the subscription it came from, and the value that source
  gave". The program matches on it, `case Event(KeyDowns(), key)`. The name
  `Event` is a placeholder: settle it by the standard.
- No class or function is a field's value anywhere, and none is written to the
  trace. `Watch(Now)` holds a class today; it should hold data.
- `Inbox` is "messages of some kind, from whatever the host wires up": it says
  nothing about what the source is. `ask.py` should subscribe to a source it
  names itself, as it sends commands it names itself.
- Then delete whatever nothing needs: `wire.Kind`, `decode`, `encode`'s class
  branch, `Wire.kinds`, the message classes that only wrapped a value. If one
  mechanism can check both an outcome against its command and a value against
  its subscription, there should be one.

Yours to settle and report:

- `Machine.subscriptions` returns `Subscription[EdgeInput]`, and its docstring
  says a parent translates its parts' subscriptions to its own messages. Say
  what that type and sentence become, by what `canvas.py`'s parts need.
- Whether a program's edge-input still needs any message that is neither an
  event nor a reply. `canvas.py`'s parts take a `Command` from `keymap`; that
  is the parent calling a part, not the host.
- Unit 002 left one unchecked narrowing in `step` (`is_message`). You will meet
  its twin for events. Aim for one such place in total, not two, and try once
  more for none: the edge-input a program declares is the only source of the
  problem, so consider what `step` could ask of the program's type instead.
  Report what you tried.

**Scope (only these files):** `python/*.py`, `python/tea/**/*.py`,
`python/README.md`, this file.

## Steps

## Decisions

## Open Questions

## Final report
