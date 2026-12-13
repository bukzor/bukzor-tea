# The owner's verdicts on reads-1, beside three predictions

The owner judged the packet blind, turned in at held-out 41b7a71
(`packet/verdicts.md`, their words), and unblinded by `KEY.md` after. It
was built and counted in `measure/held-out/` and moved out once judged
(held-out a875756). Every commit before the verdicts is sealed in
`measure/held-out.seals`, and the verdicts' own commit is sealed too (60e4a96). So every agreement
below is predicted (`../../../CLAUDE.md`):

- **reads**: READ_FOR_ONE's count, frozen at 7a56298 (`reads.rule.md`),
  no price fitted, tie width 1 by a rule fixed beforehand
  (`predictions/W-criterion.md`), on the two blind counts X and Y
  (held-out 68162e4; predictions 0fce043). X and Y agree on every verdict.
- **cone**: the formalization's cone of the 55, seven prices, as
  EIGHT_PREDICTED, on the same counts (held-out 0fce043). "open" is a
  verdict it does not force.
- **scorer**: the scorer as it stands, whose rules last changed at
  c401872; its totals are from the `rows.json` recorded when the pairs were
  built (held-out 50917c1), lower is simpler, a tie only where equal.

| packet | pair | owner | clarity | reads | cone | scorer |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `bundle-or-split--3-users-need-both--library` | split | "clearly?" | split ✓ | split ✓ | split (12 < 15) ✓ |
| 2 | `all-lists-three-or-one--library` | tie | clearly | all three listed ✗ | tie ✓ | tie (7 = 7) ✓ |
| 3 | `two-functions-or-one-with-flag--library` | two functions | plainly | two functions ✓ | flag or tie ✗ | tie (2 = 2) ✗ |
| 4 | `four-steps-whole-or-split--whole-codebase` | split | clearly | whole ✗ | open | split (13 < 16) ✓ |
| 5 | `with-or-without-composer--library` | by the number of callers: 0 or 1, without; 2, tie; 3 or more, with | clear, but for 2 callers | tie | without | without (5 < 8) |
| 6 | `named-or-bare--1-site--library` | named | clearly | tie ✗ | named ✓ | bare (1 < 2) ✗ |

Pair 3's cone forced no verdict but excluded the owner's, so it counts as
wrong. Pair 5 has no single verdict to score: the owner
took it, as the cover letter says, to be one program, so the callers build
`schedule()`'s string themselves, and ruled by how many callers do so, which
the premise leaves unknown.

Of the five pairs with a single verdict:

- **reads**: 2 right, the bundle (1) and the flag (3).
- **cone**: 3 right (1, 2, 6), 1 wrong (3), 1 open (4).
- **scorer**: 3 right (1, 2, 4).

## What it shows

- **READ_FOR_ONE's count failed where it parts from the scorer.** Of the
  four scored pairs where its verdict differs from the scorer's, the owner
  went against READ_FOR_ONE on listing all three in `__all__` (2), the whole
  (4) and the named rate (6), and with it only on the flag (3). Its premise-driven entry ("a whole in
  the whole codebase") failed its only test: the owner split the four
  chained steps clearly, for the count of variables in the whole and the
  scanning it takes to check that they stay disjoint, now and after a
  change. The eight's chained wholes (2 by 2 and 3 by 3, both narrowly
  whole) were smaller.
- **The named rate won again**, now with callers unseen: it was named in
  the eight (as the whole codebase) and named here, clearly ("the added
  semantics makes it much more resilient to misunderstqanding and revision
  mistakes"). The scorer has now missed it twice, and READ_FOR_ONE's count
  misses it here and on the 65. Only the cone, which prices names from the
  55, gets it.
- **The bundle depends on the premise.** Its twin in the eight was a tie,
  as the whole codebase; here, as a library, the split won ("Given 'enough'
  other code, some code will care about cups() without any concern for
  heading()"). This agrees with the premise test (`../premise-test/`).
- **Publishing, of itself, changes nothing** (2): "publication, itself, has
  no effect on the clarity of code."
- **The composer is ruled by the rule of three** (5): with the same
  behaviour, a function whose work callers would otherwise repeat is
  simpler absent at 0 or 1 callers, even at 2, and present at 3 or more.
  The verdict is a function of the number of callers, which no predictor
  takes as an input, and which a packet must state where a side drops a
  function its callers would use (`../README.md`, "Judging packets").
- **The flag** (3): two functions plainly, where "well factored" and KISS
  agree; the owner would rule the same way for an application.
