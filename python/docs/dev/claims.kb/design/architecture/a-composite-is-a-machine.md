---
label: COMPOSITE_IS_A_MACHINE
standing: agent
why:
  - ../principles/kinds-are-counted-and-folded.md
  - ../principles/the-prior-art-is-honored.md
  - ../owner-goals/formal.md
  - a-cause-only-causes.md
  - ../owner-goals/views-placed.md
---

# Two machines side by side are a machine

`tea.MachinePair(a, b)` is a tea machine. Its messages and causes are
`First[..] | Second[..]`, its subscriptions are placed (`InPlace`), and
its view is `(First(v1), Second(v2))`. Each part is given what follows
its own outputs: what it causes and what it shows. One rule,
`Placed.within(give)`, places what follows a view and what follows a
cause alike. An event in no place reaches every part that holds it.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable
> (`/python/.claude/rationalize.md`, "Vetoable, not waiting", items 11, 12 and
> 20).

It is the prior art's "composition is an operation": the composite is the same
kind of thing, so a law about parts can be stated. The ledger's
`PAIR_AND_PARALLEL` names the pair `MachinePair` and plans a row of N parts,
`MachineParallel`; until the Python has the row this claim says the pair.