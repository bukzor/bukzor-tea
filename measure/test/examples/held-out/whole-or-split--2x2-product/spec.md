# Spec: cost

Module `pkg.stay`: `cost(nights: int, guests: int) -> int` is a rate times
the nights billed.

- R1 Rate: `guests > 2` is 200, otherwise 120.
- R2 Billed nights: from 7 nights on (`nights >= 7`) one night is free
  (`nights - 1`); otherwise `nights`.
- R3 `cost = rate * billed`: `cost(1, 2) == 120`, `cost(1, 3) == 200`,
  `cost(7, 2) == 720`, `cost(8, 3) == 1400`.

## Where the sides differ

Side a exposes `rate(guests)` (R1) and `billed(nights)` (R2).
