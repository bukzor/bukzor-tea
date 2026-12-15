---
label: STALL_COUNTER
standing: agent
verdict: rejected
why:
  - two-runs-that-saw-it-as-it-is.md
  - ../../requirements.kb/state-is-derived.md
---

# The driver keeps a count of empty runs per node

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `two-runs-that-saw-it-as-it-is.md`.

The answer: a file beside the tree, counting the empty runs on each
node, reset by hand.

Declined because it is state kept apart from the record, which
DERIVED_STATE forbids. It is also one more thing to reset, and one more
writer. The digest in each run record gives the same answer from the
record alone, and an addition releases it without anyone resetting it.
