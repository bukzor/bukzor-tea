# Spec: commission

Module `pkg.sales`: `commission(sale: float) -> float` is 5% of `sale`
(`commission(100) == 5`, `commission(0) == 0`, `commission(20) == 1`). No
error cases.

## Where the sides differ

Side b also names the rate: module constant `COMMISSION_RATE == 0.05`. Side a
has no such name.
