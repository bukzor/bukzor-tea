---
label: FULL_IDS_ONLY
standing: agent
verdict: rejected
why:
  - refused-by-the-schema.md
---

# A given's commit is a full 40-digit object id

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `refused-by-the-schema.md`.

Declined because every given now committed uses an 8-digit id, and
records are never edited, so `questions/` would fail lint for good. An
abbreviated id that becomes ambiguous fails lint's resolution where it
is read, which is visible, not silent.
