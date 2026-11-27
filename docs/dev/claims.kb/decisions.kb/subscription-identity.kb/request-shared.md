---
label: SUBSCRIPTION_IDENTITY_SHARED
standing: open
why:
  - ../../findings.kb/request-identity-shared-source.md
  - ../../findings.kb/prior-art-subscription-identity.md
---

# Identity is the request alone, and equal requests share one source

The core compares the request part of a subscription and leaves the route
out. Subscriptions with equal requests share one source. On each
reconcile the core rebuilds the list of routes for that source, and a
reply is delivered once to each of them. Elm's time and browser-event
subscriptions work this way, and Hyperapp's restart rule compares only
the data part ([prior art][pa]).

What it keeps:

- No keys anywhere, and children cannot collide ([shared source][shared]).
- One source for equal requests: one key listener, one frame loop.
- It works for an Elm-style mapper, which a route-in-identity design
  cannot.

What it costs:

- A source whose stream should differ per subscriber (an independent
  random stream) needs a distinguishing field in the request, chosen by
  the program that knows.
- Under Elm-style, the core must keep the mapper list per identity and
  refresh it at every reconcile, or a live source routes through a stale
  closure ([keys collapse][loop]).
- Under first-order, the core must diff the request separately from the
  route. Nobody built this; it is argued in the declared-routing spike
  only.
- A reply fans out to every route, so one event can cause several
  messages.

What it would change in `SPEC.md` if chosen:

- D2: replace the Elm-style sentence "equality can't work on functions,
  and explicit keys are mandatory" with "identity is equality of the
  request part; equal requests share one source".
- F4: say that equal requests share one source.

[shared]: ../../findings.kb/request-identity-shared-source.md
[loop]: ../../findings.kb/elm-loop-keyed-identity.md
[pa]: ../../findings.kb/prior-art-subscription-identity.md
