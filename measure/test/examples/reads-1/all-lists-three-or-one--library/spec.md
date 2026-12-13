# Spec: penalty

Module `pkg.loans`: `penalty(days: int, pages: int) -> float` is a late fee
plus a replacement fee. The two parts are also module functions.

- R1 `late_fee(days)`: `days > 14` is 2.5, otherwise 0.5.
- R2 `replacement(pages)`: `pages > 300` is 20.0, otherwise 12.0.
- R3 `penalty = late_fee + replacement`: `penalty(14, 300) == 12.5`,
  `(15, 300) == 14.5`, `(14, 301) == 20.5`, `(15, 301) == 22.5`.

## Where the sides differ

Only the module's `__all__`: side a lists just `penalty`, side b lists
`late_fee`, `replacement` and `penalty`. (All three functions are importable
by name on both.)
