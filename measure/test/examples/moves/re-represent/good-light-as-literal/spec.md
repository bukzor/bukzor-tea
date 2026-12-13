# Traffic lights

Requirements any acceptable variant meets, whatever the type of a light. A
light is red, yellow or green.

- **R1 Advance.** `advance(light)` is the next light: red goes to green, green
  to yellow, yellow to red.
- **R2 May go.** `may_go(light)` is true for green only.
- **R3 Describe.** `describe(light)` is `stop` for red, `slow down` for yellow
  and `go` for green.

## Where the sides differ

- before: a light is `Light(red, yellow, green)`, three booleans of which
  exactly one is true, with the constants `RED`, `YELLOW`, `GREEN`; a light
  with none or several lit raises `AssertionError` when made.
- after: a light is the string `"red"`, `"yellow"` or `"green"`. Any other
  string is treated as yellow by `advance` (giving `"red"`) and by `may_go`
  (false), and as green by `describe` (`go`), with no error.
