# Spec: water, light

Module `pkg.greenhouse` has two independent functions.

- R1 `water(celsius: float) -> float`: above 25 is 3.0, otherwise 1.5 (25 is
  1.5).
- R2 `light(month: int) -> int`: month above 10 is 14; above 4 up to 10 is 0;
  otherwise (4 and below) 6.

## Where the sides differ

Side b also composes them: `schedule(celsius, month) -> str` is
`"<water> L, <light> h"`, e.g. `schedule(30, 11) == "3.0 L, 14 h"`. Side a has
no `schedule`.
