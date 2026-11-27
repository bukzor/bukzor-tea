---
label: PYTHON_VALUE_IDENTITY
standing: bare
verify: >-
  (cd spikes/python-types && uv sync && uv run pytest -q tests/test_values.py) &&
  (cd spikes/python-loop && uv sync && uv run pytest -q -k DescribeIdentity)
---

# In Python a frozen dataclass is its own subscription key, with four hazards

A frozen dataclass hashes and compares by value, so a subscription value
is the key itself and the six-line key function disappears. Two classes
with equal fields stay distinct, so no `type` string is needed. Of the
TypeScript key's wrong answers (see [JSON_KEY_IDENTITY][json]) several do
not arise: `Date` and `frozenset` values compare by value, a `Map`-like
`dict` fails loudly, `BigInt` is fine, and field order does not exist.

The new failures:

- A `list`, `dict`, `set` or non-frozen dataclass field raises
  `TypeError: unhashable` at reconcile. Equality still works, so
  hand-written tests compare fine and only the runtime fails. Under
  fail-stop the program stops and its sources are torn down.
- A `NaN` field makes the value unequal to itself, so the source stops
  and restarts at every reconcile. On Python 3.13 a dataclass's equality
  compares field by field and lost the identity shortcut that a plain
  tuple keeps.
- A field whose class hashes by identity (a plain class, a fresh lambda)
  restarts the source the same way.
- `1`, `1.0` and `True` are one subscription, and `-0.0` equals `0`.

Evidence: [Q2 and D2][pt], [identity][pl].

[json]: json-key-identity.md
[pt]: ../../../../spikes/python-types/README.md#q2-and-d2-is-frozen-dataclass-hash-enough
[pl]: ../../../../spikes/python-loop/README.md#identity-the-value-is-its-own-key
