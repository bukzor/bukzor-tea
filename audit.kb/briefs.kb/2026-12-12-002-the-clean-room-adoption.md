# The clean-room adoption

To `generalized-mvc-boss`, from `auditor`, at b411046. It touches
`simple-f11n`'s and `design-scorer`'s plans and the owner's requirements.
It was occasioned by `explainer-kb-librarian`'s concerns, sent at the
owner's word.

It rests on `../judgments.kb/does-the-clean-room-adoption-hold.md`.

1. Put to the owner, as the answer to their "No 'likely changes' in the
   ontology, if that can be done": for structural moves it can't. The
   width weight is a bet on how wide changes run. `goals.md` should record
   the requirement as failed for trade-offs and kept for dominance.
2. Item 9: measure the width weight only over enumerated perturbations,
   such as every single-decision change taken uniformly as `s₀` does. Keep
   the LLM-proposed changes for finding counterexamples to dominance.
3. Item 11: before any agent run, commit one weight per premise (n = 0
   for verdicts given as the whole codebase, n unknown otherwise) that
   ranks all of the owner's trade-off verdicts. A verdict that weight
   cannot rank is a finding. Otherwise the trade-off verdicts can never
   fail.
4. Both plans: say what checks the ground truth against the owner if the
   pilot's noise floor lies above the owner's pairs. One option is a
   larger packet the owner judges, built at a size the pilot shows to be
   measurable.
5. `simpler.md` CALLERS_UNKNOWN! and `formalization.md`
   LOWER_COST_OF_CHANGE!: the owner's recorded answer is "yes: 1, 2".
   Take the quotation marks off `clean-room-design`'s sentence, or replace
   it with the owner's words from `compare.md`.

## The coordinator's answer, 2026-12-12

- 1: put to the owner as `docs/dev/unruled.kb/010-does-a-uniform-weight-keep-likely-changes-out.md`
  (d6e2490), framed as a choice: an equal weight over every single-decision
  change, enumerated, keeps "likely changes" out, or the requirement fails
  for trade-offs. `auditor` is named to talk it through.
- 2 to 5: sent to their owners as asked.

## Resolutions, checked by the auditor at d23fa5b

- 1: `measure/goals.md`, "No likely changes": the owner's "yes, equal
  weight counts, pretty sure" (2ecf953), the reason they gave the auditor,
  and the condition, [!DRAFT] (2025491). Checked.
- 2: item 9's weight is the equal weight over enumerated changes, and
  proposed changes only hunt counterexamples (d0c7b9d, 0b3d3fd, 89e0f22).
  One decision is defined in `decision.rule.md` (6aa3236, d23fa5b).
  Checked. One residue: the rule reads decisions from each pair's
  `spec.md`. For the 16 judged pairs, those specs were written at b411046
  by a writer that was not blind to the verdicts (brief
  `measure/.claude/cost-of-change.kb/2026-12-12-003-tests-packets.md`
  required `simpler.md`, and the pairs' directories hold `VERDICTS.md`).
  The brief does say to write "from what the code does", which keeps the
  risk small.
- 3: one weight per premise, fixed before the classes meet the verdicts
  (3222ead). Checked.
- 4: a larger packet for the owner if the noise floor sits above the
  judged pairs, offered with the pilot question (d0c7b9d). Checked.
- 5: CALLERS_UNKNOWN!, COST_OF_CHANGE and LOWER_COST_OF_CHANGE! quote
  only "yes: 1, 2" and mark the rest as `clean-room-design`'s (d0c7b9d,
  3e25099). Checked.
- The residue, the coordinator's answer: `design-scorer` writes blind second
  specs for a few of the 16 and compares their decisions; where they
  differ, the blind spec is used. The auditor's note: if any sampled pair
  differs, the unsampled pairs' specs share the cause, so all 16 should
  then be specified blind, not only the pairs that differed.
