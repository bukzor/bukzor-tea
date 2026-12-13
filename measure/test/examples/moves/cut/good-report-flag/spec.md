# Requirements: sales reports (`pkg.sales`)

`Sale(region: str, amount: int)` is a frozen record. A report is a string of
lines joined by `"\n"`, over any sequence of sales, in the sales' order; the
total is the sum of the amounts (0 for none).

- R1 `dashboard(sales)` is the HTML report: `<table>`; a line
  `<tr><td>{region}</td><td>{amount}</td></tr>` per sale; and a last line
  `<tr><th>Total</th><th>{total}</th></tr></table>`.
- R2 `console(sales)` is the text report: a header
  `{'Region':<10}{'Amount':>8}`; a line `{region:<10}{amount:>8}` per sale
  (a region longer than 10 characters is not cut); and a last line
  `{'Total':<10}{total:>8}`.
- R3 With no sales each report is its header and its total line only.

R0 The record types `Sale` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

- D1 before: also `report(sales, html)`, which is `dashboard(sales)` when
  `html` is true and `console(sales)` when false.
- D2 after: also `html_report(sales)` and `text_report(sales)`, which are
  `dashboard(sales)` and `console(sales)`.
