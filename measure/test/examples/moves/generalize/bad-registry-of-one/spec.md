# A cart's totals

Requirements any acceptable variant meets, whatever its internals. A line is a
price and a quantity, both integers.

- **R1 Subtotal.** A line's subtotal is its price times its quantity.
- **R2 Total.** A cart's total is the sum of its lines' subtotals; an empty
  cart totals 0.
- **R3 Shipping.** A cart's total with shipping is its total plus the shipping
  amount.

## Where the sides differ

- before: a plain function `add(a, b)`; nothing else is exposed.
- after: addition is looked up by name in a registry. `OPERATIONS` maps names
  to two-argument functions, `register(name)` is a decorator that adds one,
  `apply(name, a, b)` calls it, and an unregistered name raises `KeyError`.
  `"add"` is registered.
