# Records from comma-separated lines

Requirements any acceptable variant meets, whatever its internals.

- **R1 Records.** `person(line)` reads `name,age` into `Person(name, int)`;
  `address(line)` reads `street,city,postcode` into `Address`; `order(line)`
  reads `sku,quantity` into `Order(sku, int)`.
- **R2 Spaces.** Spaces and other whitespace around each field are dropped in
  every record (`" Ada , 36 "` is `Person("Ada", 36)`); spaces inside a field
  are kept (`"New York"`).
- **R3 Field count.** A line with too few or too many fields raises
  `ValueError`.
- **R4 Numbers.** An `age` or `quantity` that is not an integer raises
  `ValueError`.
- **R5 Splitting.** `fields.split(line)` gives the comma-separated fields of a
  line as a list, one more than there are commas; the empty line is one empty
  field.

## Where the sides differ

- before: `split` itself drops the whitespace around each field, so
  `split(" a , b ")` is `["a", "b"]`.
- after: `split` gives the fields as written (`[" a ", " b "]`); each record
  function drops the whitespace itself, so R2 holds of the records only.
