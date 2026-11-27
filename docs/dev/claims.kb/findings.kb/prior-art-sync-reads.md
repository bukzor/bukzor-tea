---
label: PRIOR_ART_SYNC_READS
standing: bare
verify: >-
  mkdir -p trash/prior-art && cd trash/prior-art && B=https://raw.githubusercontent.com &&
  curl -sfL $B/elm/time/dc3b75b7366e59b99962706f7bf064d3634a4bba/src/Time.elm -o Time.elm &&
  curl -sfL $B/elm/random/ecf97bb43f0d5cd75243428f69f45323957bda25/src/Random.elm -o Random.elm &&
  curl -sfL $B/redux-loop/redux-loop/f2c40f907d4f91fcd1606b643f486688bd086077/src/cmd.js -o redux-loop-cmd.js &&
  grep -q '^now : Task x Posix' Time.elm &&
  grep -q '^generate : (a -> msg) -> Generator a -> Cmd msg' Random.elm &&
  grep -q '^step : Generator a -> Seed -> (a, Seed)' Random.elm &&
  grep -q 'cmd.forceSync' redux-loop-cmd.js
---

# Elm makes synchronous reads commands or tasks; its random generator is also a pure value; redux-loop can force a command to run synchronously

Three verified facts about reading the clock or a random number:

- **Elm, clock.** `Time.now` is a `Task` (`now : Task x Posix`), so
  reading the time goes through the runtime and arrives as a message.
- **Elm, random.** `Random.generate` is a command, but a `Generator` is
  also a pure value: `Random.step : Generator a -> Seed -> (a, Seed)` takes
  a seed and returns the value and the next seed. A program that keeps the
  seed in its model never involves the runtime
  ([the seed-in-model option][reads]).
- **redux-loop.** `Cmd.run` can be forced to run its function
  synchronously (a `forceSync` flag on the command), which still produces
  an action.

Not certified, and so left out: that Hyperapp and Raj read the clock
directly. The prior-art survey inferred it from the absence of any
mechanism in their source, and an absence cannot be checked by a command.
The Elm sources were pinned at the commits above (elm/time `dc3b75b`,
elm/random `ecf97bb`, redux-loop `f2c40f9`).

Evidence: [synchronous reads][pa].

[reads]: ../decisions.kb/sync-reads.kb/seed-in-model.md
[pa]: ../../../../spikes/prior-art/README.md#synchronous-reads
