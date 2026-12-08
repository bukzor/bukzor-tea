---
label: VIEWS_PLACED
standing: agent
why:
  - a-composite-is-a-machine.md
  - ../owner-goals/cares.md
  - ../principles/types-carry-the-bounds.md
  - ../principles/the-program-is-the-reader.md
---

# A row shows each part's view in its place

A row's view is its parts' views, each placed: `Placed(i, view)`. What
follows a view, a button's event, goes back to the part that showed it, by the
rule that places what follows a cause (`Placed.within(give)`).

> [!DRAFT] agent-authored 2026-12-07, `python-rationalize`, vetoable
> (`/python/.claude/rationalize.md`, "Vetoable, not waiting", item 20). The
> reasons for the choice are stated here, once; the repository ledger's
> `VIEWS_PLACED` points at this claim.

Against marking each input for the row's view to map: an author marks
nothing, the types stay exact, a parent that drops a place is refused by the
checker, and two parts that each define `View` share a trace. The kernel
session reached the same form blind
(`/docs/dev/mealy-kernel/docs/tea-view-inputs.md`).

Its limit: an arena that unwraps a placed view by `.value` gives what follows
it to every part, silently ([EVERY_PREMISE_CHECKED][]).

[EVERY_PREMISE_CHECKED]: every-premise-is-checked.md
