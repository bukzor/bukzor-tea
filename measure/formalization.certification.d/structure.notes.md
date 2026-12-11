# Blind structure count: notes

## Nonzero counts

- 01: y copies 4. The weight-band thresholds (1, 5, 20) are restated in `domestic`, `europe` and `world` (2). The band base prices, which are x's `rate * band` products precomputed, are restated per zone (2).
- 03: x copies 1. The signed value `credit - debit` is stated in `balance` and again in `combine`.
- 05: y copies 2. The field-strip rule `[field.strip() ...]` is written in `person`, `address` and `order`.
- 06: y copies 1. The colour order is written in `COLOURS` and again in the `zip` tuple of fields in `colour`, and the two must agree.
- 07: y copies 1. `total = sum(...)` is written in both `html_report` and `text_report`. x choices 2: `report(sales, html=True)` and `report(sales, html=False)`.
- 10: x copies 2. The boiling and freezing points are each written in both F and C (212/100, 32/0), which restates the conversion `to_celsius` already states. y copies 1. The label format `"{:.0f} <unit>"` is written in both `label_celsius` and `label_fahrenheit`.
- 11: x copies 2. `Customer` restates `Address.label`'s address lines and `Address.in_zone`.
- 15: x copies 1 and y copies 1, so the sides tie on different rules. In x, cent rounding `round(..., 2)` is written twice in `price_json`. In y, the money keys `"usd"`/`"tax"` are written in `MONEY` and again in `price_json`, and they must agree.
- 17: x choices 2: `to_mm(..., unit)` twice in `parse`. y choices 9: `area`/`perimeter`/`diagonal` called with `s.unit` (3), plus `to_mm(..., unit)` twice inside each of the three (6).
- 18: y choices 2: `store.read(raw=True)` in `audit` and in `leaked`.
- 19: y copies 6. The tuple layout (index 0 width, 1 height, 2 margin) is written out at three sites per index (2 each).
- 21: y copies 3. The check `id is None` is in `load`, `link` and `display_name` (2), and the conversion `int(id)` is in `load` and `link` (1).
- 22: x copies 2. The CSV quoting rule is written three times, for name, author and text.
- 23: x copies 6. Three rules are each written in three `notify_*` functions: truncating the summary to 60 characters, the footer format, and the subject format `[team] summary` (2 each).
- 24: y copies 5. The retry loop is in three `get_*` functions (2), and each of them writes its path format twice, in `client.get` and in `TimeoutError` (3).
- 25: x copies 2. The rate 0.2 is written at three sites.
- 27: x copies 1. Status code `1` = pending is written in `label` and in `can_cancel`.
- 28: x choices 1: `reduce(add, ...)` passes a function. y choices 3: `reduce(lambda ...)` passes a function, plus two `apply("add", ...)` mode keys.
- 32: y copies 2. The exactly-one-lit invariant is partly restated as guards in `stop`, `go` and `caution`.
- 34: y copies 3. The length-bounds check is in three functions (2), and the lowercase-alnum check is in `check_username` and `check_tag` (1). x choices 4: `word=True`, `strip=True`, `word=True`, `hyphens=True`.
- 35: x copies 2. The insufficient-funds check is in `pay_bill`, `withdraw` and `send_gift`.
- 36: y jobs 1. `setup` bundles reading the port (from `env`) and the greeting (from `user`), which share no data.
- 37: x copies 1. The flag prefix `-` is stated in `startswith("-")` and assumed again in `arg[1:]`. y copies 3. The prefix is written into `"-v"`, `"-f"` and `"-o"` and also in `startswith("-")`.
- 38: x copies 3. The domain check `assert player in (0, 1)` is in four functions.
- 41: x copies 1. Same as 06 y: the order in `COLOURS` versus the field tuple in `zip`.
- 42: y copies 2. The minute (`* 60`) and hour (`* 3600`) conversions are each written in both `retry_delay` and `session_lifetime`.

## Judgment calls

