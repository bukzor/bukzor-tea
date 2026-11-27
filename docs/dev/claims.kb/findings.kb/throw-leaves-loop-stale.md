---
label: THROW_LEAVES_STALE
standing: bare
verify: >-
  cd spikes/runtime-loop && pnpm install &&
  node --test --test-name-pattern='^failure: (update throws|a handler throws)'
---

# With no failure policy, a throw leaves the loop alive but stale

This refutes the plan's hypothesis 6 ("a throw is a defect and
propagates") as stated. The throw does propagate, to whoever called
`dispatch`, but propagating is not enough: the loop stays alive in a state
that is consistent but out of date, and nothing tells the program so.

In the TypeScript loop, which has no failure policy:

- **`update` throws.** The model keeps its last good value and the bad
  message is consumed. The messages queued behind it stay queued until
  some unrelated `dispatch` drains them. Subscriptions are not reconciled
  and `render` is not called, so the view and the sources describe an old
  model. The exception goes to whoever called `dispatch`, which is often a
  handler, that is adapter code ([it may swallow it][swallow]).
- **A handler throws.** The model has already advanced and been observed.
  The rest of that command's batch is skipped. `render` is not called.

Evidence: [`failure:` tests][rl]. The Python loop has a policy, so it does
not show this; its result is [fail-stop's cost][cost].

[swallow]: sync-drain-swallows-update-bugs.md
[cost]: fail-stop-cost.md
[rl]: ../../../../spikes/runtime-loop/README.md#answers
