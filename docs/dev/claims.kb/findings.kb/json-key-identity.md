---
label: JSON_KEY_IDENTITY
standing: bare
verify: cd spikes/runtime-loop && pnpm install && node --test --test-name-pattern='identity'
---

# What a sorted-JSON key says about two subscriptions, and where it is wrong

A six-line function, JSON text with the fields sorted, makes two
subscriptions the same one exactly when their data is structurally equal,
for plain JSON data. This is shorter than the spec's estimate of about 15
lines for D2. Field order does not matter (naive `JSON.stringify` would
restart the source), and a changed parameter stops the old source before
it starts the new one.

Outside JSON values the key is wrong:

- `NaN` and `null` are one key, and so are `-0` and `0`.
- Every `Date` is one key, every `Map` is one key, and every function is
  one key.
- A `BigInt` makes the key function throw.
- A field holding `undefined` is a different key from a missing field,
  which is the right answer but the opposite of what JSON would say.

Evidence: [identity, hypothesis 5][rl]. The same spike's recommendation is
to define "data" as JSON values; that is the decision
[DATA_VALUE_DOMAIN][domain], not this fact.

[rl]: ../../../../spikes/runtime-loop/README.md#answers
[domain]: ../decisions.kb/data-value-domain.md
