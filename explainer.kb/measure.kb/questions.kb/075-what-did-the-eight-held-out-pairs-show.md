---
standing: supported
cites:
  - measure/test/examples/held-out/VERDICTS.md
  - measure/test/examples/held-out/packet/verdicts.md
  - measure/test/examples/held-out/README.md
  - measure/test/examples/held-out/design-019.md
  - measure/formalization.md#EIGHT_PREDICTED
  - measure/formalization.md#GLUE
  - measure/formalization.md#BUNDLE_FORCED
  - measure/simpler.md#JUDGED_SEPARATED
  - audit.kb/judgments.kb/does-the-held-out-test-still-stand.md
  - audit.kb/judgments.kb/is-it-a-theory-or-a-fit.md
  - docs/dev/unruled.kb/040-what-simpler-means-after-the-eight.md
  - .claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md
---

# What did the eight held-out pairs show?

You judged seven of them on 2026-12-12. Pair 2 has no verdict yet, and
this explainer says nothing of what was predicted for it. Judge it before
you open `VERDICTS.md` under `measure/test/examples/held-out/`, which
holds its predictions.

Three sets of verdicts were committed before you judged, so every
agreement below is *predicted*.

- The formalization's model *forced* five of the seven. Four were right
  and one was wrong. It left two open.
- The design for the scorer that is not yet built got two of seven right.
- The *scorer* as it stands got five of seven right.

## The model's one wrong verdict

It is the pair that splits a product of two results. The model said the
split is simpler, and you called the whole simpler, narrowly. Two things
produced that verdict: the amended counting rule read the product as a
step that only combines, and a bundle is priced above two *parts*, two
*uses* and a *case*. The auditor's judgment, made before your verdicts,
was that a wrong forced verdict refutes the model as frozen. The
formalization's ledger has not yet answered it.

Its four right verdicts are the three *dominated* pairs, which test the
counting and not the prices, and the rate given a name at one site.

## The unbuilt design failed its first test

Its one part that acts on these pairs is its price on a bundle. That part
turned two pairs from right to wrong: the scorer without it ranks both as
you did. The design had been held unbuilt until you judged.

## Your verdicts go against your earlier ones

You chose the whole at all five splits, two cases by two and three by
three, each narrowly or slightly. Your notes give the reason as KISS
"where it's otherwise a toss up". On the twelve pairs of 2026-12-11 you
chose the split at two by two, two by three and three by three, plainly
each time. Neither the model nor the scorer's ledger reconciles the two
sets. The coordinator has put the question to you.

Your stance in the discussion that followed is recorded as not yet a
ruling: simpler is how the code reads as it stands, and ease of a future
change counts only where it can be checked now.

## Whether the test was fair

The auditor judged, before your verdicts, that the test stands. The code
you judged is the code that was counted. The cover letter changed while
you judged, in answer to your question, and the change moves no count.

## What would change it

Your verdict on pair 2, and your answer on which set of split verdicts
says what you mean.
