---
label: SUBSCRIPTION_IDENTITY_REQUEST_AND_ROUTE
standing: agent
why:
  - ../../findings.kb/json-key-identity.md
  - ../../findings.kb/route-in-identity.md
  - ../../findings.kb/python-value-identity-hazards.md
  - ../../findings.kb/front-runners-in-one-core.md
  - ../../findings.kb/effect-tea-subscription-keys.md
  - ../../findings.kb/prior-art-subscription-identity.md
---

# Identity is the request plus the route, with no keys

A subscription is its request together with its whole route (its string
tags, or its constructor templates), compared by structure. No key
exists. Two children asking for the same source get two instances. In
TypeScript the comparison is the six-line sorted-JSON function, in Python
the frozen value is its own key.

> [!DRAFT] agent-authored 2026-11-27, vetoable: the front-runner.

What it keeps:

- No key to choose or clash, and no mapper to refresh: the route is data,
  so a live source never holds a stale one.
- Small: six lines in TypeScript ([JSON key][json]), none in Python
  ([Python values][py]).
- It is what effect-tea does by other means ([effect-tea][ea]), and the
  runtime-loop and constructor-tag spikes pinned it by tests
  ([route in identity][route]). It composes with the other front-runners
  in both languages, and a keyed list starts one source per row under
  it ([composition][comp]).

What it costs:

- It exists only where the route is data, so it rules out the Elm-style
  mapper in REPLY_ROUTING.
- One listener per child for the same source, and no fan-out.
- Two identical routed subscriptions collapse to one instance, so a list
  of items needs an id in each route.
- A keyed row removed and added again within one drain keeps its old
  source, because reconcile sees an unchanged request and route. A row
  that owns a device would then never be told `ready` by a new source.
  Argued, not tested; an instance number in the route would change the
  identity and fix it (STALE_CHILD_REPLIES).
- Its correctness is the correctness of equality on the request, which is
  [DATA_VALUE_DOMAIN][domain]: the JSON key misidentifies `NaN`, `-0`,
  `Date`, `Map`, functions, `BigInt` and `undefined` fields, and Python
  frozen values have hazards of their own.

What it would change in `SPEC.md` if chosen:

- D2: under first-order, "structural equality of the request and its
  route; no keys are needed", with "about 15 lines" corrected to about
  six.
- D2: delete the sentence that explicit keys are mandatory under
  Elm-style, since that is false ([shared source][shared]).

[json]: ../../findings.kb/json-key-identity.md
[py]: ../../findings.kb/python-value-identity-hazards.md
[ea]: ../../findings.kb/effect-tea-subscription-keys.md
[route]: ../../findings.kb/route-in-identity.md
[comp]: ../../findings.kb/front-runners-in-one-core.md
[domain]: ../data-value-domain.md
[shared]: ../../findings.kb/request-identity-shared-source.md
