# Requirements: points in the plane (`pkg.geometry`)

Any acceptable variant offers these operations on points of the plane
(coordinates are floats):

- R1 `norm`: the distance of a point from the origin, the Euclidean length.
- R2 `distance`: the Euclidean distance between two points; symmetric; 0 for
  the same point.
- R3 `midpoint`: the point whose coordinates are the means of the two points'.
- R4 `scale`: the point whose coordinates are each multiplied by a factor `k`
  (any sign, including 0).
- R5 `nearest`: of a list of points, the one with the least distance from a
  target; on a tie the earliest in the list; an empty list raises
  `ValueError`.

## Where the sides differ

- D1 before: a point is one value, `Point(x, y)` (frozen, fields `x`, `y`),
  and each operation takes and returns `Point`s.
- D2 after: a point is the pair of two values of two classes, `X(value)` and
  `Y(value)` (each frozen), passed as separate arguments (`norm(x, y)`,
  `distance(ax, ay, bx, by)`, `scale(x, y, k)`, `nearest(tx, ty, points)`);
  `midpoint`, `scale` and `nearest` return an `(X, Y)` tuple, and `points` is
  a list of such tuples. There is no `Point`.
