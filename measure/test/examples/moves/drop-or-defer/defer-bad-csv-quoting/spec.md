# Requirements: comma-separated rows (`pkg.rows`)

`Contact(name, email)`, `Note(author, text)` and `Order(sku, quantity)` are
frozen records. A row is a string of fields joined by `","`.

A field is *quoted* as CSV does: when it holds a comma, a double quote or a
newline it is wrapped in double quotes with each inner double quote doubled
(`say "hi"` becomes `"say ""hi"""`); otherwise it is as it is.

- R1 `row(fields)` joins the fields with commas; no fields is `""`.
- R2 `contact_row(contact)`: the contact's name, quoted, then its email.
- R3 `note_row(note)`: the note's author and text, each quoted.
- R4 `order_row(order)`: the order's sku, then the quantity as decimal text
  (`str(quantity)`).
- R5 A field with no comma, quote or newline is never changed, by any row.

Which fields are quoted beyond R2 and R3, and whether `row` itself quotes, is
where the sides differ.

R0 The record types `Contact`, `Note` and `Order` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

- D1 before: `row(fields)` quotes each field it is given; so does every
  other row function, for each of its fields: a contact's email and an
  order's sku are quoted too.
- D2 after: `row(fields)` joins the fields as given, quoting none. Only the
  name (R2) and the author and text (R3) are quoted, by the row function that
  has them; a contact's email and an order's sku are as given.
