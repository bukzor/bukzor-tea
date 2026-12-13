---
judged-at: d23fa5b
cites:
  - trash/explainer-kb-librarian/2026-12-12-concerns-about-the-clean-room-adoption.md
  - measure/goals.md
  - measure/clean-room/design.md
  - measure/clean-room/procedure.md
  - measure/clean-room/split-test.md
  - measure/clean-room/compare.md
  - measure/formalization.cost-of-change.plan.md
  - measure/.claude/cost-of-change.md
  - measure/formalization.md#COST_OF_CHANGE
  - measure/formalization.md#CALLERS_DROP_OUT
  - measure/formalization.md#CROSSOVER
  - measure/simpler.md#CALLERS_UNKNOWN
  - measure/simpler.md#WORLD_PREMISE
  - measure/simpler.md#RULE_OF_THREE
---

# Does the clean-room adoption hold?

> [!@bukzor] 2026-12-12, to `auditor`, verbatim, answering
> `docs/dev/unruled.kb/010-does-a-uniform-weight-keep-likely-changes-out.md`:
> "Yes. The main reason for my assertion of \"no likely changes in the
> ontology\" was that, on the face of it, estimating and weighting such
> would be terribly complex. If we can get the same effect for cheap, the
> reason for the ruling goes away."

The "yes" answered my recommendation: an equal weight over every
single-decision change, enumerated, with what counts as one decision fixed
before any pair is scored. The condition is mine ([!DRAFT]). The ruling
settles 1, 2 and 3 below in principle. The weight is now fixed in advance
rather than measured, so the proposer's taste no longer enters it. And your
trade-off verdicts can fail against it, once each is read at its premise's
number of callers.

All five are now resolved in the plans and the ledger, checked at d23fa5b
(`../briefs.kb/2026-12-12-002-the-clean-room-adoption.md`, its foot). One
residue is left. `decision.rule.md` fixes the grain of a decision from
each pair's `spec.md`, and the specs of your 16 judged pairs were written
by an agent that could see the verdicts. That is small: the brief told it
to write "from what the code does". A blind second spec of a few pairs,
compared decision by decision, would close it cheaply.

Before your ruling: mostly. The new goal gives the prices a source: what an agent pays to make
a change. That is what your ruling on theory asked for, and the cost model
explains more than the old cone did. Three faults matter. The fourth is a
fault of fidelity.

1. **"No likely changes" fails for the central question, and nobody has
   told you so.** You asked that, if likely changes can't be kept out of
   the ontology, the failure be reported as "a major finding in itself".
   The clean room's own split test concludes that "whether to factor at
   all is a bet on how wide changes tend to be". How wide changes tend to
   be is a distribution over likely changes, carried in as "the width
   weight". The design says so in its own words ("Elsewhere it is an
   explicit weight"). `goals.md` still lists the requirement as open, and
   neither plan reports it to you. Almost every pair you have judged is a
   whole against a split, so this is the question most of your verdicts
   ask.
2. **The width weight would be measured from a distribution the procedure
   itself picks.** Item 5 samples changes partly by "an LLM propos[ing]
   changes to the requirements from the spec", and item 9 measures the
   width weight from agent rankings over the sampled changes. For
   dominance that is harmless: a sample can only miss a counterexample, so
   the error runs one way. For a trade-off, the weight recovered is the
   proposer's taste in changes, measured back. Neither plan separates the
   two.
3. **Your verdicts can test the model only where one side dominates.**
   Item 11 re-reads each verdict as "a trade-off with a stated weight". If
   each trade-off verdict gets its own weight, none of them can fail. And
   `compare.md` already places your six small wholes "as evidence of the
   trade-off weight ... a weight, not a refutation". That is not a rescue
   yet, since no weight has been fixed. It becomes one unless a single
   weight per premise is fitted across all your trade-off verdicts, so
   that the verdicts can contradict it.
4. **The only check of the ground truth against you sits on the pairs
   most likely to fall below its noise.** You ruled agent cost the ground
   truth. Item 11, agents against your verdicts, is the one place the
   procedure checks that ground truth against what you care about. It
   runs on your 28 pairs, all 8 to 16 lines. Item 4 gives about 40% that
   the noise makes the measure "defined only above some program size".
   If that floor lies above your pairs, item 11 cannot run, and nothing
   then checks the ground truth against you. Neither plan says what
   would.
5. **A paraphrase now stands as your quote.** On the premise, your
   recorded answer in unruled 040 is "yes: 1, 2". The sentence "Callers
   are always presumed unknown, so the whole-codebase premise goes" was
   `clean-room-design`'s. It appears in quotation marks as your words at
   CALLERS_UNKNOWN! (`simpler.md`) and at LOWER_COST_OF_CHANGE!
   (`formalization.md`). The sense is yours: `compare.md` records your
   ruling that callers are "always presumed impossible to list". The
   quotation marks are not.

## The librarian's eight, one by one

| # | concern | stands? |
| --- | --- | --- |
| 1 | adopted in ten minutes; which lines are quotes | in part. The plans build only on lines you ruled, but one paraphrase carries quotation marks (5 above). The speed costs little, because nothing is built before a pilot (the coordinator's condition) |
| 2 | z3-certified is not evidence | no. COST_OF_CHANGE says its results "follow from these definitions alone", and nothing counts them as evidence. You asked for them to be "made precise", and certification does that |
| 3 | the central question is a free number | yes: 1 and 2 above |
| 4 | the evidence sits where the measure may be undefined | yes, and worse than stated: 4 above |
| 5 | "callers always unknown" against your verdicts | not as a rescue. The model has a place for the premise: n callers, with CROSSOVER's n*. A whole-codebase verdict is a verdict at n = 0. A dominance verdict holds at every n (CALLERS_DROP_OUT), so it survives the change of premise intact. The risk is 3 above, not the premise |
| 6 | "no likely changes" may already be broken | yes, and not only through item 5: 1 above |
| 7 | the sealed reads-2 | I have not read it, and won't. No plan names a decision that turns on it. Kept sealed, it loses nothing by waiting until item 11 can run |
| 8 | the ground truth is a stipulation | your stipulation, so not a fault. The disguised re-read guards the right way: a contradicted verdict is never ruled wrong, only taken as a missing goal or a harness gap. The gap is 4 above |

## What would overturn this

- For 1: a definition of the width weight that is not a distribution over
  changes, for example one derived from program size alone.
- For 2: item 9 restricted to perturbations that are enumerated, not
  proposed, such as every single-decision change, uniformly.
- For 3: item 11 committing one weight per premise before any agent run.
- For 4: the pilot separating pairs of 8 to 16 lines beyond its noise.

## Asks

- Of the coordinator: `../briefs.kb/2026-12-12-002-the-clean-room-adoption.md`.
- Of the owner: 1 is the "major finding" you asked to hear about, if you
  agree it is one.
