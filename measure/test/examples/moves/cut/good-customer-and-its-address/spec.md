# Requirements: addresses, customers and shipping labels (`pkg.shipping`)

- R1 `Address(street, city, postcode)`; `label()` is
  `"{street}\n{city} {POSTCODE}"`, the postcode in upper case.
- R2 `Address.in_zone(prefixes)`: true when the upper-cased postcode starts
  with any of the prefixes, which are compared as given (so a lower-case
  prefix never matches); no prefixes, false.
- R3 `Warehouse(name, address)`.
- R4 A customer has a `name`, an `email` and an address; `greeting()` is
  `"Dear {name},"`; `label()` is `"{name}\n"` followed by the address's label
  (R1), the postcode upper-cased.
- R5 `shipping_label(customer, warehouse)` is
  `"From: {warehouse.name}\n{warehouse address label}\n\nTo: {customer label}"`.
- R6 `deliverable(customer, warehouse, zones)`: true when both the customer's
  and the warehouse's postcodes are in the zones (R2), else false.

R0 The record types `Address`, `Warehouse` and `Customer` are frozen: assigning to a field raises
`dataclasses.FrozenInstanceError`.

## Where the sides differ

- D1 before: `Customer(name, email, street, city, postcode)` holds the
  address's three fields itself, and has its own `in_zone(prefixes)` (as R2,
  on its postcode). It has no `address`.
- D2 after: `Customer(name, email, address)` holds an `Address` (as
  `customer.address`), and has no `in_zone`.
