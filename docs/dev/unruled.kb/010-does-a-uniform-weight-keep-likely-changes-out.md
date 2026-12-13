# Does a uniform weight keep "likely changes" out?

> [!DRAFT] agent-authored 2026-12-12 by the coordinator, from the auditor's
> finding. Vetoable.

**Open:** `audit.kb/judgments.kb/does-the-clean-room-adoption-hold.md`, its
item 1 and "What would overturn this". **Talk it through with:** `auditor`.

You required "No 'likely changes' in the ontology, if that can be done. If it
can't, that is a major finding in itself" (`measure/goals.md`). The auditor
finds it can't be done in general for trade-offs. Where neither side
dominates (a whole against a split, which is most of your judged pairs), the
ranking turns on a weight for how wide changes tend to run, and any such
weight is a distribution over changes. There is one way it might hold: weight
every single-decision change equally, enumerated rather than proposed, as the
clean room's `s₀` does.

Does an equal weight over every single-decision change count as keeping
"likely changes" out?

- **Yes:** the requirement holds, with that weight fixed in advance.
- **No:** it fails for trade-offs. That is your major finding, and dominance
  alone is free of likely changes.

**If you say nothing:** the work uses the equal weight, and
`measure/goals.md` records the requirement as held only under it.

**Recorded in:** `measure/goals.md`, under the requirement.
