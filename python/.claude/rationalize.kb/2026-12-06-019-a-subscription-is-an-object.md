---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last two especially
  - python/tea/machine.py # the matching code: is_of, is_held, and what takes generic aliases apart
  - python/tea/loop.py
  - python/tea/sampling.py
  - python/tea/wire.py # written_name, and how a subscription is written
  - python/tea/monitor.py
  - python/ask.py
  - python/canvas.py
  - python/.claude/rationalize.kb/2026-12-06-017-third-review.md # findings 3 and 6: what the class form costs
---

# A subscription is an object of our own, not a class

**Parent:** [the plan](../rationalize.md) (nineteenth)

## Problem Statement

Earlier today the owner ruled that a subscription is a class, checked with
`isinstance`. Having seen it built, they doubt it: "is class-based
subscriptions helping us more than it's causing pain? I suspect we might
should use our own objects rather than types." The coordinator agrees, on this
evidence from units 016 and 017:

- The second kind of subscription is already not a class.
  `tea.Sampled[tea.Time, browser.Frame]` is a class given arguments;
  `isinstance` does not work on it, and `type[TimeAtFrame]` is a fiction only
  the checker reads.
- Covering that takes code that picks generic aliases apart at run time, and
  a string syntax in the trace (`"Sampled[Time, KeyDown]"`).
- One name is both a type and a value. A configured source ("a tick every 16
  ms") cannot be written. And the cure planned for that, a predicate, was an
  object standing where a class goes.

So: a subscription is a frozen dataclass of the library's own, with one job,
to say whether an event matches it. Only the subscription side changes.

- An event stays a plain frozen dataclass instance, and programs match on it
  as they do now (`case Ask(n)`). `update` still returns what it causes.
- `subscriptions` returns subscription objects: for "any event of this class",
  something that reads like `tea.Each(Ask)`; for the time at each frame,
  something like `tea.Sampled(tea.Time, at=browser.Frame)`, a value. The names
  are placeholders: settle them by how `ask.py` and `canvas.py` read.
- `step` gives a program an event only if a subscription it holds matches,
  and that check is what narrows the event to the program's message type, with
  no unchecked assumption. Prove this under the checker before building on
  it; if it cannot be had without a cast in disguise, stop and report, since
  this is the benefit the class form was chosen for.
- A sampled event's type is a real type, separate from the subscription that
  asks for it. No name is both.
- In a record a subscription is written as any other dataclass instance is,
  with a class it holds written as its bare name. The bracket syntax goes.
  Reading a trace still builds only what the caller's vocabulary holds.
- What picks generic aliases apart at run time should have no use left.
  Delete what does not.

Not to be built, by the owner's word: predicates, configured sources. Say in
your Final report, in two or three lines, what each would be as a member of
this family, so that the claim "this form has room for them" is checked.

Commits that each pass the checks. The record last.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

## Decisions

## Open Questions

## Final report
