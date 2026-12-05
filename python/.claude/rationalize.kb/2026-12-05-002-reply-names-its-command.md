---
managed-by: Skill(llm-subtask)
status: done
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

- [x] probe the loop's typing (`trash/reply-guard-probe/`)
- [x] `Request` goes; `sources.Reply`; the loop holds unanswered commands
- [x] `ask.py`, `replay.py`, the tests, `README.md` brought along
- [x] checks, commit

## Decisions

- Names: `CommandNumber` (no request is left for `RequestNumber` to number);
  `Response` stays the host's answer, a number and data (the owner's own
  example; the wire's key); `Reply[C, Outcome]` is the program's message;
  `Sent` is `(number, command)`; `LoopState.commands_sent`, `.unanswered`.
- `Reply` lives in `sources.py` beside `Command`: a program names it as it names
  `sources.Command`, so `tea.py` does not re-export it.
- Data to a checked outcome: `sources.is_outcome` reads the `Outcome` the
  command's class names in its `Command[...]` base, and `wire.is_of` checks it
  exactly (a NewType as its supertype; None as None). `decode` shares `is_of`.
  Outcomes are passed through as data, so only scalar outcomes pass, which is
  every outcome today. An outcome of the wrong type fails hard. Before, a
  response to a request with no `response_as` was dropped whatever it held.
- `Command[None]` answered: built as decided; it cost `ask.py` one `case`. The
  test host now answers `Hello` and `Log` with `None`.

## Open Questions

- The one assumption the checker can't see: `step`'s nested `is_message` guard
  narrows a `Reply` to the program's `Message` by checking only that it is a
  `Reply`. No Python type can say "Message contains `Reply[C, Outcome]` for
  every C the program sends". Pyright rejects a bound that mentions another
  type parameter, and it narrows a generic class from `object` to `Unknown`
  arguments. So the guard does what a `cast` would, and its docstring says so.
  The program's half is checked by nothing: a program that leaves a reply out
  of its `Message` fails at run time, when its `update` returns None. A fully
  checked guard would reflect on the program's `update` annotation, about 25
  lines of reflection on `Any`-typed APIs. I judged it not worth those lines.
  Overrule if the owner counts this guard as a cast.
- `Reply[Double, str]` type-checks in a message union. Pairing is checked only
  at run time (`is_outcome`).
- `is_outcome` reads only a direct `Command[X]` base. No command needs more.

## Final report

pyright 0 errors; ruff clean; pytest: 10 failed (the baseline ten), 7 passed
(the old 6, plus `it_refuses_an_outcome_its_command_is_not_answered_with`,
seen red under a mutation of `is_outcome`). Deviations: none.

The wire: an `edge_out` entry is `{"number", "command"}`, with no
`response_as`. Every command is owed a response, a `Command[None]` too, with
outcome `null`. A response of the wrong type for an unanswered command is an
error, not dropped. `ask` takes no `Answer` message kind. `spec/` (the ask
README, its traces, the procedure for dropping responses) owes this.

Next unit, what I would do: treat a subscription like a command. A message from
a source is `(subscription, value)`, matched as
`case Event(KeyDowns(), key)`, with the value checked by the type the
subscription class names, as `is_outcome` does. Then `Inbox.message`,
`KeyDowns.message` and `replay.Wire.kinds` go, and the trace names a message by
its subscription. `Watch.command` becomes an instance, `Watch(Now())`: data, not
a class. `wire.Kind`, `decode` and `encode`'s class branch then go too.
