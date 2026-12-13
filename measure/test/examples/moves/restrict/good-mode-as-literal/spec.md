# Rounding prices

Requirements any acceptable variant meets, whatever its internals.

- **R1 Up.** `round_price(amount, "up")` rounds to the next cent at or above:
  `1.234` is `1.24`, an exact cent (`2.5`) stays, a negative amount rounds
  toward zero (`-1.234` is `-1.23`).
- **R2 Down.** `round_price(amount, "down")` rounds to the cent at or below:
  `1.236` is `1.23`, an exact cent stays, a negative amount rounds away from
  zero (`-1.234` is `-1.24`).
- **R3 Quote.** `quote(amount)` is `round_price(amount, "up")`.

## Where the sides differ

- before: a mode that is not `"up"` or `"down"` raises `ValueError` with the
  message `unknown rounding mode: <mode>`.
- after: the mode is a `Literal["up", "down"]` for the type checker only; any
  other value is rounded down, with no error.
