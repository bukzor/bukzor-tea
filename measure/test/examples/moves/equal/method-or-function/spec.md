# Requirements: rectangles (`pkg.shapes`)

`Rect(width, height)` is a frozen record of numbers.

- R1 The area of a rectangle is `width * height`.
- R2 Its perimeter is `2 * (width + height)`.
- R3 `describe(rect)` is `"area {area}, perimeter {perimeter}"`, each number
  as Python writes it (`str`): ints stay ints (`Rect(2, 3)` gives `"area 6,
  perimeter 10"`), floats keep their point (`Rect(1.5, 2)` gives `"area 3.0,
  perimeter 7.0"`).

R0 The record types `Rect` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

- D1 before: the area and the perimeter are methods of `Rect`, `rect.area()`
  and `rect.perimeter()`; the module has no `area` or `perimeter` function.
- D2 after: they are module functions, `area(rect)` and `perimeter(rect)`;
  `Rect` has no such methods.
