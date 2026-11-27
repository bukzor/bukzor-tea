---
label: SUBSCRIPTION_IDENTITY_KEYED
standing: open
why:
  - ../../findings.kb/elm-loop-keyed-identity.md
  - ../../findings.kb/effect-tea-subscription-keys.md
---

# Each subscription carries a key, and the core compares keys

The program gives every subscription a key, and a parent prefixes the
keys of a child's subscriptions so that two instances of one child differ.
The core keeps a source running while its key is listed. This is the
spec's D2 under Elm-style, and the runtime-loop spike's Elm-style variant
implements it.

What it keeps:

- Equality is never taken over a function or a request, so the domain of
  values (see [DATA_VALUE_DOMAIN][domain]) is not constrained by
  identity.
- The author decides exactly when two subscriptions are one.

What it costs:

- Two subscriptions that share a key collapse with no warning and one
  child goes deaf ([keys collapse][loop]).
- A nested child needs a prefix, which is the first-order path coming
  back into an Elm-style design ([shared source][shared]).
- Either leaf authors pick keys, and siblings collide, or `map` takes a
  key segment.
- effect-tea uses keys and adds an instance number and a generation to
  make them safe ([effect-tea][ea]).

What it would change in `SPEC.md` if chosen:

- D2: unchanged under Elm-style; under first-order, "keys are mandatory"
  replaces "no keys are needed", which weakens D1's claim that
  first-order needs no keys.
- F4: name the key as part of a subscription.

[domain]: ../data-value-domain.md
[loop]: ../../findings.kb/elm-loop-keyed-identity.md
[shared]: ../../findings.kb/request-identity-shared-source.md
[ea]: ../../findings.kb/effect-tea-subscription-keys.md
