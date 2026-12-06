---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "The owner's rulings, 2026-12-06": their words on edge configuration
  - python/tea/machine.py
  - python/tea/host.py # Command, Subscription, Event, Reply, Now, gives
  - python/tea/loop.py
  - python/tea/pump.py # a response is queued behind earlier arrivals, and answered in the same drain
  - python/tea/browser.py # Frames, which gives an Instant today and should give nothing
  - python/canvas.py
  - python/pump_test.py
---

# A subscription is an edge configuration: `Sampled`

**Parent:** [the plan](../rationalize.md) (eleventh)

## Problem Statement

A machine here takes only edges. The canvas's clock needs the time, and
commit `4fda71e` got it there by making each `Frames` event carry an
`Instant`. The owner rejected the reasoning: a frame is "it is time to draw",
the time is another thing, and the clock wants the time, not frames. They also
rejected stamping every event with its time, as a special case. What they
asked for is general. Some inputs have far more moments than a machine should
be called for (the clock's ticks, a mouse's moves; at worst a continuous
signal). A program should declare, as data, which edges it wants made from
such an input, and a subscription is already a program's declaration of the
edges it wants. Their picture is an oscilloscope's settings: declared
preprocessing of a raw signal.

The design to build, from that conversation:

- `Frames` gives nothing.
- `tea.Sampled(what, at=...)` is a subscription: `what`, read at each
  occurrence of `at`. For the clock, `tea.Sampled(tea.Now(), at=browser.Frames())`
  is "the time, at each frame". `what` is a command that can always be
  answered at once (`Now()`), so one host module, the command's handler,
  serves a command sent once and a reading taken repeatedly.
- Its meaning is a machine, and that machine is written here, pure: the
  reference machine. It wraps a program's machine and is itself an ordinary
  edge-only `tea.Machine` to the host. Where the inner program holds
  `Sampled(Now(), at=Frames())`, the outer one holds `Frames()`, sends `Now()`
  at each frame, and hands the inner program one event when the reply comes.
  The host gains nothing and knows nothing of sampling. A host may later
  replace this with a native shortcut that gives the same events; do not build
  that, but say in the reference machine's docstring that it is the meaning
  such a shortcut must keep.
- A program opts in by wrapping its machine. The base `Machine` and the pump
  do not change.
- `canvas.py` is written against it, and the pump test drives it through run,
  pause, wait, step, resume.

Yours to settle, by how the canvas reads, and report:

- What a sampled event carries when its trigger has a value of its own (a
  key): both must reach the program.
- How the match site reads. `case tea.Event(tea.Sampled(tea.Now(),
  browser.Frames()), now)` is long; find the form a first reader would thank
  you for, without hiding what is subscribed to.
- Order: a trigger waits for its reading, and nothing later overtakes it.
- The run-time check `gives` reads a type argument off a class; a generic
  wrapper's value type depends on its field.
- Whether the clock now reads the time at a key press too, so that a pause
  freezes at the key and a resume counts from it, as the level design did.
  Prefer that if it reads no worse: it is what the generality is for.

Only `Sampled`. Debounce, throttle and the rest are named in the owner's
picture and are not needed by any acceptance criterion.

One commit for the library, one for the canvas and tests, then the record.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

- [x] Library: `tea/sampling.py` (`Sampled`, `Sample`, the reference machine
      `Sampling`) and its pure tests; `tea.tea` exports them and `Now`
- [x] `canvas.py` against it, the time read at keys too; `Frames` gives
      nothing; the pump test and the hand-written canvas trace follow
- [x] Record

## Decisions

- A sampled event's value is `tea.Sample(reading, at)`: what was read, and
  the trigger's own value, named to echo `Sampled(what, at)`. A frame's is
  `Sample(now, None)`, matched as `tea.Sample(now)`.
- The match site mirrors the construction, one part per line:
  `tea.Event(tea.Sampled(tea.Now(), at=browser.KeyDowns()), tea.Sample(now, at=key))`.
  Pyright narrows through it (`key: Key`). Named constants as value
  patterns were rejected: they hide what is subscribed to and do not narrow.
  The clock, which has one subscription, matches `tea.Event(_, tea.Sample(now))  # a frame`.
- Order: `Sampling` holds whatever arrives behind the first reading not yet
  taken. A reply goes to the earliest unanswered equal command, which is exact
  for commands answered at once, as `Sampled`'s docstring requires. The
  program's own commands are tracked too, so a program that sends `Now` itself
  still gets its own replies. Tested in `tea/sampling_test.py`.
- `gives` is unchanged and is never asked about a `Sampled`: the host never
  holds one, and the event is built from an event and a reply the loop has
  already checked. If a `Sampled` did reach the host, the assertion would
  fail, because its type argument is a generic alias.
- Time at keys: yes. `Running(origin, shows)` replaces
  `Running(shows, last_frame | None)`, so the two frame cases become one. A
  step while running counts the time elapsed first, as the level design did.
- `is_message_by_assumption` moves to `machine.py`, so `step` and
  `Sampling` share one stated assumption.
- `Sampling`'s subscriptions are deduplicated, since a host would otherwise
  run a source twice.

## Open Questions

- An event from a trigger the program no longer reads is dropped: there is
  nothing to give the program in its place. The loop passes such events on
  (For the owner, 4).
- `Sampling` sends commands typed `tea.Command[object]`, so a pump's
  interpreter loses the program's command type and needs a `case _: raise`.
- `Canvas.update` needs `case _: raise AssertionError(msg)`: pyright narrows
  each nested pattern but cannot see that the two together are exhaustive.

## Final report

Checks: pyright, ruff check and ruff format are clean. pytest: 10 failed, 11
passed. The ten are the same stale replay tests, and the three new passes are
`tea/sampling_test.py`. I watched each new test fail under a mutation. The
pump test's times are 0, 16, 32, 40, 56, 72: the pause freezes at the key, and
the resume counts from it. No deviations from the brief.

Wire: subscriptions are still `"KeyDowns"` and `"Frames"`, because the host
never sees a `Sampled`. Every key-down and frame now has `edge_out`
`[{"number": n, "command": "Now"}]`, and the next line answers it,
`{"response": {"number": n, "outcome": <ms>}}`. That response line is where
the view and subscriptions change. A frame event's value is `null`. `spec/`
owes all of this. Acceptance criterion 3 in `../rationalize.md` still says
the canvas has a level-input.
