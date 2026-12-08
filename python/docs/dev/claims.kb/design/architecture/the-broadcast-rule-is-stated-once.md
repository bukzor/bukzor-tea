---
label: BROADCAST_ONCE
standing: agent
todo: true
why:
  - ../principles/a-rule-is-removed-by-a-change-of-presentation.md
  - a-composite-is-a-machine.md
  - ../owner-goals/formal.md
---

# The rule for an event in no place is stated once, and the rest derived

"An event in no place reaches every part that holds it" is stated once, as
the step of a placed subscription's machine (`Placing.step`), and every other
statement that carries it is derived from that one.

Today five statements carry it, each on its own
(`/docs/dev/formalization.md`, PLACES):

- "of a class" reaching placed events, but for `object`;
- what follows a part's output, with its exception for a parent that causes;
- the tree's exception to flattening: a pair of pairs takes `Placed(1, m)`,
  which reaches two parts and which no event of the row becomes;
- thinning's "in no place";
- views.

> [!DRAFT] agent-authored 2026-12-08 by the session `python-reader`, at the
> owner's request to it ("please amend the python design claims, with !TODO
> where you present future direction"), and landed here by
> `python-rationalize`; vetoable. The draft:
> `/python/.claude/postbox/from/python-reader/000-change-of-presentation-amendments.md`.

The derivations are the Lean's to hold, and the kernel session is at them
(the bridge plan's unit 023, stage 2); the spec's sentences follow that unit,
not apart from it.
