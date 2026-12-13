# Spec: a kitchen's pantry labels

Package `pkg`. The modules `items`, `inventory`, `orders` and `export` are
the same on both sides; `measures` and `labels` differ (below).

## Items (`pkg.items`)

- I1 An item comes from a stock-sheet row: name, `ml`, `g` (blank is 0,
  negative is an error), `allergens` (comma-separated, any case), `best_before`
  (ISO date or blank) and `frozen` (`y`, `yes` or `1`).
- I2 The allergens are celery, egg, gluten, milk, mustard, nuts, sesame and
  soya; any other is an error. Two rows of one name, in any case, are an error.

## What a label shows

- M1 Cups: millilitres in cups of 250 ml, rounded up (0 is 0, 251 is 2).
- M2 Ounces: grams in ounces of 28.35 g, to a tenth.
- M3 Servings: grams in servings of 75 g, rounded down, at least 1.
- M4 Caption: the name in Title Case, then `:`.
- M5 Tags: each allergen in capitals in square brackets, alphabetically,
  with nothing between: `[GLUTEN][NUTS]`; none is empty.
- M6 Date: `BB 31 Dec 2026`, or `no date`.
- M7 Mark: `*` for a frozen item, otherwise empty.

## Labels (`pkg.labels`)

Each takes an item. Trailing spaces are trimmed where tags end a label.

- B1 `card`: `<caption> <cups> cups <tags>`.
- B2 `shelf`: `<cups>c | <caption> <date>`.
- B3 `menu`: `<caption> (<cups> cups)<mark>`.
- B4 `jar`: `<cups> cups, <ounces> oz`.
- B5 `freezer`: `<mark><caption> <date> <tags>`.
- B6 `shopping_line`: `<name in lower case> - <ounces> oz <tags>`.
- B7 `gift_tag`: `<caption> serves <servings>, <date>`.
- B8 `recipe_line`: `<cups> cups (<ounces> oz) <name in lower case>`.

## Inventory (`pkg.inventory`)

- V1 The names holding an allergen, and the names free of a set of them,
  alphabetically.
- V2 Expiring: items dated within the coming days, soonest first, then by
  name; frozen items never expire.
- V3 Low: under 250 ml where the item has millilitres, otherwise under 100 g.
- V4 Shelf order: cupboard items before frozen ones, each by name in any case.

## Orders (`pkg.orders`)

- O1 A recipe needs its millilitres and grams per portion, times its
  portions; needs add over recipes.
- O2 The shortfall is need less stock, per ingredient, never negative; only
  ingredients short appear.
- O3 Packs are 500 ml or 1000 g, rounded up, whichever needs more; the order
  sheet is `<packs> x <name in lower case>` per ingredient, alphabetically.
- O4 Of several weeks' plans, the one needing fewest packs; the first on a tie.

## Export (`pkg.export`)

- E1 CSV with the header `name,shelf label,shopping,allergens` and a row per
  item in shelf order: its name, `shelf`, `shopping_line`, and its
  allergens joined by `;`, alphabetically.

## Where the sides differ

`pkg.measures`, and how `pkg.labels` uses it. Side a has a function per
part of a label (`cups`, `ounces`, `servings`, `caption`, `allergen_tags`,
`best_before_text`, `frozen_mark`), each label calling those it shows; side
b has one `prepare(item)` giving all seven at once, which every label calls.
