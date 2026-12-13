# Requirements: a traffic light (`pkg.signal`)

A light is red, yellow or green (exactly one).

- R1 `stop(light)` is true iff the light is red.
- R2 `go(light)` is true iff the light is green.
- R3 `caution(light)` is true iff the light is yellow.
- R4 `describe(light)` is `"go"` for green, `"slow down"` for yellow and
  `"stop"` for red.

How a light is built differs by side, and so does what a value that is no
valid light does.

## Where the sides differ

- D1 before: a light is `Light(red, yellow, green)`, a frozen record of three
  booleans. With none or several lit, `stop`, `go`, `caution` and `describe`
  raise `ValueError`. The module also has `colour(light)`, `"red"`,
  `"yellow"` or `"green"` for the one lit, raising `ValueError` otherwise.
- D2 after: a light is the string `"red"`, `"yellow"` or `"green"`; there is
  no `Light` class and no `colour`. A string that is none of the three is
  not rejected: `stop`, `go` and `caution` are false of it and `describe`
  is `"stop"`.
