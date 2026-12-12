---
standing: supported
cites:
  - measure/simpler.md#JUDGED_WITH_CALLERS
  - measure/simpler.md#WORLD_PREMISE
  - measure/simpler.md#JUDGED_SEPARATED
  - measure/formalization.md#PREMISE_TEST
  - measure/formalization.md#EIGHT_PREDICTED
  - measure/test/examples/premise-test/VERDICTS.md
  - measure/test/examples/premise-test/packet/verdicts.md
  - measure/test/examples/premise-test/README.md
  - measure/test/examples/held-out/VERDICTS.md
---

# Why did the eight part from the twelve?

Because of what you took to lie outside the code shown. That is your own
account, and a test built to check it bore it out on two pairs of two.
Nothing yet measures it.

Your account, 2026-12-12: "I took the examples at hand as the whole
codebase, as we'd agreed, and I'm not sure i did that before. There were
either in fact or presumed more callers in the prior packet."

## The test

Two pairs you judged opposite ways are counted alike and differ in two
ways at once. One was judged with
callers presumed and adds its two results. The other was judged as the
whole codebase and multiplies them. So either difference could have
parted your verdicts. Two new pairs crossed them: a sum judged as the
whole codebase, and a product judged with callers not shown. Each new
pair is counted exactly as its twin, and its *premise* was stated above
it. The formalization committed both readings' verdicts before you
judged.

- The sum, as the whole codebase: you chose the whole, "clearly, in view
  of KISS/Ro3".
- The product, with callers not shown: you chose the split, plainly:
  "unknown code will want to address the separable concerns separately".

The premise reading was right on both and the other reading on neither.
Both agreements are predicted.

## What it does not give

- No measure prices the premise. The model fitted to the 55 pairs and the
  *scorer* each got one of the two right, and each the one the other
  missed.
- The premise reading is, by the formalization's own caveat, two fits: one
  set of *prices* for code with callers presumed and another for the whole
  codebase. One theory would count the callers not shown, by a rule frozen
  before the pairs that test it are built. Nobody has written that rule.
- Whether a measure should take the premise as an input at all is open in
  the scorer's ledger, for both agents to answer.

## Why it stands as supported

Two pairs, each called clear, against predictions committed beforehand.
Two is few, and how you judged the earlier packet is your recollection.

## What would change it

A pair whose verdict the premise does not part, or a rule that counts the
callers not shown and is tested on new pairs.
