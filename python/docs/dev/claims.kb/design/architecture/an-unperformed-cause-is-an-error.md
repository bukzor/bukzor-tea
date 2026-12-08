---
label: UNPERFORMED_CAUSE
standing: agent
why:
  - ../principles/a-check-outlives-the-checkers-word.md
  - ../principles/failure-is-loud.md
  - a-host-is-performers.md
---

# A cause no module performs is a run-time error, whatever the checker says

A `Performer` handed a cause that none of its modules performs raises as
the cause is caused, naming the cause. A class named in `Each`, `Sampled`
or a performer that is not a class of events is refused as the object is
made (`tea/core/machine.py`, `refuse_unless_class_of_events`).

> [!DRAFT] agent-authored 2026-12-08, `python-rationalize`, vetoable
> (`/python/.claude/rationalize.md`, "Vetoable, not waiting", item 19).