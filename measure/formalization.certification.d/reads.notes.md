# Reads of the 65 judged pairs, counted blind by the frozen rule
By `reads.rule.md` as frozen at 7a56298, by two counters, on copies renumbered and their sides renamed x and y (`key.tsv` below), each with its `premise.md`. `reads.tsv` and `reads.2.tsv` hold their counts rejoined to the pairs' names; the trial before the freeze is `reads.trial.tsv`.

## Counter 1

# Reads per reader, counter 1

Whole counts throughout (no reader left out). Conventions used everywhere
are listed under "judgment calls" (C1..), and cited by number in the pairs.
Notation: `enter P 1+k` = the part opened (1) and its k pieces; `name N`
= a package name read (1); `follow P 1+k` = opening a followed part;
`fact` = a fact traced (1 each); `copy` = another place a rule read is
written again (1 each).

### Pairs

### 01 (whole codebase) -- 49 / 49
Identical apart from order.
Jobs: summary, tax, discount, line_total (`total` and `subtotal` hold only
glue, C8). All enter `summary` (only root). summary 6; tax 14 (follows
total, tax; fact 8); discount 13; line_total 16. Same on both sides.

### 02 (whole) -- 18 / 26
Jobs: split, person, address, order (strip is work on the fields, part of
whichever job holds it).
- person (likewise address, order): x enter person 1+1, names split,
  Person = 4. y the same plus copy 2 (the strip comprehension written in
  two other places) = 6.
- split: enters person (one other job); x 4 + follow split 1+1 = 6; y 4 +
  copy 2 + follow split 1+1 = 8.

### 03 (library) -- 12 / 7
Jobs: rate, fee. x: each enters postage 1+5 arms (2+3, C1) = 6 each. y:
rate enters rate 1+2 = 3; fee enters fee 1+3 = 4.

### 04 (whole) -- 8 / 11
One job (parse, all work on `options`). x: enter parse 1 + 5 cases + 1
outside work, name Options = 8. y: 1 + `if` 2 arms + 4 cases + `or` 2
arms (C2) + 1 outside work, name Options = 11.

### 05 (whole) -- 31 / 16
Jobs: zone, weight band (domestic/europe/world differ only in constants:
one job).
- zone: x enter shipping 1+3 (C1), names domestic, europe, world 3, not
  followed = 7. y enter shipping 1+7 arms = 8.
- weight: x 7 + follows all three (its job runs in each) 3x(1+4) + copy 2
  (the thresholds written twice more) = 24. y 8.

### 06 (library) -- 2 / 3
Job: label. x enter label 1+1 = 2. y the same plus fact: unannotated
`order` = 3.

### 07 (whole) -- 49 / 49
Same code as 01 with every name changed; all names still say what they
give, so no follow changes. As 01.

### 08 (library) -- 6 / 10
Jobs: unit, counted. x: each enters its own part 1+2 = 3. y: each enters
price 1+4 = 5.

### 09 (whole) -- 37 / 24
Jobs (finest partition across the sides, C9): norm, dx, dy (x's distance
is two jobs joined by `hypot` glue), mx, my (likewise midpoint), scale,
nearest.
- norm: 2 / 2.
- dx, dy: enter nearest (distance is called, not a root). x: 1+1, name
  distance, facts `p[0]`, `p[1]`, follow distance 1+2 = 8 each. y: 1+1,
  name distance, follow distance 1+1 = 5 each.
- mx, my: enter midpoint. x 1+2, names X, Y = 5 each. y 1+1, name Point
  = 3 each.
- scale: x 1+1, names X, Y = 4. y 1+1, Point = 3.
- nearest: x 1+1, name distance, facts p[0], p[1] = 5. y 1+1, name = 3.

### 10 (whole) -- 8 / 13
Jobs: label, can_cancel.
- label: x 1+3 cases, name Status = 5. y 1+4 cases, facts 1, 2, 3
  (numbers standing for cases), copy 1 (1 = pending, again in can_cancel)
  = 9.
- can_cancel: x 1+1, Status = 3. y 1+1, fact 1, copy 1 = 4.

### 11 (whole) -- 7 / 11
Job: cost (total holds only glue, C8). Enter total 1+1, name cost, follow
cost 1+3 (2 arms of the conditional expression, 1 outside) = 7. y adds 4
facts: unannotated parcel, rate (cost) and parcels, rate (total) = 11.

### 12 (library) -- 2 / 2
One job: dividing (`half` and `tenth` differ only in a constant; deposit
and tip only pass on to a call, C8). Ties for entry broken to the part
with least to read (C10): x enters share 1+1; y enters half 1+1. (Had
deposit been entered: x 6 with the bare `2` as a fact; y 5.)

### 13 (whole) -- 12 / 12
The rule's own example. Jobs: celsius, shout. x: enter a formatter 1+1,
names celsius, shout, follow own 1+1 = 6 each. y: enter a formatter 1+1,
name prepare, follow 1+2 = 6 each (unpacking into names is not a tuple
position fact, C5).

### 14 (whole) -- 13 / 20
Jobs (finest partition, C9): parse-s (`30s`), parse-m/h. Key lookups
passed straight to a call are glue (C8); each config key read is a string
key fact.
- parse-s: x enters timeout (no other job) 1+1, name seconds, fact
  "timeout", follow seconds 1+1 = 6. y every root does both jobs; enters
  timeout 1+1, fact, name seconds, follow seconds 1+1, name UNITS, its 3
  entries (C11) = 10.
- parse-m/h: x enters retry_delay (tie with session_lifetime) 1+3, name
  seconds, fact "retry_delay", copy 1 (the m/h rule again in
  session_lifetime) = 7. y as parse-s = 10.

### 15 (whole) -- 9 / 6
Job: rounding (quote only passes on). Enter quote 1+1, name round_price,
follow round_price. x: `mode: str`, so facts "up" and "down", and 1+3
(C1) = 9. y: `mode` is a Literal, which tells the strings (C17), 1+2 = 6.

### 16 (whole) -- 22 / 34
Jobs: load, link, display_name (mention is glue; `__init__` identical,
left as no job). All enter mention 1+1, names display_name, link.
- load: x follow display_name 1+1, name load, follow load 1+1 = 9. y
  follow display_name 1+2, name load, follow load 1+2, copy 2 (the None
  check in two other places), copy 1 (`int(id)` again in link) = 14.
- link: x follow link 1+1 = 6. y follow link 1+2, copy 2, copy 1 = 10.
- display_name: x follow 1+1, name load = 7. y follow 1+2, name load,
  copy 2 = 10.

### 17 (library) -- 4 / 6
Jobs: celsius, shout (forecast's and alarm's fixed text is work on the one
value, so part of those jobs). x: celsius reader ties celsius/forecast,
enters celsius 1+1 = 2; shout enters shout 2. y: every public part does
both jobs (prepare runs both whenever called); each reader enters prepare
1+2 = 3.

