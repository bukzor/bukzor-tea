# Requirements: invoices (`pkg.invoice`)

An invoice has a customer, a tuple of lines and a discount percent (an int);
a line has an item, a quantity and a unit price (ints). All money is in ints.

- R1 A line's total is its quantity times its unit price.
- R2 An invoice's subtotal is the sum of its lines' totals (0 for no lines).
- R3 Its discount is the subtotal times the percent, divided by 100, rounded
  down.
- R4 The tax of an amount is 8% of it, rounded down.
- R5 Its total is the net, the subtotal less the discount, plus the tax of
  the net.
- R6 Its summary is, by the number of lines, `"{customer}: nothing owed"` for
  none, `"{customer}: one line, {total} owed"` for one, and
  `"{customer}: {n} lines, {total} owed"` for `n` of two or more.

R0 The record types a line and an invoice are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

Only in names, which the requirements above state by role. Before: `Line`
(`item`, `quantity`, `unit_price`), `Invoice` (`customer`, `lines`,
`discount_percent`), `line_total`, `subtotal`, `discount`, `tax`, `total`,
`summary`. After: `Item` (`name`, `count`, `price`), `Bill` (`payer`,
`items`, `rebate_percent`), `item_cost`, `gross`, `rebate`, `levy`,
`amount_due`, `headline`, in that order. The tests of the sides adapt to
them and are otherwise the same.
