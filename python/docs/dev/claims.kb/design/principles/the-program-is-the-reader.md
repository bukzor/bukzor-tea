---
label: PROGRAM_IS_THE_READER
standing: agent
why:
  - ../goals/lines-read-into-english.md
  - ../owner-goals/cares.md
---

# The library is judged where a program uses it

A name, a module boundary or a type is judged by the line of user code
that uses it, read by someone who knows nothing of the library's insides.
Minimality counts what that reader must know, before the library's lines.

> [!@bukzor] a6eaef15 line 516: "Extrapolate a higher principle, please. It
> relates to the `tea.Machine` ruling. It matters how the user code reads,
> and module/interface naming/structure is part of that."

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable: the
> extrapolation they asked for.

It is what makes the implementation "usable" in the ledger's `CARES`. A class
with one field, or a module that only re-exports, earns its place when user
code reads worse without it.