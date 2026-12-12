---
judged-at: 2faa485
cites:
  - explainer.md
  - explainer.check.py
  - explainer.kb/measure.md
  - explainer.kb/measure.kb/questions.kb/075-what-did-the-eight-held-out-pairs-show.md
  - explainer.kb/measure.kb/questions.kb/077-why-did-the-eight-part-from-the-twelve.md
---

# Is the explainer enough to audit from?

It is enough to start from, as an index. It is not enough to judge from,
and it should not be.

- **Current.** This run began at 6e6a454. The explainer's last commit,
  15d002f, came after the premise test. `explainer.check.py`: 31 entries,
  0 faults. It flags four answers touched once each since then, all by
  the ledger's later commits.
- **Faithful to the records, and so to their framing.** 075 states the
  sum pair's miss as a fact, but not that it was GLUE's own test, a miss
  of the counting. It says "the unbuilt design failed its first test",
  with no word that the premise confounds that failure as it does the
  cone's. 077 says the premise was "right on both", and does not say
  that one of the two copies a twin. Each follows the record it cites.
  So the fix is in the records (my judgments, and the pointers they
  send), not in the explainer.
- **What it still lacks for an audit:** the order in which records were
  committed relative to the verdicts they bear on. Today that settled
  what counts: 15 minutes between your account and the pairs that tested
  it. Only `git log` has it.

What would overturn this: an audit made from the explainer alone that
holds up against the records.
