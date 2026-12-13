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

Closed by run records that carry billed totals, for every party that
spends.
