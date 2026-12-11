# Unit 019's design on the eight held-out pairs

> Committed by unit 022 of the moves plan ([brief]) before the owner judges
> the packet. Written without opening `PACKET.md` or `KEY.md`.

The design is the six parts in the Final report of [unit 019], as it stood
at e611dc8: BUNDLE at 4, FIELD_READ at 1, RESTATED_RULE at 2, CHOICE at 1 a
bit, CODE_RESTATED and LOOKUP_CASES. It was scored by 019's own `ast`
approximation (`trash/019/features.py`, `evaluate.py`, copied unchanged to
`trash/022/`). Rerun first on the 55 moves pairs, it reproduces 019's 51 of
55, the same misses with the same totals. Each side's total is its recorded
`rows.json` plus the design's added terms. No price, rule or reading changed.

## The tie's width: 1

TIE_TOLERANCE (`measure/claims.md`): two totals tie when they differ by less
than the least margin by which the design rightly ranks any judged-unequal
pair of the 55. Under the design, 46 of those pairs rank rightly, and the
least margin among them is **1**. Four pairs have it:
`cut/good-untangled--2x2` (8 vs 7), both `drop-bad-annotation` pairs, and
`lower-bad-flag--2-of-3`. So totals tie when |a − b| < 1, which on these
whole-number totals means only when they are equal. This width changes
nothing on the 55: their one tie miss, `special-or-general--2-rules`,
differs by exactly 1 (`trash/022/width.py`).

## The eight

| pair | a | b | verdict | gap |
| --- | --- | --- | --- | --- |
| `bundle-or-split--3-users-need-both` | 12 | 19 | a | G1 |
| `named-or-bare--1-site` | 1 | 2 | a | |
| `sum-in-composer-or-callee` | 7 | 7 | tie | |
| `whole-or-split--2x2-chained` | 12 | 11 | b | |
| `whole-or-split--2x2-one-parameter` | 7 | 4 | b | |
| `whole-or-split--2x2-one-record` | 7 | 10 | a | G2 |
| `whole-or-split--2x2-product` | 7 | 8 | a | |
| `whole-or-split--3x3-chained` | 19 | 19 | tie | |

Of the six parts, only BUNDLE adds anything here, 4 on one side of each of
`bundle-or-split`, `2x2-chained`, `2x2-product` and `3x3-chained`. On these
sources FIELD_READ, RESTATED_RULE, CHOICE, CODE_RESTATED and LOOKUP_CASES
each count 0. LOOKUP_CASES's table is entered by hand, and no source here
chooses by an index or by a name built at run time.

Three verdicts stand on a margin of exactly 1, the width itself:
`named-or-bare`, `2x2-chained` and `2x2-product`. TIE_TOLERANCE's "less
than" keeps them as wins. Under a width taken as "at most", they would
be ties.

## Gaps, marked

- **G1**: `bundle-or-split`'s tuple of two formulas, returned together. The
  approximation splits a returned tuple display into components, as it did
  on the 55, so the two formulas are 2 concerns (bundle 4). BUNDLE_BLIND
  says formulas meeting "in one straight-line expression" hold one concern,
  and the design does not say whether a tuple display is one. Scored by the
  approximation's rule, the one 019 used. Read as one concern, b's total is
  15, and the verdict is still a.
- **G2**: `2x2-one-record`'s two tests read different fields of one
  parameter (`order.quantity`, `order.distance`). BUNDLE joins cases whose
  tests "read what the other's test reads", without saying whether a field
  is its own datum. Scored by the approximation's rule, the one 019 used on
  the 55: a test reads its parameter, so the two cases join (one concern,
  no bundle). This is GLUE's first gap, met again by this design. Read
  the other way, a's total is 11 and the verdict would be b. The committed
  verdict is a.

[brief]: ../../../.claude/moves.kb/2026-12-11-022-design-019-predicts.md
[unit 019]: ../../../.claude/moves.kb/2026-12-11-019-design-for-the-misses.md
