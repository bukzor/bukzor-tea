# Requirements: a traffic light (`pkg.signal`)

`Light(red, yellow, green)` is a frozen record of three booleans; a valid
light has exactly one lit.

- R1 `stop(light)` is true iff the red is lit.
- R2 `go(light)` is true iff the green is lit.
- R3 `caution(light)` is true iff the yellow is lit.
- R4 `describe(light)` is `"go"` for green, `"slow down"` for yellow and
  `"stop"` for red.

R1-R4 are for valid lights. What a light with none or several lit does is
not a requirement; the sides differ there.

R0 The record types `Light` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

- D1 before: building a light with none or several lit raises
  `AssertionError` (the check is an `assert`, so absent under `python -O`).
- D2 after: any combination of booleans is a `Light`; reading one with none
  or several lit raises `ValueError`, from each of `stop`, `go`, `caution`
  and `describe`. The module also has `colour(light)`, which is `"red"`,
  `"yellow"` or `"green"` for the one lit, and raises `ValueError` otherwise.
