# Checkout discounts and item counts

Requirements any acceptable variant meets, whatever its internals.

- **R1 Volume discount.** `discount(total, member)` takes 10% off a total
  strictly over 100; a total of exactly 100 or less gets none.
- **R2 Member discount.** A member takes a further 5% off the original total
  (the two rates add: 15% off for a member over 100).
- **R3 Result.** `discount` gives `total * (1 - rate)` as a float, with `rate`
  the sum of the rates that apply; with no rate it is the total itself.
- **R4 Items.** `items(count)` is `<count> item` for exactly 1 and
  `<count> items` for any other count, 0 included.

## Where the sides differ

None in behaviour: the sides differ in how the rates and the plural are
written.
