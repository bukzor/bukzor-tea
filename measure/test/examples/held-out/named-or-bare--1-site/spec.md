# Spec: tax

Module `pkg.prices`: `tax(net: float) -> float` is 20% of `net`
(`tax(100) == 20`, `tax(0) == 0`, `tax(50) == 10`). No error cases.

## Where the sides differ

Side b also names the rate: module constant `VAT_RATE == 0.2`. Side a has no
such name.
