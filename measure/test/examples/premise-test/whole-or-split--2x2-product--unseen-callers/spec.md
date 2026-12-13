# Spec: price

Module `pkg.lumber`: `price(boards: int, length: int) -> int` is a unit price
times the boards counted.

- R1 Unit price: `length > 8` is 9, otherwise 6.
- R2 Boards counted: from 12 boards on (`boards >= 12`) one is free
  (`boards - 1`); otherwise `boards`.
- R3 `price = unit * counted`: `price(1, 8) == 6`, `price(1, 9) == 9`,
  `price(12, 8) == 66`, `price(13, 9) == 108`.

## Where the sides differ

Side b exposes `unit(length)` (R1) and `counted(boards)` (R2).
