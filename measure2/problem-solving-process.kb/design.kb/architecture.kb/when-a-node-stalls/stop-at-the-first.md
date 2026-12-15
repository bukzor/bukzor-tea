---
label: STALL_AT_ONE
standing: agent
verdict: rejected
why:
  - two-runs-that-saw-it-as-it-is.md
---

# The driver stops at the first run that leaves nothing

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `two-runs-that-saw-it-as-it-is.md`.

Declined because one empty run is most often a transient fault, an API
error or one run's slip, and a fresh retry costs about $0.1. Stopping
the pass at once calls the owner for a cause that is gone by the next
turn, which T4 counts as a break (known break K10).
