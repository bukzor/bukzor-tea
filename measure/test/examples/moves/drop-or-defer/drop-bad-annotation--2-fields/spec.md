# Requirements: order labels (`pkg.orders`)

`Order(item: str, quantity: int)` is a frozen record.

- R1 `label(order)` is `"{quantity} x {item}"`: the quantity, then ` x `, then
  the item (as given, not trimmed or changed).

R0 The record types `Order` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

Not in behaviour at run time. Before annotates `label`'s parameter as an
`Order`; after leaves it unannotated, so any object with `quantity` and
`item` works as well as an `Order`, which a type checker no longer says. That
is no requirement and not tested.
