---
managed-by: Skill(llm-subtask)
status: done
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

- [x] `sources.Event`; a subscription typed by its value; `fits` checks both
- [x] `canvas.py`, `ask.py` match on events; `Inbox`, `KeyDown`, `Ask` go
- [x] `wire.py`, `replay.py`, the tests, `README.md` brought along
- [x] try for no narrowing in `step` (`trash/event-guard-probe/`); checks

## Decisions

- `Event[S, Value]` lives beside `Reply`: "every event has the subscription it
  came from, and the value its source gave". `Subscription[Value]`;
  `KeyDowns(Subscription[Key])` has no field; `Watch(Now())`.
- `sources.fits(output, value)` replaces `is_outcome`: one check, for a command
  or a subscription, by the type argument its class gives.
- The host gives `Event(subscription, data)`, as it gives a response's data:
  `Arrival = Event[Subscription[object], Data] | Response`. `step` checks either
  with `fits` and narrows both at one `is_message`, just before `update`.
  `Arrival` and `Output` lose their `Message` parameter.
- `Machine.subscriptions` returns `Sequence[Subscription[object]]`. Nothing is
  translated: an event names its subscription, so a parent can tell whose it
  is. Canvas's parts need only that: the clock's `Watch` passes up unchanged.
- A program's edge-input is only events and replies. Parts take whatever their
  parent gives (the clock, a `Command`), so `Machine` keeps `EdgeInput` free.
- `replay.Wire` goes; `replay` takes the level reader. An event's subscription
  is found among the previous line's subscriptions by its encoding, so nothing
  maps a name to a class.
- `encode_kind` writes a kind-valued field as a kind (`payload` folded in), so
  `Watch(Now())` stays `{"Watch": "Now"}`.
- New test `it_refuses_a_value_its_subscription_does_not_give`, seen red with
  the event's `fits` assertion removed.

## Open Questions

- Narrowing: one place now, not none. Tried: (1) bound `step`'s `Message` to
  events and replies: pyright holds `Event` and `Reply` invariant (a dataclass's
  `__replace__`), and a bound would not narrow anyway. (2) A guard that reads
  `update`'s annotation (`checked.py`): about 20 lines, 6 strict errors on the
  `typing` reflection APIs, and it misses a one-member message type (canvas)
  without another special case. (3) Programs taking the broad
  `Event | Reply` and narrowing by pattern (`int(n)`) needs no guard, but undoes
  002's decision that a program states the messages it accepts. I recommend the
  one guard.
- `step` passes an event from a subscription no longer held; it drops a
  response nobody is owed. Dropping it would cost `LoopState` the subscriptions.
  The replay harness refuses one. Owner's call.

## Final report

pyright 0 errors; ruff clean; pytest: 10 failed (the baseline ten), 8 passed
(the 7, plus the new refusal test). Deviations: none.

The wire. `level_out.subscriptions`: `"KeyDowns"` (was
`{"KeyDowns": "KeyDown"}`), `"Asks"` (was `{"Inbox": "Ask"}`), and
`{"Watch": "Now"}` as before. `edge_in`'s `{"message": {"kind", "value"}}` is
now `{"event": {"subscription", "value"}}`, where `subscription` is as the
previous line's `level_out.subscriptions` wrote it, so no event is on a first
line. `ask` has no `Ask` message: it subscribes to `Asks`, which gives an int.
`spec/` owes this: the ask and canvas READMEs, the traces, and the TODO on where
messages come from.
