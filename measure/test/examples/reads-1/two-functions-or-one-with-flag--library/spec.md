# Spec: postage

Module `pkg.postage` prices a mailing from its weight in grams.

- R1 A letter costs `50 + grams * 2`: 0 g is 50, 10 g is 70.
- R2 A parcel costs `90 + grams * 3`: 0 g is 90, 10 g is 120.

## Where the sides differ

The API. Side a: `letter(grams)` and `parcel(grams)`. Side b:
`postage(grams, parcel: bool)`, a letter when `parcel` is false. The tests
adapt each to R1 and R2.
