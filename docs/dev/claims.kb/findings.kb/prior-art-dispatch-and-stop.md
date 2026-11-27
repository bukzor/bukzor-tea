---
label: PRIOR_ART_DISPATCH
standing: bare
verify: >-
  mkdir -p trash/prior-art && cd trash/prior-art && B=https://raw.githubusercontent.com &&
  curl -sfL $B/andrejewski/raj/a5e351f7d46e95a0ed26e505fc02a82d4880226e/index.js -o raj.js &&
  curl -sfL $B/jorgebucaran/hyperapp/5a113fa00450302be9234e0a74ee634ed5574243/index.js -o hyperapp.js &&
  curl -sfL $B/elm/core/65cea00afa0de03d7dda0487d964a305fc3d58e3/src/Elm/Kernel/Platform.js -o elm-platform.js &&
  grep -q 'effect(dispatch)' raj.js && grep -q 'if (isRunning) {' raj.js &&
  grep -q '(fx\[0\] || fx)(dispatch, fx\[1\])' hyperapp.js &&
  grep -q 'if ((state = newState) == null) dispatch = subscriptions = render = id' hyperapp.js &&
  grep -q '^// Effects must be queued!' elm-platform.js
---

# Raj and Hyperapp dispatch re-entrantly and Elm queues; both Raj and Hyperapp drop messages after stop

Three libraries answer "what happens when a reply arrives while a message
is being processed" in three ways, read from pinned source:

- **Raj** (commit `a5e351f`). `dispatch` calls `update` immediately, and
  the new effect runs inside that call (`effect(dispatch)`), so a
  synchronous reply from an effect runs a nested update and view call
  before the outer one finishes. Nothing is queued.
- **Hyperapp** (commit `5a113fa`). An effect is called from inside the
  dispatch that produced it, so a synchronous effect dispatches
  re-entrantly in the same way.
- **Elm** (elm/core commit `65cea00`). The runtime queues effects. A
  comment in its platform code ("Effects must be queued!") explains that a
  synchronous command's follow-up effects would otherwise be processed
  before earlier ones, a bug that was reported.

After the program is stopped, both Raj and Hyperapp drop later messages
and do nothing else. Raj's `end` sets a flag that makes `dispatch` ignore
messages, and cancels nothing. Hyperapp's state becoming `null` replaces
`dispatch` with a no-op. Neither cancels in-flight work.

The spec's design drains synchronously and queues a dispatch made from
inside a drain, like Elm's queue and unlike the other two
([the loop's ordering][order]).

Evidence: [hypotheses 8 and 9][pa].

[order]: reconcile-and-render-per-drain.md
[pa]: ../../../../spikes/prior-art/README.md#hypotheses-against-the-prior-art
