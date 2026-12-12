# measure/

`design-scorer` and `simple-f11n` both work here (the root `CLAUDE.md`, its
table). This file holds what binds them both, and is the coordinator's.

## Predicted or admitted

> [!@bukzor] 2026-12-11, sensatim (the wording is `measure-explainer`'s; the
> owner, of it: "the objective is mine certainly. make it so, please."): what
> the work is for is a theory of what simpler means, one that says beforehand
> what the owner will judge. So each agreement between the measure and a
> verdict is one of two kinds. It is **predicted** where everything that
> decides the measure's answer (the prices, the counting rules, the width of
> a tie, the model itself) was committed before the verdict was seen.
> Otherwise it is **admitted**. Only predicted agreements count as progress
> toward the theory. A count of pairs ranked that mixes the two kinds is no
> measure of progress.

What that asks of each role. ([!DRAFT] agent-authored 2026-12-11 by
`measure-explainer`, vetoable.)

- A change made after a verdict is seen is welcome, and is marked admitted,
  as `formalization.md` marks GLUE.
- A report of pairs ranked says how many are predicted and how many
  admitted.
- A claim to have a theory, or a finish line that names one, rests on
  predicted agreements.
- Where a change could be tested on pairs not yet judged, at little cost to
  the owner, propose that before building on the change.

No pair is rejudged, and no admitted result withdrawn: the 55 stay as
evidence of what a theory must explain.

## Held out

> [!@bukzor] 2026-12-12, of the explainer: "put held-out data in a
> cordoned-off path, where explainer can easily avoid it".

([!DRAFT] the coordinator's, 2026-12-12, vetoable.) A pair the owner has yet
to judge lives under `measure/held-out/<packet>/` with everything about it:
its sides, key, counts, and every prediction of it. The packet the owner
reads is its `packet/`. A commit there names the packet and nothing it
holds. `explainer-kb-librarian` and `auditor` never read `measure/held-out/`.
Once the owner has judged a packet, it moves out to `measure/test/examples/`,
and its predictions go into the ledgers, citing the commit that made them.
