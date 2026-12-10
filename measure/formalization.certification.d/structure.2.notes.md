# Blind structure count, second counter

Counts are in `counts.tsv`. Only places where the sides differ were counted.

## Nonzero counts

- 01: y copies 4. The weight-band thresholds (1, 5, 20) are written in `domestic`, `europe` and `world` (2), and so is the band price ladder (3/6/12/30), with each zone's rate folded into it (2).
- 03: x copies 1. The signed net (credit minus debit) is written in both `balance` and `combine`.
- 05: y copies 2. The field-strip comprehension is in `person`, `address` and `order`.
- 06: y copies 1. `COLOURS` lists the colour names again, after the `Colour` literal.
- 07: x choices 2: `report(..., html=True)` and `report(..., html=False)`. y copies 1: `total = sum(...)` is in both `html_report` and `text_report`.
- 10: x copies 2. The boiling point and the freezing point are each written in both units (212/100 and 32/0), where `to_celsius` could serve. y copies 1: the label format `f"{degrees:.0f} U"` is in both label functions.
- 11: x copies 2. `Customer.label` and `Customer.in_zone` repeat `Address`'s label format and its zone check.
- 15: x copies 1: `round(..., 2)` for usd and for tax. y copies 1: `MONEY` names the keys `usd` and `tax` again, which `price_json` also writes.
- 17: y copies 2. The step "convert to mm before measuring" is in `area`, `perimeter` and `diagonal`. Choices: x 2, the two `to_mm(..., unit)` calls in `parse`. y 9, the three calls in `describe` that pass `s.unit` and the six `to_mm(..., unit)` calls inside geometry.
- 18: y choices 2, the two `read(raw=True)` calls in `audit` and `leaked`.
- 19: y copies 6. The tuple positions are bare constants: `[0]`, `[1]` and `[2]` are each written at three sites.
- 21: y copies 3. The `id is None` test is in `load`, `link` and `display_name` (2), and the `int(id)` conversion is in `load` and `link` (1).
- 22: x copies 2. The CSV quoting rule is written three times (contact name, note author, note text).
- 23: x copies 9. Three notify functions each repeat the 60/57 truncation (2), the footer format (2) and the `[team]` subject format (2). Each also writes its team name in both the subject and the body (1 per team, so 3).
- 24: y copies 5. The retry loop is in three functions (2), and each function writes its path twice, once for the call and once for the raise (3).
- 25: x copies 2. The rate 0.2 is written at three sites.
- 27: x copies 1. "Status 1 is pending" is written in both `label` and `can_cancel`.
- 28: y copies 2: the key `"add"` is written at `register` and at the two `apply` sites. Choices: x 1, `reduce(add, ...)`. y 3, `reduce(lambda ...)` and the two `apply("add", ...)` calls.
- 32: y copies 2. The exactly-one-lit invariant is restated in part in `stop`, `go` and `caution`, where x asserts it once.
- 33: y copies 5. Dict keys are string constants: `"salary"` is written 3 times (2), `"manager"` 3 times (2), and `"name"` twice (1).
- 34: x choices 3, the three call sites of `check` that pass `word`, `strip` or `hyphens`. y copies 3: the lowercase-alphanumeric check is in username and tag (1), and the length-bounds check is in all three (2).
- 35: x copies 2. The insufficient-funds check is in three callers.
- 36: y jobs 1. `setup` bundles reading the port and making the greeting, which share no data.
- 38: x copies 3. `assert player in (0, 1)` is in four functions.
- 41: x copies 1. `COLOURS` repeats the `Colour` literal, as in 06y.
- 42: y copies 2. The minute (60) and hour (3600) parsing is in both `retry_delay` and `session_lifetime`.

## Judgment calls

1. 01y: I counted the band price ladder as its own rule, apart from the thresholds. If the 1 kg price changes, all three zone functions must change, because the zone rate is folded into each ladder.
2. 03x: `combine`'s net and `balance`'s signed sum count as one rule, the debit sign convention.
3. 06y/41x: the `COLOURS` tuple counts as a copy of the `Colour` literal. The zip tuple `(light.red, light.yellow, light.green)` does not count: it is the one place that maps fields to colours. A `__post_init__` assert that names all the fields (20x, 32x, 41y) is the single statement of the invariant, so 0.
4. 07x: `report`'s html and text branches share `sales`, `lines` and `total`, so it is one job (0), not two.
5. 07y: the `"\n".join` in both reports is not counted as a shared rule, because the two formats could diverge.
6. 10x: the `fahrenheit` field passed to the `Temperature(...)` constructor is not counted as a choice: it is a field stored in a record. 17y's `Sheet(..., unit)` is treated the same way.
7. 10y: the duplicated label format counts as a copy.
8. 15y: `MONEY` restating keys that `price_json` writes counts as 1. The `key` argument in `rounded`'s recursion counts as data, not a choice.
9. 17y: the per-function conversion step counts as a duplicated order of steps (2), even though each site calls `to_mm`.
10. 17: `unit` counts as a selecting argument at every call that passes it, including the internal `to_mm` calls (x 2, y 9).
11. 18y: `read(raw)` is one job, because both branches read `lines`.
12. 19y and 33y: positional indices and dict-key strings count as constants written out at several sites, not as names.
13. 21y: the three `None` checks count as one rule (how "no user" is represented), although each site responds to it differently.
14. 23: team email addresses are not counted as copies of team names, because they could change independently. The `@example.com` domain appears three times on both sides, so it cancels.
15. 23y: passing a `Team` record counts as data, not a choice.
16. 24y: the path written twice in each function counts as a copy.
17. 28: `reduce(f, ...)` counts as a choice on both sides, and the `register("add")` decorator does not count (it defines, it does not pick). The `"add"` key repeated in y counts as copies.
18. 34y: the length-bounds check with different bounds in three functions counts as one check stated three times.
19. 38y: the literal `"white"` at several sites is not counted, since it is the type's own value, like x's 0/1.
20. 39: `quote`'s `round_price(amount, "up")` is identical on both sides, so it cancels (0/0).
21. 42y: the duplicated m/h branch counts as two rules (60 and 3600), not one block.

## On the rule itself

- The copies count has no clear line between "a value written at several sites" and "a name used at several sites" when the value is a literal type member, a dict key or a tuple index (19, 33, 38). The rule says names are not counted, but these are constants in effect.
- For choices, it is unclear whether a selecting value stored in a record field (10x, 17y) is a choice at construction or no choice at all. As it stands, the rule lets a flag escape the count by riding inside data.
- For jobs, the test "they work on common data" is satisfied by almost any branch of a function that builds one output (07x), so a mode-split function rarely counts. The example of different arguments per branch is the only case that clearly counts.
- Parametrised repetition (34y bounds, 01y ladders) does not fit "one statement could serve them all" cleanly, because the parameters differ while the form of the check is the same.
