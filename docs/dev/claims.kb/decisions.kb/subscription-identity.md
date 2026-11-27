---
label: SUBSCRIPTION_IDENTITY
standing: open
why:
  - reply-routing.md
  - ../python-implementation.md
---

# What makes two subscriptions the same one across a reconcile?

This is the spec's D2. After every drain the core compares the program's
subscriptions with the running ones, and keeps, stops or starts sources.
The question is what "the same" means, and in particular whether two
equal requests that arrive by different routes (two child counters that
both listen for key presses) share one source or get one each. The
spec's own answer depends on D1: structural equality if first-order,
mandatory keys if Elm-style. The spikes show that second half is false.

- [Keyed][keyed]: the program supplies a key for each subscription, and
  the core compares keys.
- [Request-shared][shared]: identity is the request alone, the route is
  kept out, and equal requests share one source that fans replies out to
  each route.
- [Request and route][both]: identity is the request plus the route, no
  keys, and equal requests on different routes get a source each.

| | Keyed | Request-shared | Request and route |
|---|---|---|---|
| Who makes sure identities differ | the program, by hand | nobody; a request field if streams must differ | the route does it |
| Two children, one request | per keys | one source, replies fanned out | one source each |
| Two identical routed subscriptions | per keys | one source, two replies | collapse to one instance, one reply |
| Silent failure | a key clash collapses two silently | an independent stream needs a field the author must remember | a list item with no id in its route collapses |
| Needs the route to be data | no | no (works for a function mapper) | yes, so not Elm-style |
| Python | extra concept beside a value that is its own key | needs the mapper kept apart from the value | the value is the key |

Evidence for the rows: [keys collapse][elm-loop], [shared source][shared-f],
[route in identity][route-f], [Python values][py-f],
[how effect-tea and others do it][ea] and [prior art][pa]. The related
question of which values make a sound identity is
[DATA_VALUE_DOMAIN][domain].

Request-shared is not tied to Elm-style: under a first-order design the
core could diff the request part separately from the route and share the
source. The declared-routing spike proposed this but nobody built it.

Whether two routes should share a source is the real question, and no
spike measured a case where sharing was wrong or where one source per
child cost something beyond one listener. The evidence is by tests of the
mechanism, not by a program that needed one answer. The integrated cores
run request and route in both languages, with a keyed list that starts one
source per row ([composition][comp]); the TypeScript test fails if
identity is the request alone, but that variant has no fan-out, so it
says nothing about the request-shared candidate.

Waits on [REPLY_ROUTING][routing]: "request and route" needs a route that
is data, so it is available under the string tag and the constructor tag
and not under the Elm-style mapper.

> [!DRAFT] agent-authored 2026-11-27, vetoable: recommend
> [request and route][both]. It needs no keys and no extra concept in
> either language, the runtime-loop spike's key is six lines, and it is
> the answer that effect-tea reaches too. What it gives up, one shared
> source for equal requests, costs one listener per child, and a program
> that wants sharing for a costly source can lift the subscription to the
> parent. If the user rules for Elm-style routing, this recommendation
> falls and request-shared is the live answer.

## Ruling

[keyed]: subscription-identity.kb/keyed.md
[shared]: subscription-identity.kb/request-shared.md
[both]: subscription-identity.kb/request-and-route.md
[routing]: reply-routing.md
[domain]: data-value-domain.md
[elm-loop]: ../findings.kb/elm-loop-keyed-identity.md
[shared-f]: ../findings.kb/request-identity-shared-source.md
[route-f]: ../findings.kb/route-in-identity.md
[py-f]: ../findings.kb/python-value-identity-hazards.md
[ea]: ../findings.kb/effect-tea-subscription-keys.md
[pa]: ../findings.kb/prior-art-subscription-identity.md
[comp]: ../findings.kb/front-runners-in-one-core.md
