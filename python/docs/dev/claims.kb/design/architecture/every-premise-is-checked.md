---
label: EVERY_PREMISE_CHECKED
standing: agent
todo: true
why:
  - ../principles/failure-is-loud.md
  - a-composite-is-a-machine.md
  - a-dense-source-is-sampled.md
  - ../principles/a-rule-is-removed-by-a-change-of-presentation.md
---

# Every rule an author must keep is refused when broken

No rule of the library rests on its author's care alone: each is refused
by the checker or by an assertion that names the fault.

Six rules are stated today and checked by nothing, and each fails
silently:

- an arena gives what follows a placed view through `within`; unwrapping
  by `.value` gives to every part;
- a hand-written parent keeps each part's view in its place, or routes
  what follows it itself;
- a host with no `SyncPerformer(Read, read)` gives a sampling program no
  sample;
- a result that the program holds no subscription to is dropped;
- an event the world gives at a place past a row's end is held by no part,
  and dropped;
- a parent's own messages are in no place: a placed one is handed to its
  parts, never to `handed`.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable.

The last two are the design ("held is one rule"), so what they are owed is an
aid an author can switch on, not a refusal. They are stated in `Placed.within`'s
docstring, `Machine`'s, the spec's "Composition" and `/python/README.md`.

Checking is the fallback. A premise that some presentation keeps by
construction is better removed than checked (PRESENTATION): the second rule
above is the first candidate ([PARENT_COMBINATOR][]).

[PARENT_COMBINATOR]: a-parent-is-written-with-a-combinator.md
