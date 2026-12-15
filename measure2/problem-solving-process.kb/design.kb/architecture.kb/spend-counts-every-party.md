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

> [!@bukzor] 2026-12-13, 25182370: "you weren't meant to rely on
> claude-usage-rate, itself. only as prior art to convert tokens to
> dollars."

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: a run launched
> by `ratchet drive` needs no conversion, since its result reports its own
> dollars beside its four token counts. A party with no result event (a
> sitting, or a sub-agent a sitting launched) has only its transcript, and
> the conversion for that exists: `claude-tokens | claude-tokens-cost`.
> `claude-usage-rate` itself holds no prices.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: measured once,
> and relied on by nothing but the ground of the limit row then in force.
> Over every local session from the week's start to a reading of 4.6%, a
> dollar billed off Fable moved the weekly allowance by about 1/25 of a
> percent; a dollar on Fable moved it about 2.3 times as far, and the
> separate Fable line by about 1/6 of a percent.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: every party
> was costed once, from transcripts, for 2026-12-13 up to 13:10: 33.96
> dollars over 11 sessions. The four sittings on Fable and their
> sub-agents were 32.69 of it (23.61 on Fable, about 4.0% of the week's
> Fable line); the seven headless runs were 1.24. The recorded spend, 0.58,
> is the three runs `ratchet drive` launched. So the limit bounds under a
> fiftieth of what the work cost, and the sittings are the spend to bound.
> Recompute: `trash/cost-by-pool/cost_by_pool.py` at the repository root.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: from 12:36 to
> 15:04, of $31.63 across every `measure2/` session, the design sitting
> and its sub-agents were about 85%, and every task run and manager at
> most $4.53 (`measure2/process-trials.kb/what-the-failures-share.md`,
> "What the window cost"). A headless manager costs cents a round, so
> the spend to bound is still the sittings'.

> [!@bukzor] 2026-12-15, 25182370, answering which model the design
> sitting should run on
>
> we'll stay on fable. I want full nuance on these decisions. I've
> started a secondary agent to do secondary tasks that would "waste"
> fable tokens.

> [!DRAFT] agent-authored 2026-12-15, 25182370, vetoable: the sitting's
> consequences. The design sitting stays on Fable, so the spend that
> dominates the figures above stays; bounding what the sittings spend
> remains open. The secondary agent is `assistant-to-the-fable` (session
> 2ece389f, Sonnet): the sitting sends it small tasks that need no
> nuance, and its transcript is spend to count as a party of its own,
> beside the sitting's.

Closed by run records that carry billed totals, for every party that
spends.
