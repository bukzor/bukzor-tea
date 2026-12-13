# pair-04: kitchen

Three functions take `(millilitres: int, name: str)` and return a string. All use the same two parts: a count of cups, and a caption.

- Cups is millilitres divided by 250, rounded up (computed as `(ml + 249) // 250`): 0 gives 0, 1 and 250 give 1, 251 gives 2. Negative inputs follow that floor-division formula.
- Caption is the name in title case (`str.title`) followed by a colon, e.g. "olive oil" gives "Olive Oil:".
- `card(ml, name)` returns `"<caption> <cups> cups"`, e.g. `card(500, "olive oil")` is `"Olive Oil: 2 cups"`.
- `shelf(ml, name)` returns `"<cups>c | <caption>"`, e.g. `"2c | Olive Oil:"`.
- `menu(ml, name)` returns `"<caption> (<cups> cups)"`, e.g. `"Olive Oil: (2 cups)"`.
- The word "cups" is not made singular for 1. No errors are defined; a non-string name fails only because `.title()` is missing.

## Where the sides differ

Observable behaviour of `card`, `shelf` and `menu` is the same. The x side also offers two public helpers, `cups(millilitres)` returning the count and `heading(name)` returning the caption; the y side instead offers one helper, `portion(millilitres, name)`, returning the tuple `(count, caption)`.
