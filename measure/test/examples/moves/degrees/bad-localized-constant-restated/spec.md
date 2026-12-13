# Requirements: value-added tax at 20% (`pkg.vat`)

Floats in, floats out; the rate is 20% (compare with `pytest.approx`).

- R1 `gross(net)` is `net * 1.2`.
- R2 `vat(net)` is `net * 0.2`.
- R3 `net_of(gross)` is `gross / 1.2`, the inverse of R1.

## Where the sides differ

- D1 before: the rate is a module constant, `VAT_RATE == 0.2`, which the
  three functions read.
- D2 after: the module has no `VAT_RATE`; each function holds the 0.2 itself.