1. 01: I counted the y per-zone price tables as copies of the band-price rule, as well as the thresholds. The products match x's `rate * band` exactly, so I treated them as one requirement. A reader who takes each zone's table as an independent requirement would count 2, not 4.
2. 01, 12, 29: the selector parameters `zone`, `fmt` and `express` have no call site inside the package, so they count 0. I counted only call sites present in the code.
3. 02: `page` and `feed` leave `cache` at its default, so x choices are 0 even though the flag exists.
4. 07: by the rule's letter, the html/text branches of x `report` are one job, because both read the parameter `sales` and append to the same `lines`. I scored x jobs 0. A spirit reading (two output formats) would give 1.
5. 07: the `"\n".join(lines)` in both y reports was not counted as a copied rule. Only the total was counted.
6. 10: `Temperature(..., False)` in x passes a unit flag, but the constructor has only one behaviour, so it is not a choice: 0.
7. 10: the y label format repeated in two functions was counted (1). The separate unit strings "C"/"F" were not.
8. 15: I counted the money keys in y's `MONEY`, restated in `price_json`, as a copy. That treats them as data, not as names.
9. 17: in y, the calls to `to_mm` in `area`, `perimeter` and `diagonal` are uses of one statement, so 0 copies. The repeated step "convert before computing" was not counted as a copied order of steps.
10. 17: the `unit` arguments passed to `area`/`perimeter`/`diagonal` count as choices, because `unit` exists to select `to_mm`'s branch, even though those functions only pass it along.
11. 19: I counted positional indices as a restated layout rule, but in 33 I treated dict keys as names (0). If a field is inserted, every index must change, but a key does not.
12. 21: I counted the `id is None` checks as one rule copied, even though each site responds differently (raise, "", "nobody"). What counts as "no id" must change everywhere together.
13. 23: passing `BILLING`/`SUPPORT`/`SECURITY` to `notify` is plain data (name, address) that the function works on, not a selector: 0 choices.
14. 24: I counted each y path written twice per function (the request and the error message) as a copy.
15. 28: the `"add"` key in `register("add")` and `apply("add", ...)` was treated as a name, not as copies. Registration was not counted as a choice.
16. 32: I counted y's partial, mutually inconsistent guards as three statements of the exactly-one invariant (2).
17. 37: I counted the dash prefix as a rule. The two sides also differ in features (combined flags), and that difference is not counted.
18. 39: `quote` passing `"up"` is the same on both sides, so it cancels: 0/0.

## On the rule itself

- Bundled jobs almost never fires by the letter. Any two branches of one function usually read a common parameter, so "both read the same parameter" merges them. The `report(kind, ...)` example only works when the branches take *different* arguments. Only 36 scored. If the intent is to catch mode-switched functions such as 07 x and 34 x's `check`, the common-data test probably needs to exclude the parameter being worked on, or the accumulator.
- Choices count every call site that passes a selector, including internal pass-through calls (17 y). One design decision can therefore score many times.
- "Names are not counted" sits badly beside "a constant written out at k sites". String keys and literal enum values (20, 28, 33, 38) fall between the two, and I had to decide case by case.
- Copies requires guessing the requirement ("must every place change together?"). Pairs such as 01 and 21 turn on that guess, and the code alone does not settle it.

## Pairs 44 to 55, counted 2026-12-11 by another counter

### Nonzero counts

- 48: x jobs 1 -- `prepare` returns a tuple of two computations (Fahrenheit-to-Celsius, shouting) that share no data.
- 49: x copies 1 -- the clamp `if amount < 0: amount = 0` is stated in both `spendable` and `statement`. y choices 3 -- `balance(..., floor=True)` twice and `floor=False` once; `floor` has no default, so every call site selects.
- 50: x jobs 1 -- `prepare`, as in 48.
- 51: y jobs 1 -- `prepare`, as in 48.

### Judgment calls

1. 44 and 54, x: the clamp `v if v > 0 else 0` in refund, shortfall, days_late (and overdraft) counted 0, not 3 (or 1 in 54). Each floors a different quantity for a different requirement; a change to how refunds floor need not change lateness. Counting it as one rule would give 44 x 3, 54 x 1.
2. 49, x: the two clamps counted as one rule (1). `statement` prints the same floored balance that `spendable` returns, so the two must change together.
3. 53, y: `amount // 2` and `amount // 10` counted 0 copies. Rounding a deposit and rounding a tip are separate requirements. Counting floor-division as one rounding rule would give y 1.
4. 53, x: the divisor passed to `share(price, 2)` and `share(bill, 10)` counted as plain data, not a choice (0).
5. 45, 47, 55: in the inline `postage`, the rate branch and the fee branch counted as one job (0). They feed one sum, which reads both. Contrast judgment call 6.
6. 48, 50, 51: `prepare` counted as two jobs (1). Its tuple only places side by side two results that nothing combines, so no piece reads both.
7. 50, x: the dummy arguments `""` and `0.0` passed to `prepare` counted as plain data, not choices (0). They select nothing; they fill a slot whose result is thrown away.

### On the rule itself

- Copies: the test "if the requirement changed, must every place change together?" settles almost nothing for a generic helper (clamp at zero, floor-divide). The answer depends on domain intent the code does not state. So pairs 44, 53 and 54 turn on the counter's reading, not on the code.
- Jobs: "common data" does not say whether an expression that combines two results joins them into one job. A sum does join them (judgment call 5) and a tuple does not (6), but the rule leaves that line to the counter.
- 46 and 52 differ only in an annotation, which the rule excludes, so they count 0 on every count.
