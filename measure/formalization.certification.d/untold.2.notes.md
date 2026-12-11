# Blind count, second counter

Places identical on both sides are cancelled one-for-one: where a construct
appears once on one side and three times on the other, the extra two count
for the second side only.

## Places counted

- 01 y: 12 bare prices returned from `domestic`/`europe`/`world`; the weight
  thresholds `1`, `5`, `20` appear three times each, against once in x (x's
  three cancel), so 6 extra. x binds its prices to `rate`/`band` (judgment 1).
- 02 x: `fetched, body = self.cached[url]`, an unpack of a `tuple[float, str]`
  whose positions nothing names.
- 06 y: meaning, the positional alignment of `COLOURS` with
  `(light.red, light.yellow, light.green)` in the `zip`; choice, the colour
  picked by filtering that zip in place of a branch.
- 08 y: meaning, `for test, letter in RULES` unpacks unnamed tuple positions;
  choice, the grade picked by scanning a table in place of a branch.
- 09 y: choice, `0.1 * (total > 100)`, `0.05 * member`, `"s" * (count != 1)`;
  meaning, `0.1` and `0.05` bare in the expression (x binds them to `rate`).
- 10 x: `Temperature(..., False)` positional bool for the unit; `212` and the
  freezing `32` in `boils`/`freezes` (the `100`/`0` cancel against y).
- 15 y: the string keys `"usd"`, `"tax"` in `MONEY`, standing for fields.
- 19 y: `page[0]`, `page[1]`, `page[2]` indices: 2 in `area`, 2 in
  `content_width`, 2 in `content_height`, 3 in `scaled`.
- 22 x: the needs-quoting string `',"\n'` appears 3 times against y's once: 2.
- 23 x: `60` and `57` appear 3 times each against y's once each: 4.
- 25 x: bare `0.2` VAT rate, 3 places.
- 27 x: status codes `1`, `2`, `3` in the `match`, and `status == 1`: 4.
- 28 y: destination, `OPERATIONS[name](a, b)` in `apply`; meaning, the string
  `"add"` naming an operation at 2 call sites; type, the unannotated lambda
  parameters `a`, `b` in `total`.
- 29 y: meaning, `4.0`, `9.0`, `20.0` bare in the expression (x binds them to
  `base`); choice, `* (2 if express else 1)` multiplying by 1 in place of a branch.
- 31 x: `p[0]`, `p[1]` in `nearest`.
- 33 y: string keys standing for fields: 3 in the dict built by `hire`,
  `"salary"` in `payroll`, `"manager"` twice in `managers`, `'name'` and
  `'salary'` in `describe`: 8.
- 34 y: length bounds `3`, `20`, `1`, `50`, `1`, `20` bare in comparisons;
  x passes them as `shortest=`/`longest=` keywords.
- 36 y: the unpacks `port, _ = setup(...)` and `_, text = setup(...)`, and the
  dummy arguments `""` and `{}` passed only to fill `setup`'s slots.
- 38 x: meaning, the `0` and `1` in `player in (0, 1)` standing for colours,
  in 4 asserts: 8; choice, `1 - player`, `1 - 2 * player`, `7 * player`,
  `NAMES[player]`: 4.
- 39 y: `mode: str`, so the strings `"up"` (twice) and `"down"` stand for
  modes with nothing naming the set; x types them with a `Literal`.
- 41 x: as 06 y: meaning 1 (zip alignment), choice 1 (filtering for the case).
- 42 x: meaning, `text[-1]` for the unit field; choice, `UNITS[unit]` lookup in
  place of a branch. y: `60` and `3600` bare twice each (x binds them as
  values of `UNITS`): 4; `text[:-1]` 4 times against x's once: 3.
- 43 x: `cost` and `total` lack annotations on 2 parameters and a return
  each: 6.

## Judgment calls

1. A number assigned to a named variable or passed as a keyword argument
   (`rate = 2.5`, `base = 4.0`, `shortest=3`, a value in a named dict) is told;
   one bare in an expression, return or comparison is untold. Applied in
   01, 09, 29, 34, 42.
