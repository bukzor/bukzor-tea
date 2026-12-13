# Requirements: two chores and two users, each of one (`pkg.chores`)

- R1 Fahrenheit to Celsius: `(fahrenheit - 32) * 5 / 9` (212 gives 100.0,
  32 gives 0.0, -40 gives -40.0).
- R2 Shouting: the text in upper case followed by `"!"` (`"hi"` gives
  `"HI!"`, the empty text `"!"`).
- R3 `forecast(fahrenheit)` is R1 formatted to no decimals, then
  `" degrees"`: `forecast(212.0)` is `"100 degrees"`, `forecast(100.0)` is
  `"38 degrees"`.
- R4 `alarm(room)` is R2 on `"fire in the {room}"`: `alarm("kitchen")` is
  `"FIRE IN THE KITCHEN!"`.

## Where the sides differ

- D1 before: the chores are one function, `prepare(fahrenheit, text)`, which
  returns the tuple `(celsius, shouted)`.
- D2 after: the chores are two functions, `celsius(fahrenheit)` and
  `shout(text)`; there is no `prepare`.
