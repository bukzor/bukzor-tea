# Totals, largest and joined names

Requirements any acceptable variant meets, whatever its internals.

- **R1 Total.** `total(amounts)` is the sum of a list of integers; the empty
  list totals 0.
- **R2 Largest.** `largest(amounts)` is the greatest of a list of integers
  (negative ones too, so `[-3, -1, -2]` gives -1, and a lone 0 gives 0); the
  empty list gives `None`.
- **R3 Joined.** `joined(names)` is a list of strings joined by `", "`; one
  name is itself, no names give the empty string.

## Where the sides differ

None in behaviour: the sides differ in how the three are written.
