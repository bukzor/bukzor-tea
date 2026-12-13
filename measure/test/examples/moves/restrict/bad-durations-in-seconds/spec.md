# Durations in a configuration

Requirements any acceptable variant meets, whatever its internals. A
configuration is a mapping of strings; a duration is written as a whole number
followed by a unit, `s` seconds, `m` minutes (60 s) or `h` hours (3600 s), and
read as seconds.

- **R1 Keys.** `timeout(config)`, `retry_delay(config)` and
  `session_lifetime(config)` read the keys `timeout`, `retry_delay` and
  `session_lifetime`; a missing key raises `KeyError`.
- **R2 Seconds.** In every one of the three, `30s` is 30; `0s` is 0 and a
  negative number is read as written (`-5s` is -5).
- **R3 Minutes and hours.** In `retry_delay` and `session_lifetime`, `5m` is
  300 and `2h` is 7200.
- **R4 Bad numbers.** A number that is not a whole number (`xs`, `1.5s`) raises
  `ValueError`, in all three.

## Where the sides differ

- before: one function `seconds(text)` reads any of the units, and all three
  settings use it: `timeout` accepts `5m` and `2h` too (300, 7200). A text
  with no unit (`30`) or with another unit (`5d`) raises `KeyError`, an empty
  text `IndexError`.
- after: `seconds(text)` reads seconds only: `30s`, or just `30`, and `5m`
  raises `ValueError`. So `timeout` accepts seconds only (`5m` raises
  `ValueError`), while `retry_delay` and `session_lifetime` each read `m` and
  `h` themselves. A bare `30` is 30 seconds in all three; another unit (`5d`)
  and an empty text raise `ValueError`.
