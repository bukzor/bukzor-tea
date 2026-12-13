---
label: STOP_REPORTING
standing: open
holder: agent
why:
  - the-driver-is-a-program.md
  - ../requirements.kb/failures-kept.md
---

# How does `drive` report a stop, so that one cause stops a pass once?

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: held
> meanwhile, the review's cause C2 ([failures], section 2). Every stop
> is exit 1, and a tripwire row tests the whole tree and its history;
> records are never deleted, so a row that fires once fires on every
> later turn. A manager then reads the same stop again and again and
> copes by truncating or capturing the output, which loses stop lines.
> Its predictions are P5 to P7 there.

Acting on it: `measure2/driver-script.kb/2026-12-13-007-delete-what-no-case-called-for.md`
takes the tripwire step out of `drive`, leaving the register to a
sitting. Closed by a case in which a condition that persists is
reported once.

[failures]: ../../../process-trials.kb/what-the-failures-share.md
