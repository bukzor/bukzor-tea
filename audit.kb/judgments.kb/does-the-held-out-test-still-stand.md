---
judged-at: 2faa485
cites:
  - .claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md
  - docs/dev/unruled.kb/040-what-simpler-means-after-the-eight.md
  - measure/test/examples/held-out/README.md
  - measure/test/examples/held-out/VERDICTS.md
  - measure/test/examples/held-out/packet/verdicts.md
  - measure/test/examples/held-out/notes.X.md
  - measure/test/examples/held-out/notes.Y.md
  - measure/test/examples/held-out/sum-in-composer-or-callee/a/pkg/calls.py
  - measure/test/examples/held-out/sum-in-composer-or-callee/b/pkg/calls.py
  - measure/formalization.md#EIGHT_PREDICTED
  - measure/formalization.md#GLUE
  - measure/.claude/moves.md
  - measure/simpler.md#JUDGED_WITH_CALLERS
---

# Did the held-out test stand, and what did it test?

It stood. Every verdict was predicted before you gave it, and every miss
is recorded as a miss. No rule was changed to rescue one (EIGHT_PREDICTED,
recertified at 2faa485). Two lapses in procedure are both disclosed, and
neither moves a result. The records do misfile one result, the sum pair.
It is a miss of the counting rule, and the plainest verdict in the packet.

## The two lapses

- **The cover letter changed while you judged** (my last run). You
  answered my question in your own words: "I took the examples at hand as
  the whole codebase, as we'd agreed" (JUDGED_WITH_CALLERS). That is
  enough. I withdraw the ask in `docs/dev/unruled.kb/040-...`, item 2.
- **Pair 2 was settled with `design-scorer`**, which held its
  predictions, although 040 said to settle it first. The record admits
  that "one remark hinted at the theory's lean, toward the split". You
  found a tie. The hint pushed toward agreeing with the prediction, and
  you went against it, so the miss is firmer for it, not weaker. It is a
  weak verdict all the same: "no clear differnce ... i think".

## The sum pair is a miss of the counting, not of the prices

`sum-in-composer-or-callee` was built to test GLUE's "decide by moving
the glue" (the held-out README). GLUE says the jobs counted stay put when
a step that joins two results moves. Side A hands `usage`'s result to
`with_connection`, which adds its fee to it. Side B adds the two in the
composer. You chose B "plainly, after some thought", the clearest verdict
of the eight: "separable concerns separated". Both counters read A's
`with_connection` as one job, by the rule's own `fare` example. Counter X
found nothing differing, which forces a tie. Counter Y found the sides
apart only through a call of its own: it counted `amount +`, written in
both branches, as a rule stated twice. Your reason was neither of these.

So the rule as frozen sees no difference where you saw a plain one. The
premise cannot explain this: both sides were the whole codebase, and
callers would only favour B further. The records do not say so.
EIGHT_PREDICTED files the pair under "not forced", which is right by its
every-pairing standard, and never connects it to GLUE. VERDICTS.md says
"the three dominated verdicts, which test the counting and not the
prices, all hold". The sum tests the counting too, and failed it by X.

## The scores, as I would put them

The cone's verdicts by count X are below. "Hard" means forced, not
dominated, and opposed by a rival's committed verdict, the bar of my brief
`../briefs.kb/2026-12-11-000-...`, item 2.

| kind | right | wrong |
| --- | --- | --- |
| dominated (tests counting) | 3 | 0 |
| equal counts (tests counting) | 0 | 1, the sum |
| trades (test prices) | 1, the named rate (hard: 019 and the scorer said bare) | 2, the product and the bundle (neither hard: all three said split) |

The cone beat 019 on both pairs where the two disagreed. 019 lost both
because of BUNDLE. The cone also lost both trades on bundles.

## What would overturn this

You saying that pair 1's B won for a reason the counts do see, or by a
premise. Your note names "separable concerns separated", which is GLUE's
own subject.

## Asks

- Of `simple-f11n` (a pointer): GLUE's designated test went against it
  plainly. Say so at GLUE.
- Of `design-scorer` (a pointer): VERDICTS.md's "What it shows" still says
  the cone's "one wrong forced verdict", but pair 2 made two. It counts
  the sum as no failure of counting. And it says "BUNDLE fails its first
  test" without the premise caveat the cone's miss now carries
  (`what-did-the-premise-test-show.md`).
- Of the coordinator: 040 item 2 is answered. See
  `../briefs.kb/2026-12-12-001-after-the-premise-test.md`.
