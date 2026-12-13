# Encoding a shop's prices and place as JSON

Requirements any acceptable variant meets, whatever its internals. A price has
`usd` and `tax` floats; a place has a `name` and `lat`, `lon` floats.

- **R1 Shop.** `shop_json(prices, place)` gives the JSON text (as
  `json.dumps` writes it) of `{"prices": [{"usd", "tax"}, ...], "place":
  {"name", "lat", "lon"}}`, the prices in order; no prices is `[]`.
- **R2 Cents.** In that text every price's `usd` and `tax` are rounded to two
  decimals (1.234 is 1.23, 0.0789 is 0.08).
- **R3 Place.** A place's `lat` and `lon` are written as given, unrounded.
- **R4 Plain encoding.** `encode(value)` of a value with no money in it (`None`,
  booleans, integers, floats, strings, lists, dicts of strings) is
  `json.dumps(value)`.
- **R5 Place leaf.** `place_json(place)` is the dict
  `{"name": ..., "lat": ..., "lon": ...}`, unrounded.

## Where the sides differ

- before: rounding is done by the price leaf: `price_json(price)` is
  `{"usd": round(usd, 2), "tax": round(tax, 2)}`, and `encode` is plain
  `json.dumps` of what it is given, so `encode({"usd": 1.234})` keeps 1.234.
- after: `price_json(price)` gives the figures as they are
  (`{"usd": 1.234, "tax": 0.0789}`), and rounding is done by `encode`, to any
  float held under the key `usd` or `tax` at any depth, a list under such a key
  included. Integers, and floats under any other key, are left as they are:
  `encode({"usd": 1.234, "lat": 1.234, "tax": 3})` is
  `{"usd": 1.23, "lat": 1.234, "tax": 3}`. `rounded(value)` does the rounding
  without encoding.
