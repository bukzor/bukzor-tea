# Counter Y notes

## `whole-or-split--2x2-product--unseen-callers` (lumber)

- a, jobs 1: `price` sets `unit` from `length` and `counted` from `boards`; no piece of either reads the other's value. `unit * counted` is a product of finished results, glue by the rule. Two jobs: 1.
- b, jobs 0: `unit(length)`, `counted(boards)` one job each; `price` is glue only. Judgment: a part that is glue alone counted as one part with 0 beyond the first (consistent with the badge example).
- copies 0 both: each threshold and rate is stated once per side.
- choices 0 both: no argument selects a behaviour; `length`, `boards` are data that branches test.
- untold 0 both: all parameters and returns annotated. Bare numbers 8, 9, 6, 12 appear once on each side in the same roles; judged identical across sides, so they cancel. Judgment: had they not cancelled, each side would be meaning:4 (`1` in `boards - 1` left as plainly itself).

## `whole-or-split--2x2-sum--whole-codebase` (gym)

- a, jobs 1: `dues` sets `tier` from `visits` and `joining` from `months`; disjoint data. `tier + joining` is arithmetic on finished results, glue. Two jobs: 1.
- b, jobs 0: `tier(visits)`, `joining(months)` one job each; `dues` glue only.
- copies 0, choices 0 both, as `whole-or-split--2x2-product--unseen-callers`.
- untold 0 both: annotated throughout; bare numbers 12, 30, 18, 15 appear once per side in the same roles and cancel. Judgment: uncancelled, each side would be meaning:4 (`1` in `months <= 1` and `0` left as plainly themselves).

## Judgment calls (summary)

1. Literals in the same role on both sides, though the surrounding statement differs (assignment vs return), treated as identical and cancelled for untold.
2. A function that is only glue over called parts counts 0 jobs.
