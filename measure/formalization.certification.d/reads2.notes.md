# Reads of the 71 judged pairs, counted blind by the amended rule
By `reads.rule.md` as frozen at ad6e6bc (READS_2), by two counters, on copies renumbered and their sides renamed x and y (`key.tsv` below). `reads2.tsv` and `reads2.2.tsv` hold their counts rejoined to the pairs' names; the trial before the freeze is `reads2.trial.tsv`.

## Counter 1

# Reads counts, readsF2 blind pairs

Each pair: its premise, then `x N, y N` (as in `counts.tsv`), its jobs, and for each reader whose reading differs, where they enter and what they read on each side. Readers and facts that read the same on both sides are left out of both counts, as named under each pair. Every pair has a premise.md.

### 01 (whole codebase) x 18, y 36

Jobs: path (the f-string per resource; the three differ only in fixed text: one job), retry. Facts: attempts (3); the three path texts.

- path: x enters `get_user` 1, 1 piece, name `get` 1 = 3. y enters `get_user` 1, 4 pieces (try arm, except arm, retry work, path work in `raise`), names `get`, `ATTEMPTS` 2, path written again in the `raise` 1 = 8.
- retry: x `get_user` 1+1 piece+`get` 1, follows `get` (job runs there) 1, 3 pieces (try, except, loop/raise) = 7. y `get_user` 1+4+2 names, retry written again in `get_order`, `get_invoice` 2 = 9.
- attempts: x `Client.__init__` 1 + glue-only 1 = 2 (told by `attempts`). y `ATTEMPTS = 3` 1.
- each path text (x3): x its `get_*` 1+1 = 2; y its `get_*` 1+4, second writing 1 = 6. x 6, y 18.

### 02 (whole codebase) x 6, y 10

Job: grade. Facts (thresholds, letters) read the same on both (x: `grade` 1+5 arms+untold; y: `RULES` 1+5 entries+untold): left out.

- grade: x `grade` 1, 5 arms (return-chain read as if/elif/else) = 6. y `grade` 1, generator filter 2 arms, name `RULES` 1, follows it (its tests are there) 1, 5 entries = 10.

### 03 (whole codebase) x 6, y 12

Jobs: total, largest, joined. Fact: `", "`. `total` reads the same (1 part + 1 piece): left out.

- largest: x 1+1 = 2; y 1, `if` without else 2 arms, loop work 1 = 4.
- joined: x 2; y 1+2 arms+1 = 4.
- `", "`: x `joined` 1+1 = 2; y `joined` 1+3 = 4.

### 04 (whole codebase) x 4, y 6

Job: tax. Fact: the rate.

- tax: x `tax` 1+1 piece+name `VAT_RATE` 1 = 3; y 1+1+untold 0.2 1 = 3.
- rate: x `VAT_RATE` 1; y `tax` 1+1+untold 1 = 3.

### 05 (whole codebase) x 16, y 10

Jobs: translate, displacement, length, centroid's mean; `distance` and the conversions are glue. Entries: `distance`, `centroid`. displacement and length readers read the same (enter `distance`, follow their own): left out.

- translate: x enters `centroid` 1, 1 piece, names `Point`, `translate`, `to_vector`, `Vector`, `to_point` 5, follows `translate` 1+1 = 9. y `centroid` 1+1, names `Vec2`, `translate` 2, follows 2 = 6.
- mean: x `centroid` 1+1+5 names = 7; y 1+1+2 = 4.

### 06 (whole codebase) x 22, y 20

Jobs: tier, base price by size, express (y's factor makes it a job apart; x's test on `base` bundles it, so both sides get two readers for price). Entry `price`. Facts (thresholds, prices, factor, size texts) are written in the same parts with the same pieces: left out. base reader reads the same (9): left out.

- tier: x `price` 1, 5 arms, name `tier` 1, follows 1+3 arms, local `base` 1, traced strings `"small"`, `"medium"` 2 = 14. y the same without the local = 13.
- express: x `price` 1+5+`tier` 1, local `size` 1 = 8; y 7.

### 07 (whole codebase) x 31, y 18

Jobs: duration parse (x: `seconds` for "s", the m/h arms in `retry_delay`/`session_lifetime`), config lookup (three, differing only in key text: one job; reads the same, left out). Facts: units s/m/h with 1/60/3600; keys (same, left out).

- parse: x enters `retry_delay` (the whole parse runs there) 1, 3 arms + lookup work 1, name `seconds` 1, follows 1+1, the m/h rule again in `session_lifetime` 1 = 9. y enters `timeout` 1+1, `seconds` 1, follows 1+1 piece, name `UNITS` 1 = 6.
- m/60, h/3600: x each `retry_delay` 1+4 and `session_lifetime` 1+4 = 10; y each `UNITS` 1 + 3 entries = 4.
- s: x `seconds` 1+1 = 2; y `UNITS` 4.

### 08 (library) x 4, y 6

Job: division (half/tenth differ only in a constant: one job; reads the same, left out). Facts: 2, 10.

- 2: x `half` 1+1 (told by its name) = 2; y `deposit` 1 + glue-only 1 + untold argument 1 = 3. 10 likewise: x 2, y 3.

### 09 (whole codebase) x 34, y 52

