---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - layering/python-tea.md # the probe of this tree: Findings, the table's rows 1 to 4, and "For the Python's session", items 1 to 3; read only
  - layering/policy.md # the claims it cites: READS_TRUE, TEST_EDGE, SKIP, DECLARED_ONCE, EDGE_USED, TEST_SUPPORT, STRICTIFY; "Declaring a layering"; read only
  - python/.claude/rationalize.kb/2026-12-08-068-cut-into-packages.md # the cut this amends
  - python/layering.py
  - python/layering_test.py
  - python/README.md # the layers, and the checks
  - python/tea/ # each layer's facade and edge modules
---

# The layering, declared once

**Parent:** [the plan](../rationalize.md) (seventy-second)

## Problem Statement

Unit 068 cut `tea/` into layers from the layering policy as it then read.
The layering sprint has since read the cut against the policy, and the
owner has ruled three claims from that reading (`/layering/policy.md`):

- READS_TRUE: every line of a layering reads true: a declared edge is one
  the layer's own code uses, and a name a facade gives out is that layer's
  to give.
- TEST_EDGE: an edge that only a layer's tests use is declared apart from
  the layer's own.
- SKIP: a declared edge may skip a layer that another path reaches.

The cut breaks the first two: `tea/host` declares an edge to `tea/record`
that only its tests and test support use; the edge modules re-export the
core's fixtures beside its real names; and the facades export test
support (`fixtures`, `testing`) whole.

Land items 1 to 3 of `/layering/python-tea.md`, "For the Python's
session". They are that probe's recommendations, unruled, and this
session takes them: each makes a line of the layering true. In short:

1. The layering is declared once, as a table in `layering.py`: each
   layer, its edges, and its `tests` and `support` groups with theirs.
   Every import is held to the group its module is in, and a declared
   edge that no module of the group imports is reported.
2. The four edge modules go (`tea/derived/core.py`, `tea/host/core.py`,
   `tea/host/record.py`, `tea/record/core.py`); each module imports the
   lower layer's facade itself.
3. Test support comes off the facades; tests and `traces.py` import those
   modules by path.

Not item 4 (the monitor's sink): it waits on the owner. Not the names
(`bkz/strict`, `bkz/world`), the bindings, or distributions.

No behaviour changes: no trace, no wire, nothing a program is written
with (`from tea import tea` and every name of `tea/tea.py` as it is).
Each layer's tests still run with the layers above it unimportable, by
the declaration and not by 068's guess: show it as 068 did. See the new
check fail on an import against the table, and on a declared edge
nothing uses, and pass once each is mended. Then `python/README.md`, and
an item on `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
only if a binding would need to follow (say which paths moved).

Report: what `layering.py` prints before and after; the files touched;
and anything of the probe's page that the tree showed to be wrong.

**Scope (only these files):** this file; `python/**` except
`python/docs/**` and `.claude/rationalize.md`. Not `spec/` (but a path in
`spec/README.md` that a move breaks: fix that link alone).

## Steps

## Decisions

## Open Questions

## Final report
