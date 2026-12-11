# Untold count: notes

> [!DRAFT] agent-authored 2026-12-10, blind counter, vetoable.

Places are counted only where the sides differ; a place matched on the other
side cancels (see judgment call 2).

## Places counted

- 01
  - y: 12 bare prices returned from the three zone functions (each a zone
    rate times a band price, neither named); 6 extra weight-threshold places
    (1, 5, 20 written three times against x's once)
- 02
  - x: `fetched, body = self.cached[url]`, an unpacked plain tuple
- 06
  - y: `zip(COLOURS, (light.red, light.yellow, light.green))`, colour names
    paired with fields by position
- 08
  - y: `for test, letter in RULES`, unpacked tuple (meaning); the grade chosen
    by scanning a rule table with `next` in place of a branch (choice)
- 09
  - y: `0.1 * (total > 100)`, `0.05 * member`, `"s" * (count != 1)`, three
    cases chosen by arithmetic
- 10
  - x: positional `False` in `Temperature(..., False)`; 212 and 32 as the
    Fahrenheit boiling and freezing points (100 matches y's and cancels)
- 12
  - y: `globals()[f"to_{fmt}"]`, a call target built at run time
- 15
  - x: one extra `round(..., 2)` (cents as a digit count)
  - y: `MONEY = {"usd", "tax"}`, two strings standing for Price fields,
    tested against JSON keys
- 19
  - y: `page[0]`, `page[1]`, `page[2]` as width/height/margin, 9 places
- 22
  - x: two extra places of `',"\n'` (the characters that force quoting)
- 23
  - x: two extra copies each of 60 and 57 (summary length limit and its
    truncation point)
- 25
  - x: `0.2` three times, the VAT rate
- 27
  - x: status codes 1, 2, 3 in `match`, and `status == 1`
- 28
  - y: lambda params `a`, `b` unannotated (type 2); `"add"` twice as a
    string standing for an operation (meaning 2); `OPERATIONS[name](a, b)`,
    a call target chosen at run time (destination 1)
- 29
  - y: 4.0, 9.0, 20.0 inline (x binds them to `base`)
- 31
  - x: `p[0]`, `p[1]` indexing an (X, Y) tuple as fields
- 33
  - y: five string-key lookups: `["salary"]` in `payroll`, `["manager"]`
    twice in `managers`, `['name']` and `['salary']` in `describe`
- 34
  - y: length bounds 3, 20, 50, 20 inline (x passes them as `shortest=`,
    `longest=`)
- 36
  - y: dummy `""` and `{}` passed to `setup` to fill slots (2); `port, _`
    and `_, text` unpacking an unnamed tuple (2)
- 38
  - x: `(0, 1)` standing for the players in four asserts (meaning 4);
    `1 - player`, `1 - 2 * player`, `7 * player`, `NAMES[player]`, cases
    chosen by arithmetic or indexing (choice 4)
- 39
  - y: `"up"` twice and `"down"` once as mode strings with no Literal type
    naming the set
- 41
  - x: the same `zip(COLOURS, ...)` positional pairing as 06 y
- 42
  - x: `UNITS[unit]`, a case chosen by table lookup (choice)
  - y: 60 twice and 3600 twice, seconds per minute and hour
- 43
  - x: `cost` and `total` have no annotations, 2 params and 1 return each

## Judgment calls

1. A literal bound directly to a name counts as told: local variables
   (01 x `rate`/`band`, 29 x `base`), module constants (25 y, 27 y enum,
   24), keyword arguments or defaults (34 x, 02 x `ttl`, 24 x). Went: not
   counted.
2. Cancellation is per place: matched occurrences cancel, surplus repetitions
   of the same literal count (01 thresholds, 10, 15, 22, 23).
3. Unpacking a plain tuple or list into names counts once per site (02 x,
   08 y, 36 y; 05's three sites per side cancel). Unpacking a tuple written
   on the same line (17, 42 x slicing) and `(only,) = lit` (06 y, 41 x) not
   counted.
4. Lambda params not counted when the binding carries a `Callable`
   annotation (08 y, 29 y); counted when it does not (28 y).
5. The `zip(COLOURS, fields)` positional pairing counted as one meaning
   place (06 y, 41 x).
6. `next(...)` over a rule table counted as a choice (08 y).
7. `UNITS[unit]` counted as a choice; its 60 and 3600 told by their keys
   (42 x). y's inline 60 and 3600 counted.
8. `red + yellow + green == 1` invariant asserts not counted (20 x, 32 x,
   41 y): arithmetic, but checking, not choosing.
9. 38 x: each `(0, 1)` in an assert counted as one place, not two; 0 and 1
   standing for players are not "plainly themselves". The `7` in
   `7 * player` cancels against y's `7`.
10. `round(x, 2)` counted (cents as a digit count), 15.
11. 15 y `MONEY` strings counted as field-standing strings even though
    bound to a named constant, since what they stand for is fields.
12. 28 y: both the `"add"` strings and the `OPERATIONS[name]` lookup counted.
13. 33 y: key lookups counted; the keys in `hire`'s dict literal (where the
    fields are defined) not; `dict[str, Any]` not counted as a type miss.
14. 39 y: mode strings counted for want of a Literal; `mode: str` not
    counted as a type miss, since it has an annotation.
15. Strings typed by a `Literal` alias ("red", "csv", "white") not counted.
16. 01 y: all 12 prices counted, domestic ones included.
17. 22: `'"'` and `'""'` taken as plainly themselves; `',"\n'` counted.
18. 34 y: `1 <= len(...)` exempt as a plain 1.
19. 10 x: the positional `False` counted as meaning (a bare value whose
    field is untold at the call).

## On the rule itself

- "Has a name" is the crux and it is vague. A local `rate = 2.5` names a
  role but not which rate. Whether such a binding tells the fact moved 01
  and 29 more than anything else.
- "Identical on both sides cancels" does not say whether it works per place
  or per literal. Repeating a literal is the main way the sides differ here.
- Python lambdas cannot be annotated, so a "type" miss there falls on the
  writer's choice of lambda, not on a missing annotation.
- Some differences the rule cannot see: 01 y's prices hide a rate times band
  factoring; 23 x's 57 is derived from 60; 11 x, 14 x, 35 x, and 24 y
  duplicate logic; 18 y and 34 x add flag parameters; 21 y widens types;
  26 x has meaningless names; 32 y states its invariant only in a docstring.
  All count zero.
- `Any` and over-wide annotations (`str` for a two-value mode) are
  annotations, so "no annotation" lets them through.

## Pairs 44 to 55, counted 2026-12-11 by another counter

### Pairs with a nonzero count

- 46: y `label(order)` -- parameter `order` unannotated (type:1).
- 50: x `forecast`: `degrees, _ = prepare(...)` -- unnamed tuple position (meaning:1); `""` passed only to fill the `text` slot (dummy, meaning:1). x `alarm`: `_, loud = prepare(...)` -- unnamed tuple position (meaning:1); `0.0` passed only to fill the `fahrenheit` slot (dummy, meaning:1).
- 52: y `is_bulk(order)` -- parameter `order` unannotated (type:1).
- 53: x `deposit`: `share(price, 2)` -- bare `2` stands for the deposit fraction (meaning:1); x `tip`: `share(bill, 10)` -- bare `10` stands for the tip fraction (meaning:1).

### Judgment calls

1. 45, 47, 55: the bare thresholds and amounts (500, 7, 4, 1, 9, 3, 5, 2000, 12) appear with equal multiplicity on both sides, only moved between local variables and functions; treated as identical, cancelled. If counted, they would add the same amount to both sides.
2. 48, 51: a function returning an unnamed `tuple[float, str]` was not counted, since nothing unpacks it (the rule names only unpacked positions).
3. 49: y's `floor: bool` flag is passed by keyword (`floor=True`) and selects a real `if` branch; not counted as a meaning or a choice.
4. 50: `""` counted as a dummy argument despite being an empty-string literal; the dummy clause takes precedence over "plainly itself".
5. 50: each unpacking counted once per used position (two, one per statement); the discarded `_` positions not counted separately.
6. 53: x's `2` and `10` counted as rates deserving a name; y's `// 2` in `half` and `// 10` in `tenth` counted as numbers in a formula that names itself.

### On the rule itself

- "Identical on both sides cancels" is unclear when the same literal moves from one context to another (pairs 45, 47, 55, 53); I cancelled by multiplicity of the literal, except in 53 where the naming context differs.
- Tuple-returning functions whose positions go unnamed are only counted at an unpack site; a caller that passes the tuple through (48) or a package with no caller (51) gets zero, which may undercount.
