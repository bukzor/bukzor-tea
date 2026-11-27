---
label: PRIOR_ART_SUB_IDENTITY
standing: bare
verify: >-
  gh api -H 'Accept: application/vnd.github.raw' 'repos/jorgebucaran/hyperapp/contents/index.js?ref=5a113fa00450302be9234e0a74ee634ed5574243' | grep -q 'newSub\[0\] !== oldSub\[0\]' &&
  gh api -H 'Accept: application/vnd.github.raw' 'repos/jorgebucaran/hyperapp/contents/index.js?ref=5a113fa00450302be9234e0a74ee634ed5574243' | grep -q 'a\[k\] !== b\[k\]' &&
  gh api -H 'Accept: application/vnd.github.raw' 'repos/elm/time/contents/src/Time.elm?ref=dc3b75b7366e59b99962706f7bf064d3634a4bba' | grep -q 'Dict.get interval state'
---

# Libraries that work split a subscription into a data part and a function part

Hyperapp and Elm, read at the pinned commits in `verify:`, both split a
subscription into an identity part that is data and a routing part that
is a function. They compare only the first and replace the second in
place.

- Hyperapp restarts a subscription when its effect function differs by
  reference, or when any non-function property differs by `!==`, which is
  shallow, not deep. Function-valued properties are excluded from the
  comparison and overwritten.
- Elm's time subscriptions are keyed by the interval alone, and the
  runtime keeps a list of taggers for each interval.
- Hyperapp's positional array is its documented gotcha: the array must
  keep a fixed size and stable positions, and an inline function in it is
  a new reference on every state change and so restarts the subscription.

None of them compares deeply. A first-order design turns the function part
into data too, which is what [ROUTE_IN_IDENTITY][route] describes. The
effect-tea library compares keys with Effect's own `Equal`
([EFFECT_TEA_SUB_KEYS][keys]).

Only claims read from source are here. The library-by-decision table in
the README marks other cells as recalled or seen only in a search
snippet; they are left out.

Evidence: [subscription identity and its bugs][pa].

[pa]: ../../../../spikes/prior-art/README.md#subscription-identity-and-its-bugs
[route]: route-in-identity.md
[keys]: effect-tea-subscription-keys.md
