---
judged-at: 1d39760
cites:
  - explainer.md
  - explainer.check.py
  - explainer.kb/measure.md
---

# Is the explainer enough to audit from?

Enough to start from, as an index. Not enough to judge from, and it should
not be.

- It found the right questions fast. Each answer names its records, and
  those led straight to the claims that decide it.
- It holds no evidence, by its own rule ("the record is right and this is
  stale"). Every judgment here needed the ledgers, the plans, and `git log`
  to establish the order of commits. Under the owner's predicted-or-admitted
  ruling, that order decides what counts.
- It was behind when this run started. At c2bb0bd, the explainer's last
  commit (0efa350) predated the owner's ruling and EIGHT_PREDICTED. The
  librarian caught up at e7e56d6 a minute later.
  `explainer.check.py` flagged every entry as touched (3 to 8 commits
  each), which cannot tell which answer is stale. A list of the changed
  claims a given answer cites would be more useful.
- On the second run, at 1d39760, it was current: `explainer.check.py`
  flagged four entries, one commit each. What it could not show was the
  one thing that had moved, the packet's instructions while you judged it
  (`does-the-held-out-test-still-stand.md`). It records results, not the
  state of a test in progress, and it should not.
- What it lacks for an audit: when each cited record was committed
  relative to the verdicts it bears on. That is the one fact the ruling
  makes decisive, and only `git log` has it.

What would overturn this: an audit made from the explainer alone that
holds up against the records.
