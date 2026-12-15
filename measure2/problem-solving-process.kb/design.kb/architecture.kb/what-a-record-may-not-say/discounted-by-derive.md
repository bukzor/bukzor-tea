---
label: DERIVE_DISCOUNTS
standing: agent
verdict: rejected
why:
  - refused-by-the-schema.md
---

# The state rules discount such a record

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `refused-by-the-schema.md`.

The answer: `derive` reads an accepted verdict with a failed check as no
verdict, and lint flags a given that names a ref.

Declined because the contradictory record would still be committed,
and frozen there, for every other reader to meet. Refused by the schema,
it goes back to its writer in the one resume, which is the cheapest
point to correct it, and it never enters the tree.
