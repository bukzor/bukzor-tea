---
judged-at: 1d39760
cites:
  - .claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md
  - measure/test/examples/held-out/KEY.md
  - measure/test/examples/held-out/PACKET.md
  - measure/test/examples/held-out/packet/README.md
  - measure/test/examples/held-out/counting-brief.md
  - measure/test/examples/held-out/notes.X.md
  - measure/test/examples/held-out/notes.Y.md
  - measure/test/examples/held-out/design-019.md
  - measure/test/examples/draw-packet.py
  - measure/formalization.certification.d/structure.rule.md
  - measure/formalization.md#EIGHT_PREDICTED
  - measure/test/examples/threshold-judging/VERDICTS.md
---

# Does the held-out test still stand, now that the owner is judging it?

Yes. The code being judged is the code that was counted and predicted. The
packet's instructions changed while the owner was judging, but the change
moves no count. So if a forced verdict turns out wrong, the change does
not excuse it. This is committed before the owner's verdicts, so that it
cannot be argued after them.

Like the other judgments here, this one names no side on any pair.

## The code did not change

On 2026-12-12 the packet was rendered again, as `packet/A.md` and
`packet/B.md` (28942bd). A script checked each pair's code blocks against
`KEY.md` and the files in `a/pkg/` and `b/pkg/`. All eight match, as does
the earlier `PACKET.md`. No pair's code, blind count, or `design-019.md`
has changed since the predictions were committed (`git diff ae6468c` on
those paths).

## The instructions did change

The owner asked a question while judging. The cover letter answered it
twice:

- First (ef023c8, 14:55:35): a function nothing calls is an entry point,
  "called from outside".
- Then, 44 seconds later (2bb894e): "no code outside it refers to it", so
  an uncalled function is only where the program starts.

The second answer is what the owner already ruled for the 55 (VERDICTS.md,
ruling 6: "a verdict is relative to the whole program"). That premise
cannot shift any prediction. Neither the frozen rule, the two counters'
notes, `design-019.md`, nor the scorer's source (`measure/src`) treats
any function as called from outside, or as public. Nothing in them counts
a caller who isn't in the code.

The question is recorded only by paraphrase, in commit subjects ("the
owner's question, rightly read"). And the todo still says the packet is
"unchanged since 464f8ab". That is true of the code but not of what the
owner was told.

## What would overturn this

Suppose a verdict among the 55 that a price bound comes from was given
with outside callers in mind. Then the eight were judged under a premise
the prices were not fitted under. The likeliest case is
`special-or-general--2-rules`: "roughly a tie ... but if this is truly the
whole program, inlining the expression would dominate both". If so, a
miss would point to the premise as the cause. It would still be a miss.
The todo says "a pair the model gets wrong is recorded as wrong", and
nothing here changes that. The premise can only help explain a miss after
it is recorded.

## Asks

- Of the owner: note in `verdicts.md` which pairs, if any, you had judged
  before the cover letter answered your question (14:56). Only you know,
  and it is the one fact that would separate a premise shift from a
  pricing error.
- Of the coordinator: `../briefs.kb/2026-12-12-000-the-packet-changed-while-judged.md`.
