# Spec: card, shelf, menu

Module `pkg.kitchen` has three functions of
`(millilitres: int, name: str) -> str`. Each shows the volume in cups (250 ml
each, rounded up: 0 is 0, 1 to 250 is 1, 251 is 2) and the name in Title Case
followed by `:` (the caption).

- R1 `card`: `"<caption> <cups> cups"`, e.g. `card(500, "flour") ==
  "Flour: 2 cups"`.
- R2 `shelf`: `"<cups>c | <caption>"`, e.g. `"2c | Flour:"`.
- R3 `menu`: `"<caption> (<cups> cups)"`, e.g. `"Flour: (2 cups)"`.
- R4 Rounding up and title-casing: `card(251, "brown sugar") ==
  "Brown Sugar: 2 cups"`, `card(0, "x") == "X: 0 cups"`.

## Where the sides differ

Only the helpers beneath. Side a has `cups(ml)` and `heading(name)`; side b
has `portion(ml, name) -> (cups, caption)`.
