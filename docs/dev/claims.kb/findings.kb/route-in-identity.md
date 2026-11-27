---
label: ROUTE_IN_IDENTITY
standing: bare
verify: >-
  (cd spikes/runtime-loop && pnpm install && node --test --test-name-pattern='identity') &&
  (cd spikes/constructor-tags && pnpm install && node --test --test-name-pattern='keyed children' test/*.test.ts)
---

# What happens when a subscription's route is part of its identity

When the identity of a subscription is its request plus the route that
carries its replies, two children that ask for the same source get two
instances, one per route. Each reply reaches only its own child. This
costs one listener per child.

The same rule collapses two subscriptions that are identical in both
request and route into one instance. Items in a list whose route carries
no index are the case: each event then produces one message, not two. A
route that carries an id, as a keyed child's constructor does, keeps them
apart, and the constructor-tag spike's keyed list starts one source per
child.

Both outcomes are what the rule says, not bugs. They matter because
[SUBSCRIPTION_IDENTITY][identity] chooses between this and sharing one
source across routes.

Evidence: [identity][rl], [what the constructor tag gives up][ct].

[rl]: ../../../../spikes/runtime-loop/README.md#answers
[ct]: ../../../../spikes/constructor-tags/README.md#answers-to-the-brief
[identity]: ../decisions.kb/subscription-identity.md
