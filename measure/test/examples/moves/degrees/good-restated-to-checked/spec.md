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

- D1 before: any combination of booleans is a `Light`. For one with none or
  several lit, each function applies its own formula: `stop` is
  `red and not green`, `go` is `green and not (red or yellow)`, `caution` is
  `yellow and not red`, and `describe` is `"go"` if `go`, else `"slow down"`
  if `caution`, else `"stop"`. So `Light(False, False, False)` is not
  `stop`, yet `describe` of it is `"stop"`.
- D2 after: building a light with none or several lit raises
  `AssertionError` (the check is an `assert`, so absent under `python -O`).
