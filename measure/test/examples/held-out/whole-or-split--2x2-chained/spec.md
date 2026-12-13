# Spec: toll

Module `pkg.tolls`: `toll(axles: int, hour: int) -> int`.

- R1 Base price: `axles > 2` is 8, otherwise 4.
- R2 Before 6 o'clock (`hour < 6`) the base is halved, with `//`; from 6 on it
  is unchanged.
- Table: `toll(2, 12) == 4`, `toll(3, 12) == 8`, `toll(2, 5) == 2`,
  `toll(3, 5) == 4`; boundaries `toll(2, 6) == 4`, `toll(3, 6) == 8`.

## Where the sides differ

Side b exposes the two steps: `base(axles)` (R1) and `adjusted(price, hour)`
(R2, on any price). Side a has only `toll`.
