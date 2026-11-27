---
label: DATA_VALUE_DOMAIN
standing: open
why:
  - subscription-identity.md
  - ../python-implementation.md
---

# Which values may a command or subscription hold, so that equality on it is exact?

The spec's F2 says a message holds "no functions inside", and its D2
rests on structural equality. Neither says which other values are data.
Equality, logging, cloning to a worker and replay all depend on the
answer, and the spikes found that every plausible rule has values it gets
wrong. The candidates:

- [JSON-safe values][json]: only what JSON represents exactly. In
  Python, hashable frozen values, and a field that is not hashable is
  rejected loudly.
- [Cloneable values][clone]: whatever structured clone carries (`Date`,
  `Map`, `Set`, `bigint`, `undefined` fields, `ArrayBuffer`), with an
  equality written for them.

| | JSON-safe | Cloneable |
|---|---|---|
| Equality | the six-line key, exact inside the domain | a clone-aware equality nobody has written |
| `Date`, `Map`, `Set`, `bigint`, `undefined` | barred, or encoded by the author | allowed and kept distinct |
| A class instance | barred | allowed, but arrives as a plain object, silently |
| Spec A.2's `IDBValidKey` (a `Date` or `ArrayBuffer` key) | not representable | representable |
| What breaks if the rule is not enforced | wrong identity (`NaN`, `Date`, `Map`), silently | a class loses its methods, silently |
| Python | hashable frozen values, equal to JSON's role | a `Date` and a `frozenset` already compare by value; no clone concept applies |

The rows come from [the JSON key][json-f], [structured clone][clone-f],
[the key after a clone][after-f] and [Python values][py-f].

Whichever candidate wins, the check can be a runtime one that fails loudly
(Python's `TypeError: unhashable` under fail-stop does) or only a
document. The spikes built the loud one in Python only.

The domain may also differ between a subscription's request, which is
compared, and a command's payload, which is only sent. Neither spike
tested that split.

Waits on [SUBSCRIPTION_IDENTITY][identity]: a design that compares by key
or by request needs the domain only where it compares.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend
> [JSON-safe values][json]. It is the only rule whose equality is already
> written and exact, and it fits Python's hashable frozen values with the
> same loud rejection. The cost is real: spec A.2's own example sends a
> `Date` or `ArrayBuffer` as an `IDBValidKey`, which this rule bars from a
> command. That favours the split mentioned above, with cloneable payloads
> and JSON-safe subscription requests, and the user should rule on it.

## Ruling

[json]: data-value-domain.kb/json-safe-values.md
[clone]: data-value-domain.kb/cloneable-values.md
[identity]: subscription-identity.md
[json-f]: ../findings.kb/json-key-identity.md
[clone-f]: ../findings.kb/structured-clone-behaviour.md
[after-f]: ../findings.kb/json-key-after-clone.md
[py-f]: ../findings.kb/python-value-identity-hazards.md
