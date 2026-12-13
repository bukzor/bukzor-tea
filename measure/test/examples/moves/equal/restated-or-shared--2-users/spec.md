# Requirements: amounts that cannot be negative (`pkg.amounts`)

Ints in, ints out. Each function is a difference, kept when positive and 0
otherwise (0 at equality).

- R1 `refund(paid, price)`: `paid - price`, or 0.
- R2 `shortfall(stock, ordered)`: `ordered - stock`, or 0.

## Where the sides differ

- D1 before: only the two functions exist.
- D2 after: also `at_least_zero(amount)`, which they call: `amount` when
  positive, else 0.
