---
label: COMPOSITE_IS_A_MACHINE
standing: agent
why:
  - ../principles/kinds-are-counted-and-folded.md
  - ../principles/the-prior-art-is-honored.md
  - ../owner-goals/formal.md
  - a-cause-only-causes.md
  - ../owner-goals/views-placed.md
  - ../principles/a-rule-is-removed-by-a-change-of-presentation.md
---

# A row of machines side by side is a machine

`tea.MachineParallel(p0, ..., pn)` is a tea machine, and `tea.MachinePair(a, b)`
is the row of two. A part is told apart by its index: its messages, causes and
view are placed, `Placed(i, ..)`, and its subscriptions are placed
(`InPlace(i, s)`). Each part is given what follows its own outputs: what it
causes and what it shows. One rule, `Placed.within(give)`, places what follows
a view and what follows a cause alike. An event in no place reaches every part
that holds it.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable
> (`/python/.claude/rationalize.md`, "Vetoable, not waiting", items 11, 12, 20
> and 22).

It is the prior art's "composition is an operation": the composite is the same
kind of thing, so a law about parts can be stated. With places as indexes the
law is one rule, flattening: a row that holds a row is the row of all the
parts, its places renamed (the spec's "Composition").

"An event in no place reaches every part that holds it" is the one rule of
composition that no change of presentation eliminates (PRESENTATION). It is
where two kinds of routing meet, and both are needed:

- routing by class: subscriptions, by which the world's key reaches both of
  the canvas's parts and a reading reaches a `Sampled` in a part;
- routing by address: places, by which what follows a part's output returns
  to that part.

With address alone, every part's `Sampled(Time)` needs a copy someone writes.
With class alone, two `Counter`s cannot be told apart. So the rule is
localized ([BROADCAST_ONCE][]), and one restriction of it is open
([EACH_UNPLACED][]).

> [!DRAFT] agent-authored 2026-12-08 by the session `python-reader`, at the
> owner's request to it ("please amend the python design claims, with !TODO
> where you present future direction"), and landed here by
> `python-rationalize`; vetoable. The draft:
> `/python/.claude/postbox/from/python-reader/000-change-of-presentation-amendments.md`.
> It gives the reason for the plan's "Vetoable, not waiting", item 23.

[BROADCAST_ONCE]: the-broadcast-rule-is-stated-once.md
[EACH_UNPLACED]: each-gives-no-placed-event.md
