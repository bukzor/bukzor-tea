---
label: GROUPED_BY_PROPERTY
standing: user
why:
  - ../goals/lines-read-into-english.md
  - ../owner-goals/formal.md
---

# Code with different properties lives apart

A module holds code of one kind: pure or effectful, formal or fast, what
a program is written with or what a host needs. A module whose halves
are unlike is cut.

> [!@bukzor] 2026-12-06, relayed as verbatim by the session
> `bukzor-tea-git-63` and quoted in `/python/.claude/rationalize.md`, "The
> owner's rulings": "let's separate groups of code with differernt properties:
> the two halves of sampling.py are unlike each other."

A reader, and a proof, can then say one thing of a whole module: "`run.py`
is pure" is a statement the formalization can use.
