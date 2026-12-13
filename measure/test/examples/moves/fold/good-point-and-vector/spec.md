# Points and displacements on a plane

Requirements any acceptable variant meets, whatever its types. A position and a
displacement are both a pair of floats `(x, y)`.

- **R1 Translate.** Translating a position by a displacement adds the
  coordinates: `(1, 2)` by `(3, 4)` is `(4, 6)`.
- **R2 Displacement.** The displacement from a start to an end is
  `end - start`, coordinate by coordinate.
- **R3 Length.** The length of a displacement is its Euclidean norm:
  `(3, 4)` has length 5.
- **R4 Distance.** The distance between two positions is the length of the
  displacement between them, in either order.
- **R5 Centroid.** The centroid of a list of positions is their coordinate-wise
  mean; one position is its own centroid.
- **R6 Empty centroid.** The centroid of an empty list raises
  `ZeroDivisionError`.
- **R7 Values.** Positions and displacements are immutable and equal when their
  coordinates are.

## Where the sides differ

- before: two types, `Point` and `Vector`, with `to_vector` and `to_point`
  converting between them (coordinates unchanged). `translate` takes a `Point`
  and a `Vector` and gives a `Point`; `displacement` gives a `Vector`; `length`
  takes a `Vector`.
- after: one type, `Vec2`, for both; there are no conversion functions.