2. Tuples: counted the unpack site (the rule's wording) and indexing, not the
   site that builds the tuple. Applied in 02, 08, 36; 31's `tuple[X, Y]`
   returns not counted, since the classes name the positions.
3. The parallel `zip` of two 3-tuples (06 y, 41 x) counted as one
   index-for-field meaning.
4. Filtering a table or zip to find the case (06 y, 08 y, 41 x) and a dict
   lookup of a factor (42 x) counted as choice by indexing.
5. 29 y's `(2 if express else 1)` counted as choice: the conditional
   is a branch, but its use as a multiplier by 1 stands in for one.
6. 38 x: `0` and `1` are not exempt as "plainly themselves" here because they
   stand for players; each literal counted.
7. 28 y: lambda parameters with no enclosing annotation counted as types; 08 y
   and 29 y lambdas not counted, since the annotation on `RULES` / the
   `Callable` annotation types them.
8. 28 y: the registry dispatch counted once as destination (in `apply`), and
   the `"add"` literals separately as meaning.
9. 39 y: strings compared against an un-`Literal` `str` parameter counted as
   meaning; `Literal`-typed strings elsewhere (01, 12, 20, 38 y) not counted.
10. 22: `',"\n'` counted as a string that deserves a name (the characters
    that force quoting); `'"'` and `'""'` treated as plainly themselves.
11. Not counted: sign-as-debit/credit in 03 y; `red + yellow + green == 1` in
    20, 32, 41 (arithmetic in an assert, not choosing a case); `dict[str, Any]`
    in 33 y (annotated, though weakly); `round(..., 2)` in 15 (plainly cents);
    slice offsets in 37 x; `if i:` in 40 y; unit letters in 37 and 42.
12. Constants identical in form on both sides cancelled: format widths
    `10`/`8` in 07, `8 // 100` and `100` in 13, 16, 26, 30, `25.4` in 17.

## On the rule

- "Bare" is the crux and is undefined: a literal bound to a local variable or
  keyword is half-named. Judgment 1 decided 5 pairs; flipping it would move
  01, 09, 29, 34 and 42 substantially.
- Cancelling "identical" places needs a convention when the same constant is
  repeated a different number of times on each side; I cancelled one-for-one.
- The kinds miss some untold facts that the pairs plainly vary: an invariant
  encoded only in a docstring or comment (19 y's comment, 31 x's comment, 32
  y), a sign convention (03 y), and `Any`.
- `0`/`1` exemption fails when they encode an enum (38 x).

## Pairs 44 to 55, counted 2026-12-11 by another counter

### Pairs with a nonzero count

- 46: y `label(order)` -- parameter `order` unannotated (type:1).
- 50: x `forecast` -- `""` passed to `prepare` only to fill the `text` slot (meaning:1);
  `degrees, _ = prepare(...)` -- tuple position unpacked, nothing names the positions (meaning:1).
  x `alarm` -- `0.0` passed only to fill the `fahrenheit` slot (meaning:1);
  `_, loud = prepare(...)` -- unpacked position (meaning:1).
- 52: y `is_bulk(order)` -- parameter `order` unannotated (type:1).

### Judgment calls

1. 45, 47, 55: the thresholds and rates (500, 2000, 7, 4, 12, 1, 3, 9, 5) are bare
   numbers that deserve names, but the same literals sit on both sides; they cancel,
   even though one side holds them in named functions and the other in named locals.
   Not counted.
2. 48: x's `prepare` returns an unnamed `(float, str)` tuple, but nothing unpacks it,
   and both sides' `bulletin` return the same tuple type. Not counted.
3. 49: y's `floor=True`/`floor=False` is a flag choosing a case, but it is passed by
   keyword and chosen by a branch, so it is named. Not counted.
4. 50: `""` is on the not-counted list as a literal that is plainly itself; here it is
   a dummy argument, which the rule counts. Went with dummy: counted.
5. 50: in `degrees, _ = ...` the target name `degrees` is the reader's label, not the
   callee's; the tuple's positions are named nowhere. Counted, once per unpacking.
6. 51: y's `prepare` returns an unnamed tuple with no unpacking in the package; the
   types (float vs str) distinguish the positions. Not counted.
7. 53: x's `share(price, 2)` / `share(bill, 10)` vs y's `amount // 2` inside `half` /
   `tenth`. Both sides hold bare 2 and 10; in x the parameter `parts` names their role,
   in y the function name does. Treated as plainly themselves (a count of parts).
   Not counted on either side.

### On the rule

- "Identical on both sides cancels" is unclear when the same literal moves between
  places (local variable vs function body, as in 45/47/53/55). I cancelled by literal
  multiset, not by place.
- `""` and `0` are both exempt as plain literals and countable as dummies; the rule
  should say the dummy reading wins.
- A tuple return is not counted unless unpacked, so a package that only defines the
  tuple-returning function (51) scores nothing for it; the cost lands only on callers.
