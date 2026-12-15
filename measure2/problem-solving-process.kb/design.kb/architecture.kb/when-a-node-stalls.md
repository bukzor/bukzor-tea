---
label: STALL
standing: open
holder: agent
why:
  - ../requirements.kb/bounded-work.md
  - ../requirements.kb/state-is-derived.md
  - how-a-stop-is-reported.md
---

# What ends the offers of an action whose runs leave nothing?

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. Held meanwhile: nothing. A run that leaves nothing passes
> as a clean turn, the same action is ready again, and it is launched
> again on every turn until the spend limit stops the pass. A run that
> ends in error stops the pass at once, with no retry. The answer held
> is `when-a-node-stalls/two-runs-that-saw-it-as-it-is.md`, and the
> answers it beat are beside it.

Closed by the round-1 attacks on a run that leaves nothing passing once
the held answer is built, and by a pass on `questions/` in which no
transient error reaches the owner.
