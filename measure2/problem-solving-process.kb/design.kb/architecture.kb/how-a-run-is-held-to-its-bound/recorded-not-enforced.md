---
label: BOUNDS_RECORDED
standing: agent
verdict: superseded
why:
  - killed-at-twice-capped-at-what-remains.md
---

# Bounds are recorded, and a sitting's register flags an overrun

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: superseded by `killed-at-twice-capped-at-what-remains.md`.

The process as built. Each record holds `minutes` and `budget-minutes`.
The row "budgets are recorded, not enforced" fires once a record passes
twice its budget, but only when a sitting runs the register, so a run
that never ends is never flagged. A run's spend is known only after it
returns, so one run can take the spend past its limit, and a run that
never returns has no record at all. The rule detects a fault after the
fact; the kill and the cap prevent it.
