# Spec: Order and delivery

Module `pkg.orders` has a dataclass `Order(quantity: int, distance: int)` and
`delivery(order: Order) -> int`, the sum of two parts.

- R1 Packing: `quantity > 3` is 5, otherwise 2.
- R2 Carriage: `distance > 100` is 12, otherwise 4.
- Table: `delivery(Order(3, 100)) == 6`, `(4, 100) == 9`, `(3, 101) == 14`,
  `(4, 101) == 17`.

## Where the sides differ

Side b exposes `packing(quantity)` (R1) and `carriage(distance)` (R2).
