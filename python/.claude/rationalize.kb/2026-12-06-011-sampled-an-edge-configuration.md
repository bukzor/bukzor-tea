---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
