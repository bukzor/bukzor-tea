---
label: Q2_TEST_INTERPRETER
standing: agent
why:
  - ../findings.kb/elm-style-mapper-equality.md
  - ../findings.kb/python-route-equality-and-pickling.md
  - ../python-implementation.md
---

# Q2 tests what `update` decides, not where a reply goes

The core should ship a small test interpreter that takes a command and a
fake reply for each leaf type, and returns the messages the program would
receive, routed through every `map` or tag.

> [!DRAFT] agent-authored 2026-11-27, vetoable

Q2 now reads:

> `update` and `subscriptions` are testable by plain equality on their
> return values, with no DOM and no mocks.

Equality on the return value checks that `update` chose the right command.
It does not check that a reply to that command reaches the right message
through the routes. Two spikes built the helper that does:

- The Elm-style TypeScript spike's `simulate(cmd, fakes)` is 6 lines, and
  its fakes table is type-checked against the command's leaf types. It
  checks routing end to end without regard to how the mappers were
  written, which the spike prefers to any equality that ignores functions
  ([equality finding][eq]).
- The Python spike's core has `perform(cmd, handlers)`, a synchronous test
  interpreter used on all three routing shapes, and a test that a fake
  reply through two levels comes out as `Panel(Counter(Stepped(10)))`
  ([pickling and equality][py]).

Neither spike tested the helper under the other designs in TypeScript,
where equality on the data command already covers routing; the helper is
then a convenience, not a necessity. Its cost is a few lines of the core,
counted in Q1.

Proposed addition to Q2:

> The core also exports a small test interpreter (`simulate` in TypeScript,
> `perform` in Python). Given a command and a fake reply for each leaf
> type, it returns the messages the program would receive, so a test can
> check where a reply goes without running a loop.

[eq]: ../findings.kb/elm-style-mapper-equality.md
[py]: ../findings.kb/python-route-equality-and-pickling.md
