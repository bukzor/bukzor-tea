---
label: TOTAL_BY_ASSERTION
standing: user
why:
  - ../owner-goals/formal.md
  - types-carry-the-bounds.md
---

# A function is total: outside its bounds it raises `AssertionError`

A function the design calls total raises `AssertionError`, and nothing
else, when it is given what it does not support. Three things can then
happen in a call, and they are told apart:

- an assertion of a bound no type can carry is an outcome the model has;
- an assertion of a bound a type could carry is a [typing defect][types];
- any other exception is a breach of totality, and nothing is promised
  after it.

> [!@bukzor] a6eaef15 line 3252: "in python, we model "total functions" as
> functions that raise AssertionError when out of supported bounds ideally
> our types mean that we don't need such assertions, but if the pump
> handles assertionerror appropriately, it can treat the rest as "total".
> only non-assertionerror exceptions should count against totality. Pretty
> sure..."

The formalization's functions are total by construction, so this is the
rule by which the Python may be read as that formalization.

[types]: types-carry-the-bounds.md