### 18 (whole) -- 14 / 10
Jobs: sign, parity. x: enter describe 1+1 (glue), names sign, parity,
follow own 1+2 = 7 each. y: enter describe 1+4 = 5 each.

### 19 (whole) -- 10 / 14
Jobs (finest partition, C9): base price, night adjustment (x's toll is one
job by the structure rule, since the hour test works on `price`; y splits
it). x: each enters toll 1+4 = 5. y: each enters toll 1+1 (glue), names
adjusted, base, follows own 1+2 = 7.

### 20 (whole) -- 31 / 26
Jobs (finest partition): append, copy lines, redact, join (export), audit
filter, leak search. Comprehension filters are tests of 2 arms (C2).
- append: 2 / 2.
- copy: x enters leaked (tie with audit, C10) 1+1, names SECRET, read,
  follow read 1+2 = 7 (audit would be 8). y: audit 1+2, name read,
  follow read 1+1 = 6; leaked the same, 6.
- redact: x enters export 1+1, name read, follows it (its job runs there)
  1+2, name SECRET = 7. y enters export 1+2 (redact and join), names
  SECRET, read = 5.
- join: x enters export, follows read since `read()` gives redacted lines
  and its name does not say so (C13) = 7. y 5.
- audit filter: x enter audit 1+2, name read = 4; y 4.
- leak search: x enter leaked 1+1, SECRET, read = 4; y 4.

### 21 (whole) -- 14 / 10
Jobs: port, greeting. x: serve and welcome both run setup, so both do both
jobs; tie (C10), either costs 7: e.g. serve 1+1 (fixed text on port),
name setup, follow setup 1+2, fact "PORT". y: port enters serve 1+1, name
read_port, follow 1+1, fact "PORT" = 5; greeting enters welcome 1+1
(glue), name greeting, follow 1+1 = 5.

### 22 (whole) -- 3 / 3
The rule's own example. Job: tax. x 1+1 + fact 0.2. y 1+1 + name VAT_RATE.

### 23 (library) -- 12 / 10
Jobs: refund, shortfall (the clamp is work on the one value, part of each;
C18). x: enter refund 1+1, name at_least_zero, follow it (job runs
there) 1+2 = 6; shortfall 6. y: enter refund 1+3 (subtraction, 2 arms),
copy 1 (the clamp in shortfall) = 5; shortfall 5.

### 24 (library) -- 24 / 28
As 23 with four users of the clamp. x: 6 each. y: 1+3 + copy 3 = 7 each.

### 25 (whole) -- 27 / 70
Jobs: describe, stop, go, caution (x's read different fields: three jobs,
C16; y's differ only in a constant, but the finest partition keeps x's
three), one-lit invariant (x's `__post_init__`; y's `(only,) = lit`).
Roots: stop, describe, and x's `__post_init__`.
- describe: 1+3 arms, names go, caution = 6 / 6.
- stop: x 1+1 = 2. y enter stop 1+1, name colour, follow colour 1+4
  (filter 2 arms, zip work, `(only,) = lit`), name COLOURS and its 3
  entries (C11), fact: COLOURS' order must match the tuple of fields
  = 13. ("red" is a Literal Colour: told, C17.)
- go, caution: enter describe 6, follow own 1+1: x 8 each; y also name
  colour, follow colour, COLOURS, fact, as stop = 19 each.
- invariant: x `__post_init__` 1 + assert 2 arms (C2) = 3. y enters stop
  (fewest other jobs), as stop = 13.

### 26 (whole) -- 23 / 14
Jobs: balance, reverse, combine, describe, invariant (x only; 0 on y).
- balance: x 1 + 2+2 arms + outside 1 = 6. y 1 + filter 2 + sum 1 = 4.
- reverse: 1+1, name Entry = 3 / 3.
- combine: x 1+2 arms+1, Entry = 5. y 1+1, Entry = 3.
- describe: 1+3 = 4 / 4.
- invariant: x `__post_init__` 1 + two asserts 2+2 = 5. y 0.

### 27 (library) -- 8 / 14
Jobs: rate, fee. x: own part 1+3 each = 8. y: each enters postage 1+6 = 7.

### 28 (library) -- 6 / 4
Jobs: celsius, shout. x: both public parts do both; enter prepare 1+2 = 3
each. y: own part 1+1 = 2 each.

### 29 (whole) -- 14 / 10
Jobs: rate, billed. x: enter cost 1+1, names rate, billed, follow own 1+2
= 7 each. y: enter cost 1+4 = 5 each.

### 30 (whole) -- 63 / 30
Jobs (finest partition): username, display name, tag check (x's `check`
is one job by the structure rule, every test on `value`). All enter
profile 1+1 (glue), names Profile and the three checks 4.
- each in x: follow own check_* 1+1, name check, follow check 1+11 (strip
  2, bounds 2, word/printable chain 3, hyphens conditional 2, word test 2)
  = 21.
- y: username follow 1+2, copy 1 (isalnum-and-islower again in check_tag)
  = 10; display follow 1+3 = 10; tag follow 1+2, copy 1 = 10.

### 31 (whole) -- 49 / 84
Same code as 01; y names every part and class by a letter. x as 01. y:
every name is a letter, so every reader follows every name and reads the
whole tree: n 1+4, names m, g, h, k, f (5), follow m, g, h, k, f
(1+1 each, 10), fact 8 = 21 for each of the four readers. (Field names
are letters too; field access is not counted, C3.)

### 32 (whole) -- 14 / 8
Jobs: get (the fetch), page URL (fixed text on `path`), cache (x only).
page and feed call `fetch` with `cache` left False, so no root does the
cache job: its reader reads nothing on either side. `__init__` not a job
(C14).
- get: enter feed 1+1 (glue), name fetch, follow fetch: x 1+7 (two
  cache tests 2+2, `if cache` 2, the get 1) = 11; y 1+1 = 5.
- page URL: enter page 1+1, name fetch = 3 / 3.

### 33 (whole) -- 6 / 10
Jobs: total, largest, joined. x: 1+1 each. y: total 1+1 = 2; largest 1+2
arms+1 = 4; joined 1+2 arms+1 = 4.

### 34 (whole) -- 18 / 14
Jobs: quote (one job on whatever field), join (row), order's `str`
conversion. Roots: the three *_row.
- quote: x enters contact_row (tie with note_row) 1+1, name row, follow
  row 1+1, name quoted, follow quoted 1+2 = 9. y enters contact_row 1+2
  arms, name row, copy 2 (the quoting twice more in note_row) = 6.
- join: x enters contact_row, follows row, reads quoted = 6. y enters
  order_row (all roots have one other job; least to read, C10) 1+1, name
  row, follow row 1+1 = 5.
- str conversion: order_row 1+1, name row = 3 / 3.

