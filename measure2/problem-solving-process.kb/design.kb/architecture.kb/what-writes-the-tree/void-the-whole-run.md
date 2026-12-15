---
label: VOID_THE_RUN
standing: agent
verdict: rejected
why:
  - carry-from-a-copy.md
---

# A run that changes anything it may not keeps nothing

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `carry-from-a-copy.md`.

The answer: if a run changed, removed or added anything beyond its
action's additions, none of its additions are carried.

Declined because honest runs change files. An acceptor tries to break
a finding by changing its input in the copy, as the verdict example in
`questions/CLAUDE.md` does. And a check that writes a cache does so at
every acceptor's rerun. Voiding those runs would turn every such answer
into a stall the owner is called to. In the copy, what a run changed
harms nothing, so dropping it and listing it in the run's record is
enough. The one run whose additions are dropped whole is one that did
not end of itself, or whose records still fail lint, since its
additions are incomplete.
