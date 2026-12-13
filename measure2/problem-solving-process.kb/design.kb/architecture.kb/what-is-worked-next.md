---
label: NEXT_ORDER
standing: open
holder: agent
why:
  - ../requirements.kb/cheapest-refutation-first.md
  - ../requirements.kb/several-answers.md
---

# Which ready action is taken next, and does it serve REFUTATION_FIRST?

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: held
> meanwhile, accept first and propose last, and tree order within each
> kind, so answers are worked in slug order
> (`next_actions` in `measure2/packages/ratchet/src/ratchet/derive.py`).
> Once one answer holds, its question offers nothing more, and the
> other answers stay `proposed`. Whether a false answer is ever worked
> depends on how its slug sorts, so REFUTATION_FIRST is not served.
> Found building the first set
> (`measure2/process-trials.kb/2026-12-13-000-the-set.md`, Open
> Questions); round 1's starved question left `a=partial-total-of-nine`
> `proposed` under its holding answer
> (`measure2/process-trials.kb/round-1.md`).

Closed by an order that puts the likeliest refutation first, or by the
owner ruling that one holding answer ends a question.
