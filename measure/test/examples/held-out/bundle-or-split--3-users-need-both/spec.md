# Spec: bulletin, ticker, headline

Module `pkg.chores` has three functions of `(fahrenheit: float, text: str) -> str`.
Each shows the text upper-cased with `!` appended (the title) and the
temperature converted to Celsius, `(f - 32) * 5 / 9`.

- R1 `bulletin`: `"<title> <C:.0f>C"`, e.g. `bulletin(212, "hi") == "HI! 100C"`.
- R2 `ticker`: `"<C:.1f>C | <title>"`, e.g. `"100.0C | HI!"`.
- R3 `headline`: `"<title> (<C:.0f> degrees)"`, e.g. `"HI! (100 degrees)"`.
- R4 The Celsius value is rounded by the format (100F is 37.78C: `38C`,
  `37.8C`), negative values keep their sign (-40F is `-40C`), and the text is
  upper-cased whatever its case ("Hi" becomes `HI!`).

## Where the sides differ

Only the helpers beneath the three functions. Side a has `celsius(f)` and
`shout(text)`; side b has `prepare(f, text) -> (celsius, title)`.
