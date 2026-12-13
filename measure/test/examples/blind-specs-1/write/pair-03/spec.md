# pair-03: gym

`pkg.gym.dues(visits: int, months: int) -> int` is the sum of a tier charge and a joining charge.

- Tier: more than 12 visits gives 30; otherwise (12 or fewer, including 0 and negatives) gives 18.
- Joining: membership of 1 month or less gives 15; more than 1 month gives 0.
- So the possible results are 18, 30, 33 and 45; for example `dues(13, 1)` gives 45 and `dues(12, 2)` gives 18.
- No validation or errors are defined.

## Where the sides differ

Observable behaviour of `dues` is the same. The x side also offers two public helpers, `tier(visits)` and `joining(months)`; the y side offers only `dues`.
