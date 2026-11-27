---
label: PRIOR_ART_FAILURE
standing: bare
verify: >-
  mkdir -p trash/prior-art && cd trash/prior-art && B=https://raw.githubusercontent.com &&
  curl -sfL $B/redux-loop/redux-loop/f2c40f907d4f91fcd1606b643f486688bd086077/src/cmd.js -o redux-loop-cmd.js &&
  curl -sfL $B/fgaudo/effect-tea/df46d6a4134b24ff452c9c9b112654a676a9c729/site/guide/commands.md -o effect-tea-commands.md &&
  curl -sfL $B/jorgebucaran/hyperapp/5a113fa00450302be9234e0a74ee634ed5574243/index.js -o hyperapp.js &&
  curl -sfL $B/elm/core/65cea00afa0de03d7dda0487d964a305fc3d58e3/src/Task.elm -o Task.elm &&
  grep -q "throw err; //don't swallow errors if they are not handling them" redux-loop-cmd.js &&
  grep -q 'onFail = console.error;' redux-loop-cmd.js &&
  grep -q 'defect (`Effect.die`, a thrown error) ends the run' effect-tea-commands.md &&
  test "$(grep -cE '\b(try|catch)\b' hyperapp.js)" -eq 0 &&
  grep -q '^perform : (a -> msg) -> Task Never a -> Cmd msg' Task.elm &&
  grep -q '^attempt : (Result x a -> msg) -> Task x a -> Cmd msg' Task.elm
---

# Four libraries, four failure policies, and none turns a throw into a message by default

When effect code throws, existing libraries do one of four things. Each
row was read from a pinned source file (the command fetches them).

- **redux-loop** (commit `f2c40f9`). A synchronous throw from a command's
  function is logged and rethrown, unless the command gave a
  `failActionCreator`, which turns the error into an action. A rejected
  promise with no `failActionCreator` is only logged with `console.error`,
  and the command's action is dropped.
- **effect-tea** (commit `df46d6a`). Its guide says an expected failure
  becomes a message, and a defect (`Effect.die`, a thrown error) ends the
  run. Read as documentation; the runtime was not run.
- **Hyperapp** (commit `5a113fa`). The effect call has no `try` or
  `catch` anywhere in the file, so a throw propagates to whoever called
  `dispatch`.
- **Elm** (elm/core commit `65cea00`). `Task.perform` takes only a
  `Task Never a`, a task that cannot fail. A task that can fail reaches
  the program through `Task.attempt`, as a `Result` in a message.

The plan's survey summarized redux-loop as "rethrows". The source shows
that holds for synchronous throws only; a rejection without a handler is
logged and lost.

Rows not verified from a primary source (raj's lack of any policy, redux-saga,
elm-ts, Foldkit) are left out.

Evidence: [prior-art table, failure column][pa].

[pa]: ../../../../spikes/prior-art/README.md#table-library-by-decision
