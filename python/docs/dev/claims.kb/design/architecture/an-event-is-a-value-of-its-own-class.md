---
label: EVENT_IS_A_VALUE
standing: agent
why:
  - ../principles/kinds-are-counted-and-folded.md
  - ../principles/one-duty-per-kind.md
  - ../principles/wants-are-declared-as-values.md
---

# An event is a value of its own class, caused and given alike

One kind, the event, is what `update` returns to cause something and what
a subscription names to be given something. An event is an instance of a
frozen dataclass: immutable all through, hashable, compared by its key
(`key`), which tells `True` from `1` from `1.0` as `==` does not.

> [!@bukzor] a6eaef15 line 1033: "proposal, for you to tear down as strawman:
> Returning Event from update means: I hereby cause this event. Returning
> Event form subscriptions means: I want to know about the result of such
> events. In that world, I don't see that Command is necessary to hold as
> a separate thing? In fact it's useful to have them match across update
> and subscriptions."

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable: the
> strawman stood.

`Command`, `Reply`, `Request` and `Response` folded into it. The pump asserts
that each event it is given is a value, naming the event (`tea/core/machine.py`,
`is_value`).