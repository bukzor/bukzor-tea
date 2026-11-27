---
label: PRIOR_ART_RESOURCES
standing: bare
verify: >-
  curl -sfL https://raw.githubusercontent.com/elm/time/dc3b75b7366e59b99962706f7bf064d3634a4bba/src/Time.elm | grep -c 'processes : Processes' &&
  curl -sfL https://raw.githubusercontent.com/jorgebucaran/hyperapp/5a113fa00450302be9234e0a74ee634ed5574243/index.js | grep -c 'oldSub\[2\]()'
---

# Elm keeps long-lived resources outside the model; Hyperapp keeps them in subscription closures

Elm's `Time` effect manager holds the running timer processes in its own
state, which is not the program's model. Hyperapp's runtime stores, for
each live subscription, the function its start returned, and calls it
to stop. Neither puts a resource in the model, and the second is the
same shape as a source that owns its resource.

The check reads the two source files on their default branches, so it can
go stale when they change (the survey read them on 2026-11-27). The
Hyperapp half is read from `patchSubs`: the third slot of each stored
subscription is the stop function, called when the subscription is
replaced or dropped. Elm's effect managers are restricted since 0.19 to
core packages, but that restriction was read from a search summary and
is not certified here.

Evidence: [table][table], [effect managers][em].

[table]: ../../../../spikes/prior-art/README.md#table-library-by-decision
[em]: ../../../../spikes/prior-art/README.md#why-elms-cmd-is-opaque-and-what-it-cost-testing
