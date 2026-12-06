---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Probe the narrowing under the checker (`trash/019/probe.py`, `variants.py`)
- [x] Subscriptions as objects: library, programs, tests, README (commit 1/2)
- [x] Delete what picks generic aliases apart; the wire's bracket syntax (2/2)
- [x] Mutations; both programs read top to bottom; this record

## Decisions

- `Subscription[Message]` is a Protocol with one method, `match(event) ->
  Message | None`: the event as its holder's message, or None. Not a `TypeIs`,
  which the checker trusts unread: here each `match` body must give a value of
  `Message`, and the checker checks that it does. `held(event, subscriptions)`
  is the first match; `step` and `Sampling` give the program that.
- Names: `tea.Each(Ask)`; `tea.Sampled(tea.Time, at=browser.Frame)`, a
  subscription; `tea.Sample(reading, at)`, the event it matches. A class held
  by a subscription is its `source`, as in `Read(source)`.
- `Each` matches with `isinstance`, as the owner ruled for classes; it was an
  exact class check before. No program here has a subclassed event.
- Two concessions to the checker, each commented or local: `Sampled` declares
  type defaults (`= object`), and `Sampling` reads a `Sampled` only through
  helpers typed `Subscription[object]` (`taken`, `waiting_at`). Without these,
  a pattern on a generic class gives unknown types or "never matched".
  `Sampled.match` captures with `object() as` for the same reason.
- `machine_test.py` is gone: its one test moved to `DescribeSampled`, with a
  third assertion, since dropping `Sampled`'s source check survived the two.

## Open Questions

- `Sampling.arrive` gives an event once per subscription that matches it, so
  two equal subscriptions give it twice. Older than this unit; `step` gives it
  once. Not met by either program.
- None means "no match", so a message type holding None would be ambiguous. No
  event is None.

## Final report

Checks clean: pyright 0, ruff, format; pytest 19 passed. Mutations seen red:
`Sampled` ignoring `at` (1 test) or `source` (1, after the added assertion);
`Each` matching anything (3); `Sampling` giving without `held` (1); the wire
without its class branch (4). Commits: the switch, then the deletion.

Lines, now/before: `machine.py` 66/83, `wire.py` 89/105, `sampling.py`
173/149, `canvas.py` 211/209, `ask.py` 76/76. The checker-only fiction
`type[TimeAtFrame]` is gone; every `TimeAt*` is a `type` statement.

Wire, owed by `spec/` and its traces: a sample `{"Sample": {"reading":
{"Time": {"now": 5020}}, "at": "step"}}`; a subscription `{"Each": {"source":
"Ask"}}` or `{"Sampled": {"source": "Time", "at": "KeyDown"}}`. The plan's
criterion 4 ("a class, or a class given arguments") and "For the owner" item 4
are now stale (the coordinator's).

Room for the two held forms, unbuilt:
- A predicate is one more frozen dataclass, `Where(KeyDown, key=" ")`, whose
  `match` checks a field; its fields are data, so the wire writes it as it is,
  with no class encoding. `Sampled.at` could then be any subscription.
- A configured source, `Every(ms=16)`: the host reads its fields when it
  reconciles subscriptions and starts that timer; `match` accepts the ticks it
  gives. The configuration is the subscription's value, which a class could
  not carry.
