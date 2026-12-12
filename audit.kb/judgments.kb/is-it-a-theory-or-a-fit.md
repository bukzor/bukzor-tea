---
judged-at: 9bf3496
answers: explainer.kb/measure.kb/questions.kb/020-is-it-a-theory-or-a-fit.md
cites:
  - measure/CLAUDE.md
  - measure/formalization.rebuild.md
  - measure/formalization.role.kb/state.md
  - measure/formalization.md#FOUNDATION
  - measure/formalization.md#PRICE_CONE
  - measure/formalization.md#GLUE
  - measure/formalization.md#EIGHT_PREDICTED
  - measure/formalization.md#PREMISE_TEST
  - measure/formalization.md#UNSEEN_CALLERS
  - measure/test/examples/held-out/VERDICTS.md
  - measure/test/examples/premise-test/VERDICTS.md
  - audit.kb/judgments.kb/does-the-held-out-test-still-stand.md
  - audit.kb/judgments.kb/what-did-the-premise-test-show.md
---

# Is it a theory or a fit?

> [!@bukzor] 2026-12-12, to `auditor`, answering
> `docs/dev/unruled.kb/010-is-predicting-enough.md`, item 1, verbatim:
> "no, that would be simply a fit. A theory has something explanatory that
> *motivates* a fit, may even suggest corrections to the thing that's being
> fit where it disagrees."

A fit, and by your ruling predicting alone will never make it more. The
rebuild plan's own goal, which you accepted on 2026-12-10, already says
this: "a few principles from which the verdicts follow", and a pair that
contradicts a well-derived principle "goes back to a judge before the
principle is doubted". What has drifted from it is downstream. The plan's
success line, the agent's state ("a theory only by predicted
agreements") and `measure/CLAUDE.md` ("A claim to have a theory ... rests
on predicted agreements") let predicted agreements stand in for the
theory. They are evidence for one, and a test of one. They are not what
makes it a theory.

What would make it a theory is something that motivates the prices. Today
nothing does: the cone is the set of prices the verdicts allow, and the
plan declines to fix them by any principle. The nearest thing in the
records is UNSEEN_CALLERS's motive ("unseen callers each want one job
alone"), and that motivates a count, not a price.

On corrections (my proposal, [!DRAFT]): a verdict the theory says is
wrong counts for the theory only if the theory committed to the
correction before you re-judged the pair, and you accept it on reflection.
Otherwise a correction is a rescue, which the work has so far refused.

## Before your ruling

Still a fit. As frozen it is now refuted: its rules cannot match all of
your verdicts at any prices. Its successor, the cone chosen by premise,
is "two fits", in `simple-f11n`'s words, until a rule that counts unseen
callers is frozen and tested. One predicted agreement meets the bar I
proposed, and three predicted verdicts that test the same bar or the
counting are wrong.

## Why

The structure is derived. The prices are fitted, and no plan explains
them (`formalization.rebuild.md`). That much is unchanged.

What changed on 2026-12-12:

- **Refuted as frozen.** The held-out product and its twin
  `cut/good-untangled--2x2` have the same counts with the sign turned, and
  you judged them opposite ways. No prices rank both, so the pooled cone
  is empty (EIGHT_PREDICTED). Separately, the counting missed the sum pair
  plainly (`does-the-held-out-test-still-stand.md`).
- **Hard agreements, by the bar in unruled 010** (forced, not dominated,
  a rival opposed, and not a copy of one judged pair with the same
  counts): the named rate. The product with unseen callers meets the
  first three conditions, but it copies `cut/good-untangled--2x2`
  (`what-did-the-premise-test-show.md`). The hard misses are the two bundle trades, judged as the whole
  codebase. No rival opposed those, so by the bar they are not hard. But
  they are misses of forced trades, and they count against the model in
  full.
- **The premise.** It parts your verdicts
  (`what-did-the-premise-test-show.md`). As run, it only chose which cone
  to ask. The cone with callers presumed is your twelve, and on these
pairs one of them decides. UNSEEN_CALLERS
  proposes the theory's form: unseen callers counted as bundled jobs, with
  no new price. It is a draft, not frozen, and it is to be fitted first
  to the 55 as tagged after the fact.

The records state all of this except the counting miss. The ledger and
the agent's state call the four held-out agreements and the two premise
agreements "predicted". They are, but of the six only the named rate
meets the bar.

## What would overturn this

A principle that fixes the prices, or bounds them more tightly than the
verdicts do, written before the pairs that test it and borne out on
them. UNSEEN_CALLERS frozen and borne out would not be enough by itself.
That would be a better fit with a motivated count, not a theory.

## Asks

- Done: the ruling filed in `measure/CLAUDE.md`, 010 closed, and the
  finish lines sent to their owners (04c9177).
- Of the coordinator: `measure/CLAUDE.md` now says both "No pair is
  rejudged" and "a theory may say where a verdict is the one in error".
  A correction can only be borne out by judging the pair again, as the
  rebuild plan's goal says ("goes back to a judge"). The first sentence
  should allow a rejudging that a theory asked for in advance, and keep
  the first verdict as evidence beside the second.
