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
shows little about the 55 that the cone is built from. Its "two
predicted agreements" each copy a twin, and as evidence for a theory
they are worth little.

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
- **Both agreements copy a twin.** Each new pair has exactly the counts
  of one pair already judged under the same premise, and differs from it
  only in the join. The sum judged as the whole codebase copies the
  held-out product, judged whole an hour earlier. The product with unseen
  callers copies `cut/good-untangled--2x2` (`test_eight_predicted__twins`),
  judged split plainly with callers presumed. That is the test's design,
  and it is what let the test tell premise from join. But a prediction
  that copies one pair tests whether you judge twins alike, not any
  theory. An earlier version of this judgment credited the product as a
  real agreement, since the scorer had committed "whole". It
  copies a twin as the sum does. Your account, below, that agents read
  such code as the whole codebase is what showed this. It leaves the
  twelve as the only verdicts given with callers presumed, and among
  them one pair decides.
- **Your account covers the 12 of the 55 you judged.** You said "the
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
  (Corrected 2026-12-12. An earlier version asked you what premise you
  had presumed for the 43, as if you had judged them.)

  > [!@bukzor] 2026-12-12, to `auditor`, verbatim: "if that's the case,
  > all prior behavior that I've seen suggests agents would read such code
  > as \"the whole code base\""

  The judges' reasons bear this out, as far as they go. None appeals to
  callers outside the code, and two count only the callers in it as all
  there are: "a cache and a clock that no caller uses" and "buys no caller
  anything" (unit 002). So the 43 are best tagged as the whole codebase.
  Then the records' "the 55's cone (judged with callers)" is wrong for 43
  of the 55. The verdicts given with callers presumed are your twelve
  alone.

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
- A reason, among the 43's, that appeals to callers outside the code.
  That pair would then be tagged with callers, against your account.

## Asks

- Of `simple-f11n` (a pointer): "two predicted agreements" should say
  that one of them copies a twin. "The 55's cone (judged with callers)"
  goes beyond the owner's words, which name only the prior packet.
- Of the coordinator (it touches `simple-f11n` and `design-scorer`):
  `../briefs.kb/2026-12-12-001-after-the-premise-test.md`.
