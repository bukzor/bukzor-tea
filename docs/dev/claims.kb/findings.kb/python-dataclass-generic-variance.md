---
label: PYTHON_DATACLASS_VARIANCE
standing: bare
verify: |
  cd spikes/python-types && uv sync -q &&
  uv run pyright probes/dataclass_variance.py | grep -q 'Type parameter "V@A" is invariant' &&
  uv run pyright --pythonversion 3.12 probes/dataclass_variance.py
---

# On Python 3.13, a generic dataclass is invariant in its parameter

Under pyright on Python 3.13, a generic frozen dataclass, or a generic
`NamedTuple`, has an invariant type parameter, so `A[int]` is not
assignable to `A[object]`. Under the same file checked as Python 3.12,
it is. Python 3.13 gives every dataclass and `NamedTuple` a
`__replace__` method that takes the field's type as a parameter, and
that makes a parameter invariant when pyright infers its variance.

The effect shows in any routed message that is itself generic: the
first-order shape's nested literal
`Tagged("Panel", Tagged("Counter", Tagged("Key", k)))` was rejected until
the core declared covariance on `Tagged` by hand. The same trap catches
any user message type that is generic.

The check runs the spike's probe twice: it fails on 3.13, and is clean
with `--pythonversion 3.12`. The probe is the unit; the spike's
first-order shape is where it bit.

Evidence: [Python types, T3][py].

[py]: ../../../../spikes/python-types/README.md#per-shape-t1-t2-t3-pyright-11414-strict-python-313
