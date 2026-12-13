# Spec: toll

Module `pkg.tolls`: `toll(axles: int, hour: int) -> int`.

- R1 Base price by axles: more than 4 is 12; more than 2 (3 or 4) is 8;
  otherwise 4.
- R2 Hour adjustment of the base: `hour < 6` halves it (`//`); `hour >= 17`
  doubles it; otherwise (6 to 16) unchanged.
- Examples: `toll(2, 12) == 4`, `toll(5, 5) == 6`, `toll(3, 17) == 16`.

## Where the sides differ

Side a exposes the steps: `base(axles)` (R1) and `adjusted(price, hour)`
(R2, on any price). Side b has only `toll`.
