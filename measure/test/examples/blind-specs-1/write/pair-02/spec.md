# pair-02: orders

`pkg.orders.Order` is a dataclass with integer fields `quantity` and `distance`. `pkg.orders.delivery(order) -> int` is the sum of a packing charge and a carriage charge.

- Packing: quantity above 3 gives 5; otherwise (3 or fewer, including 0 and negatives) gives 2.
- Carriage: distance above 100 gives 12; otherwise gives 4.
- So the possible results are 6, 9, 14 and 17; for example `Order(4, 101)` gives 17 and `Order(3, 100)` gives 6.
- No validation or errors are defined.

## Where the sides differ

Observable behaviour of `Order` and `delivery` is the same. The x side also offers two public helpers, `packing(quantity)` and `carriage(distance)`; the y side offers only `Order` and `delivery`.
