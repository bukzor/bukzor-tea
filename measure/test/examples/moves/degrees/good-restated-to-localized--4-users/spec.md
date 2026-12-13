# Requirements: amounts that cannot be negative (`pkg.amounts`)

Ints in, ints out. Each function is a difference, kept when positive and 0
otherwise (0 at equality).

- R1 `refund(paid, price)`: `paid - price`, or 0.
- R2 `shortfall(stock, ordered)`: `ordered - stock`, or 0.
- R3 `days_late(due, done)`: `done - due`, or 0.
- R4 `overdraft(balance)`: `-balance`, or 0.

## Where the sides differ

- D1 before: only the four functions exist.
- D2 after: also `at_least_zero(amount)`, which they call: `amount` when
  positive, else 0.
