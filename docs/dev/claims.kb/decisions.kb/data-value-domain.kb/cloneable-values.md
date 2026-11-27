---
label: DATA_VALUE_DOMAIN_CLONEABLE
standing: open
why:
  - ../../findings.kb/structured-clone-behaviour.md
  - ../../findings.kb/json-key-after-clone.md
  - ../../findings.kb/python-value-identity-hazards.md
---

# Data means whatever structured clone carries, with an equality to match

A command, a subscription and a message may hold any value that
structured clone preserves: `Date`, `Map`, `Set`, `bigint`, `undefined`
fields, `ArrayBuffer`, and the `IDBValidKey` shapes of spec A.2. The core
needs an equality that treats them correctly, instead of the JSON key.

What it keeps:

- Every `IDBValidKey` shape crosses a worker boundary and stays itself
  ([clone][clone]).
- A `Date` or a `Set` in a subscription is distinguishable by value,
  where the JSON key calls them all equal ([key after clone][after]).

What it costs:

- A clone-aware structural equality, which nobody has written; its
  size is unknown.
- A class instance is accepted and arrives as a plain object with its
  methods gone, with no error ([clone][clone]).
- A `Date` or `Set` compares by value only if the equality is written
  for it, and a transferred buffer is detached on the sending side.
- In Python the question does not translate: a `Date` and a `frozenset`
  already compare by value, and `list` or `dict` fields are rejected by
  hashing, so the rule is JSON-safe in effect there
  ([Python values][py]).

What it would change in `SPEC.md` if chosen:

- F2: replace "no functions inside" with "structured-cloneable values";
  say that instances of classes lose their methods.
- D2: replace "about 15 lines" by a clone-aware equality, of unmeasured
  size.

[clone]: ../../findings.kb/structured-clone-behaviour.md
[after]: ../../findings.kb/json-key-after-clone.md
[py]: ../../findings.kb/python-value-identity-hazards.md
