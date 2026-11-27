---
label: WORKER_SPLIT_BOUNDARY
standing: bare
verify: cd spikes/worker-split && pnpm install && pnpm exec tsc --noEmit && pnpm test
---

# What crosses a worker boundary when `update` and the interpreters are split

Running `update` in a Node worker and the handlers and sources on the
main thread works for both the Elm-style and the first-order core,
unchanged, through one shared split adapter. This refutes the plan's
hypothesis 1 on its worker (F7) leg.

- The split sits at the spec's `Handler`/`Source` boundary. By the time
  the core calls a handler, it has already separated the leaf data from
  the reply route, in both designs. Only leaf payloads, replies, ids and
  views cross.
- An Elm-style command does fail `postMessage`, with `DataCloneError`.
  No part of the split posts one.
- Both designs need the same table of pending replies on the `update`
  side, so that a reply arriving after its command was cancelled is
  dropped.

What first-order data still buys at a boundary is narrower: a whole
command or subscription tree can be posted, so diffing or logging on the
far side is possible. No requirement in the spec uses that.

Tested with `worker_threads` in Node 22, not with a browser Web Worker.

Evidence: [answer][answer], [the arrangement][arr].

[answer]: ../../../../spikes/worker-split/README.md#answer
[arr]: ../../../../spikes/worker-split/README.md#the-arrangement-and-the-minimal-api-it-assumes
