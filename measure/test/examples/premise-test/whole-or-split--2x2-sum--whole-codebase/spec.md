# Spec: dues

Module `pkg.gym`: `dues(visits: int, months: int) -> int` is a tier plus a
joining fee.

- R1 Tier: `visits > 12` is 30, otherwise 18.
- R2 Joining fee: `months <= 1` is 15, otherwise 0.
- R3 `dues = tier + joining`: `dues(0, 2) == 18`, `dues(13, 2) == 30`,
  `dues(12, 1) == 33`, `dues(13, 1) == 45`.

## Where the sides differ

Side b exposes `tier(visits)` (R1) and `joining(months)` (R2).
