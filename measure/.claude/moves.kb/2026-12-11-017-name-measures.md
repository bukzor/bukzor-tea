---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.kb/2026-12-11-015-what-no-price-ranks.md
  - measure/simpler.md
  - measure/formalization.md
---

# `name-measures`: measures that should correlate with readable names, in the cone

**Parent:** <https:../moves.md> (the new gate); follows unit 015

## Problem Statement

The owner, 2026-12-11, to unit 015's agent, verbatim:

> It seems to me we can use entropy or some other measure(s) to form
> bounding heuritics.
> Or is that not the case?
> Think on: what are some measures that "should be" correlated with
> "readable" variable names?
>
> as just a few real-world experiences:
>
> - a single-letter loop variable that's used for 1/2 lines is fine,
>   expecially where it's obviously nmemonic: red_rows = [r for r in rows
>   where r.color is RED]
> - variables that are overly long hurt readability by making the code
>   mostly noise that doesn't differentiate anything
> - where there are more variables of import, longer names are more
>   helpful. my intuition is the "good" name length grows by log2 variable
>   count, maybe.
>
> can we perhaps add such measures to "the cone" to allow us to think
> formally about how/whether such measures should interact with the ones
> we already have?

Answer the question first: can such measures bound what unit 015 called
uncountable (TELLING_UNCOUNTED in `simpler.md`), and how far? Then propose
measures, each with why it should correlate with a name that tells, where
it would be gamed, and whether it keeps the properties and TIES as
`simpler.md` states them. Compute them for both sides of the 43 judged
pairs (`measure/test/examples/moves/`), and ask of each whether, added as a
feature beside the scorer's columns, the cone (`formalization.md`,
PRICE_CONE) still admits prices and which pairs it newly ranks; the cone's
inputs are the moves' `rows.json` and
`formalization.certification.d/untold.tsv`. Leave
`measure/test/examples/unjudged/` alone: the owner has not judged it.

The cone and its certification are `simple-f11n`'s: compute in scratch,
and propose what it should add, as a file it can read. Propose ledger
claims for `simpler.md` in its notation, signed `+` or `?+`; edit no
ledger. Write your answer in this file, under Final report.

Scope: this file, and scratch in the repository's `trash/017/`.
