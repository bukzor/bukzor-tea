---
label: CHILD_ROUTING_DECLARATION_HIDDEN
standing: open
why:
  - ../../findings.kb/effect-tea-size-breakdown.md
  - ../../findings.kb/effect-tea-interpreter-typing.md
  - ../../findings.kb/effect-tea-instance-numbers.md
---

# The library keeps each child's state, out of the parent's sight

This is effect-tea's whole model. The parent declares its children and
the library runs them: it writes the routes, holds each child's state
where the parent cannot read or write it, and numbers each start of a
child so that a reply to a replaced child is refused. The parent then
asks a child for data through the child's outputs, sends it data through
`tell` or external messages, and hears from it through events.

What it keeps:

- Encapsulation: a child's state is its own.
- Stale-reply protection for keyed children, built in
  ([instances][inst]).

What it costs:

- Size. About half of effect-tea's API is composition and routing, most
  of it the machinery for hiding state ([size][size]). That is by the
  spike's hand classification; a different assignment moves about 30
  lines.
- The core stops being style-neutral and small: F11 says the core places
  no constraint on how `update` is written, and a parent that cannot see
  its child's state cannot write a reset as an assignment. Q1's line
  budget is unlikely to hold. The spike judged the budget a mismatch;
  nothing was built to measure it.
- A weaker T2: effect-tea checks that a program has a `runCommand`, per
  program, not a combined handler set ([typing][t2]).
- Read as text and not run: no error text or behaviour here is measured.

What it would change in `SPEC.md` if chosen:

- F6: replace "mapping is all embedding needs" with the full child model.
- Add concepts the spec does not have: events, outputs, external
  messages, `tell`, and instance numbers.
- F11 and Q1: reword both; T2: say it is checked per program.

[inst]: ../../findings.kb/effect-tea-instance-numbers.md
[size]: ../../findings.kb/effect-tea-size-breakdown.md
[t2]: ../../findings.kb/effect-tea-interpreter-typing.md
