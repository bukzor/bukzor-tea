---
term: cone
formal: [cone, admissible, PRICE_CONE]
checked-at: 377de37
cites:
  - measure/formalization.md#PRICE_CONE
  - measure/formalization.certification.d/tests/test_price_cone.py
---

# Cone

All the sets of *prices* that rank every *judged pair* the way it was
judged. Each pair rules some prices out; the cone is what is left.

It is called a cone because doubling every price changes no ranking, so
the allowed prices fan out from zero. Where the cone is empty, no prices
can reproduce the verdicts, and something that matters is not being
counted.
