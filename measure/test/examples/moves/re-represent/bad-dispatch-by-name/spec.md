# Exporting rows as CSV or JSON

Requirements any acceptable variant meets, whatever its internals. A row has a
`name` (string) and an `amount` (integer).

- **R1 CSV.** `export(rows, "csv")` is one line `<name>,<amount>` per row,
  joined by newlines, with no final newline and no quoting; no rows is the
  empty string.
- **R2 JSON.** `export(rows, "json")` is `json.dumps` of the list of
  `{"name": ..., "amount": ...}` dicts, in order; no rows is `[]`.
- **R3 Per-format functions.** `to_csv(rows)` and `to_json(rows)` give the
  same text as `export` with their format.

## Where the sides differ

- before: any format other than `"csv"` is exported as JSON, so
  `export(rows, "xml")` is `to_json(rows)`.
- after: the format picks the function `to_<fmt>` by name; a format with no
  such function raises `KeyError`.
