---
label: SPEND_COUNTS_EVERY_PARTY
standing: open
holder: agent
why:
  - ../requirements.kb/spend-is-limited-and-earned.md
  - party-kinds.md
---

# What does the recorded spend leave out?

Held meanwhile: `ratchet spend` sums the `tokens` of run records, against
the limit in `measure2/questions/spend-limit.yaml`.

Two things are missing after the first pass. Each run recorded its final
context size (about 24 000 tokens), not what every turn was billed, so
the 73 438 recorded is low by a multiple nobody measured. And only tasks
have run records: the driving session, on a costlier model with a far
larger context, recorded nothing.

> [!@bukzor] 2026-12-13, 25182370: "dollars is good. prior art:
> `claude-usage-rate`". The limit is counted in dollars.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: the reading of
> "prior art". A dollar sum over run records covers only the parties that
> leave a run record. The allowance reading from `claude-usage-rate`
> counts every party, sittings included, with no record needed, so the
> difference in its weekly percentage across a pass is the candidate
> measure of the whole pass. Its limits: it also counts every other
> session the owner ran meanwhile, and it reads to a tenth of a percent.
> The two together give what a dollar is in allowance, the unit the owner
> pays in. Nothing is built on this yet.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: the two were
> compared once, over every local session from the week's start to a
> reading of 4.6%. A dollar billed off Fable moved the weekly line by
> about 1/25 of a percent; a dollar billed on Fable moved it about 2.3
> times as far, and moved the separate Fable line by about 1/6 of a
> percent. So a sitting, which runs on Fable, draws about four times the
> allowance per dollar that a task run does, on the line that binds it.
> Use from other machines was not counted, which makes these low. The
> limit in force is sized from the first figure, as 1% of the week.

Closed by run records that carry billed totals, for every party that
spends.
