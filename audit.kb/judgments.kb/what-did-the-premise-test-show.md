---
judged-at: 38bdc04
cites:
  - measure/simpler.md#JUDGED_WITH_CALLERS
  - measure/simpler.md#WORLD_PREMISE
  - measure/simpler.md#PREMISE_DECLARED
  - measure/formalization.md#PREMISE_TEST
  - measure/formalization.md#UNSEEN_CALLERS
  - measure/formalization.certification.d/callers.rule.md
  - measure/formalization.certification.d/tests/test_premise_test.py
  - measure/test/examples/premise-test/README.md
  - measure/test/examples/premise-test/VERDICTS.md
  - measure/test/examples/premise-test/packet/A.md
  - measure/test/examples/premise-test/packet/verdicts.md
  - measure/test/examples/threshold-judging/VERDICTS.md
  - docs/dev/unruled.kb/040-what-simpler-means-after-the-eight.md
---

# What did the premise test show?

That you now judge a 2 by 2 split by whether the code has unseen callers.
That holds firmly. It also showed that the way the two results are joined
(a sum or a product) does not part your verdicts, and that holds too. It
shows little about the 55 that the cone is built from, and its "two
predicted agreements" are worth about one.

## What it establishes

The two pairs crossed premise against join, so they could tell the two
apart. Your verdicts went with the premise on both and with the join on
neither. Nothing pointed you at the join, so ruling it out is genuine. The
measure needs the premise: a model with no premise is refuted, since its
cone (the 55's with the held-out eight) is empty. The ledger says so.

## What it does not

- **You knew the hypothesis.** It was your own account, written 15 minutes
  before you judged, and each pair printed its premise in its heading. So
  this tested whether you judge by your stated principle, not whether the
  principle explains verdicts you gave before stating it.
- **One agreement copies a twin.** The sum judged as the whole codebase
  was predicted "whole" from a single pair: the held-out product, judged
  whole an hour earlier, whose counts it has exactly. That tests whether
  you judge twins alike, not any theory. The other agreement does carry
  weight. The product with unseen callers was forced "split" by the 55's
  cone, and the scorer committed "whole". It is the cone's second
  agreement by my bar, after the named rate.
- **Your account covers 12 of the 55, the 12 you judged.** You said "the
  prior packet": the twelve of `threshold-judging/`, which hold the twin
  `cut/good-untangled--2x2`. You did not judge the other 43. Agents built
  and labelled them, and blind agent judges kept the labels: units 002,
  005 and 010 of `measure/.claude/moves.kb/` (the owner, 2026-12-08: "ask
  boss for a fable subagent to judge"; `simpler.md`, JUDGED, "kept by a
  blind judge"). None of the three briefs stated a premise. The judges'
  reasons, on disk in those briefs, cite only callers written in the
  code. The records extend your account to all 55: "the 55's cone
  (judged with callers)" in PREMISE_TEST, and "the earlier pairs" in
  EIGHT_PREDICTED. For the 43, no account exists to extend. The premise
  each judge assumed can be read only from the reasons it wrote.
  UNSEEN_CALLERS plans to tag the 55 after their verdicts are known. The
  ledger calls the result "admitted", which is honest. But the frozen
  rule's first test will run against prices partly set by 43 tags that
  have no owner's word behind them, on verdicts that are not yours.
  (Corrected 2026-12-12. An earlier version asked you what premise you
  had presumed for the 43, as if you had judged them.)

## Your reason is about present callers

On pair 2 you wrote: "unknown code will want to address the separable
concerns separately". An earlier version of this judgment read that as a
forecast, in tension with the stance in 040, item 1. You corrected it:
"They're present (not future), but unknown" (2026-12-12, via the
coordinator, 1ba5ee9). So there is no tension. UNSEEN_CALLERS, which
counts unseen callers as present uses, reads you as you meant.

## What would overturn this

- Pairs built after a rule that counts unseen callers is frozen, judged as
  that rule predicts, on moves your account of the premise does not
  already decide. That would show the premise working beyond the case you
  described.
- The three judges' written reasons showing they presumed unseen
  callers. Then a tag for each of the 43 could be read from what that
  judge wrote.

## Asks

- Of `simple-f11n` (a pointer): "two predicted agreements" should say
  that one of them copies a twin. "The 55's cone (judged with callers)"
  goes beyond the owner's words, which name only the prior packet.
- Of the coordinator (it touches `simple-f11n` and `design-scorer`):
  `../briefs.kb/2026-12-12-001-after-the-premise-test.md`.
