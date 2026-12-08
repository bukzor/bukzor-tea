---
label: PARENT_COMBINATOR
standing: agent
why:
  - ../principles/a-rule-is-removed-by-a-change-of-presentation.md
  - every-premise-is-checked.md
  - a-composite-is-a-machine.md
  - ../method/contending-forms-are-built-and-compared.md
---

# A parent is written with a library constructor

The canvas is the only parent written by hand (`/python/canvas.py`,
`Canvas`). It is three functions around a `MachinePair`:

- `update` turns its own message, a key's `Sample`, into a list of placed
  messages, and passes every other message straight through;
- its subscriptions are its own and its parts';
- its view is a function of its parts' views.

A combinator of those three would keep two of a hand-written parent's duties
by construction: holding what the parts hold, and handing each what that
gives. The third, showing each view in its place, would stay unchecked past
the types. Turning one message into a list is also the shape the run needs to
be a term of the kernel (`/docs/dev/formalization.md`, RUN_TERM), so the same
shape is written by hand twice.

> [!DRAFT] agent-authored 2026-12-08 by the session `python-reader`, at the
> owner's request to it ("please amend the python design claims, with !TODO
> where you present future direction"), and landed here by
> `python-rationalize`; vetoable. The draft:
> `/python/.claude/postbox/from/python-reader/000-change-of-presentation-amendments.md`.

A probe closes it: the canvas written with such a combinator beside the
canvas as it is, compared by what its author writes, by what the checker then
refuses, and by size.

The probe is run (`/python/.claude/rationalize.kb/2026-12-08-069-the-canvas-wiring-probed.md`,
on the TypeScript port's note that the canvas's wiring is where its reader
stumbles). The combinator, `tea.Parent`, takes the wiring from 69 lines to 61
and its score from 39 to 27, changes no trace, and makes a parent that forgets
its parts' subscriptions unwritable. It costs a kind of six type parameters
with one user, and leaves the parts addressed by position and `Caused` as it
is. So the question stays open, for the owner: the evidence is in, and it is
not enough to add a kind unasked.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable.

Closed, 2026-12-08: `tea.Parent(row, holds=, handed=, shows=)`
(`/python/tea/derived/parent.py`), a tea machine made of a row, the
subscriptions it holds of its own, and two functions, in a layer of its own above the core: it is defined from the row
and adds no law. The canvas is one expression of 20 lines, where its wiring
was 69 by hand and 61 as a subclass, and its author writes no type, no place's
type and no `Caused`: each is said by the arguments. The checker refuses a
message at a place a part does not take, one in no place, and a view the parts
do not give.

> [!@bukzor] 2026-12-08, shown the class form and its price: "seems like it
> should be representable as an outer Machine? No? or have tea.parent as a
> higher-order constructor?" And, in a message they then withdrew for that
> question: "i think add it, but mark it as tentative due to no second use
> yet".

It is tentative as they said: one user. What it costs: `handed` must be a
lambda, as a `def` loses the places' exact types; a misplaced message is
reported at the row, not at `handed`; and one rule is unchecked
([EVERY_PREMISE_CHECKED][]).

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable
> (`/python/.claude/rationalize.md`, "Vetoable, not waiting", item 32).

[EVERY_PREMISE_CHECKED]: every-premise-is-checked.md
