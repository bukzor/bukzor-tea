---
label: MONITORS
standing: user
why:
  - ../principles/wants-are-declared-as-values.md
  - ../principles/solve-the-class-not-the-case.md
---

# A trace is what a monitor, placed by name, wrote

Any machine is monitored under a name, where machines are composed. A
monitor records what the machine was given and what it gave, and never
its state. No part of the library takes a trace on its own account.

> [!@bukzor] a6eaef15 line 866: "let's make these things more concrete, with
> explicit Monitors inserted just where we want, can use traces. ... the
> intent is to avoid ad-hoc special casas about where/how to tqake traces
> but isntead allow it to be explicitly denoted/configured. A secondary
> intent is to allow "monitors" to be a generic tool for driving,
> producing data for visualizations/debugging."

> [!@bukzor] 2026-12-07, relayed by the session `lean-vs-python` and quoted in
> `/python/.claude/rationalize.md`, "The owner's rulings": "perhaps monitors
> should never write out state." And to "monitors never write state", with its
> consequences: "agreed."

Meaning is then the visible trace, and two machines are equal when
their traces are.

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize` unit 067, vetoable.

A run is a machine too (`Running(program)`), and a host is handed it, so
whoever makes the host places the monitor:
`Host(Monitor("asker", Running(asker)), ...)`. The traces under `spec/` are of
runs; a monitor of a program or a part is the library's, not the spec's.
