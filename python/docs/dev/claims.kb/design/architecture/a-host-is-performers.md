---
label: HOST_IS_PERFORMERS
standing: agent
why:
  - ../owner-goals/host-generic.md
  - ../principles/kinds-are-counted-and-folded.md
  - ../principles/types-carry-the-bounds.md
---

# A host is a pump and performers, and knows no program

`Host(program, performer, world)`: the program's performer and the
world's, each a sum (`p + q`) of modules. A module is a
`Performer(Cause, perform)`, which gives what follows later, or a
`SyncPerformer(Cause, read)`, which gives before it returns. A
performer's type comes only from its own arguments, so the checker
refuses a host that leaves a cause unperformed wherever its types can
see it.

> [!@bukzor] a6eaef15 line 2885: "tell me: how come a reader isn't a
> "performer of a read" ?" And a6eaef15 line 2920: "So it's more like
> Performer versus SyncPerformer?"

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable.

Two kinds of module is the count found; the owner's ideal is zero (the
ledger's `HOST_GENERIC`).