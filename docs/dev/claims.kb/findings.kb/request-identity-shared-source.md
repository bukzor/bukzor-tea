---
label: REQUEST_IDENTITY_SHARED
standing: bare
verify: cd spikes/elm-style-types && pnpm install && node --test --experimental-strip-types test/run.test.ts
---

# Identity by the request alone needs no keys and shares one source

In the Elm-style design, a subscription's identity can be its request
alone, with the mapper (a function) kept out of the comparison. Two
nested counters that both subscribe to `{type: "keydown"}` then start one
source, and each key press reaches both counters, each through its own
mapper chain. On every reconcile the list of mappers for an identity is
rebuilt, so a live source always routes through the newest ones.

This refutes the spec's D2 sentence "If D1 is Elm-style, equality can't
work on functions, and explicit keys are mandatory": equality of the
request part is enough, and nobody picks a key, so children cannot
collide.

The price is sharing. Two subscribers with equal requests get the same
stream. That is right for key presses and animation frames. A source
whose stream should differ per subscriber, such as an independent random
stream, needs a distinguishing field in the request: a key, but chosen
only where the meaning needs it.

Elm itself does the same (its time subscriptions are identified by the
interval and keep a list of taggers); see [PRIOR_ART_SUB_IDENTITY][prior].

Evidence: [subscription identity without keys][es].

[es]: ../../../../spikes/elm-style-types/README.md#subscription-identity-without-keys
[prior]: prior-art-subscription-identity.md
