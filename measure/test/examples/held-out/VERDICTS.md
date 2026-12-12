# The owner's verdicts on the eight, beside three predictions

The owner judged the packet blind, turned in at 51fcfc5
(`packet/verdicts.md`, their words), and unblinded by `KEY.md` after.
Three predictions were committed before it, so every agreement below is
predicted (`../../../CLAUDE.md`):

- **cone**: the formalization's EIGHT_PREDICTED (ae6468c; tie width at
  a1190cd, no verdict moved). "open" is a verdict it does not force.
- **019**: unit 019's six-part design, applied unchanged
  (`design-019.md`, 07a5b35; tie width 1).
- **scorer**: the scorer as it stands, whose rules last changed at c401872,
  before the eight were built; its totals are from the `rows.json` recorded
  at 6ba343c (lower is simpler).

| packet | pair | owner | clarity | cone | 019 | scorer |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `sum-in-composer-or-callee` | sum in the composer | plainly, after some thought | tie by count X ✗; open by Y | tie ✗ | tie (7 = 7) ✗ |
| 2 | `bundle-or-split--3-users-need-both` | none yet: "needs discussion" | unclear | withheld | withheld | withheld |
| 3 | `whole-or-split--2x2-one-parameter` | whole | unclear and slight | whole ✓ | whole ✓ | whole (4 < 7) ✓ |
| 4 | `whole-or-split--2x2-one-record` | whole | unclear, slight | whole ✓ | whole ✓ | whole (7 < 10) ✓ |
| 5 | `whole-or-split--2x2-product` | whole | narrowly | split ✗ | split ✗ | whole (4 < 7) ✓ |
| 6 | `named-or-bare--1-site` | named | narrowly | named ✓ | bare ✗ | bare (1 < 2) ✗ |
| 7 | `whole-or-split--3x3-chained` | whole | narrowly | open | tie ✗ | whole (15 < 19) ✓ |
| 8 | `whole-or-split--2x2-chained` | whole | narrowly | whole ✓ | split ✗ | whole (8 < 11) ✓ |

Of the seven with a verdict:

- **cone**: by count X it forced six, four right: the sum (1) a tie and
  the product (5) split, both wrong. By count Y it forced five, four right,
  leaving the sum open. It left 7 open by both (`formalization.md`,
  EIGHT_PREDICTED, marked at 50fd074).
- **019**: two of seven right.
- **scorer**: five of seven right; it misses the named rate (6) and calls
  the sum (1) a tie.

## What it shows

- 019's one active part on these pairs, BUNDLE, is what turned 5 and 8
  from right to wrong: the scorer without it ranks both rightly. Holding
  the build until the packet was judged paid off; BUNDLE fails its first
  test.
- The cone's one wrong forced verdict is a trade (5, GLUE's product read
  as glue, a bundle costing more than two parts, two uses and a case). The
  three dominated verdicts, which test the counting and not the prices,
  all hold. Its other forced trade, the named rate (6), holds.
- The product (5) counts the same as `moves/cut/good-untangled--2x2`
  with the sign turned, by every count, so no prices rank both as judged:
  there the split won plainly, here the whole narrowly. The only difference
  the cases show is that one multiplies the two results and the other adds
  them. Whatever reconciles them is admitted (`simple-f11n`, 50fd074).
- The owner chose the whole at every 2 by 2 and at 3 by 3, each narrowly or
  slightly, and in their notes by KISS "where it's otherwise a toss up".
  The previous packet's 2 by 2, 2 by 3 and 3 by 3 splits of independent
  concerns went the other way, plainly (JUDGED_SEPARATED in `simpler.md`).
  The sounding board raised this; it is the owner's to reconcile, and
  whatever reconciles it bears on BUNDLE_FORCED and SEPARATION_ALWAYS.
- Pair 2 waits on the owner. Its predictions are withheld here until it is
  judged; they stand committed where they were made (ae6468c, 07a5b35,
  6ba343c).
