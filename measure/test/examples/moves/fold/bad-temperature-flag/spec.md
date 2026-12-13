# Temperatures in Celsius and Fahrenheit

Requirements any acceptable variant meets, whatever its types and names.

- **R1 Conversion.** A Fahrenheit temperature converts to Celsius as
  `(F - 32) * 5 / 9`: 32 F is 0 C, 212 F is 100 C, -40 F is -40 C.
- **R2 Boiling.** A temperature boils when it is at least 100 C (212 F). The
  boundary counts: exactly 100 C boils, a little under does not.
- **R3 Freezing.** A temperature freezes when it is at most 0 C (32 F). The
  boundary counts.
- **R4 Label.** A temperature is labelled with its degrees to a whole number
  (formatted `:.0f`), a space, and its unit letter: `22 C`, `72 F`.

## Where the sides differ

- before: the unit is the type (`Celsius`, `Fahrenheit`). `to_celsius` takes
  only a `Fahrenheit`; `boils` and `freezes` take only a `Celsius`, so a
  Fahrenheit reading is converted first. Two labellers, `label_celsius` and
  `label_fahrenheit`.
- after: one `Temperature(degrees, fahrenheit)`. `boils`, `freezes` and `label`
  take either unit directly. `to_celsius` of a Celsius temperature gives it
  back unchanged.
