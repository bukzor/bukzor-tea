# Requirements: two chores and a user of both (`pkg.chores`)

- R1 Fahrenheit to Celsius: `(fahrenheit - 32) * 5 / 9` (212 gives 100.0,
  32 gives 0.0, -40 gives -40.0).
- R2 Shouting: the text in upper case followed by `"!"` (`"hi"` gives
  `"HI!"`, the empty text `"!"`).
- R3 `bulletin(fahrenheit, text)` is the tuple of R1 on the temperature and
  R2 on the text.

## Where the sides differ

- D1 before: the chores are one function, `prepare(fahrenheit, text)`, which
  returns the tuple `(celsius, shouted)`; `bulletin` returns what it does.
- D2 after: the chores are two functions, `celsius(fahrenheit)` and
  `shout(text)`; there is no `prepare`.
