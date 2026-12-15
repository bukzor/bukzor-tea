---
label: DRIVE_RERUNS_CHECK
standing: agent
verdict: rejected
why:
  - refused-by-the-schema.md
  - ../../requirements.kb/independent-acceptance.md
---

# The driver reruns each check itself before carrying a verdict

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `refused-by-the-schema.md`.

The answer: the driver reruns the check in the box after the accept run,
and carries the verdict only if its own exit status is 0.

Declined because it duplicates the acceptor's own rerun, at up to 60
seconds a turn, to guard against an acceptor that lies about the exit
status. That acceptor could defeat the acceptance in many other ways.
The independent acceptor is the trust root that INDEPENDENT_ACCEPTANCE
names, and its role cases test it.
