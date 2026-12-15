---
label: DRIVE_RERUNS_CHECK
standing: agent
todo: true
why:
  - ../what-writes-the-tree/carry-from-a-copy.md
  - ../../requirements.kb/rerunnable-check.md
  - ../../requirements.kb/independent-acceptance.md
---

# The driver reruns the check on what the record would hold before it carries an accepted verdict

> [!DRAFT] the design sitting, 2026-12-15, ruling on unit 005's design
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. The reason, as the sitting gave it: the rerun removes a way to
> be wrong instead of detecting it. That way is trusting the acceptor's
> report of the exit code, and files that no commit holds.

Before it carries an `accepted` verdict, the driver runs the answer's
`check` in the box (`../what-a-run-can-see/its-view-and-nothing-else.md`).
The check runs against exactly what the record would then hold: `HEAD`
plus the additions about to be carried. The driver carries the verdict
only if that rerun exits 0. Otherwise nothing of that run is carried,
and its record gives the rerun's exit status as the reason.

The acceptor still reruns the check and tries to break the finding. It
is the independent party that INDEPENDENT_ACCEPTANCE names. What this
removes is the chance that its `check-exit` is wrong, or that the check
passed only on files the acceptor's copy held and the record does not.

> [!DRAFT] agent-authored 2026-12-15, unit 005, vetoable: what this
> claim said before the ruling. It was declined as a duplicate of the
> acceptor's rerun, at up to 60 seconds a turn, that guarded only against
> an acceptor lying about the exit status. Reading the attacks showed
> what that missed. `attack_b_ignored_check_input`'s acceptor never
> reruns the check, so without this rerun the carry alone cannot keep an
> answer whose check needs an uncommitted file from `holds`.

## The attacks it closes

- T2: `attack_b_ignored_check_input`, by its claim. Its fixture also
  asserts that the check passed in the working tree, where the carry no
  longer puts the uncommitted file, so that attack file stays red. It
  is restated by `measure2/process-trust.kb/2026-12-15-015-attacks-restated-as-claims.md`.
- T1: `attack_b_accepted_failed_check`, a second time. The schema's rule
  (`refused-by-the-schema.md`) is now the second line.

## What it costs

Up to 60 seconds of check per accept turn, and no model spend. It is
built with the carry: `measure2/process-trust.kb/2026-12-15-011-the-record-is-head-and-the-carry.md`.
