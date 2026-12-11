# Counter Y: judgment calls

- `sum-in-composer-or-callee` a copies=1: `with_connection` writes `amount +` in both branches; one statement (`amount + fee`) could serve both, and a change to how the connection charge applies would change both. Counted as one rule stated twice. `sum-in-composer-or-callee` b states the addition once.
- `sum-in-composer-or-callee` a jobs=0: the test on `zone` works on `amount` (adds to it), as in the `fare` example; one job. `charge` only passes results on to a call: glue.
- `sum-in-composer-or-callee`, `whole-or-split--2x2-product`, `whole-or-split--3x3-chained`, `whole-or-split--2x2-chained`, `whole-or-split--2x2-one-record` untold: the bare numbers (50, 10, 200, 120, 12, 8, 4, 100, ...) appear identically on both sides, though in differently shaped lines; treated as cancelling, so 0 each side.
- `whole-or-split--2x2-product` b jobs=1: `rate` from `guests` and `billed` from `nights` share no value; the product is glue. `whole-or-split--2x2-product` a's `cost` is pure glue: 0.
- `whole-or-split--3x3-chained` b, `whole-or-split--2x2-chained` a jobs=0: the `hour` test works on `price` computed from `axles`: one job (the `fare` example).
- `bundle-or-split--3-users-need-both` b jobs=1: `prepare` returns a tuple of two computations on different parameters: two jobs and glue. The three formatters on each side only format finished results: glue, 0.
- `bundle-or-split--3-users-need-both` b untold=3: one per unpacking site `degrees, title = prepare(...)` (3 sites); nothing but each caller's own names says which position is which. Counted per site, not per position (per position would be 6). The `tuple[float, str]` return annotation was not counted as a separate place.
- `whole-or-split--2x2-one-record` a jobs=0: `order.quantity` and `order.distance` are fields of one value, so the two pieces are one job by the rule's "other value's fields" clause.
- `whole-or-split--2x2-one-parameter` b jobs=0: both pieces read the parameter `n`, so they are one job by the rule as written, though they compute unrelated facts. Moving glue check agrees (`whole-or-split--2x2-one-parameter` a's `sign(n)`, `parity(n)` each 0).
- `named-or-bare--1-site` a untold=1: `0.2` is a bare rate; `named-or-bare--1-site` b names it `VAT_RATE` (the literal at its naming site not counted).
- Choices: no call passes a selecting argument on any side; `zone`, `hour`, `guests` etc. are data compared against thresholds, not selectors.
