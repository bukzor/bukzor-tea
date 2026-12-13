# Sheets of paper in millimetres or inches

Requirements any acceptable variant meets, whatever its internals.

- **R1 Description.** `describe(spec)` for a size such as `210x297mm` or
  `8.5x11in` gives `<area> mm2, perimeter <p> mm, diagonal <d> mm`, each number
  rounded to a whole number (`:.0f`), in millimetres; inches count 25.4 mm.
  `210x297mm` is `62370 mm2, perimeter 1014 mm, diagonal 364 mm`; `8.5x11in`
  is `60322 mm2, perimeter 991 mm, diagonal 353 mm`.
- **R2 Bad specs.** `parse(spec)` and `describe(spec)` raise `ValueError` for
  a spec whose last two characters are neither `mm` nor `in` (`10x20cm`, in
  capitals too), that does not have exactly one `x` between two numbers
  (`10mm`, `10x20x30mm`), or whose numbers are not numbers (`axbmm`).
- **R3 Rectangles.** In millimetres, a width by height rectangle has area
  `width * height`, perimeter `2 * (width + height)` and diagonal
  `hypot(width, height)`: 3 by 4 has area 12, perimeter 14, diagonal 5.
- **R4 Inches.** One inch is 25.4 mm.

## Where the sides differ

- before: a `Sheet` keeps what was written, `Sheet(width, height, unit)`, so
  `8.5x11in` is `Sheet(8.5, 11.0, "in")`. `geometry.to_mm(length, unit)` and
  the three rectangle functions take the unit as a third argument and convert.
- after: a `Sheet` is in millimetres only, `Sheet(width, height)`, so
  `8.5x11in` is `Sheet(215.9, 279.4)`. The conversion is `sheet.to_mm(length,
  unit)`, done when parsing; `geometry.area`, `perimeter` and `diagonal` take
  only a width and a height, in millimetres.
