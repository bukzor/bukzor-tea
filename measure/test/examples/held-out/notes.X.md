# Counter X: judgment calls

- all pairs, untold: literals present on both sides (thresholds, prices, 32/5/9, "!") treated as cancelling even where the surrounding code differs; only literals present on one side counted.
- all pairs, choices: numeric parameters tested against thresholds (`zone`, `hour`, `guests`) are data, not selecting arguments: 0.
- `sum-in-composer-or-callee` a `with_connection`: each branch on `zone` adds its constant to `amount`; read as the `fare` case (the test works on `amount`): one job, 0. `charge` passing `usage(...)` on to a call is glue.
- `sum-in-composer-or-callee` b `charge`: `usage(...) + connection(...)` is glue: 0.
- `whole-or-split--2x2-product` b `cost`: `rate` from `guests`, `billed` from `nights`, the product is glue: two jobs, 1.
- `whole-or-split--3x3-chained` b, `whole-or-split--2x2-chained` a `toll`: the `hour` test rewrites `price`, so it works on what the `axles` branch computed: one job, 0 (the `fare` case). `whole-or-split--3x3-chained` a/04b `adjusted` likewise 0.
- `bundle-or-split--3-users-need-both` b `prepare`: celsius and shout share no value, returned as a tuple (glue): two jobs, 1. The three callers' unpack-and-format is glue: 0.
- `bundle-or-split--3-users-need-both` b untold: each `degrees, title = prepare(...)` counted as one place (position in an unpacked tuple whose positions the return type does not name): 3. Counted per unpack site, not per position; the variable names at the site not taken as naming the positions.
- `named-or-bare--1-site` a untold: bare `0.2` (a rate): 1. `named-or-bare--1-site` b names it `VAT_RATE`: 0.
- `whole-or-split--2x2-one-record` a `delivery`: packing and carriage read different fields of `order`, one value per the rule: one job, 0.
- `whole-or-split--2x2-one-parameter` b `describe`: sign and parity both read parameter `n`: one job, 0. The `tuple[str, str]` return is identical on both sides: cancels.
