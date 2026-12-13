# Requirements: two chores (`pkg.chores`)

- R1 Fahrenheit to Celsius: `(fahrenheit - 32) * 5 / 9` (212 gives 100.0,
  32 gives 0.0, -40 gives -40.0).
- R2 Shouting: the text in upper case followed by `"!"` (`"hi"` gives
  `"HI!"`, the empty text `"!"`).

## Where the sides differ

- D1 before: one function, `prepare(fahrenheit, text)`, returns both as the
  tuple `(celsius, shouted)`.
- D2 after: two functions, `celsius(fahrenheit)` and `shout(text)`; there is
  no `prepare`.
