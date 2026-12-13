# Requirements: bulk orders (`pkg.orders`)

`Order(item: str, quantity: int)` is a frozen record.

- R1 `is_bulk(order)` is true when the order's quantity is over 100, and
  false at 100 or under (including zero and negative quantities).

R0 The record types `Order` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

Not in behaviour at run time. Before annotates `is_bulk`'s parameter as an
`Order`; after leaves it unannotated, so any object with a `quantity` works
as well as an `Order`, which a type checker no longer says. That is no
requirement and not tested.
