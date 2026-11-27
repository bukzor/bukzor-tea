---
label: DATA_VALUE_DOMAIN_JSON_SAFE
standing: agent
why:
  - ../../findings.kb/json-key-identity.md
  - ../../findings.kb/python-value-identity-hazards.md
---

# Data means JSON values, and the library rejects the rest loudly

A command, a subscription and a message hold only values that JSON
represents exactly: strings, finite numbers, booleans, `null`, arrays and
objects of those. In Python the equivalent is hashable frozen values,
with `NaN` and identity-hashed fields forbidden. Under this rule the
sorted-JSON key is exact, and equality needs nothing else.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps:

- The key function stays six lines, and its wrong answers (`NaN`, `-0`,
  `Date`, `Map`, functions, `BigInt`, `undefined` fields) are outside the
  domain ([JSON key][json]).
- Python's own value equality is the key, and a field that is not
  hashable already fails loudly at reconcile ([Python values][py]).
- Cloning, logging and replay carry every value, so a command tree is
  also what a worker or a log can hold.

What it costs:

- A `Date`, `Map`, `Set`, `bigint` or `undefined` field must be encoded
  by the author. Spec A.2's `IDBValidKey` can be a `Date` or an
  `ArrayBuffer`, which this rule bars from a command unless encoded.
- A rule that is only documented fails silently; one that is enforced
  needs a runtime check, which neither spike built for TypeScript.
- Python's "the same as JSON" is looser: `1`, `1.0` and `True` still
  compare equal.

What it would change in `SPEC.md` if chosen:

- F2: replace "no functions inside" with "built from JSON values: no
  `NaN`, `-0`, `undefined` fields, `Date`, `Map` or `BigInt`; in Python,
  hashable frozen values".
- D2: say that structural equality is exact under this rule.
- A.2: either narrow `IDBValidKey` to string and number keys or say
  that other key types are encoded.

[json]: ../../findings.kb/json-key-identity.md
[py]: ../../findings.kb/python-value-identity-hazards.md
