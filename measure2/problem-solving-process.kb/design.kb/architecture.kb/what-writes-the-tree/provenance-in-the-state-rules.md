---
label: PROVENANCE_IN_DERIVE
standing: agent
verdict: rejected
why:
  - carry-from-a-copy.md
  - ../../requirements.kb/state-is-derived.md
---

# The state rules count a record only if the right run wrote it

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `carry-from-a-copy.md`.

The answer: the driver commits as now, and `derive` and `lint` read the
history to find which turn added each record, discounting a verdict a
work turn added, or a record changed after it was added.

Declined because it detects what the carry prevents. Every reader of
the state would have to walk the history on every call. Who wrote a
record would rest on commit messages, which any committer can write. A
removed record leaves nothing to discount. And the bad record stays in
the tree for every reader that does not apply the rule, such as a run
reading its siblings.
