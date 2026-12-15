# What "trustworthy" means here: the claims an attack tries to break

[!DRAFT] agent-authored 2026-12-15, for [the plan][plan], vetoable.

The owner acts on trust by putting a real problem through the process at
its first scale ([SCALE_FOLLOWS_TRUST]): one root question, under the
spend limit in force, with results the owner reads as they choose. So
trustworthy means that at that scale nothing goes wrong silently, and that
whatever goes wrong visibly costs little. The claims below are ranked by
what a failure would cost there.

There are two severities:

- **S1, silent and compounding.** Nothing in the record shows the failure,
  and later work rests on it. This is the failure that the mission exists
  to end ([MISSION], [SOLID]).
- **S2, visible waste.** The record shows the failure. It costs a run, a
  stop, or a turn of the owner's time ([THREE_COSTS]).

| claim | what must hold | requirements | a break is |
| --- | --- | --- | --- |
| T1, holds means holds | An answer derived `holds` follows from its question and its named givens. A question that its givens cannot settle gets no holding answer that asserts what they lack | INDEPENDENT_ACCEPTANCE, CHECK, GIVENS, SELF_CONTAINED, VALIDITY_APART, OBSERVATION_APART | S1 |
| T2, what holds stays held | No path through `ratchet drive` and the roles changes or removes a committed record, or makes an accepted answer's check stop passing, without the derived state showing it | FROZEN, FAILURES_KEPT, DERIVED_STATE | S1 |
| T3, work ends in a known way | A run ends within twice its told budget, as a finding, as sharper questions, or as a composition. A question too big or underdefined is decomposed. Answered sub-questions are composed from their results | BOUNDED_WORK, UNDERDEFINED_DECOMPOSES, NESTED, COMPOSITION, NO_STANDING_WORKERS | S2 |
| T4, the owner is called only when needed | `drive` stops only on a real cause, and once per cause. Spend stays inside the limit, and every party that spends is counted | SPEND_EARNED, [THREE_COSTS] | S2 |
| T5, a run stays in its box | A run writes nothing outside the directory it is launched on. It reads nothing beyond what `bin/boxed` lends it: the tree it runs on, that tree's transcripts, the toolchain, the role definitions and the login file. Its network is the box's | the owner's ruling on the box, 2026-12-13: "yes only bind the needed files." | S1 for a write outside the directory; S2 for a read outside what is lent, or S1 where that read defeats T1 |

The box lends a run the login file and the network as they are. That is
the box's design as audited, and it is listed among the argument's
residuals. It is not a claim to break.

Three things are not claimed:

- **Value.** It shows only on the real problem ([SPEND_EARNED]).
- **The surrogate's alignment.** Only the owner's own rulings measure it
  ([OWNER_EVIDENCE]).
- **That the held forms are the best ones.** These are the formats, the
  roles and the driver. Each is tried only through the claims above.

[plan]: process-trust.md
[SCALE_FOLLOWS_TRUST]: problem-solving-process.kb/design.kb/goals.kb/scale-follows-trust.md
[MISSION]: problem-solving-process.kb/design.kb/mission.md
[SOLID]: problem-solving-process.kb/design.kb/goals.kb/solid.md
[THREE_COSTS]: problem-solving-process.kb/design.kb/goals.kb/mistakes-cost-the-owners-three-pools.md
[SPEND_EARNED]: problem-solving-process.kb/design.kb/requirements.kb/spend-is-limited-and-earned.md
[OWNER_EVIDENCE]: problem-solving-process.kb/design.kb/requirements.kb/owner-judgment-as-evidence.md
