# Requirements: shares of an amount (`pkg.shares`)

Ints in, ints out; division rounds down (towards minus infinity).

- R1 `deposit(price)` is half the price: `price // 2`.
- R2 `tip(bill)` is a tenth of the bill: `bill // 10`.

## Where the sides differ

- D1 before: the module also has `half(amount)` (`amount // 2`) and
  `tenth(amount)` (`amount // 10`), which `deposit` and `tip` call. It has no
  `share`.
- D2 after: the module also has `share(amount, parts)`, `amount // parts`
  (`parts` of 0 raises `ZeroDivisionError`), which `deposit` and `tip` call
  with 2 and 10. It has no `half` or `tenth`.
