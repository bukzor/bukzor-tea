# Requirements: postage by weight and delivery time (`pkg.postage`)

`postage(weight, days)` (ints) is the sum of a rate, which depends on the
weight alone, and a fee, which depends on the days alone.

- R1 Rate by `weight`: weight over 2000, 12; over 500 and up to 2000, 7; otherwise 4.
- R2 Fee by `days`: at most 1 day, 9; over 1 and at most 3 days, 5; otherwise 0.
- R3 The postage is the rate plus the fee, for every combination of weight
  and days.

## Where the sides differ

- D1 before: `postage` is the only function.
- D2 after: `rate(weight)` and `fee(days)` are also functions of the
  module, returning R1's and R2's values; `postage` is their sum.
