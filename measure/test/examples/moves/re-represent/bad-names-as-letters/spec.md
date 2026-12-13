# Invoices

Requirements any acceptable variant meets, whatever its names. A line has an
item, an integer quantity and an integer unit price; an invoice has a
customer, a tuple of lines and an integer discount percentage.

- **R1 Line total.** A line's total is its quantity times its unit price.
- **R2 Subtotal.** An invoice's subtotal is the sum of its lines' totals; with
  no lines it is 0.
- **R3 Discount.** An invoice's discount is its subtotal times its percentage,
  divided by 100 and rounded down (integer division).
- **R4 Tax.** The tax on an amount is 8% of it, `amount * 8 // 100`, rounded
  down.
- **R5 Total.** An invoice's total is its net (subtotal less discount) plus the
  tax on the net.
- **R6 Summary.** An invoice's summary is `<customer>: nothing owed` with no
  lines, `<customer>: one line, <total> owed` with one, and
  `<customer>: <n> lines, <total> owed` with more.

Worked example: lines `2 x 150` and `1 x 400`, discount 10%: subtotal 700,
discount 70, net 630, tax 50, total 680.

## Where the sides differ

Names only; the behaviour is the same. The tests call each side's own names:

| role          | before     | after |
| ------------- | ---------- | ----- |
| line          | `Line(item, quantity, unit_price)` | `A(a, b, c)` |
| invoice       | `Invoice(customer, lines, discount_percent)` | `B(a, b, c)` |
| line total    | `line_total` | `f` |
| subtotal      | `subtotal` | `g` |
| discount      | `discount` | `h` |
| tax           | `tax` | `k` |
| total         | `total` | `m` |
| summary       | `summary` | `n` |