Jobs: conversion, boils, freezes, label (x's two labels differ only in text: one job). Facts: 32 and 5/9 (conversion), 100, 212, 0, 32 (freezing F), "C", "F".

- conversion: x `to_celsius` 1+1+name `Celsius` 1+untold 2 = 5; y 1+2 arms+`Temperature` 1+2 = 6.
- boils: x 1+1+untold 100 = 3; y 1+2+untold 212, 100 = 5. freezes likewise 3 / 5.
- label: x `label_celsius` 1+1, format again in `label_fahrenheit` 1 = 3; y `label` 1+2 arms+1 = 4.
- facts: x conversion 3+3, 100 3, 212 2 (reads `boils`, which decides it), 0 3, 32F 2, C 2, F 2 = 20; y each 4 (part 1 + 2 arms + untold, or + 3 pieces for texts) = 32.

### 10 (whole codebase) x 5, y 6

Jobs: split, strip, record building. Entry `person`. split, record and the `","` fact read the same: left out.

- strip: x `person` 1+1+names `split`, `Person` 2, follows `split` (job runs there) 1+1 = 5; y `person` 1+1+2, strip written again in `address`, `order` 2 = 6.

### 11 (whole codebase) x 10, y 24

Jobs: gross, vat, net_of. Fact: rate.

- each job: x 1+1+name `VAT_RATE` 1 = 3 (9); y 1+1+untold 0.2 1, rate written again in two other parts 2 = 5 (15).
- rate: x 1; y three parts each 1+1+1 = 9.

### 12 (whole codebase) x 12, y 4

Jobs: decode (x's `colour`; y does none), compare (stop/go/caution differ only in text: one job), describe (same, left out). Entry `stop`. Colour texts are case names, not facts.

- compare: x `stop` 1+1+name `colour` 1 = 3; y `stop` 1+1 = 2.
- decode: x `stop` 1+1+`colour` 1, follows 1, 3 pieces (filter 2 arms, unpack check), name `COLOURS` 1, tuple position COLOURS/fields 1 = 9; y enters `stop` and finds none: 2.

### 13 (whole codebase) x 147, y 73

Jobs: summary (truncate + subject), body, send, event message. Entry `on_refund`. Facts: 60, 57, "...", each team's name and address (6), body template, subject template.

- summary: x `on_refund` 1+1+`notify_billing` 1, follows 1+4 pieces (2 arms, body work, subject work), `send` 1, untold 60, 57 2, truncation again in two parts 2, local `body` 1 = 14; y 1+1+names `notify`, `BILLING` 2+1+4+1+2+1 = 13.
- body: x 1+1+1+1+4+1, local `summary` 1, template again in two parts 2 = 12; y 1+1+2+1+4+1+1 = 11.
- send: x 1+1+1+1+4+1, follows `send` 1+1 = 11; y 12.
- event message: x 1+1+1 = 3; y 4.
- facts: 60, 57: x 3 parts x (1+4) + untold 1 = 16 each; y 6 each. "...": x 15, y 5. Team names/addresses: x 5 each (30); y 1 each (6). Body and subject templates: x 15 each; y 5 each.

### 14 (whole codebase) x 45, y 39

Jobs: base, discount (x bundles; y splits: two readers both sides). Entry `toll`. Facts: axle threshold 2, prices 8 and 4, hour 6, halving 2.

- base: x `toll` 1+4 arms+untold 2, 8, 4 3 = 8; y `toll` 1+glue 1+names 2+follows `base` 1+2 arms+untold 3 = 10.
- discount: x 1+4+untold 6, 2 = 7; y 1+1+2+1+2+2 = 9.
- facts: x each `toll` 1+4+1 = 6 (30); y each its part 1+2+1 = 4 (20).

### 15 (whole codebase) x 0, y 0

Jobs: usage, connection. Every reader and fact reads the same (connection reader: `charge` 1+1+2 names, follows 1+2 arms+2 untold, either side): all left out.

### 16 (library) x 14, y 19

Jobs: celsius, shout. Facts: 32, 5/9, "!".

- celsius: x `celsius` 1+1+untold 2 = 4; y `prepare` 1+2+2 = 5.
- shout: x 2; y 3.
- facts: 32 and 5/9: x 3 each, y 4 each; "!": x 2, y 3.

### 17 (whole codebase) x 11, y 8

Jobs: celsius, shout; the formatters are glue (as the rule's `prepare` example). Job readers read the same (celsius 8 either side: the example's 6 plus untold 32, 5/9; shout 6): left out. Facts: 32, 5/9, "!".

- 32 and 5/9: x `prepare` 1+2 pieces+untold 1 = 4 each; y `celsius` 1+1+1 = 3 each.
- "!": x `prepare` 1+2 = 3; y `shout` 1+1 = 2.

### 18 (whole codebase) x 5, y 14

Jobs: advance, may_go, describe, and (y) the one-lit check in `__post_init__`. Colour names are case names, not facts; output texts read the same. may_go and describe read the same: left out.

- advance: x `advance` 1+3 arms = 4; y 1+3+names `GREEN`, `YELLOW`, `RED` 3 = 7.
- one-lit check: y enters `RED` 1 + glue-only 1, name `Light` 1, opens the class 1 and `__post_init__` 1, the assert's 2 arms = 7; x has the `Light` alias, read 1.

### 19 (library) x 19, y 14

Jobs: cups, heading; the formatters are glue. Entry: x `portion`, y `cups`/`heading`. Facts: 249, 250, ":".

- cups: x `portion` 1+2 pieces+untold 249, 250 2 = 5; y `cups` 1+1+2 = 4.
- heading: x `portion` 1+2 = 3; y `heading` 2.
- 249, 250: x `portion` 1+2+1 = 4 each; y `cups` 3 each. ":": x 3, y 2.

### 20 (whole codebase) x 12, y 6

Jobs: the one colour lit (x's `colour`, y's assert), compare (one job), describe (same, left out). Entries `stop`, `describe`; y's check is reached only at `Light`, which nothing in the package constructs.

- compare: x `stop` 1+1+name `colour` 1 = 3; y `stop` 1+1 = 2.
- one lit: x `stop` 1+1+`colour` 1, follows 1, 3 pieces, `COLOURS` 1, tuple position 1 = 9; y `Light` 1, `__post_init__` 1, the assert's 2 arms = 4.

### 21 (library) x 6, y 4

Job: commission. Fact: the rate.

- commission: x 1+1+untold 0.05 = 3; y 1+1+name `COMMISSION_RATE` = 3.
- rate: x `commission` 1+1+1 = 3; y 1.

### 22 (whole codebase) x 16, y 10

Jobs: hire, payroll, managers, describe; each its own entry.

- hire: x 1+1+traced keys "name", "salary", "manager" 3 = 5; y 1+1+name `Employee` 1 = 3.
- payroll: x 1+1+key 1 = 3; y 2.
- managers: x 1+filter 2 arms+key 1 = 4; y 3.
- describe: x 1+1+keys 2 = 4; y 2.

### 23 (whole codebase) x 13, y 18

Jobs: redact, store read, audit filter, leak search, append. Entries `export`, `audit`, `leaked`. audit, leak and append read the same: left out. Facts: the pattern (`SECRET`, same), the mask "=***".

- redact: x `export` 1+1, names `SECRET`, `read` 2, traced group `\1` 1 = 5; y `export` 1+1+`read` 1, follows (redaction runs there) 1+2 arms, `SECRET` 1, `\1` 1 = 8.
- store read: x `export` 1+1+2 names, follows `read` 1+1 = 6; y `export` 1+1+1, follows 1+2 arms+`SECRET` 1 = 7.
- mask: x `export` 1+1 = 2; y `read` 1+2 = 3.

### 24 (whole codebase) x 95, y 70

As 14 with three arms each. Jobs: base, adjustment. Facts: axle thresholds 4, 2; prices 12, 8, 4; hours 6, 17; halving 2; doubling 2.

- base: x `toll` 1+6 arms+untold 5 = 12; y `toll` 1+1+2 names, follows `base` 1+3+5 = 13.
- adjustment: x 1+6+4 = 11; y 1+1+2+1+3+4 = 12.
- facts (9): x each `toll` 1+6+1 = 8 (72); y each its part 1+3+1 = 5 (45).

### 25 (library) x 19, y 14

Jobs: celsius, shout. Entry x `prepare` (`bulletin` does the same jobs through glue); y `celsius`, `shout`. Facts: 32, 5/9, "!".

- celsius: x `prepare` 1+2+untold 2 = 5; y 1+1+2 = 4.
- shout: x 3; y 2.
- 32, 5/9: x 4 each; y 3 each. "!": x 3, y 2.

### 26 (whole codebase) x 36, y 41

The sides differ in behaviour (y also takes combined flags). Job: parse (one job on `options`). Facts: the letters v, f, o and the "-" prefix.

- parse: x `parse` 1+5 cases+outside work 1, name `Options` 1 = 8; y 1+2 arms+4 cases+1, `Options` 1 = 9.
- each fact (4): x `parse` 1+6 = 7; y 1+7 = 8.

### 27 (library) x 16, y 20

Jobs: net, clamp (x selects it by the `floor` flag, so it is not common data and counts as its own job), label ("balance: "/"net: " differ only in text: one job, reads the same, left out). Facts: the floor 0, "balance: " ("net: " the same, left out).

- net: x `balance` 1+2 arms+net work 1 = 4; y `balance` 2.
- clamp: x `balance` 1+3+untold 0 = 5; y `spendable` 1+2 arms+name `balance` 1+untold 1, clamp again in `statement` 1 = 6.
- 0: x `balance` 1+3+1 = 5; y `spendable` 1+2, `statement` 1+3, untold 1 = 8.
- "balance: ": x `statement` 1+1 = 2; y 1+3 = 4.

### 28 (whole codebase) x 23, y 16

Jobs: port, greeting. Entries `serve`, `welcome`. Facts: "PORT", "8080", the greeting text ("listening on" the same, left out).

- port: x `serve` 1+1+name `setup` 1, follows 1+2, dummy argument `""` 1 = 7; y `serve` 1+1+`read_port` 1, follows 1+1 = 5.
- greeting: x `welcome` 1+glue 1+`setup` 1, follows 1+2, dummy `{}` 1 = 7; y 1+1+1+1+1 = 5.
- each fact (3): x `setup` 1+2 = 3; y its part 1+1 = 2.

### 29 (whole codebase) x 21, y 16

Job: rounding. Entry `quote`. Facts: 100, the error text.

- rounding: x `quote` 1+glue 1+`round_price` 1, follows 1+3 arms, untold 100 1, 100 written again 1, traced mode strings "up", "down" 2 = 11; y 1+1+1+1+2+1+1 = 8 (the Literal tells the strings).
- 100: x `round_price` 1+3+1+second writing 1 = 6; y 1+2+1+1 = 5.
- error text: x `round_price` 1+3 = 4; y reads the part that decides it 1+2 = 3.

### 30 (library) x 106, y 68

The rule's `postage` example with three arms each. Jobs: rate, fee. Facts: 2000, 500, 12, 7, 4; 1, 3, 9, 5, 0.

- rate: x `postage` 1+6 arms+untold 5, local `fee` 1 = 13; y `rate` 1+3+5 = 9.
- fee: x 13; y 9.
- facts (10): x each `postage` 1+6+1 = 8 (80); y each 1+3+1 = 5 (50).

### 31 (whole codebase) x 14, y 10

Jobs: csv, json; the dispatch on `fmt` only selects. Entry `export`.

- csv: x `export` 1+2 arms+names `to_csv`, `to_json` 2, follows `to_csv` 1+1 = 7; y `export` 1+1 piece, traced key `f"to_{fmt}"` 1, opens `to_csv` 1+1 = 5.
- json: x 7; y 5.

### 32 (whole codebase) x 54, y 26

Jobs: add, subtotal, total (the sum), registration (x only). Entry `with_shipping` (x's registration entered at `_add`, whose decorator runs it).

- add: x `with_shipping` 1+glue 1+names `apply`, `total` 2, follows `apply` 1+1+`OPERATIONS` 1, traced key "add" 1, finds `_add` 1+1, name `register` 1, opens `register` 1+1 and `put` 1+1 = 15; y `with_shipping` 1+1+2, follows `add` 1+1 = 6.
- subtotal: x 4, follows `total` 1+1+name `subtotal` 1, unannotated lambda parameters 2, follows `subtotal` 1+1 = 11; y 4+1+1+1+1+1 = 9.
- total: x 4, `total` 1+1+`subtotal` 1+lambda 2, then the add chain (`apply` 2+1, "add" 1, `_add` 2, `register` 1+2, `put` 2) = 20; y 4+2+1, follows `add` 2 = 9.
- registration: x `_add` 1+1+`register` 1, opens `register` 1+1 and `put` 1+1, `OPERATIONS` 1 = 8; y enters `add` and finds none: 2.

### 33 (library) x 0, y 0

Only `__all__` differs, and it decides no entry: every reader reads the same.

### 34 (whole codebase) x 174, y 96

Jobs: heat, soak, cool, finish (x bundles them in one chain; y splits: four readers both sides). Entry `firing`. Facts: 12 (each stage's threshold and two values).

- each stage: x `firing` 1+8 arms+3 untold, locals checked (heat 2: `soak`, `cool`; soak 1; cool 1: `heat`; finish 2) = 14, 13, 13, 14; y `firing` 1+glue 1+4 names, follows its own 1+2 arms+3 untold = 12 each.
- facts (12): x each `firing` 1+8+1 = 10 (120); y each its part 1+2+1 = 4 (48).

### 35 (library) x 3, y 4

Job: is_bulk. The fact 100 reads the same (3): left out.

- is_bulk: x 1+1+untold 100 = 3; y the same and the unannotated `order` 1 = 4.

### 36 (whole codebase) x 85, y 38

Jobs: html report, text report (x's flag selects; y's two parts give two readers both sides). Entries `dashboard`, `console`. Facts: the html markup, "Region", "Amount", "Total", widths 10 and 8, "\n".

- html: x `dashboard` 1+glue 1+`report` 1, follows 1, 7 pieces (three tests on `html`, 2 arms each, and the loop/total/join) = 11; y `dashboard` 1+1+1, follows 1+1, total and join written again in `text_report` 2 = 7.
- text: x 11; y 7.
- facts: markup x 8, y 2; "Total" x 8+1 (written twice), y 2+2; "Region", "Amount" x 8, y 2 each; widths x 8+2 more writings+untold 1 = 11, y 2+2+1 = 5 each; "\n" x 8, y 2+2. x 63, y 24.

### 37 (whole codebase) x 25, y 47

Jobs: label, can_cancel. Facts: the codes 1, 2, 3; the three label texts.

- label: x 1+3 cases+names `Status.PENDING`, `.SHIPPED`, `.DELIVERED` 3 = 7; y 1+4 cases+untold 1, 2, 3 3 = 8.
- can_cancel: x 1+1+`Status.PENDING` 1 = 3; y 1+1+untold 1, pending's code written again in `label` 1 = 4.
- codes: x each in `Status` 1 (3); y code 1: `label` 1+4+untold 1, `can_cancel` 1+1 = 8; codes 2, 3: 6 each (20).
- label texts: x `label` 1+3 = 4 each (12); y 1+4 = 5 each (15).

### 38 (whole codebase) x 54, y 44

Jobs: packing, carriage (x reads both from the one `order`, so bundles them; y splits: two readers both sides). Entry `delivery`. Facts: 3, 5, 2; 100, 12, 4.

- packing: x `delivery` 1+4 arms+untold 3+local `carriage` 1 = 9; y `delivery` 1+glue 1+2 names, follows `packing` 1+2+untold 3 = 10.
- carriage: x 9; y 10.
- facts (6): x each 1+4+1 = 6 (36); y each 1+2+1 = 4 (24).

### 39 (whole codebase) x 4, y 3

Jobs: discount, items. x's comparisons used as numbers (`0.1 * (total > 100)`, `"s" * (count != 1)`) are read as tests of two arms each. The discount reader (x 1+4 arms+1+3 untold = 9; y 1+4 arms+1+3 = 9), the items reader (x 1+2 arms+1 = 4; y 1+2 arms+"item" written again 1 = 4), the rate facts (7 each both sides) and "item" (x 4; y 1+2+second writing 1 = 4) read the same: left out.

- "s": x `items` 1+3 = 4; y 1+2 = 3.

### 40 (whole codebase) x 32, y 22

Jobs: money rounding, encoding; dict building reads the same, left out. Entry `shop_json`. Facts: 2 (cents), the set of money keys.

- rounding: x `shop_json` 1+glue 1+3 names, follows `encode` 1+1, `rounded` 1, follows 1+4 arms, `MONEY` 1, traced keys "usd", "tax" 2, untold 2 1 = 17; y `shop_json` 1+1+3, follows `price_json` 1+1, untold 1, rounding written again 1 = 9.
- encoding: x 5, follows `encode` 1+1, `rounded` 1 = 8; y 7.
- 2: x `rounded` 1+4+1 = 6; y `price_json` 1+1+1+second writing 1 = 4.
- money keys: x `MONEY` 1; y reads `price_json`, which decides it, 1+1 = 2.

### 41 (library) x 27, y 20

Jobs: celsius (with forecast's " degrees"), shout, the alarm text. Entries: x `prepare` for celsius and shout, `forecast`, `alarm`; y their own parts. Facts: 32, 5/9, "!".

- celsius: x `prepare` 1+2+untold 2 = 5; y `celsius` 4.
- shout: x 3; y 2.
- forecast text: x `forecast` 1+1+`prepare` 1+dummy `""` 1 = 4; y 3.
- alarm text: x `alarm` 1+1+1+dummy `0.0` 1 = 4; y 3.
- 32, 5/9: x 4 each; y 3 each. "!": x 3, y 2.

### 42 (whole codebase) x 14, y 16

Jobs: funds check, move. Entries `pay_bill` (first of three alike).

- check: x `pay_bill` 1+2 arms+names `InsufficientFunds`, `transfer` 2, check written again in `withdraw`, `send_gift` 2 = 7; y `pay_bill` 1+glue 1+`transfer` 1, follows 1+2 arms+move work 1+`InsufficientFunds` 1 = 8.
- move: x `pay_bill` 1+2+2, follows `transfer` 1+1 = 7; y 8.

### 43 (whole codebase) x 54, y 44

As 38, with two parameters, so x is two jobs as well. Jobs: tier, joining. Facts: 12, 30, 18; 1, 15, 0.

- tier: x `dues` 1+4+untold 3+local `joining` 1 = 9; y `dues` 1+1+2, follows `tier` 1+2+3 = 10. joining likewise 9 / 10.
- facts (6): x 6 each (36); y 4 each (24).

### 44 (whole codebase) x 16, y 10

Jobs: cost, total. Entry `total`. Only annotations differ; x's unannotated parameters are kinds to infer.

- cost: x `total` 1+1+name `cost` 1+unannotated `parcels`, `rate` 2, follows `cost` 1+2 arms+1, unannotated `parcel`, `rate` 2 = 11; y 7.
- total: x 1+1+1+2 = 5; y 3.

### 45 (whole codebase) x 128, y 85

The same code; x names its parts (and fields) with letters. Jobs: line total (`f`), subtotal (`g`), discount (`h`), tax (`k`), total (`m`), summary (`n`). Entry `n`/`summary`. Letter names do not say what they give, so x's readers follow every one they read. Facts read the same: left out.

- summary: x `n` 1+4 pieces+`m` 1, follows `m` 1+1, `g`, `h`, `k` 3, follows `g` 2 (reads `f` 1, follows 2), `h` 2, `k` 2 = 20; y `summary` 1+4+`total` 1 = 6.
- line total: y `summary` 6, follows `total` 2, 3 names, follows `subtotal` 2, `line_total` 1, follows 2, follows `discount` (runs there) 2, checks `count` 1 = 19; x the same and follows `k` 2 = 21.
- subtotal: y 6+2+3+2+1+`discount` 2+check 1 = 17; x follows `f`, `k` too = 21.
- discount: y 6+2+3+2+untold 100 1+check 1 = 15; x follows `g`, `f` (with its name), `k` = 22.
- tax: y 6+2+3+2+untold 8, 100 2+check 1 = 16; x follows `g`, `f`, `h` = 23.
- total: y 6+2+3+check 1 = 12; x follows `g`, `f`, `h`, `k` = 21.

### 46 (whole codebase) x 213, y 182

The sides fix different facts: x writes each zone's four prices, y a zone rate times a weight band. Jobs: rate, band (y's two; x does them as one, in each zone function, so two readers both sides). Entry `shipping`.

- rate, band in x: each `shipping` 1+3 arms+3 names, follows all three zone parts (both jobs run there) 3x(1+4), untold 3 thresholds and 12 prices 15, the band rule again in two parts 2 = 39 each (78).
- rate in y: `shipping` 1+7 arms+untold 1.0, 2.5, 4.0 3+check `band` 1 = 12. band: 1+7+untold 7+check `rate` 1 = 16.
- thresholds 1, 5, 20: x each three parts 3x5+untold 1 = 16 (48); y `shipping` 1+7+1 = 9 (27).
- y's rates: x reads the zone part that decides each, 5 (15); y 9 each (27).
- y's bands, x's domestic prices: x `domestic` 1+4+1 = 6 (24); y 9 each (36).
- x's europe and world prices (8): x each its part 6 (48); y reads `shipping`, which decides each, 1+7 = 8 (64).

### 47 (library) x 47, y 31

Jobs: unit, counted (separate parameters: two jobs both sides). Facts: 8, 9, 6; 12, 1.

- unit: x `price` 1+4 arms+untold 3+local `counted` 1 = 9; y `unit` 1+2+3 = 6.
- counted: x 1+4+untold 2+local `unit` 1 = 8; y 1+2+2 = 5.
- facts (5): x each 1+4+1 = 6 (30); y each 1+2+1 = 4 (20).

### 48 (whole codebase) x 62, y 65

Jobs: parse, conversion, area, perimeter, diagonal; `describe` carries each measure's fixed text (3 pieces). Entry `describe`. Facts (25.4, unit texts) read the same: left out.

- conversion: x `describe` 1+3+4 names, follows `parse` 1+3 pieces, `Sheet`, `to_mm` 2, follows `to_mm` 1+2, untold 25.4 1 = 18; y `describe` 1+3+4, follows the three measures (conversion runs there) 3x2, `to_mm` 1, follows 1+2, untold 1 = 19.
- parse: x 1+3+4, `parse` 1+3, `Sheet`, `to_mm` 2 = 14; y 1+3+4+1+3+`Sheet` 1 = 13.
- each measure (3): x 1+3+4, follows its own 1+1 = 10; y the same and name `to_mm` 1 = 11.

### 49 (whole codebase) x 64, y 25

Jobs: other, pawn_direction, home_rank, name; x's assert is a piece of each. Facts: the player code, the names, rank 7, the directions.

- other: x 1+assert 2 arms+1, untold code 1, the assert again in three parts 3 = 8; y 1+2 arms = 3.
- pawn_direction: x 1+2+1+untold code, direction 2+3 = 9; y 1+2+untold 1 = 4.
- home_rank: x 1+2+1+untold code, 7 2+3 = 9; y 1+2+untold 0, 7 2 = 5.
- name: x 1+2+1+`NAMES` 1+tuple position 1+3 = 9; y 1+1 = 2.
- code: x `Player` 1, four asserting parts 4x(1+3), untold 1 = 18; y `Player` 1.
- names: x `NAMES` 1; y `name` 1+1 = 2. 7: x 1+3+1 = 5; y 1+2+1 = 4. directions: x 5; y 4.

### 50 (library) x 23, y 17

Job: price (letter and parcel differ only in constants: one job). Entry x `postage`, y `letter` (first). Facts: 90, 3, 50, 2.

- price: x `postage` 1+2 arms+untold 4 = 7; y `letter` 1+1+untold 2, the rule again in `parcel` 1 = 5.
- facts (4): x each `postage` 1+2+1 = 4 (16); y each its part 1+1+1 = 3 (12).

### 51 (whole codebase) x 28, y 35

y also takes str and None. Jobs: link, display name, load; `mention` is glue. Entry `mention`. Facts: "/u/", "nobody", "" (the empty link).

- link: x `mention` 1+glue 1+2 names, follows `link` 1+1 = 6; y the same with 2 arms = 7.
- display name: x 4, follows `display_name` 1+1+`load` 1 = 7; y 4+1+2+1 = 8.
- load: x 4+`display_name` 1+1+1, follows `load` 1+1 = 9; y 4+1+2+1+1+2 = 11.
- facts (3): x each its part 1+1 = 2 ("nobody" read at `display_name`, which decides it); y 1+2 = 3.

### 52 (whole codebase) x 0, y 0

`match` against an if-chain in `summary`: 3 cases or 3 arms, the count work outside either way, `count` a local either way (the `case count` capture binds it). Every reader reads the same.

### 53 (whole codebase) x 22, y 15

Jobs: address label, zone test, greeting (same, left out); `shipping_label` and `deliverable` are glue. Fact: the address format.

- address label: x `shipping_label` 1+1+names `Address.label`, `Customer.label` 2, follows both 2+2, the format again in `Customer.label` 1 = 9; y 1+1+2+2+2 = 8.
- zone test: x `deliverable` 1+glue 1+names (two `in_zone`s) 2, follows both 2+2, the rule again 1 = 9; y 1+1+1, follows 1+1 = 5.
- format: x two parts 2+2 = 4; y 2.

### 54 (library) x 21, y 18

Jobs: refund, shortfall (each clamps its own value). Fact: the floor 0.

- refund: x `refund` 1+2 arms+1+untold 0 1, the clamp again in `shortfall` 1 = 6; y `refund` 1+1+name `at_least_zero` 1, follows 1+2+untold 1 = 7.
- shortfall: x 6; y 7.
- 0: x `refund` 1+3, `shortfall` 1+3, untold 1 = 9; y `at_least_zero` 1+2+1 = 4.

### 55 (whole codebase) x 87, y 63

Jobs: username check, display-name check, tag check (y's three; x does them as one `check` under flags: three readers both sides). Entry `profile`. Facts: the six bounds, "-".

- each check: x `profile` 1+glue 1+4 names, follows its `check_*` 1+glue 1, `check` 1, follows 1+11 pieces (strip 2, length 2, word/elif/else 3, hyphen ternary 2, letters test 2) = 21 (63); y `profile` 6, follows its own 1+2 arms (+1 strip work for display), untold bounds 2, the word rule again (username, tag) 1 = 12 each (36).
- bounds (6): x each its `check_*` 1+1 (told by keyword) = 2 (12); y each its part 1+2+untold 1 = 4 (24).
- "-": x `check` 1+11 = 12; y `check_tag` 1+2 = 3.

### 56 (whole codebase) x 0, y 0

The same code under other words (all of them say what they give); only local names differ. Every reader reads the same.

### 57 (whole codebase) x 0, y 0

Functions against methods; each reader enters `describe` (1+1+2 names) and follows their own (1+1) either way.

### 58 (whole codebase) x 31, y 12

Jobs: fetch, cache (x only; no caller turns it on), the URLs (same, left out). Entry `page`. Fact: the ttl 60.0.

- fetch: x `page` 1+1+name `fetch` 1, follows 1+7 pieces (2+2+2 arms, the get), local `fetched` 1 = 12; y 1+1+1+1+1 = 5.
- cache: x 11 (its pieces read `fetched`: no check); y enters `page`, follows `fetch`, finds none: 5.
- ttl: x `fetch` 1+7 (told by `ttl`) = 8; y reads `fetch`, which decides it, 1+1 = 2.

### 59 (whole codebase) x 20, y 10

Jobs: the entry check (x's `__post_init__`), balance, reverse, combine, describe. reverse and describe read the same: left out.

- balance: x 1+2+2 arms+1 = 6; y 1+filter 2 arms = 3.
- combine: x 1+2 arms+1+`Entry` 1 = 5; y 1+1+1 = 3.
- check: x enters `reverse` 1+1+`Entry` 1, opens the class 1 and `__post_init__` 1, two asserts 2+2 = 9; y the same entry finds none: 1+1+1+1 = 4.

### 60 (library) x 54, y 36

The rule's `postage` example. Jobs: rate, fee. Facts: 500, 7, 4; 1, 9, 0.

- rate: x `postage` 1+4+untold 3+local `fee` 1 = 9; y `rate` 1+2+3 = 6. fee likewise 9 / 6.
- facts (6): x each 1+4+1 = 6 (36); y each 1+2+1 = 4 (24).

### 61 (whole codebase) x 4, y 2

Jobs: stop, go, caution (y's three rules differ in more than text: three readers both sides), describe, and x's one-lit check. stop (2), go and caution (enter `describe` 1+3 arms+2 names, follow their own 1+1 = 8) read the same either side, since `and`/`not` is no test here: left out.

- one-lit check: x `Light` 1, `__post_init__` 1, assert 2 arms = 4; y `Light`, fields only, 1+1 = 2.

### 62 (library) x 78, y 52

The rule's `postage` example, fee with three arms. Facts: 500, 7, 4; 1, 9, 3, 5, 0.

- rate: x `postage` 1+5 arms+untold 3+local `fee` 1 = 10; y `rate` 1+2+3 = 6.
- fee: x 1+5+untold 5+local `rate` 1 = 12; y `fee` 1+3+5 = 9.
- facts: x each 1+5+1 = 7 (56); y rate's 4 each (12), fee's 5 each (25).

### 63 (library) x 49, y 32

As 54 with four clamped amounts. Jobs: refund, shortfall, days_late, overdraft. Fact: 0.

- each job: x its part 1+2 arms+1+untold 0 1, the clamp again in three parts 3 = 8 (32); y its part 1+1+`at_least_zero` 1, follows 1+2+untold 1 = 7 (28).
- 0: x four parts 4x(1+3)+untold 1 = 17; y `at_least_zero` 1+2+1 = 4.

### 64 (whole codebase) x 23, y 15

Jobs: area, content width, content height, fits (same, left out), scaled. Entries `area`, `fits`, `scaled`. x's tuple positions are traced facts.

- area: x 1+1+positions `[0]`, `[1]` 2 = 4; y 2.
- content width: x `fits` 1+1+2 names, follows `content_width` 1+1+positions 2 = 7; y 5. content height likewise 7 / 5.
- scaled: x 1+1+positions 3 = 5; y 1+1+name `Page` 1 = 3.

### 65 (whole codebase) x 47, y 39

Jobs: rate, billed. Entry `cost`. Facts: 2, 200, 120; 7, 1.

- rate: x `cost` 1+4+untold 3+local `billed` 1 = 9; y `cost` 1+glue 1+2 names, follows `rate` 1+2+3 = 10.
- billed: x 1+4+untold 2+local `rate` 1 = 8; y 1+1+2+1+2+2 = 9.
- facts (5): x 6 each (30); y 4 each (20).

### 66 (whole codebase) x 46, y 36

Jobs: sign, parity. Entry `describe`. Facts: "negative", "non-negative", "even", "odd", 0, 2.

- sign: x `describe` 1+4 arms+untold 0 1+local `parity` 1 = 7; y `describe` 1+glue 1+2 names, follows `sign` 1+2+1 = 8. parity likewise 7 / 8.
- texts (4): x 1+4 = 5 each (20); y 1+2 = 3 each (12). numbers (2): x 6 each; y 4 each.

### 67 (library) x 2, y 3

Job: label. The " x " text reads the same: left out.

- label: x 1+1 = 2; y 1+1+unannotated `order` 1 = 3.

### 68 (whole codebase) x 44, y 28

x passes each coordinate apart, so its midpoint, scale and distance are two jobs and glue (the halves read different values); y's are one job on the points: two readers each, both sides. norm is glue in x and reads the same: left out. Entries `midpoint`, `scale`, `nearest`.

- midpoint, each coordinate: x 1+2 pieces+names `X`, `Y` 2 = 5 (10); y 1+1+`Point` 1 = 3 (6).
- scale, each coordinate: x 5 (10); y 3 (6).
- distance, each coordinate: x `nearest` 1+1+`distance` 1+positions `p[0]`, `p[1]` 2+unannotated lambda `p` 1, follows 1+2 = 9 (18); y 1+1+1+1, follows 1+1 = 6 (12).
- nearest: x 1+1+1+2+1 = 6; y 4.

### 69 (whole codebase) x 0, y 0

The same code in reverse order; layout is not counted.

### 70 (library) x 0, y 0

y adds `schedule`, glue whose fixed texts " L" and " h" are work on water's and light's values. Readers of those jobs enter at `water` and `light`, which do no other job, the same on both sides; the unit texts' readers read 3 either side (y `schedule` 1+2 pieces; x, which writes none, the same entry). All left out.

### 71 (whole codebase) x 23, y 38

y quotes only some fields, and inline. Jobs: quoting, the row join. Entry `contact_row` (first of three alike). Facts: the characters that call for quotes, the doubled-quote escape, ",".

- quoting: x `contact_row` 1+glue 1+`row` 1, follows 1+1+`quoted` 1, follows 1+2 arms = 9; y `contact_row` 1+2 arms+1+`row` 1, quoting again twice in `note_row` 2 = 7.
- join: x 1+1+1, follows `row` 1+1+`quoted` 1 = 6; y 1+3+1, follows 1+1 = 7.
- trigger characters, escape: x `quoted` 1+2 = 3 each; y `contact_row` 1+3, `note_row` 1+5, second writing there 1 = 11 each. ",": 2 either side.

### Judgment calls

1. Tests. An if/elif/else chain is one arm per branch, an `if` with no `else` two; a chain of `if ...: return` is read as if/elif/else (02's `grade` is 5 arms, not 8). try/except is a test, one arm for the body and one per handler. Loops are not tests. `and`/`or`/`not` are not tests (decisive in 61, 26). A comprehension or generator filter is two arms; an `assert` is two; a `match` is one arm per case; a comparison used as a number (39's `0.1 * (total > 100)`, `"s" * (count != 1)`) is two.
2. Names read. Package functions, methods, classes where called or constructed (not in annotations), module constants and enum members, each once per reader; fields of a value or of `self` are not names. Two methods sharing a name (53's two `label`s) are two names.
3. Names that say what they give: every word name, `get`, `send`, `fetch` and `label` included; only 45's letters fail, so only there are names followed for that reason. 45's letter fields are not counted (fields are not names).
4. Untold facts, for a job reader: bare numbers in the pieces of the reader's own job, 0 included where it is a policy value (floors, thresholds, freezing). A number is told by its part's name (08's `half`), a keyword argument (55), a parameter it defaults (`attempts`, `ttl`), or a unit key beside it (07). String literals are not untold. In 46 x, where every arm does both jobs, both readers take all fifteen numbers; in 34 x, where each stage has its own test, each reader takes only its stage's.
5. Traced facts: string keys into dicts built in the package (22); string literals one part hands another to compare (06's sizes, 29's modes in x where no Literal tells them, 31's `f"to_{fmt}"`, 32's "add", 40's money keys); keys of outside mappings (config, env) are not traced. Indexing a tuple by position (64, 49's `NAMES[player]`, 12/20's zip of parallel tuples) is traced. Unpacking a function's tuple result into names is not, following the `prepare` example (6, not more).
6. A dummy argument passed to fill a slot the caller ignores (28's `""` and `{}`, 41's `""` and `0.0`) is one untold fact for that reader.
7. Restatements are counted only for the reader's own job's rule or fact, +1 for each other place. A sibling that differs only in fixed text counts as a restatement where the template is the same (09's labels, 13's notifiers, 50's two prices).
8. The locals check is for job readers only, and in a part they came to for a piece; `_` is not checked. Locals assigned only by a call the reader follows are theirs.
9. Fact readers: a module-level scalar is 1; a module-level table is 1 and its entries (02's `RULES`, 07's `UNITS`); a fact written in several parts reads each part with its pieces, +1 for a second writing in the same part, and the untold value once.
10. Fact identity: each value with its own meaning is its own fact (13's 60 and 57, 19's 249 and 250, 09's 32 offset and 32 F freezing, 24's price 4 and threshold 4). Colour names (12, 18, 20) are identifiers of cases, not facts; 49's player code is a fact in x, where 0 and 1 stand for the players; output texts are facts.
11. Entry ties: the part where the job runs most fully (07's `retry_delay`), then the first in the file.
12. A job only one side does: on the other side its reader enters the same entry and reads what is there (12, 32, 58, 59). A check reached only by constructing a class nothing in the package constructs is entered at the class (20, 61).
13. A fact only one side writes: the other side reads the part that decides it (09's 212, 29's error text, 40, 46, 51, 58), or, where nothing does, the same entry (70).
14. A class with its fields is one part and each method its own; following a constructor into `__post_init__` opens two parts (18, 20, 59, 61).
15. Glue: formatters that only join results are glue, as in the `prepare` example (17, 19, 41's alarm/forecast texts are their values' work). 01's `Client.__init__`, 05's conversions and `distance`, 31's dispatch and 51's `mention` are glue.
16. Jobs split across sides: 27's clamp, selected by the `floor` flag, is a job of its own rather than part of the net (the flag is not common data); 36's flag-selected formats are two readers both sides; 46's x does rate and band as one job in each zone function; 55's three checks are three readers though x's callers differ only in arguments; 61 y's stop/go/caution are three rules, so three readers both sides.
17. 01: path and retry are two jobs (the path is passed on to a call); the three path texts are three facts.
18. 26 and 51 differ in behaviour (y does more); counted as written.
19. 70: y's `schedule` adds no reader, since its fixed texts are water's and light's work and those readers enter at `water` and `light`.
20. 52 and 69: a `case count` capture is a local like `count = ...`; definition order is layout.
Not a judgment call, for reading the counts: they are with identical readers left out of both sides wherever notes say so; each pair's two numbers are comparable, not its totals across pairs.

### On the rule

- Facts carry most of the weight in the larger pairs (13, 24, 34, 46) and the rule gives no test for when two writings are one fact (46's prices against rates times bands; 13's 60 and 57) or for when a value is "told". Changing either moves those pairs by dozens.
- No entry is given for a job or fact that one side lacks (12, 32, 58, 59, 70); I made the reader enter the same place and read what is there.
- "Pieces that differ only in fixed text or constants are one job" and "each other place a rule they read is written again" pull against each other for sibling functions (09, 13, 50): one job, but is the sibling a second writing? I counted it as one.
- "A clamp testing it is part of the job on that value" fights a flag that selects the clamp (27), and the structure rule's "a parameter that only selects which job runs is not common data".
- The locals rule has no clear meaning in a part the reader passes through only to follow a call, and no tie rule is given for entries.

## Counter 2

# Reads counts, out-2

Conventions used throughout (see "judgment calls" for why):

- Arms: `if` with or without `else` = 2; `if/elif/else` = one per branch; a
  conditional expression = 2; `try/except` = 2; a comprehension or generator
  filter `if` = 2. A loop is not a test.
- Pieces outside any test: 1 per job whose work sits there. A statement that
  only calls a package part, passes, or returns results is glue; a part with
  only glue counts 1.
- Names: each distinct package-defined function, class, method or module
  constant referenced in an opened part, once per reader. Field reads on a
  package dataclass or `self` are not counted as names.
- Facts: each value counted separately; a module-level name holding it (even
  a table) costs its fact reader 1.
- Counts are whole counts for the readers listed; readers whose reading is
  identical on both sides are left out where noted.

### Pairs

### 01 (whole codebase)
Jobs: path (the three getters differ only in fixed text), retry. Facts:
attempts 3; path texts `/users/`, `/orders/`, `/invoices/`.
- path: x enters get_user: part, piece, name `client.get` = 3. y get_user:
  part, 3 pieces (try, except, raise), names `client.get`, `ATTEMPTS`, path
  written twice in the part (1), retry loop written again in two getters (2) = 9.
- retry: x get_user (3) + follows `get` into Client.get (1, try, except,
  raise 3) = 7. y as path reader = 9 (Client.get not followed: job not there).
- attempts: x Client.__init__ part + glue piece = 2; y `ATTEMPTS` = 1.
- each path text: x getter part + piece = 2; y part + 3 pieces + second
  writing = 5. Three texts: 6 / 15.
x 18, y 34.

### 02 (whole)
Job: grade. Facts: 4 thresholds, 5 letters.
- grade: x part + 4 ifs x 2 arms + trailing return = 10; y grade part, filter
  2 arms, name `RULES`, follows it (part + 5 entries) = 10.
- each of 9 facts: x grade part + 9 pieces = 10; y `RULES` = 1.
x 100, y 19.

### 03 (whole)
Jobs: total, largest, joined. Fact: `", "`.
- total: x 2; y 2. largest: x 2; y part + if 2 arms + outside work = 4.
  joined: x 2; y 4. Separator fact: x 2; y 4.
x 8, y 14.

### 04 (whole)
Job: tax. Fact: rate. As the rule's `price` example.
x 3+1 = 4, y 3+3 = 6.

### 05 (whole)
Jobs: add (translate), subtract (displacement), length, mean (centroid);
to_vector/to_point and distance are glue. Roots: distance, centroid.
- subtract: x/y enter distance (part, glue 1, names length+displacement 2),
  follow displacement (1, piece 1, constructor name 1) = 7 / 7.
- length: 6 / 6.
- add: x centroid part, piece, names Point, translate, to_vector, Vector,
  to_point (5), follow translate (part, piece, Point) = 10; y centroid part,
  piece, names Vec2, translate, follow translate (3) = 7.
- mean: x 7; y 4.
x 30, y 24.

### 06 (whole)
Jobs: tier, price (base and express multiplier test the same base). Facts:
thresholds 1, 10; labels small/medium/large; bases 4, 9, 20; express 2.
- price: x price part + 3 arms + 2 arms + name tier = 7; y lambda part + 4
  arms + 2 arms + multiply outside 1 + name tier = 9.
- tier: enter price (only root) and follow tier: x 7 + 1 + 5 (if, if, return)
  = 13; y 9 + 1 + 4 = 14.
- tier facts (5): x 6 each; y 5 each. Base prices (3): x 6 each; y 8 + 1
  untold (bare number in a ternary) = 9 each. Express 2: x 6 + 1 untold = 7;
  y 8 + 1 = 9.
- String keys compared in price cancel.
x 75, y 84.

### 07 (whole)
Jobs: get (config lookup; getters differ only in key text), parse
(duration). Facts: s=1, m=60, h=3600; three keys.
- parse: x enters retry_delay (where the parse runs): part, 3 arms, lookup
  work 1, name seconds, key 1, follows seconds (part, piece), m/h parse
  written again in session_lifetime (1) = 10; y enters timeout: part, piece,
  name, key, follows seconds (part, piece, name UNITS) = 8.
- get: x timeout 4; y timeout 4.
- m, h: x written in two parts each (part + 4 pieces) = 10 each; s: 2; y
  UNITS 1 each.
- keys: x timeout 2, retry_delay 5, session_lifetime 5; y 2 each.
x 48, y 21.

### 08 (library)
Job: divide (half/tenth differ only in constants); deposit, tip are glue.
Facts: 2, 10.
- divide: x half 2; y share 2.
- 2 and 10: x half/tenth part + piece = 2 each; y deposit/tip part + glue 1 +
  untold bare argument 1 = 3 each.
x 6, y 8.

### 09 (whole)
Jobs: convert, boils, freezes, label (the two x labels differ only in fixed
text). Facts: offset 32, ratio 5/9, boiling point, freezing point, "C", "F".
- convert: x 3 (part, piece, Celsius); y part, 2 arms, Temperature = 4.
- boils: x 2; y part, 2 arms, boiling point written again in F (1) = 4.
  freezes the same: 2 / 4.
- label: x 2; y part, 2 arms, format work = 4.
- facts: x 2 each (6 facts = 12); y conversion/boil/freeze 3 each, C and F
  4 each = 20.
x 21, y 36.

### 10 (whole)
Jobs: person, address, order, fields (split and strip, one job in x's
split). Fact: separator, same both sides.
- each record reader: x part, piece, names split + record class = 4; y the
  same plus the strip comprehension written again in two other parts (2) = 6.
- fields: x person 4 + follows split (part, piece) = 6; y 6 + 2 = 8.
x 18, y 26.

### 11 (whole)
Jobs: gross, vat, net_of. Fact: rate.
- each job: x part, piece, `VAT_RATE` = 3; y part, piece, untold 0.2, rate
  written in two other places (2) = 5.
- rate: x 1; y three parts x (part, piece, untold) = 9.
x 10, y 24.

### 12 (whole)
Jobs: decode (x's `colour`), test (stop/go/caution, differ only in text),
describe. Facts: colour texts.
- decode: x enters stop (part, piece, name colour), follows colour (part,
  filter 2 arms, unpack 1, name COLOURS, untold zip position 1) = 9; y does
  not do it: 0.
- test: x stop part, piece, colour = 3; y 2.
- describe: 6 / 6.
- each colour text: x COLOURS 1 + stop-like part 2 = 3; y 2. (x 9, y 6)
x 27, y 14.

### 13 (whole)
Jobs: summary (truncate, subject), body; on x's notify_* they are two jobs,
on y's notify one (team's fields join them), so both sides have both
readers; event texts of on_refund/on_ticket/on_failed_login (3); send same
both sides. Facts: 60, 57, "...", signature, 3 team names, 3 addresses,
subject prefix form.
- summary: x on_refund (part, piece, notify_billing), follows (part, 2 arms,
  2 outside pieces, name send), local `body` check 1, truncation, subject and
  body written again in two parts each (6) = 16; y on_refund (part, piece,
  notify, BILLING), follows notify (part, 2 arms, 1 outside, send) = 9.
- body: x 16 (local `summary` check instead); y 9.
- each event job: x 3; y 4 (extra team name).
- 60, 57, "...", signature, prefix form: x three parts x 5 = 15 each; y
  notify 4 each. Team names and addresses: x 5 each; y 1 each.
x 146, y 56.

### 14 (whole)
Jobs: base (axles), adjust (hour), one job in x's toll, two in y. Facts:
2, 8, 4, 6, 2.
- base: x toll part + 4 arms = 5; y toll (part, glue, 2 names), follows base
  (part, 2 arms) = 7. adjust: 5 / 7.
- facts: x 5 each (25); y 3 each (15).
x 35, y 29.

### 15 (whole)
Jobs: usage, connection (x's with_connection tests zone and works on amount:
one job). Facts the same reading on both sides.
- usage: 7 / 7; connection: 7 / 7.
x 14, y 14.

### 16 (library)
Jobs: celsius, shout. Facts: 32, 5/9, "!".
- each job: x 2; y prepare part + 2 pieces = 3. Facts: x 2 each; y 3 each.
x 10, y 15.

### 17 (whole)
Jobs: celsius, shout (formatters hold only glue, per the rule's example).
Facts: 32, 5/9, "!", three format texts.
- celsius, shout: 6 each both sides (the rule's example).
- 32, 5/9, "!": x prepare part + 2 pieces = 3 each; y 2 each. Format texts:
  2 each both sides.
x 27, y 24.

### 18 (whole)
Jobs: advance, may_go, describe; y also validates (`__post_init__`).
- advance: x part + 3 arms = 4; y the same + names GREEN, YELLOW, RED = 7.
- may_go 2/2, describe 4/4.
- validate: x 0 (not done); y Light 1 + `__post_init__` (part, 2 arms) = 4.
x 10, y 17.

### 19 (library)
Jobs: cups, heading (formatters are glue). Facts: cup size (250, and 249
as its second writing), ":"; format texts the same both sides.
- cups, heading: x enter portion (part, 2 pieces) = 3 each; y own part 2 each.
- cup size: x portion part, 2 pieces, second writing 1, untold 1 = 5; y 4.
  ":": x 3; y 2.
x 14, y 10.

### 20 (whole)
Jobs: decode and validate (one job in x's `colour`, the unpack checks
exactly one; separate in y's `__post_init__`), test (stop/go/caution),
describe. Facts: colour texts.
- decode: x 9 (as pair 12); y does not decode: 0.
- validate: x the same path = 9; y Light + `__post_init__` (part, 2 arms) = 4.
- test: x 3; y 2. describe 6/6.
- colour texts: x 3 each; y Light 1 each (field decides it).
x 36, y 15.

### 21 (library)
As pair 04, sides swapped: x 3 + 3 = 6; y 3 + 1 = 4.

### 22 (whole)
Jobs: hire, payroll, managers, describe.
- hire: x 2; y + name Employee = 3. payroll: x 2 + untold key = 3; y 2.
  managers: x part, 2 arms, key = 4; y 3. describe: x 2 + 2 keys = 4; y 2.
x 13, y 10.

### 23 (whole)
Jobs: read (copy lines), redact, audit, leaked, append (same both). Facts:
SECRET (module-level both), "***", "\n".
- redact: x export (part, piece, SECRET, read) = 4; y export (part, glue 1,
  read), follows read (part, 2 arms, SECRET) = 6.
- read: x enters audit (part, 2 arms, read), follows read (part, piece) = 6;
  y audit (4), follows read (part, 2 arms, SECRET) = 8.
- audit 4/4, leaked 4/4, append 2/2, SECRET 1/1, "\n" 2/2.
- "***": x export 2; y read 3.
x 25, y 30.

### 24 (whole)
As pair 14 with three arms each. Jobs base, adjust. Facts: 4, 12, 2, 8, 4
(base) and 6, 2, 17, 2 (adjust).
- base, adjust: x toll part + 6 arms = 7 each; y toll (4) + follow (part,
  3 arms) = 8 each.
- facts: x 7 each (9 facts, 63); y 4 each (36).
x 77, y 52.

### 25 (library)
Jobs celsius, shout. Facts 32, 5/9, "!".
- each job: x enters prepare (part, 2 pieces) = 3; y 2.
- facts: x 3 each; y 2 each.
x 15, y 10.

### 26 (whole)
One job, parse (every piece works on arg/options). Facts: "v", "f", "o",
"-".
- parse: x part, 5 cases, outside work 1, name Options = 8; y part, if 2
  arms, 4 cases, outside 1, Options = 9.
- facts: x parse part + 6 pieces = 7 each; y 8 each.
x 36, y 41.

### 27 (library)
One job, balance: the clamp tests the balance, so it is part of that job,
and the prefixes are fixed text on it. Facts: floor 0, "balance: ", "net: ".
- balance: x enters balance (part, subtraction 1, if 2 arms) = 4; y enters
  spendable, the public part doing the whole job (part, 2 arms, name balance,
  follows it (part, piece), clamp written again in statement 1) = 7.
- floor 0: x balance 4; y spendable 3 + statement 4 = 7. "balance: ": x 2;
  y 4. "net: ": 2/2.
x 12, y 20.

### 28 (whole)
Jobs: port (with serve's fixed text), greeting. Facts: "PORT", "8080",
"Hello, " (and "listening on", same both).
- port: x serve (part, piece, setup), follows setup (part, 2 pieces) = 6;
  y serve (part, piece, read_port), follows (part, piece) = 5.
- greeting: x welcome (part, glue, setup), follows (part, 2) = 6; y 5.
- facts: x setup part + 2 pieces = 3 each; y 2 each.
x 23, y 18.

### 29 (whole)
One job, rounding. Facts: 100, "up", "down", the unknown-mode error.
- rounding: x quote (part, glue, name, untold mode string), follows
  round_price (part, 2+2 arms, raise 1) = 10; y quote (4), follows (part,
  2 arms, trailing return 1) = 8.
- 100: x round_price 6 + second writing 1 = 7; y 4 + 1 = 5. Error: x 6; y
  round_price decides it, 4. "up": x round_price 6 + quote 2 = 8; y 6.
  "down": x 6; y 4.
x 37, y 27.

### 30 (library)
Jobs rate, fee. Facts: 2000, 500, 12, 7, 4, 1, 3, 9, 5, 0.
- rate: x postage (part, 6 arms, local `fee` check) = 8; y rate (part, 3
  arms) = 4. fee the same: 8 / 4.
- facts: x postage 7 each (70); y own part 4 each (40).
x 86, y 48.

### 31 (whole)
Jobs csv, json; export only selects (its arms are glue).
- csv: x export (part, 2 arms, names to_csv, to_json, untold mode string),
  follows to_csv (part, piece) = 8; y export (part, dispatch piece 1, untold
  mode string and untold constructed name 2), follows to_csv (2) = 6.
- json: 8 / 6.
x 16, y 12.

### 32 (whole)
Jobs: add, subtotal, registry (x only); total and with_shipping are glue.
- add: x with_shipping (part, glue, apply, total, untold "add" key), follows
  apply (part, piece, OPERATIONS), OPERATIONS (1, glue 1), _add (part, piece,
  register) = 13; y with_shipping (part, glue, add, total), follows add
  (part, piece) = 6.
- subtotal: x with_shipping 5, follows total (part, piece, apply, subtotal),
  subtotal (part, piece) = 11; y 4 + total (part, piece, add, subtotal) +
  subtotal (2) = 10.
- registry: x with_shipping 5, apply 3, OPERATIONS 2, register (part, glue),
  put (part, piece) = 14; y 0.
x 38, y 16.

### 33 (library)
`__all__` does not decide entry, so the sides read alike. Jobs late_fee,
replacement 3 each; six facts 3 each.
x 24, y 24.

### 34 (whole)
Jobs heat, soak, cool, finish (one chain in x's firing; four parts in y).
Facts: 12 numbers.
- each job: x firing part + 8 arms = 9, plus locals the job's pieces neither
  read nor assign (heat 2, soak 1, cool 1, finish 2); y firing (part, glue,
  4 names), follows its own (part, 2 arms) = 9.
- facts: x firing 9 each (108); y own part 3 each (36).
x 150, y 72.

### 35 (library)
Job is_bulk; fact 100.
- is_bulk: x 2; y 2 + unannotated parameter 1 = 3. 100: 2/2.
x 4, y 5.

### 36 (whole)
Jobs html, text (one job in x's report, all pieces build `lines`; two parts
in y). Facts: three html templates, "Region", "Amount", "Total", widths 10
and 8 (each written three times in a part), "\n".
- html: x dashboard (part, glue, report), follows report (part, header 2
  arms, row 2 arms, total 1, footer 2 arms) = 11; y dashboard (3), follows
  html_report (part, piece), total and join written again in text_report
  (2) = 7. text the same: 11 / 7.
- facts: x report 8 each, widths +2 each; y own part 2 each, widths +2,
  "\n" in both parts 4.
x 98, y 38.

### 37 (whole)
Jobs label, can_cancel. Facts: codes 1, 2, 3; three label texts.
- label: x part, 3 cases, Status = 5; y part, 4 cases, 3 untold numbers,
  pending code written again in can_cancel 1 = 9.
- can_cancel: x part, piece, Status = 3; y part, piece, untold 1, written
  again in label 1 = 4.
- codes: x Status 1 each; y label 6 each, and 1 also in can_cancel 3.
  Label texts: x 4 each; y 5 each.
x 23, y 49.

### 38 (whole)
Jobs packing, carriage. Facts 3, 5, 2, 100, 12, 4.
- each job: x delivery part + 4 arms + local of the other job 1 = 6; y
  delivery (part, glue, 2 names), follows own (part, 2 arms) = 7.
- facts: x 5 each; y 3 each.
x 42, y 32.

### 39 (whole)
Jobs discount, items. Facts 0.1, 100, 0.05, " item", "s".
- discount: x part, piece, bare rates 0.1 and 0.05 untold 2 = 4; y part,
  2+2 arms, outside 1 = 6.
- items: x 2; y part + 2 arms = 3.
- 0.1, 0.05: x 3 each; 100: x 2; y 6 each. " item": x 2; y 3 + second
  writing 1 = 4. "s": x 2; y 3.
x 18, y 34.

### 40 (whole)
Jobs price, place, round (cents), encode; shop_json is glue. Facts: 2
places, which keys are money.
- round: x shop_json (part, glue, 3 names), follows encode (part, piece,
  rounded), rounded (part, 4 arms, MONEY, untold string keys 1) = 15; y
  shop_json 5, follows price_json (part, piece), rounding written twice 1 = 8.
- price: x 7; y 8 (same second writing). place 7/7. encode: x 8 (also names
  rounded); y 7.
- 2 places: x rounded 5; y price_json 3. Money keys: x MONEY 1; y 2.
x 43, y 35.

### 41 (library)
Jobs celsius, shout (forecast and alarm add fixed text to them). Facts 32,
5/9, "!" (other texts equal).
- each job: x enters prepare (part, 2 pieces) = 3; y own part 2.
- facts: x 3 each; y 2 each.
x 15, y 10.

### 42 (whole)
Jobs check, move (two parts in x, one job in y's transfer: the check tests
the balance it moves). The three callers differ only in names.
- check: x pay_bill (part, 2 arms, InsufficientFunds, transfer), check
  written again in two callers (2) = 7; y pay_bill (part, glue, transfer),
  follows transfer (part, 2 arms, outside 1, InsufficientFunds) = 8.
- move: x 7 + follows transfer (part, piece) = 9; y 8.
x 16, y 16.

### 43 (whole)
As pair 38. Jobs tier, joining; facts 12, 30, 18, 1, 15, 0.
- each job: x 6 (part, 4 arms, other job's local); y 7. Facts x 5, y 3.
x 42, y 32.

### 44 (whole)
One job, cost (fee and weight both read `rate` and `parcel`); total is
glue.
- cost: x total (part, glue, cost, 2 unannotated parameters), follows cost
  (part, 2 arms, outside 1, 2 unannotated) = 11; y the same without the
  four = 7.
x 11, y 7.

### 45 (whole)
Jobs line total, subtotal, discount, tax, total, summary (m/total and
g/subtotal hold only glue). Facts 8, tax 100, percent 100, three texts.
- x: every name is a letter, so every reader follows every call: n (part,
  3 arms, count work, m) 6, m (part, glue, g, h, k) 5, g 3, h 3, k 2, f 2,
  untold 8 and percent 100 in k and h (2) = 23 per reader, plus local `y`
  check for the five readers not after the summary: 6 x 23 + 5 = 143.
- y: summary 6; total 6 + total (part, glue, 3 names) + local `count` 1 =
  12; tax 12 + tax (part, piece, untold 8) = 15; discount 12 + 2 = 14;
  subtotal 12 + (part, piece, line_total) = 15; line_total 15 + 2 = 17 = 79.
- facts: percent 100 x 3 (untold under field `c`), y 2; others equal (8: 3,
  tax 100: 3, texts 5 each).
x 167, y 102.

### 46 (whole)
Jobs zone, band (x's three zone parts differ only in constants: one job;
y's shipping two jobs, joined by glue). Facts: thresholds 1, 5, 20; band
prices 3, 6, 12, 30 (x's domestic prices); europe and world prices (x);
rates 1.0, 2.5, 4.0 (y).
- zone: x shipping (part, if, if, return 5, three names), follows all three
  zone parts (each part + 7 pieces), thresholds written again in two parts
  (2) = 35; y shipping (part, 3 + 4 arms, local `band` 1) = 9.
- band: 35 / 9.
- facts: x thresholds three parts x 8 = 24 each; each price 8; rates read
  in the zone part deciding them, 8 each. y every fact in shipping, 8 each.
x 262, y 162.

### 47 (library)
Jobs unit, counted. Facts 8, 9, 6, 12, 1.
- each job: x price (part, 4 arms, other local) = 6; y own part 3.
- facts: x 5 each; y 3 each.
x 37, y 21.

### 48 (whole)
Jobs parse, convert (to mm), area, perimeter, diagonal (describe adds fixed
text to each). Facts equal on both sides.
- describe costs every reader 8 (part, 3 pieces, 4 names).
- convert: x describe, parse (part, 2 arms, outside 1, Sheet, to_mm),
  to_mm (part, 2 arms) = 17; y describe, area (part, piece, to_mm), to_mm
  (3), perimeter and diagonal (2 each) = 18.
- parse: x 8 + parse 6 = 14; y 8 + parse (part, 3, Sheet) = 13.
- area, perimeter, diagonal: x 10 each; y 11 each (name to_mm).
x 61, y 64.

### 49 (whole)
Jobs other, pawn_direction, home_rank, name, validate (x's assert, one rule
in four parts). Facts White, Black, directions 1 and -1, ranks 0 and 7.
- other, pawn_direction, home_rank: x part, assert 2 arms, work 1, untold
  number-for-case 1, assert written again in three parts 3 = 8 each; y part
  + 2 arms = 3 each.
- name: x 8 + NAMES + untold index = 10; y 2.
- validate: x enters other, 8; y 0 (not done).
- facts: names x NAMES 1 each, y 2 each; directions and ranks x 5 each
  (part, 3 pieces, untold), y 3 each.
x 64, y 27.

### 50 (library)
Jobs letter, parcel (one job in x: both arms work on grams). Facts 90, 3,
50, 2 (bare in both).
- each job: x postage (part, 2 arms) = 3; y own part 2.
- facts: x 3 + untold 1 = 4 each; y 3 each.
x 22, y 16.

### 51 (whole)
Jobs load, link, display_name; mention is glue. Facts "/u/", and y's ""
and "nobody".
- every reader enters mention (part, glue, 2 names) = 4.
- load: x + display_name (part, piece, load) + load (part, piece) = 9; y +
  display_name (part, 2 arms, load) + load (part, 2 arms) + `int(id)`
  written again in link 1 = 12.
- link: x 4 + 2 = 6; y 4 + (part, 2 arms) + int written again 1 = 8.
- display_name: x 7; y 8.
- "/u/": x 2; y 3. "" and "nobody": x decided in link/display_name, 2 each;
  y 3 each.
x 28, y 37.

### 52 (whole)
Pair 45's y on both sides except summary: x matches on `len(...)` with a
capture, y assigns local `count`. Summary reader 6 / 6; the five readers
passing through summary check `count` in y only (5).
x 97, y 102.

### 53 (whole)
Jobs address label, customer label, zone check; greeting same both.
Fact: the address label layout.
- address label: x shipping_label (part, piece, 2 names), Address.label
  (part, piece), layout written again in Customer.label 1 = 7; y 6.
- customer label: x 4 + Customer.label (2) + written again 1 = 7; y 4 +
  Customer.label (part, piece, address.label) + Address.label (2) = 9.
- zone: x deliverable (part, glue, two in_zone methods), follows both (2
  each), written again 1 = 8; y deliverable (part, glue, in_zone), follows
  (2) = 5.
- layout: x two parts 4; y 2.
x 26, y 22.

### 54 (library)
Jobs refund, shortfall (the clamp is part of the job on the value it
tests). Fact: floor 0.
- each: x own part (part, outside 1, 2 arms) + clamp written again 1 = 5;
  y own part (part, piece, at_least_zero), follows (part, 2 arms) = 6.
- 0: x both parts 8; y at_least_zero 3.
x 18, y 15.

### 55 (whole)
Jobs username, display name, tag checks (one job in x's check, all on
`value`; profile is glue). Facts 3, 20, 1, 50, 1, 20, "-".
- every reader enters profile (part, glue, 4 names) = 6.
- each: x + own wrapper (part, glue, check) + check (part, 11 arms: strip
  2, bounds 2, word/elif/else 3, hyphens 2, inner 2) = 21; y + own check
  (part, 2 arms, + strip 1 for display) = 9, 10, 9.
- numbers: x wrapper (part, glue) 2 each; y own check 3 (display 4). "-":
  x check 12; y 3.
x 87, y 51.

### 56 (whole)
The same structure on both sides under different, equally telling names.
x 102, y 102 (as pair 45's y).

### 57 (whole)
Jobs area, perimeter (methods in y, functions in x): 7 each on both sides.
x 14, y 14.

### 58 (whole)
Jobs fetch, cache (x only). Fact ttl 60; URLs equal.
- fetch: x page (part, piece, fetch), follows fetch (job runs there: part,
  if 2, inner if 2, get 1, if 2), local `fetched` 1 = 12; y page 3 + fetch
  (part, piece) = 5.
- cache: x page 3 + fetch 8 = 11 (no caller passes cache=True; entered via
  page anyway); y 0.
- ttl: x fetch 8; y fetch decides it, 2.
x 31, y 7.

### 59 (whole)
Jobs balance, reverse, combine, describe, validate (x's `__post_init__`).
Description texts equal.
- balance: x part, continue-if 2, if/else 2, outside 1 = 6; y part, filter 2
  = 3. reverse 3/3. combine: x part, net 1, 2 arms, Entry = 5; y 3.
  describe 4/4.
- validate: x reverse 3 + Entry 1 + `__post_init__` (part, 2 asserts x 2
  arms) = 9; y 0.
x 27, y 13.

### 60 (library)
The rule's postage example. Jobs rate, fee. Facts 500, 7, 4, 1, 9, 0.
- each: x postage (part, 4 arms) + the other job's local 1 = 6 (the example
  says 5; see judgment calls); y 3.
- facts: x 5 each; y 3 each.
x 42, y 24.

### 61 (whole)
Jobs test (stop/go/caution), describe, validate (x's `__post_init__`; y's
`and not` guards are part of each test, not tests of their own).
- test 2/2; describe 6/6; validate: x Light + `__post_init__` (part, 2
  arms) = 4; y 0.
x 12, y 8.

### 62 (library)
Jobs rate, fee. Facts 500, 7, 4, 1, 3, 9, 5, 0.
- rate: x postage (part, 5 arms, local fee) = 7; y 3. fee: x 7; y 4.
- facts: x 6 each (48); y rate's 3 each, fee's 4 each (29).
x 62, y 36.

### 63 (library)
As pair 54 with four jobs. Fact 0.
- each: x own part 4 + clamp written again in three parts 3 = 7; y 6.
- 0: x four parts 16; y 3.
x 44, y 27.

### 64 (whole)
Jobs area, content_width, content_height, fits, scaled. Margin factor 2
reads the same.
- area: x part, piece, untold positions 0 and 1 = 4; y 2.
- content_width: x fits (part, piece, 2 names), follows (part, piece,
  positions 0 and 2) = 8; y 6. content_height 8/6.
- fits 4/4. scaled: x part, piece, 3 positions = 5; y part, piece, Page = 3.
x 29, y 21.

### 65 (whole)
Jobs rate, billed. Facts 2, 200, 120, 7, 1.
- each: x cost (part, 4 arms, other local) = 6; y cost (part, glue, 2
  names), follows own (part, 2 arms) = 7.
- facts: x 5 each; y 3 each.
x 37, y 29.

### 66 (whole)
Jobs sign, parity. Facts: 0, "negative", "non-negative", 2, "even", "odd".
- each: x 6; y 7. Facts x 5 each; y 3 each.
x 42, y 32.

### 67 (library)
As pair 35: label x 2, y 3 (unannotated parameter); text 2/2.
x 4, y 5.

### 68 (whole)
Jobs norm, distance, midpoint, scale, nearest.
- norm 2/2. distance: x nearest (part, piece, distance, untold positions
  p[0], p[1]), follows (2) = 7; y 5. midpoint: x part, piece, X, Y = 4; y 3.
  scale 4/3. nearest: x 5; y 3.
x 22, y 16.

### 69 (whole)
The same code in another order (layout is not counted): as pair 45's y.
x 102, y 102.

### 70 (library)
Jobs water, light, entered at their own parts on both sides (schedule does
both). y's schedule adds facts " L" and " h", which x does not fix and no
part of x decides: 0 in x, schedule (part, 2 pieces) 3 each in y.
x 36, y 42.

### 71 (whole)
Jobs quote, join; the record rows are glue in x. Facts: the trigger set
`,"\n`, the quote character, "," (equal).
- quote: x contact_row (part, glue, row), row (part, piece, quoted), quoted
  (part, 2 arms) = 9; y contact_row (part, 2 arms, row), quote rule written
  again twice in note_row 2 = 6.
- join: x contact_row 3 + row 3 = 6; y enters order_row (join only): part,
  glue, row, row (part, piece) = 5.
- trigger set, quote character: x quoted 3 each; y contact_row 3 + note_row
  5 + second writing 1 = 9 each.
x 23, y 31.

### Judgment calls

1. Missing `premise.md`: none was missing; no call needed.
2. Locals check vs the postage example (pairs 30, 34, 38, 43, 47, 60, 62,
   65, 66): the rule's text and the `invoice` example charge a job reader
   for a local of another job in the same scope; the `postage` example (5
   per reader) does not. Went with the text (6 per reader in pair 60).
3. Locals check applied to job readers only, not fact readers, whose list
   of reads the rule gives exhaustively.
4. Arms: an if-chain of returns with no else counts 2 per `if` plus 1 for
   the trailing statement; a ternary chain counts 2 per conditional; `and`,
   `or` and loops are not tests; `try/except`, `assert` and comprehension
   filters are 2 arms.
5. Field reads (`self.x`, `p.x` on a package dataclass) are not counted as
   names; method calls and constructors are.
6. A module-level table holding a fact (RULES, UNITS, MONEY, NAMES, Status)
   costs that fact's reader 1, entries unread.
7. A value written twice within one part costs its reader 1 extra (01, 19,
   29, 36, 40, 71), as "each other place".
8. A job (or fact) one side does not do at all, with no part deciding it,
   costs that side's reader 0 (12, 18, 20, 32, 49, 58, 59, 61, 70).
9. Entry ties among roots or public parts: entered where the job is written
   out most fully (07 at retry_delay, 27 at x's balance and y's spendable,
   41 at prepare); otherwise the first in the file.
10. Pieces differing only in fixed text or constants as one job: 01's
    getters, 07's getters, 08's half/tenth, 09's labels, 13's notify_*, 46's
    zone tables, 64's content_width/height kept as two (they read different
    fields in y).
11. Clamp as part of the job on its value (27, 54, 63): no separate clamp
    reader.
12. Rule written again counted for every rule in a piece the reader reads,
    not only their own job's (01, 13, 36, 42).
13. Untold: string keys, tuple positions and bare numbers counted once per
    distinct key or position per reader; a bare constant passed as a
    positional argument (08) counted untold; mode strings compared or passed
    (29, 31) counted 1; 31's built name `to_{fmt}` 1 more.
14. 46's facts: x's domestic prices taken as the same facts as y's bands;
    europe and world prices and y's three zone rates each a fact read on the
    other side in the part that decides it.
15. 58: no caller turns the cache on; its reader still enters page and reads
    fetch.
16. 45: every name in x is a letter, so every reader follows every call; the
    field `c` makes the percent 100 untold in x.
17. 18, 20, 59, 61: `__post_init__` validation entered via the class (1)
    since nothing in the package calls it.

### On the rule itself

- The `postage` example contradicts the locals amendment (judgment 2), and
  pair 60 is that example, so the two readings will disagree there.
- Facts dominate the totals wherever a side writes many constants in one
  branchy part (02, 24, 34, 46): every fact reader pays for every piece of
  the part, so the count is near (facts x pieces) and swamps job readers.
  Whether a table, a threshold and its label, or 249 beside 250 are one fact
  or several moves totals more than any design difference.
- "A part does a job where the job runs" leaves dead or flag-gated code (58)
  and implicit calls (`__post_init__`) without a defined entry.

## key.tsv

```
nn	pair	x	y
01	moves/lift-or-lower/lower-good-retries	after	before
02	moves/generalize/bad-rule-table	before	after
03	moves/lift-or-lower/lower-good-builtins	after	before
04	held-out/named-or-bare--1-site	b	a
05	moves/fold/good-point-and-vector	before	after
06	moves/re-represent/bad-functions-as-lambdas	before	after
07	moves/restrict/bad-durations-in-seconds	after	before
08	moves/equal/special-or-general--2-rules	before	after
09	moves/fold/bad-temperature-flag	before	after
10	moves/lift-or-lower/lift-bad-stripping	before	after
11	moves/degrees/bad-localized-constant-restated	before	after
12	moves/degrees/good-localized-to-eliminated	before	after
13	moves/generalize/good-one-notify	before	after
14	held-out/whole-or-split--2x2-chained	a	b
15	held-out/sum-in-composer-or-callee	a	b
16	moves/cut/good-unbundled--no-user	after	before
17	held-out/bundle-or-split--3-users-need-both	b	a
18	moves/re-represent/good-light-as-literal	after	before
19	reads-1/bundle-or-split--3-users-need-both--library	b	a
20	moves/degrees/bad-checked-to-localized	after	before
21	reads-1/named-or-bare--1-site--library	a	b
22	moves/re-represent/bad-record-as-dict	after	before
23	moves/lift-or-lower/lower-bad-redaction-in-store	before	after
24	held-out/whole-or-split--3x3-chained	b	a
25	moves/cut/good-unbundled--user-needs-both	before	after
26	moves/drop-or-defer/defer-good-combined-flags	after	before
27	moves/lift-or-lower/lower-bad-flag--2-of-3	after	before
28	moves/fold/bad-unrelated-into-one	after	before
29	moves/restrict/good-mode-as-literal	before	after
30	moves/cut/good-untangled--3x3	before	after
31	moves/re-represent/bad-dispatch-by-name	before	after
32	moves/generalize/bad-registry-of-one	after	before
33	reads-1/all-lists-three-or-one--library	b	a
34	reads-1/four-steps-whole-or-split--whole-codebase	b	a
35	moves/drop-or-defer/drop-bad-annotation--1-field	before	after
36	moves/cut/good-report-flag	before	after
37	moves/re-represent/bad-enum-as-ints	before	after
38	held-out/whole-or-split--2x2-one-record	a	b
39	moves/re-represent/bad-branches-as-arithmetic	after	before
40	moves/lift-or-lower/lower-bad-money-encoder	after	before
41	moves/cut/good-unbundled--users-need-one	before	after
42	moves/drop-or-defer/drop-bad-transfer-check	after	before
43	premise-test/whole-or-split--2x2-sum--whole-codebase	a	b
44	moves/drop-or-defer/drop-bad-annotations	after	before
45	moves/re-represent/bad-names-as-letters	after	before
46	moves/cut/bad-split-by-region	after	before
47	premise-test/whole-or-split--2x2-product--unseen-callers	a	b
48	moves/lift-or-lower/lift-good-units	after	before
49	moves/re-represent/bad-player-as-index	after	before
50	reads-1/two-functions-or-one-with-flag--library	b	a
51	moves/restrict/good-ids-as-ints	after	before
52	moves/equal/match-for-elif	after	before
53	moves/cut/good-customer-and-its-address	before	after
54	moves/equal/restated-or-shared--2-users	before	after
55	moves/degrees/bad-localized-with-flags	after	before
56	moves/equal/renamed	after	before
57	moves/equal/method-or-function	after	before
58	moves/drop-or-defer/drop-good-cache-option	before	after
59	moves/re-represent/good-entry-as-signed-amount	before	after
60	moves/cut/good-untangled--2x2	before	after
61	moves/degrees/good-restated-to-checked	after	before
62	moves/cut/good-untangled--2x3	before	after
63	moves/degrees/good-restated-to-localized--4-users	before	after
64	moves/re-represent/bad-config-as-tuple	after	before
65	held-out/whole-or-split--2x2-product	b	a
66	held-out/whole-or-split--2x2-one-parameter	b	a
67	moves/drop-or-defer/drop-bad-annotation--2-fields	before	after
68	moves/cut/bad-point-in-x-and-y	after	before
69	moves/equal/reordered	before	after
70	reads-1/with-or-without-composer--library	a	b
71	moves/drop-or-defer/defer-bad-csv-quoting	before	after
```
