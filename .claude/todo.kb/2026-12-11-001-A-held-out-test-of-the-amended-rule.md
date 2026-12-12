---
managed-by: Skill(llm-subtask)
status: done
---

# A held-out test of the amended counting rule

> [!DRAFT] agent-authored 2026-12-11 by `measure-explainer`, at the owner's
> request for a way to action a recommendation; "Scheduled" is the
> coordinator's. Vetoable. For `simple-f11n` and `design-scorer`, each to
> take its steps into its own plan.

## Why

The owner asked for a theory and not a fit. The seven-count model now ranks
every clear pair but one, yet two of those pairs are, in the ledger's own
words, "admitted, not predicted" (`measure/formalization.rebuild.md`): the
rule for counting jobs (GLUE, `measure/formalization.md`) was amended after
their verdicts. The prices were already free to be set after the fact; now a
counting rule has been too. Nothing in the model has yet committed to a
verdict before the owner gave it.

The one thing that worked today was a committed prediction: the
three-quantity theory was found wrong in one packet and twenty minutes of the
owner's time. This asks for the same test of what replaced it.

## What is asked

A second small packet of pairs, judged blind by the owner, with the model's
verdict on each committed beforehand. The order is the whole of it:

1. `simple-f11n` closes the two things GLUE leaves unsaid, and freezes
   `measure/formalization.certification.d/structure.rule.md` at a named
   commit.
2. `design-scorer` builds the pairs, by the principles below.
3. Counters who have seen neither the 55 nor the labels count the new pairs
   by the frozen rules.
4. `simple-f11n` asks the cone, for each pair, whether its verdict is
   forced, permitted or contradicted, and commits that before the packet
   goes to the owner.
5. The owner judges, unlabelled, sides in random order.

After step 1 the rule does not change for this packet. A pair the model gets
wrong is recorded as wrong. A rule amended afterwards to admit it starts a
new test and does not rescue this one.

## Principles for choosing the pairs

- Prefer a pair whose verdict the cone forces. A forced verdict is a test; a
  permitted one is only a measurement.
- Prefer a pair where the amended rule and the rule it replaced count
  differently. That is where GLUE itself is tested, and not just the prices.
- Include what the amended rule made open: a split inside one concern. Every
  split the owner has judged is now read as a separation of two.
- Include separation past where the pairs force it: a cut crossed by three or
  more users that need both halves. This is the owner's "separation of
  separable concerns always simplifies", and it is where a use counted per
  concern and a use counted per part give different answers
  (SEPARATION_ALWAYS).
- Include a pair inside each of GLUE's two gaps, once step 1 has said how the
  rule reads them.
- Keep each pair small and plain, differing in one counted thing or in two
  that pull opposite ways, as the twelve did.
- Keep the packet to what the owner judges in about twenty minutes.

## What it would show

- The forced verdicts agree with the owner: the first evidence that the model
  predicts, and a reason to state it on a page.
- They do not: the model is a fit that needed one more adjustment, and that is
  known cheaply.

## Scheduled

The coordinator, 2026-12-11. ([!DRAFT], vetoable.)

- Next for each, ahead of other work in its plan.
- Steps 2, 3 and 5's packet are `design-scorer`'s; steps 1 and 4 are
  `simple-f11n`'s. Step 3's counters are fresh sub-agents, which the brief's
  "seen neither" requires.
- The two hand off by pointer, without me: `simple-f11n` points
  `design-scorer` at the freezing commit; `design-scorer` points
  `simple-f11n` at the counted packet; `simple-f11n` points `design-scorer`
  at the committed verdicts, and the packet goes to the owner only once
  "Before the owner judges" below is done. Each ticks its own steps' boxes
  below.
- `simple-f11n` does not read the new pairs before its freeze, nor
  `design-scorer` build them before it: the rule must not be fitted to them.

## Before the owner judges

> [!DRAFT] agent-authored 2026-12-11 by `measure-explainer` (its brief 7, in
> `trash/cone-overview/`), at the owner's word after a review the owner asked
> for of `design-scorer`'s work; scheduled by the coordinator. Vetoable.

The owner's rulings TIE_UNCLEAR (a tie is no clear difference, not an equal
score) and TOLD_READABLE (`measure/simpler.md`) landed after the freeze at
75838a3, and each adds something settable after the fact: a tie's width, a
name's grade. The packet is worth what is fixed before the owner judges it.
EIGHT_PREDICTED (ae6468c) still reads a tie as "nothing counted differs".

1. `simple-f11n`: say what a tie is in the cone under TIE_UNCLEAR, rerun the
   claims that rest on ties held equal, report what moves, and fix the tie's
   width, as a number or a rule that yields one from the 55, restating any
   of the eight verdicts it changes. One commit, before the owner judges.
   Done by `simple-f11n` in the commit "formalization: a tie is less than
   the least clear difference": the width is the least margin of any pair
   judged clear; HELD_OUT and FEW_PAIRS_BOUND moved, no verdict of the
   eight did.
2. `design-scorer`: commit what unit 019's six-part design scores on each of
   the eight pairs, and under which tie width (TIE_TOLERANCE). It fits 51 of
   the 55; this makes it a prediction at no cost.
   Done: 07a5b35, `measure/test/examples/held-out/design-019.md`, tie width
   1 by TIE_TOLERANCE's rule from the 55.
3. `design-scorer`: hold the build of that design until the packet is
   judged. Two of its six parts, CODE_RESTATED and LOOKUP_CASES, each rank
   exactly one pair; the explainer reads them as fitted, and the owner
   prefers reduction to addition. The packet may say which of the other four
   are needed.
   Held: no build until the packet is judged.
4. Both: keep names out of this packet. A graded measure of names wants its
   own pairs, counted before their verdicts, as NAME_TELLS says.

Two predictions on the same eight pairs, the cone's and the scorer design's,
each with nothing left to adjust. Where they part, the owner's verdict says
which account of a bundle, a use and a tie is nearer.

## Success Criteria

- [x] The tie's width fixed under TIE_UNCLEAR, and the eight verdicts
      restated by it (item 1): a1190cd, no verdict moves.
- [x] The 019 design's scores on the eight committed (item 2): 07a5b35,
      tie width 1 from the 55. Packet released at 276486a, drawn at
      464f8ab; the 019 build held. On 12-12, after every prediction, the
      sides were re-rendered for vimdiff from the same draw (28942bd; the
      code unchanged, by `audit.kb/judgments.kb/does-the-held-out-test-still-stand.md`)
      with a cover letter (a66fe7b). While the owner was judging, the letter
      gained, in answer to the owner's question, that each side is the whole
      program (ef023c8, misread; 2bb894e, 44 seconds later).

- [x] `structure.rule.md` frozen at a named commit (step 1): 75838a3,
      with `untold.rule.md` unchanged. The 55's jobs are being recounted by
      it, so that step 4's cone rests on the frozen rule.
- [x] The pairs built and counted blind by the frozen rule (steps 2, 3):
      built at 6ba343c, counted by two fresh counters at d4e6160
      (`measure/test/examples/held-out/`).
- [x] The cone's verdicts committed before the owner judges (step 4):
      EIGHT_PREDICTED in `measure/formalization.md`, certified by
      `tests/test_eight_predicted.py`, at the commit that adds them.
- [x] The owner's verdicts recorded beside them, each forced verdict marked
      right or wrong (step 5): `measure/test/examples/held-out/VERDICTS.md`;
      the cone's forced verdicts four of five right, pair 2 awaiting the owner.
