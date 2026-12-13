# measure/

`design-scorer` and `simple-f11n` both work here (the root `CLAUDE.md`, its
table). This file holds what binds them both, and is the coordinator's.

The measure's goal is **lower cost of change**, not "simpler" (the owner,
2026-12-12). What it is for and the owner's requirements of it are in
`goals.md`. Where "simpler" appears below or in older records, read it as
that goal.

## Counts come from code

> [!@bukzor] 2026-12-12, to `explainer-kb-librarian`, told that the
> formalization's counts were agents following prose rules: "holy hell, i
> had no idea it was using agents for this. Yes, of course it should be
> using pyright for this. We already have prior art for this, i'm pretty
> sure. tell boss, cancel the wasteful stuff asap."

So every count is computed by code from basedpyright and the syntax tree
(the prior art: `src/`). A prose rule is a spec for that code, never a brief
for agents to count by. Agents making changes, the ruled ground truth in
`goals.md`, are another matter. ([!DRAFT] the coordinator's reading,
vetoable.)

> [!@bukzor] 2026-12-12, to the coordinator: "if/as necessary use the prior
> agent-generated numbers to test a pyright-based mechanisation / they may
> make more data to that end, if/as needed".

So the agent-made tables are test data for the code that replaces them, and
agents may count more where a test needs it. No measure result rests on an
agent's count.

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

No admitted result is withdrawn: the 55 stay as evidence of what a theory
must explain. A pair is judged again only where a theory, committed
beforehand, says its verdict is in error, and the first verdict stays
beside the second.

> [!@bukzor] 2026-12-12, asked whether a model that predicts the verdicts,
> with nothing explaining its prices, is the theory asked for: "no, that
> would be simply a fit. A theory has something explanatory that *motivates*
> a fit, may even suggest corrections to the thing that's being fit where it
> disagrees."

So predicting is needed and not enough. A finish line that names a theory
also names what explains the prices, and a theory may say where a verdict
is the one in error. ([!DRAFT] the coordinator's reading, vetoable.)

## Held out

> [!@bukzor] 2026-12-12, of the explainer: "put held-out data in a
> cordoned-off path, where explainer can easily avoid it".

> [!@bukzor] 2026-12-12: "recommended: a separate repo for measure/held-out/".

([!DRAFT] the coordinator's, 2026-12-12, vetoable.)

- **Where:** `measure/held-out/` is its own git repository. This one
  ignores it, and it is never pushed, so its history stays out of this
  repository's log.
- **What it holds:** each pair the owner has yet to judge, under
  `<packet>/`, with everything about it: its sides, key, counts, and every
  prediction of it. `design-scorer` builds the packets, and `simple-f11n`
  writes its predictions there.
- **What the owner reads:** `<packet>/packet/`.
- **Sealing:** each commit there is sealed here before the owner judges.
  Its hash goes on a line of `measure/held-out.seals`, and that is
  committed and pushed. The hash fixes what was predicted, and when,
  without saying what. A seal's commit says nothing else.
- **Who never reads it:** `explainer-kb-librarian` and `auditor`.
- **After judging:** the packet moves out to `measure/test/examples/`, and
  its predictions go into the ledgers, citing the sealed hash.
