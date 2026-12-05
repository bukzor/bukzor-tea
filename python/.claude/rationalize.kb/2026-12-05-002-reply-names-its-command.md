---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - python/.claude/rationalize.kb/2026-12-05-001-zero-type-errors.md
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/tea/machine.py # Request, which goes
  - python/tea/loop.py # step, which resolves a response into a message
  - python/tea/sources/sources.py # Command[Outcome]
  - python/tea/wire.py # Kind, decode
  - python/ask.py # the one program that sends commands
  - trash/echo-reply-probe/echo.py # the typing, probed: V2 is the one that holds
  - trash/echo-reply-probe/today.py # what today's types let through
---

# A reply names the command it answers

**Parent:** [the plan](../rationalize.md) (second)

## Problem Statement

The owner cannot read `Request.response_as: Kind[Message]` as a sensible
statement, and neither can I. Here is what it is, in plain English.

A program's `update` is pure, so it cannot wait for anything. To have something
done it returns a command, `Double(5)`. The host does it later. The outcome,
`10`, can only reach the program as one more message given to `update`. So
something has to turn an outcome into one of the program's messages. Today the
program hands that something over with the command: `response_as=Answer` means
"call `Answer` on the outcome". It is a function, passed where only data may go,
so it is restricted to classes, typed `Callable[..., M]`, and written into the
trace as the class's name. Nothing connects it to the command's `Outcome`
(`today.py`: every wrong pairing type-checks). The host never reads it
(`tea/pump.py` reads only `.command`); only `step` does.

The change: no function is handed over. The loop answers with the command and
its outcome, and the program's own `match` gives it meaning, where the rest of
its logic already lives:

    case Reply(Double(n), doubled): ...

"Every reply has the command it answers, and that command's outcome."

What follows, and is decided:

- `Request` has nothing left but its command, so it goes. A program's
  edge-outputs are its commands.
- Every command is answered once, a `Command[None]` too; a program that has no
  use for an answer matches it and does nothing. There is no flag for "no reply
  wanted". If building this shows it is wrong, build it anyway and say why in
  Open Questions.
- The loop's state holds the commands still unanswered, by number: data, where
  it held classes.
- A program states the replies it accepts in its message type, as
  `echo.py`'s V2 does, and its `match` is exhaustive.
- The names here (`Reply`, and today's `Response`, `Sent`, `RequestNumber`,
  `responses_owed`) are yours to settle by the standard. The host's answer
  (a number and an outcome) and the program's message (a command and an
  outcome) may or may not both deserve a type.

Yours to settle and report: how an outcome arriving as `Data` becomes a checked
`Outcome`. Today `decode` reflects on the message class's one field. The
command is what knows its outcome's type.

Leave for the next unit, but say in your Final report what you would do: the
other places a class or function is passed as a value (`Inbox.message`,
`KeyDowns.message`, `Watch.command`, `replay.Wire.kinds`). Remove from
`wire.py` only what this change leaves unused.

`replay_test.py` and `pump_test.py` state expectations in the old shape: bring
them along. `README.md` describes the modules: keep it true.

**Scope (only these files):** `python/*.py`, `python/tea/**/*.py`,
`python/README.md`, this file.

## Steps

## Decisions

## Open Questions

## Final report
