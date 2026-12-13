# Requirements: shipping price by zone and weight (`pkg.shipping`)

`shipping(zone, weight_kg)` returns the price (a float) of shipping a parcel:
the zone's rate times the weight band's base.

- R1 Zone rates: `"domestic"` 1.0, `"europe"` 2.5; any other zone value is
  priced as `"world"`, 4.0.
- R2 Weight bands, each lower bound inclusive: under 1 kg base 3; from 1 kg
  under 5 kg base 6; from 5 kg under 20 kg base 12; 20 kg and over base 30.
  Weights of 0 or less are in the lowest band.
- R3 The price is rate times base, for every zone and band, so
  domestic 3, 6, 12, 30; europe 7.5, 15, 30, 75; world 12, 24, 48, 120.

## Where the sides differ

Not in what `shipping` returns. The after side also exports `domestic`,
`europe` and `world`, one price function per zone taking `weight_kg`; they are
not a requirement.
