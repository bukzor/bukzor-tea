# Requirements: parcel costs (`pkg.postage`)

`Parcel(weight_kg, fragile)` and `Rate(per_kg, fragile_fee)` are frozen
records.

- R1 `cost(parcel, rate)` is `weight_kg * per_kg`, plus `fragile_fee` when the
  parcel is fragile and nothing otherwise.
- R2 `total(parcels, rate)` is the sum of `cost(parcel, rate)` over the
  parcels, in a list or any other iterable; for none it is 0.

R0 The record types `Parcel` and `Rate` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

Not in behaviour at run time. Before annotates the parameters and results
(`Parcel`, `Rate`, `list[Parcel]`, `float`); after has none, so a type
checker no longer says what each takes or returns. That is no requirement and
not tested.
