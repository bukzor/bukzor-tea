# The owner's verdicts on the two crossed pairs, beside the predictions

Turned in at 062b436 (`packet/verdicts.md`, their words), unblinded by
`KEY.md` after. Every prediction below was committed before the owner
judged, so each agreement is predicted (`../../../CLAUDE.md`). In both
pairs `a` is the whole and `b` the split.

- **premise**, **join**: `simple-f11n`'s PREMISE_TEST (`formalization.md`,
  fe40276), the verdicts if the premise parts the owner's 2 by 2 verdicts,
  and if the join (added or multiplied) does.
- **pooled**: the 55's cone with no premise (fe40276).
- **scorer**: the scorer as it stands (rules at c401872), totals from the
  `rows.json` recorded at 732b5b3; lower is simpler.

| packet | pair | owner | clarity | premise | join | pooled | scorer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `whole-or-split--2x2-sum--whole-codebase` | whole | clearly, in view of KISS/Ro3 | whole ✓ | split ✗ | split ✗ | whole (4 < 7) ✓ |
| 2 | `whole-or-split--2x2-product--unseen-callers` | split | plainly | split ✓ | whole ✗ | split ✓ | whole (4 < 7) ✗ |

## What it shows

- The premise parts the owner's verdicts, not the join: 2 of 2 against 0
  of 2. It bears out the owner's account, JUDGED_WITH_CALLERS in
  `simpler.md`, and the product's twin finding in
  `../held-out/VERDICTS.md`: with callers unseen the split wins plainly,
  as the whole codebase the whole wins.
- No measure here prices the premise. The pooled cone and the scorer each
  get one of two, and each the other's. By `simple-f11n`'s caveat, a
  premise that only chooses which cone applies is two fits. One theory
  counts the unseen callers themselves, by a rule frozen before the pairs
  that test it are built.
- The owner's notes give the mechanism in their words: as the whole
  codebase, factoring is wanted only "if/as other uses arrise"; with
  unseen callers, "unknown code will want to address the separable
  concerns separately".
