# Parcel sizes and prices

Requirements any acceptable variant meets, whatever its internals.

- **R1 Tier.** `tier(weight_kg)` is `small` below 1 kg, `medium` from 1 kg up to
  but not including 10 kg, and `large` from 10 kg. The lower bound belongs to
  its tier; weights of 0 and below are `small`.
- **R2 Price.** `price(weight_kg, express)` is 4.0 for a small parcel, 9.0 for a
  medium one and 20.0 for a large one, doubled when `express` is true.

## Where the sides differ

None in behaviour: the sides differ in how the two are defined.
