---
label: OBSERVE_REPLAY
standing: bare
verify: >-
  (cd spikes/runtime-loop && pnpm install && node --test --test-name-pattern='^Q3:') &&
  (cd spikes/python-loop && uv sync && uv run pytest -q -k DescribeObserve)
---

# One observe hook, receiving each message with the model before and after, is enough to replay a run

A single `observe({msg, before, after, cmd})` hook, called once per
message, lets a test rebuild the final model from the logged messages
alone. The logged messages go through a JSON round trip and then through
`update` with no handlers, and the model comes out equal to the live one,
even when the replies arrived out of order. This is the spec's Q3.

It works because every reply becomes a message, so the message log
contains everything the program learned from the outside. Under the
first-order branch of reply routing the logged commands are also plain
data, which the test checks. The Python port passes the same test.

The hook sees the commands, so it is also enough for logging. What it
cannot replay is a run whose `update` is impure.

Evidence: [Q3 in the runtime-loop spike][rl], [Python port][pl].

[rl]: ../../../../spikes/runtime-loop/README.md#answers
[pl]: ../../../../spikes/python-loop/README.md