### 35 (whole) -- 35 / 22
Jobs: price record (its cent rounding is work on its values, so part of
it wherever it runs), place record, dumps. All enter shop_json 1+1
(glue), names encode, price_json, place_json.
- price: x follow price_json 1+1, follow encode (rounding runs there)
  1+1, name rounded, follow rounded 1+4 arms, name MONEY and its 2
  entries (C11), facts "usd", "tax" (keys that must match price_json's)
  = 20. y follow price_json 1+1, copy 1 (`round(.., 2)` twice) = 8.
- place: follow place_json 1+1 = 7 / 7.
- dumps: x follow encode 1+1, name rounded = 8. y follow encode 1+1 = 7.

### 36 (whole) -- 18 / 39
Jobs (finest partition): subtotal, add, dispatch by name (y's `apply`;
none on x), registration (y's `register`/`put`; runs at import, from no
root, so its reader reads nothing on either side). Only root:
with_shipping.
- subtotal: x enter with_shipping 1+1, names add, total, follow total 1+1,
  name subtotal, follow it 1+1 = 9. y the same with apply for add, plus
  fact "add" = 10.
- add: x with_shipping 2, names 2, follow add 1+1, follow total 1+1, name
  subtotal = 9. y with_shipping 2, names 2, fact "add", follow apply 1+1,
  name OPERATIONS, then to find what "add" names: name register, register
  1+1, put 1+1, `_add` 1+1, then total 1+1, name subtotal = 18.
- dispatch: x 0. y with_shipping 2, names 2, fact, apply 1+1, OPERATIONS,
  follow total 1+1, name subtotal = 11.

### 37 (whole) -- 6 / 11
Jobs: discount, items. x: discount 1+1 (no written test), facts 0.1,
0.05 = 4; items 1+1 = 2. y: discount 1+2+2 arms+1, facts 0.1, 0.05 = 8;
items 1+2 = 3.

### 38 (whole) -- 15 / 10
Jobs: to_celsius, boils, freezes, label (y's two labels differ only in
fixed text: one job).
- to_celsius: x 1+2, name Temperature, fact: the positional `False` = 5.
  y 1+1, name Celsius = 3.
- boils, freezes: x 1+2 = 3 each. y 1+1 = 2 each.
- label: x 1+2+1 = 4. y enters label_celsius (tie) 1+1, copy 1 (the
  format again in label_fahrenheit) = 3.

### 39 (whole) -- 31 / 31
Jobs (finest partition): tier, base price, express factor (y's price is
two jobs and glue, the fare example; x's one). Only root: price. Both:
price 1+5 (3+2 arms), name tier, facts "small", "medium" (strings that
must match tier's) = 9 for base and for express; the tier reader also
follows tier 1+3 = 13.

### 40 (whole) -- 10 / 14
Jobs: tier, joining. x: enter dues 1+4 = 5 each. y: dues 1+1, names 2,
follow own 1+2 = 7 each.

### 41 (whole) -- 11 / 33
Jobs: other, pawn_direction, home_rank, name.
- x: 1+2 arms each (Literal type tells the strings) = 3, 3, 3; name 1+1 =
  2.
- y: each 1 + assert 2 arms + 1, fact: 0/1 stands for a player, copy 3
  (the assert in three other parts) = 8, 8, 8; name also name NAMES = 9.

### 42 (library) -- 2 / 3
As 06. Job: is_bulk. x 1+1; y 1+1 + fact: unannotated `order`.

### 43 (whole) -- 14 / 16
As 19 with three-way tests. Jobs (finest partition): base, adjustment.
x: each enters toll 1+6 (3 + 3, the `if/elif` with no `else` has 3
arms, C1) = 7. y: toll 1+1, names 2, follow own 1+3 = 8 each.

### 44 (whole) -- 10 / 16
Jobs: hire, payroll, managers, describe. x: hire 1+1, name Employee = 3;
payroll 2; managers 1+2 = 3; describe 2. y: each key read is a string
key fact (not also a copy, C15): hire 2 + 3 = 5; payroll 2 + 1 = 3;
managers 3 + 1 = 4; describe 2 + 2 = 4.

### 45 (whole) -- 14 / 14
Jobs: usage, connection (y's with_connection tests zone and adds to
`amount`, one job; x's addition is glue). Both sides: enter charge 1+1,
names 2, follow own 1+2 = 7 each.

### 46 (whole) -- 20 / 10
Jobs: path (fixed text on `id`; the three get_* differ only in it: one
job), retry. Client.get in x only passes on (glue, no job).
- path: x enters get_user (tie) 1+4 (path work, try/except 2 arms, the
  loop-and-raise 1), names get, ATTEMPTS, copy 2 (the retry loop in two
  other parts), copy 1 (the path written again in the raise) = 10. y
  get_user 1+1, name get = 3.
- retry: x the same reading = 10. y get_user 3, follow get 1+3 = 7.

### 47 (library) -- 4 / 6
Jobs: celsius, shout. x: own part 1+1 each. y: each enters prepare 1+2.

### 48 (whole) -- 9 / 15
Jobs: gross, vat, net_of. x: 1+1, name VAT_RATE = 3 each. y: 1+1, fact
0.2, copy 2 (the rate in two other parts) = 5 each.

### 49 (whole) -- 21 / 29
Jobs: area, content_width, content_height, fits (both comparisons read
`page`: one job), scaled. Roots: area, fits, scaled.
- area: x 1+1 = 2; y + facts [0], [1] = 4.
- content_width: enters fits 1+1, names 2, follow 1+1: x 6; y + facts
  [0], [2] = 8. content_height likewise 6 / 8.
- fits: 1+1, names 2 = 4 / 4.
- scaled: x 1+1, name Page = 3; y 1+1, facts [0], [1], [2] = 5.

### 50 (whole) -- 27 / 24
Jobs: describe, stop, go, caution (three predicates on different fields
are three jobs, C16), invariant (x only). Roots: stop, describe,
`__post_init__` (x).
- describe: 1+3, names go, caution = 6 / 6.
- stop: 1+1 = 2 / 2.
- go, caution: enter describe 6, follow own 1+1 = 8 each, both sides.
- invariant: x `__post_init__` 1+2 = 3; y 0 (a docstring only).

### 51 (whole) -- 16 / 10
Jobs: advance, may_go, describe, invariant (x only).
- advance: x 1+3, names GREEN, YELLOW, RED = 7; y 1+3 = 4 (Literal type
  tells the strings).
- may_go: 2 / 2. describe: 4 / 4.
- invariant: x `__post_init__` 1+2 = 3; y 0.

### 52 (whole) -- 19 / 13
Jobs: csv, json, choosing by `fmt`. Only root: export.
- csv: x export 1+2, names to_csv, to_json, follow to_csv 1+1 = 7. y
  export 1+1, fact: the key built as `to_{fmt}` (no name of the package's
  is written), follow to_csv 1+1 = 5. json likewise 7 / 5.
- choosing: x 1+2, names 2 = 5; y 1+1, fact = 3.

### 53 (whole) -- 22 / 14
Jobs (finest partition): html report, text report (x's report is one job
by the structure rule, every arm appending to `lines`; y splits it).
Roots: dashboard (runs only the html arms), console (only the text arms).
- html: x enter dashboard 1+1, name report, follow report 1+7 (three
  html tests, 2 arms each, and the shared sum-and-join) = 11. y dashboard
  1+1, name html_report, follow 1+1, copy 1 (the total's sum again in
  text_report), copy 1 (the `"\n".join` again there) = 7.
- text: the same through console, 11 / 7.

### 54 (whole) -- 12 / 12
Jobs: area, perimeter. Both sides: enter describe 1+1, names area,
perimeter (methods or functions), follow own 1+1 = 6 each.

### 55 (whole) -- 9 / 6
Job: grade. x: 1 + the generator's filter 2 arms, name RULES and its 5
entries (C11) = 9. y: 1+5 arms (C1) = 6.

### 56 (whole) -- 27 / 21
Jobs: address label, customer label (the name line), zone test, greeting.
shipping_label and deliverable are glue.
- address label: x enter shipping_label 1+1, names Address.label,
  Customer.label, follow both (x's Customer.label does the address job
  again) 2x(1+1), copy 1 = 9. y follow both as well (Customer.label calls
  Address.label) = 8.
- customer label: x 2+2, follow Customer.label 1+1, copy 1 = 7. y 6.
- zone: x enter deliverable 1+1, names Customer.in_zone, Address.in_zone,
  follow both 2x(1+1), copy 1 = 9. y 1+1, name Address.in_zone, follow
  1+1 = 5.
- greeting: 2 / 2.

### 57 (whole) -- 56 / 44
Jobs: summary (truncation and subject), body, send, and the three event
messages (refund, ticket, failed login). The three notify_* differ only
in fixed text: one part's jobs, written three times.
- summary, body: x enter on_refund (tie) 1+1, name notify_billing, follow
  1+4 (2 arms, subject, body), name send, copy 6 (truncation, subject
  and body each in two other parts; C7: every rule in an opened part) =
  15 each. y on_refund 1+1, names notify, BILLING, follow notify 1+4,
  name send = 10 each.
- send: as above and follow send 1+1: 17 / 12.
- event messages: x on_X 1+1, name notify_X = 3 each; y 1+1, names
  notify, the team = 4 each.

### 58 (whole) -- 10 / 14
Jobs: packing, carriage. x: enter delivery 1+4 = 5 each. y: delivery 1+1,
names 2, follow own 1+2 = 7 each.

### 59 (library) -- 10 / 6
The rule's own example. Jobs: rate, fee. x: each enters postage 1+4 = 5.
y: own part 1+2 = 3 each.

### 60 (whole) -- 62 / 65
Jobs: parse, mm conversion, area, perimeter, diagonal (describe's fixed
text on each result is part of that result's job). Only root: describe,
1+3 pieces, names parse, area, perimeter, diagonal.
- parse: x follow parse 1+3, names Sheet, to_mm = 14. y follow parse
  1+3, name Sheet = 13.
- conversion: x follow parse (to_mm runs there) 1+3, names Sheet, to_mm,
  follow to_mm 1+2, fact 25.4 = 18. y follow area, perimeter, diagonal
  (to_mm runs in each) 3x(1+1), name to_mm, follow it 1+2, fact 25.4 =
  19.
- area, perimeter, diagonal: x follow own 1+1 = 10 each. y the same and
  name to_mm = 11 each.

### 61 (whole) -- 16 / 16
Jobs (finest partition): funds check, move (y's transfer is one job by
the structure rule). Roots: the three callers, tied (C10).
- check: x enter pay_bill 1+2, names InsufficientFunds, transfer, copy 2
  (the check in withdraw and send_gift) = 7. y pay_bill 1+1, name
  transfer, follow 1+3, name InsufficientFunds = 8.
- move: x as check and follow transfer 1+1 = 9. y 8.

### 62 (library) -- 2 / 4
One job: the balance. The clamp and the fixed text in spendable,
statement and audit are work on the value `balance` gives, so part of its
job (as in 17, 21, 60). Every public part does only that job; tie broken
to the least to read (C10): x balance 1+1 = 2; y balance 1+3 (2 arms and
the subtraction) = 4. (Entering spendable instead: x 1+2, name balance,
follow 1+1, copy 1 = 6; y 1+1, name, follow 1+3 = 7.)

### 63 (whole) -- 49 / 49
As 01; y's `match` has 3 cases where x's chain has 3 arms.

### 64 (whole) -- 19 / 8
Jobs: describe, predicate (stop/go/caution differ only in the constant on
both sides: one job). x's colour enforces one-lit as work on `lit`, part
of the same job. Literal types tell the strings (C17).
- describe: 1+3, names go, caution = 6 / 6.
- predicate: x enter stop 1+1, name colour, follow colour 1+4, name
  COLOURS and 3 entries, fact: COLOURS' order must match the tuple of
  fields = 13. y stop 1+1 = 2.

### 65 (whole) -- 22 / 28
Jobs: translate, displacement, length, centroid's mean (distance only
glue; y's to_vector/to_point only repackage, glue). Roots: distance,
centroid.
- translate: x enter centroid 1+1, names Vec2, translate, follow
  translate 1+1 = 6. y centroid 1+1, names Point, translate, to_vector,
  Vector, to_point, follow translate 1+1 = 9.
- displacement, length: enter distance 1+1, names 2, follow own 1+1 = 6
  each, both sides.
- centroid: x 1+1, names 2 = 4; y 1+1, names 5 = 7.

### Judgment calls

Conventions, applied to every pair (22):

- C1. An `if/elif/else` chain, or a run of early-return `if`s ending in a
  return, counts one arm per outcome; an `if/elif` with no `else` adds one
  for falling through (43). A `match` counts its cases as written.
- C2. A conditional expression, an `x or default` (04), a comprehension's
  `if` filter, and an `assert` are tests of 2 arms. Bool arithmetic
  (37x) and `(only,) = lit` are work, not tests.
- C3. Names are counted once per reader however often seen. Calls of the
  package's classes and methods count; field access and annotations do
  not (so 31y's letter field names cost nothing).
- C4. A dataclass with no methods holds no job and is never opened.
- C5. Indexing a tuple by position is a fact (09x, 49y); unpacking into
  names is not (the rule's own `prepare` example counts none).
- C6. Each job's straight work in a part is 1 piece even where the part
  also has arms for that job. A bare lookup or field read is not work.
- C7. Copies: every rule in a part opened counts, since no piece is
  skipped; each other place it is written counts once per reader, opened
  or not.
- C8. Glue-only parts: a call passing on parameters, constants or keyed
  lookups (12, 14, 15, 32), a sum or arithmetic over call results (01
  `total`/`subtotal`, 11 `total`), a record or tuple of results.
- C9. Jobs are the finest partition across the two sides: where the
  structure rule finds one job on one side and two on the other (09, 14,
  19, 20, 30, 39, 43, 53, 61), both sides get both readers. A job one
  side lacks costs 0 there (26, 32, 36, 50, 51).
- C10. Where two entry parts tie on fewest other jobs, the reader enters
  the one with least to read (12, 14, 17, 20, 21, 28, 34, 46, 57, 61,
  62).
- C11. A module-level table reached by name (UNITS, COLOURS, MONEY,
  RULES): the name 1 and each entry a piece; no charge for a part.
- C12. Bare multipliers are facts (8, 0.2, 25.4, 0.1, 0.05);
  thresholds and constants in arms are not.
- C13. A name is followed where what it gives differs from what it says
  (20x `read()` redacts).
- C14. `__init__` is no job.
- C15. A string key repeated across parts counts as a fact, not also as a
  copy (44, 35).
- C16. Predicates reading different fields are different jobs (25x, 50);
  ones differing only in a compared constant are one (64).
- C17. Strings typed by a `Literal` are told, not facts (05, 15y, 25y,
  41x, 51y, 52, 64); strings typed `str` that stand for cases are facts
  (15x, 39).
- C18. Fixed text or a clamp applied to a call's result is part of the
  callee's job (17, 21, 23, 60, 62).
- C19. A job no root runs (32's cache, every caller leaving `cache`
  False; 36y's registration, run at import) has a reader who reads
  nothing.
- C20. Dummy arguments (`""`, `0.0`, `{}` in 17y, 21x) are not facts.
- C21. Arms that differ only in fixed text are not copies of each other
  (37y).
- C22. A function whose result needs a bare argument to mean anything is
  not thereby opaque (12x `share(price, 2)`): `share` says what it gives.

Pair-specific (8):

- 12: constant arguments are glue, and half/tenth differ only in a
  constant, so one job; with C10 both sides cost 2. Had deposit and tip
  been jobs, 12 / 4.
- 14: a config lookup passed to `seconds` is glue; each key a fact.
- 30y: `isalnum() and islower()` in check_username and check_tag is one
  rule written twice (copy 1 each).
- 35y: `round(.., 2)` twice in one expression is a copy.
- 41y: the 0/1 encoding is one fact per reader, however many numbers use
  it.
- 57: each `on_*` builds its own message, a job of its own (same both
  sides).
- 62: one job (C18), entered at `balance` on both sides; entering
  spendable would give 6 / 7.
- 01, 07, 31, 63: summary's three-way test and its straight work count
  4 pieces on both sides.

### On the rule itself

- Its weakest point is what a job is. "Work on one value is part of the
  job on that value", "one job wherever it runs" and "pieces that differ
  only in constants are one job" together collapse many packages to one
  job (12, 62), and then "fewest other jobs" ties among every public
  part, so the reader may never meet the parts where the sides differ.
  The tie-break (mine, C10) decides those pairs.
- "A job either side does has its reader on both sides" does not say what
  to do when one side's job is the union of two of the other side's; the
  finest partition (C9) doubles readers there (09: 37 / 24, against 24 /
  16 with one reader per operation).
- Entry at an uncalled part makes the whole-codebase count pay for every
  layer between the root and the job (01: the line_total reader reads 16
  of 49), so a deep call chain is charged once per job beneath it.
- Copies counted for every rule in an opened part (C7) make duplicated
  multi-rule parts (57x) costly for every reader, not only for the one
  whose rule it is; the rule does not say whether "a rule they read"
  means every rule read or only their job's.

## Counter 2

# Reads counts, counter 2

Counts in `counts.tsv` sum only the readers whose reading differs between
the sides (a reader whose reading differs only in names, annotations,
layout or order is left out of both). Each reader so kept is counted in
full on both sides. A pair with every reader left out is `0 0`.

Notation: `P` part opened (1), `a` arms, `w` straight-work pieces, `g`
glue-only (1), `n` package names read, `f` facts, `r` other places a read
rule is written again. `->` follows a call.

### Pairs

- 01 (whole). Jobs: line_total, subtotal, discount, tax, total, summary.
  Sides differ only in order of definitions and of two statements: all
  readers left out.
- 02 (whole). Jobs: split (with strip), person, address, order. All enter
  a record part (person).
  - split: x person P1 w1 n2 (split, Person) -> split P1 w1 = 6; y same
    -> split = 6, + r2 (strip written in address, order) = 8.
  - person / address / order: x P1 w1 n2 = 4 each; y P1 w1 n2 r2 = 6
    each (strip, read in their part, is written in the other two).
- 03 (library). Jobs: rate, fee. x each enters postage P1 a5 = 6, total
  12; y rate P1 a2 = 3, fee P1 a3 = 4.
- 04 (whole). One job, parse. x parse P1 w1 a5 n1 (Options) = 8; y P1 w1
  a2 (if-not-flag, no else) a4 (cases) n1 = 9.
- 05 (whole). Jobs: zone rate, weight band (domestic/europe/world differ
  only in constants: one band job). x both enter shipping P1 a3 n3 ->
  domestic, europe, world (each P1 a4) + r2 (band thresholds in three
  places) = 24 each; y shipping P1 a3 a4 = 8 each.
- 06 (library). Job: label. x P1 w1 = 2; y + f1 (unannotated `order`) = 3.
- 07 (whole). As 01 with other names, all of which say what they give:
  all readers left out.
- 08 (library). Jobs: unit, counted. x each enters own part P1 a2 = 3; y
  each enters price P1 a4 = 5.
- 09 (whole). Jobs: norm, distance, midpoint, scale, nearest.
  - norm: x P1 w1 = 2; y 2.
  - midpoint, scale: x P1 w1 n2 (X, Y) = 4; y P1 w1 n1 (Point) = 3.
  - nearest: x P1 w1 n1 f1 (`p[0]`, `p[1]` positions) = 4; y 3.
  - distance (enters nearest): x 4 -> distance P1 w1 = 6; y 3 + 2 = 5.
- 10 (whole). Jobs: label, can_cancel. label x P1 a3 n3 (enum members) =
  7, y P1 a4 f3 (1, 2, 3 stand for cases) = 8; can_cancel x P1 w1 n1 =
  3, y P1 w1 f1 = 3.
- 11 (whole). Jobs: cost, total. Both enter total. total x P1 w1 n1 = 3,
  y + f2 (parcels, rate unannotated) = 5. cost x 3 -> cost P1 a2 w1 = 7;
  y 5 -> cost 4 + f2 = 11.
- 12 (library). One job, floor division (half/tenth differ only in
  constant); deposit/tip are glue. x enters share P1 w1 = 2; y enters half
  P1 w1 = 2.
- 13 (whole). Jobs: celsius, shout. As the brief's own example: 6 per
  reader on both sides.
- 14 (whole). Jobs: duration parse, config lookup (keys differ only in
  text; lookup reader identical, left out). parse: x enters retry_delay
  P1 w1 a3 n1 f1 (key) -> seconds P1 w1 + r1 (m/h block in
  session_lifetime) = 10; y enters timeout P1 w1 n1 f1 -> seconds P1 w1 +
  UNITS n1 + 3 entries = 10.
- 15 (whole). One job, rounding; enter quote. x quote P1 g n1 f1 ("up",
  mode is str) -> round_price P1 a3 = 8; y same but "up" is a Literal (no
  fact) and a2 = 6.
- 16 (whole). Jobs: load, link, display_name; mention is glue, the only
  entry (P1 g n2 = 4).
  - load: x 4 -> display_name P1 w1 n1 -> load P1 w1 = 9; y 4 ->
    display_name P1 a2 n1 -> load P1 a2 + r2 (None test elsewhere) + r1
    (`int(id)` in link) = 14.
  - link: x 4 -> link P1 w1 = 6; y 4 -> link P1 a2 + r2 + r1 = 10.
  - display_name: x 4 -> 3 = 7; y 4 -> 4 + r2 = 10.
- 17 (library). Jobs: celsius, shout (forecast/alarm add fixed text). x
  each enters its own part P1 w1 = 2; y every public part does both;
  enters prepare P1 w2 = 3 each.
- 18 (whole). Jobs: sign, parity. x describe P1 g n2 -> own part P1 a2 =
  7 each; y describe P1 a4 = 5 each.
- 19 (whole). One job (the hour test works on price). x toll P1 a4 = 5; y
  toll P1 g n2 -> base P1 a2 -> adjusted P1 a2 = 10.
- 20 (whole). Jobs: append (identical, left out), read, redact, export
  (join), audit, leaked.
  - read (enters audit): x audit P1 w1 a2 n1 -> read P1 a2 n1 (SECRET) =
    9; y audit 5 -> read P1 w1 = 7.
  - redact (enters export): x export P1 w1 n1 -> read 4 = 7; y export P1
    w1 n2 (read, SECRET) = 4.
  - export: x 3; y 4. audit: x 5, y 5. leaked: x P1 w1 n2 = 4, y 4.
- 21 (whole). Jobs: port, greeting. port: x serve P1 w1 n1 -> setup P1
  w2 + f1 ("PORT") = 7; y serve P1 w1 n1 -> read_port P1 w1 f1 = 6.
  greeting: x welcome P1 g n1 -> setup 3 + f1 = 7; y welcome P1 g n1 ->
  greeting P1 w1 = 5.
- 22 (whole). Job: tax. x P1 w1 f1 (bare 0.2) = 3; y P1 w1 n1 (VAT_RATE)
  = 3.
- 23 (library). Jobs: refund, shortfall (the clamp is part of each). x
  P1 w1 n1 -> at_least_zero P1 a2 = 6 each; y P1 w1 a2 r1 = 5 each.
- 24 (library). As 23 with four jobs: x 6 each; y P1 w1 a2 r3 = 7 each.
- 25 (whole). Jobs: one-lit check / colour, stop, go, caution, describe
  (identical, left out).
  - check: x enters `__post_init__` (no part calls it) P1 w1 = 2; y
    enters stop P1 w1 n1 -> colour P1 w1 a2 (filter) n1 (COLOURS) f1
    (position match of COLOURS with the fields) = 9.
  - stop: x P1 w1 = 2; y P1 w1 n1 = 3.
  - go, caution (enter describe P1 a3 n2): x -> own P1 w1 = 8; y -> own
    P1 w1 n1 = 9.
- 26 (whole). Jobs: entry check (x only), balance, reverse, combine,
  describe.
  - check: x enters reverse P1 w1 n1 -> Entry P1 -> `__post_init__` P1
    w1 = 6; y 0 (no such job).
  - balance: x P1 a2 a2 w1 = 6; y P1 w1 a2 (filter) = 4.
  - reverse: 3 / 3. combine: x P1 w1 a2 n1 = 5; y P1 w1 n1 = 3.
    describe: 4 / 4.
- 27 (library). Jobs: rate, fee. x own part P1 a3 = 4 each; y postage P1
  a6 = 7 each.
- 28 (library). Jobs: celsius, shout. x enters prepare P1 w2 = 3 each; y
  own part P1 w1 = 2 each.
- 29 (whole). Jobs: rate, billed. x cost P1 g n2 -> own P1 a2 = 7 each;
  y cost P1 a4 = 5 each.
- 30 (whole). Jobs: username, display-name and tag checks; profile is
  glue, the only entry (P1 g n4 = 6). x 6 -> check_* P1 g n1 -> check P1
  a11 = 21 each; y username 6 -> P1 a2 + r1 (isalnum/islower in tag) =
  10, display 6 -> P1 w1 a2 = 10, tag 6 -> P1 a2 + r1 = 10.
- 31 (whole). Jobs as 01; all enter summary. x: summary 6, total 11, tax
  14 (f1, the 8), discount 13, subtotal 14, line_total 16 = 74. y: every
  name is a letter and does not say what it gives, so every reader opens
  all six parts: P6 + pieces 9 + names 5 + f1 = 21 each, 126.
- 32 (whole). Jobs: fetch, cache (x only); page/feed identical, left out.
  fetch: x page P1 w1 n1 -> fetch P1 a6 w1 = 11; y page 3 -> fetch P1 w1
  = 5. cache: x enters page (no uncalled part runs it) 3 + fetch 8 = 11;
  y 0.
- 33 (whole). Jobs: total, largest, joined. x each P1 w1 = 2; y total 2,
  largest P1 w1 a2 = 4, joined P1 w1 a2 = 4.
- 34 (whole). Jobs: quote, row, contact, note, order (order identical,
  left out). x contact, note each P1 w1 n1 = 3; row: contact_row 3 -> row
  P1 w1 n1 = 6; quote: 6 -> quoted P1 a2 = 9. y contact P1 w1 a2 n1 + r2
  = 7; note P1 w1 a4 n1 + r2 = 9; row enters order_row P1 w1 n1 -> row P1
  w1 = 5; quote enters contact_row = 7.
- 35 (whole). Jobs: money rounding, encode, price_json, place_json
  (identical, left out), shop_json (identical, left out). All enter
  shop_json P1 g n3 f2 ("prices", "place") = 7.
  - rounding: x 7 -> encode P1 g n1 -> rounded P1 a4 n1 f2 ("usd",
    "tax" in MONEY) = 18; y 7 -> price_json P1 w1 f2 = 11.
  - encode: x 7 -> encode 3 = 10; y 7 -> encode P1 w1 = 9.
  - price_json: x 7 + 4 = 11; y 11.
- 36 (whole). Jobs: add, subtotal, total, shipping sum; all enter
  with_shipping. x with_shipping P1 g n2 = 4; total 4 -> total P1 w1 n1
  = 8; subtotal 8 + 2 = 10; add 4 -> add P1 w1 = 6. y with_shipping P1 g
  n1 f1 ("add") -> apply (name does not say) P1 w1 n1 = 7; total 7 ->
  total P1 w1 n1 = 10; subtotal 12; add 7 -> `_add` P1 w1 n1 (register)
  = 10.
- 37 (whole). Jobs: discount, items. x each P1 w1 = 2; y discount P1 w1
  a2 a2 = 6, items P1 a2 = 3.
- 38 (whole). Jobs: to_celsius, boils, freezes, label. x to_celsius P1
  a2 n1 = 4, boils 3, freezes 3, label P1 a2 w1 = 4; y to_celsius P1 w1
  n1 = 3, boils 2, freezes 2, label (two parts differing in fixed text,
  one job) 2.
- 39 (whole). Jobs: tier, price. price: x P1 a3 a2 n1 f2 ("small",
  "medium") = 9; y the lambda P1 a3 a2 n1 f2 = 9. tier: 9 + tier P1 a3 =
  13 both.
- 40 (whole). Jobs: tier, joining. x dues P1 a4 = 5 each; y dues P1 g n2
  -> own P1 a2 = 7 each.
- 41 (whole). Jobs: other, pawn_direction, home_rank, name. x three P1
  a2 = 3, name P1 w1 = 2; y each P1 w1 f1 (0/1 encoding) r3 (assert in
  the other three) = 6, name + n1 (NAMES) f1 (position) = 8.
- 42 (library). As 06: 2 / 3.
- 43 (whole). One job. x toll P1 a3 a3 = 7; y toll P1 g n2 -> base P1 a3
  -> adjusted P1 a3 = 12.
- 44 (whole). Jobs: hire, payroll, managers, describe. x hire P1 g n1 =
  3, payroll 2, managers P1 w1 a2 = 4, describe 2; y hire P1 g f3 = 5,
  payroll 3, managers 5, describe 4 (string keys as facts).
- 45 (whole). Jobs: usage, connection; enter charge P1 g n2 = 4. x usage
  -> P1 a2 = 7, connection -> P1 a2 = 7; y usage 7, connection ->
  with_connection P1 a2 = 7.
- 46 (whole). Jobs: path (one job, differ in text), retry, send; enter
  get_user. x get_user P1 a2 (try/except) w1 n2 (get, ATTEMPTS) = 6:
  path 6 + r2 = 8, retry 8, send 6 -> get P1 w1 + r2 = 10. y get_user P1
  w1 n1 = 3: path 3, retry 3 -> get P1 a2 w1 = 7, send 7.
- 47 (library). As 17: x 2 each; y prepare 3 each.
- 48 (whole). Jobs: gross, vat, net_of. x each P1 w1 n1 = 3; y each P1
  w1 f1 r2 = 5.
- 49 (whole). Jobs: area, content_width, content_height, fits (identical,
  left out), scaled. x area 2, scaled P1 w1 n1 = 3, cw and ch via fits 4
  -> P1 w1 = 6; y area P1 w1 f2 = 4, scaled P1 w1 f3 = 5, cw, ch 4 -> P1
  w1 f2 = 8.
- 50 (whole). Jobs: one-lit check (x only), stop, go, caution, describe
  (identical, left out). check x `__post_init__` 2, y 0; stop 2 / 2; go,
  caution via describe 8 / 8.
- 51 (whole). Jobs: one-lit check (x only), advance, may_go, describe.
  check x 2, y 0; advance x P1 a3 n3 = 7, y P1 a3 = 4; may_go 2 / 2;
  describe 4 / 4.
- 52 (whole). Jobs: to_csv, to_json, dispatch. dispatch: x export P1 a2
  n2 = 5; y P1 w1 f1 (`to_{fmt}` key into globals) = 3. csv, json: x 5 +
  P1 w1 = 7 each; y 3 + 2 = 5 each.
- 53 (whole). Jobs: html report, text report. x dashboard P1 g n1 ->
  report P1 a6 w1 = 11, console likewise 11; y dashboard P1 g n1 ->
  html_report P1 w1 + r1 (total formula in text_report) = 6, text 6.
- 54 (whole). Jobs: area, perimeter; describe is glue. Both sides
  describe P1 g n2 -> own P1 w1 = 6 each.
- 55 (whole). Job: grade. x P1 w1 a2 (filter) n1 + 5 table entries = 10;
  y P1 a5 = 6.
- 56 (whole). Jobs: address label, customer label, zone test, greeting
  and shipping_label (identical, left out).
  - address label: x shipping_label P1 g n2 -> Address.label P1 w1 ->
    Customer.label P1 w1 + r1 = 9; y 4 -> Address.label 2 ->
    Customer.label P1 g = 8.
  - customer label: x 4 -> Customer.label 2 + r1 = 7; y 4 ->
    Customer.label 2 -> Address.label 2 = 8.
  - zone: x deliverable P1 w1 n2 -> both in_zone 2 + 2 + r1 = 9; y
    deliverable P1 w1 n1 -> in_zone 2 = 5.
- 57 (whole). Jobs: notify (three copies differ only in text), send,
  refund, ticket, login summaries. x on_* P1 w1 n1 = 3 each; notify 3 ->
  notify_billing P1 a2 w1 n1 + r2 = 10; send 10 -> send P1 w1 = 12. y
  on_* P1 w1 n2 (notify, team) = 4 each; notify 4 -> notify P1 a2 w1 n1
  = 9; send 11.
- 58 (whole). As 29: x 5 each, y 7 each.
- 59 (library). As 03 with two-arm fee: x 5 each; y 3 each.
- 60 (whole). Jobs: to_mm, parse, area, perimeter, diagonal; enter
  describe P1 g n4 = 6. parse: x 6 -> parse P1 w1 a2 n2 = 12; y 6 -> P1
  w1 a2 n1 = 11. to_mm: x 12 -> to_mm P1 a2 = 15; y 6 -> area P1 w1 n1
  -> to_mm 3 -> perimeter 2 -> diagonal 2 = 16. area/perimeter/diagonal:
  x 6 + 2 = 8 each; y 6 + 3 = 9 each.
- 61 (whole). Jobs: funds check, move; enter pay_bill. x pay_bill P1 a2
  n2 + r2 = 7 (check); move 5 -> transfer P1 w1 + r2 = 9. y pay_bill P1 g
  n1 -> transfer P1 a2 n1 = 7 each.
- 62 (library). Jobs: net, floor. x net balance P1 w1 = 2; floor
  spendable P1 w1 a2 n1 + r1 (clamp in statement) = 6. y both enter
  balance P1 w1 a2 = 4.
- 63 (whole). As 01; summary differs (match). Every reader enters
  summary, which counts 6 on both sides: 74 / 74.
- 64 (whole). Jobs: colour check (x only), stop, go, caution, describe
  (identical, left out). x as 25's y side: 9, 3, 9, 9; y 0, P1 w1 = 2, 8,
  8.
- 65 (whole). Jobs: translate, centroid, displacement and length (both
  differing only in class names, left out); distance is glue. translate:
  x centroid P1 w1 n2 -> translate P1 w1 = 6; y centroid P1 w1 n5 -> 2 =
  9. centroid: x 4, y 7.

### Judgment calls

1. Readers whose reading differs only in names, annotations, layout or
   order were left out, but those differing in substance were counted in
   full even where their counts tie (13, 22, 39, 45, 54, 62, 63).
2. A guard chain of early returns (`if: return` ... `return`) has one
   arm per outcome, like an elif chain, rather than two per `if` (05, 15,
   39, 55).
3. A conditional expression is a test with two arms; a comprehension's
   `if` filter is a test with two arms; `and`/`or`, booleans used as
   numbers, and loops are not tests (04, 25, 26, 37, 44, 55, 64).
4. `try`/`except` is a test with two arms (46). An `assert` is straight
   work, not a test (25, 26, 41).
5. Straight work is one piece per data-connected group in the part, so a
   strip feeding a constructor is one piece (02, 20).
6. A format string with fixed text around call results is glue (54, 60),
   following the brief's formatter example.
7. Field reads are not names; method calls and module constants are.
   Enum members count one name each (10).
8. A name read twice by one reader counts once.
9. Strings checked against a `Literal` type are not facts; string keys,
   dict keys and string modes typed `str` are (15, 21, 35, 39, 44, 52).
   Unpacking a returned tuple into named locals is not a fact; indexing a
   tuple by position is (09, 41, 49).
10. A value set in an arm, or a rate next to its own condition, is not a
    bare rate (05, 37); a lone multiplier is (22, 31's 8, 48).
11. A repeat counts only where the same rule, with the same constants,
    is written again (k-1 per rule read); copies differing in constants
    or text are one job but not repeats (12, 30's bounds, 38). String
    keys are not also counted as repeats (10, 44).
12. Where entries tie on fewest other jobs, the entry whose own body
    does the job, else the cheapest (14, 17, 20, 34, 46, 61, 62).
13. A job only one side has gets 0 on the other (26, 32, 50, 51, 64,
    25's check is matched to `colour`).
14. A check in `__post_init__` that no part constructs is entered there
    directly (25, 50, 51); where a part constructs it, at that part (26).
    The x cache in 32, reachable from no uncalled part with its flag
    set, is entered at page.
15. 05: the per-zone functions carry the zone job (their constants), so
    the zone reader opens all three.
16. 31: letter names do not say what they give, so every reader opens
    every part.
17. 36, 52: a call by string key through a registry or `globals()` costs
    one fact; the reader then opens the target as if followed.
18. 62: clamp and fixed text are part of the job on the value, which
    leaves one job; I counted net and floor as two readers anyway, since
    one job alone left the x floor unread.

### On the rule

- Weakest point: identifying jobs across sides. "One job wherever it
  runs", glue, "fixed text and clamps are the job on that value" and "a
  job either side does has a reader on both" pull against each other
  when one side moves work between parts (02, 17, 45, 62). Small changes
  in where a job is drawn swing the counts more than anything the design
  does.
- Entry ties are frequent and the rule gives no tie-break; a job absent
  on one side has no entry there.
- Follow-on-vague-name is all-or-nothing: a package of letter names (31)
  makes every reader read everything, which dwarfs the other terms.
- The repeat term is ambiguous between "same rule" and "same shape with
  other constants", which the "one job" clause blurs further.
- Dynamic dispatch (`globals()`, registries) comes out cheap, at one
  fact.

## key.tsv

```
nn	pair	x	y
01	moves/equal/reordered	after	before
02	moves/lift-or-lower/lift-bad-stripping	before	after
03	moves/cut/good-untangled--2x3	before	after
04	moves/drop-or-defer/defer-good-combined-flags	after	before
05	moves/cut/bad-split-by-region	after	before
06	moves/drop-or-defer/drop-bad-annotation--2-fields	before	after
07	moves/equal/renamed	before	after
08	premise-test/whole-or-split--2x2-product--unseen-callers	b	a
09	moves/cut/bad-point-in-x-and-y	after	before
10	moves/re-represent/bad-enum-as-ints	before	after
11	moves/drop-or-defer/drop-bad-annotations	before	after
12	moves/equal/special-or-general--2-rules	after	before
13	held-out/bundle-or-split--3-users-need-both	a	b
14	moves/restrict/bad-durations-in-seconds	after	before
15	moves/restrict/good-mode-as-literal	before	after
16	moves/restrict/good-ids-as-ints	after	before
17	moves/cut/good-unbundled--users-need-one	after	before
18	held-out/whole-or-split--2x2-one-parameter	a	b
19	held-out/whole-or-split--2x2-chained	a	b
20	moves/lift-or-lower/lower-bad-redaction-in-store	after	before
21	moves/fold/bad-unrelated-into-one	after	before
22	held-out/named-or-bare--1-site	a	b
23	moves/equal/restated-or-shared--2-users	after	before
24	moves/degrees/good-restated-to-localized--4-users	after	before
25	moves/degrees/bad-checked-to-localized	before	after
26	moves/re-represent/good-entry-as-signed-amount	before	after
27	moves/cut/good-untangled--3x3	after	before
28	moves/cut/good-unbundled--user-needs-both	before	after
29	held-out/whole-or-split--2x2-product	a	b
30	moves/degrees/bad-localized-with-flags	after	before
31	moves/re-represent/bad-names-as-letters	before	after
32	moves/drop-or-defer/drop-good-cache-option	before	after
33	moves/lift-or-lower/lower-good-builtins	after	before
34	moves/drop-or-defer/defer-bad-csv-quoting	before	after
35	moves/lift-or-lower/lower-bad-money-encoder	after	before
36	moves/generalize/bad-registry-of-one	before	after
37	moves/re-represent/bad-branches-as-arithmetic	after	before
38	moves/fold/bad-temperature-flag	after	before
39	moves/re-represent/bad-functions-as-lambdas	before	after
40	premise-test/whole-or-split--2x2-sum--whole-codebase	a	b
41	moves/re-represent/bad-player-as-index	before	after
42	moves/drop-or-defer/drop-bad-annotation--1-field	before	after
43	held-out/whole-or-split--3x3-chained	b	a
44	moves/re-represent/bad-record-as-dict	before	after
45	held-out/sum-in-composer-or-callee	b	a
46	moves/lift-or-lower/lower-good-retries	before	after
47	moves/cut/good-unbundled--no-user	after	before
48	moves/degrees/bad-localized-constant-restated	before	after
49	moves/re-represent/bad-config-as-tuple	before	after
50	moves/degrees/good-restated-to-checked	after	before
51	moves/re-represent/good-light-as-literal	before	after
52	moves/re-represent/bad-dispatch-by-name	before	after
53	moves/cut/good-report-flag	before	after
54	moves/equal/method-or-function	before	after
55	moves/generalize/bad-rule-table	after	before
56	moves/cut/good-customer-and-its-address	before	after
57	moves/generalize/good-one-notify	before	after
58	held-out/whole-or-split--2x2-one-record	a	b
59	moves/cut/good-untangled--2x2	before	after
60	moves/lift-or-lower/lift-good-units	after	before
61	moves/drop-or-defer/drop-bad-transfer-check	after	before
62	moves/lift-or-lower/lower-bad-flag--2-of-3	before	after
63	moves/equal/match-for-elif	before	after
64	moves/degrees/good-localized-to-eliminated	before	after
65	moves/fold/good-point-and-vector	after	before
```
