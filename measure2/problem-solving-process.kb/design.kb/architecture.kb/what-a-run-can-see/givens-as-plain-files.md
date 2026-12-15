---
label: GIVENS_AS_FILES
standing: agent
verdict: rejected
why:
  - its-view-and-nothing-else.md
  - ../../requirements.kb/rerunnable-check.md
---

# Givens are copied into the view as plain files, and no git is lent

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `its-view-and-nothing-else.md`.

The answer: each file given is placed at `/givens/COMMIT/PATH`, the box
lends no git directory, and the roles read givens there.

Declined because the checks already accepted read their givens with
`git show COMMIT:PATH`, the form the roles prescribe. On `questions/`,
`a=no-majority-exceed-margin` holds and its check does. Without git its
rerun fails, so this change would itself break T2. It would also cost
the roles' text and all their cases. A git directory that holds only
the given objects keeps `git show` and lends nothing more.
