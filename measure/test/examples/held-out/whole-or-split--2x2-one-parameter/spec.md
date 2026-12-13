# Spec: describe

Module `pkg.signs`: `describe(n: int) -> tuple[str, str]` is
`(sign, parity)`.

- R1 sign is `"negative"` if `n < 0`, else `"non-negative"` (zero included).
- R2 parity is `"even"` if `n % 2 == 0`, else `"odd"` (so -1 is odd).
- The two are independent: all four combinations occur.

## Where the sides differ

Side a also has `sign(n)` and `parity(n)`, returning each half.
