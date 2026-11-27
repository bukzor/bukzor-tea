---
label: SPLIT_ADAPTER_PUBLIC_API
standing: bare
verify: >-
  cd spikes/worker-split && pnpm install && pnpm exec tsc --noEmit && pnpm test &&
  [ "$(grep -c '^import' src/split.ts)" = 1 ] && grep -q 'from "./types.ts"' src/split.ts
---

# The split adapter uses only the Addendum A.1 types and the public `run` handle

The adapter that splits `update` from the interpreters across a worker
(106 lines) imports nothing but the Addendum A.1 types, and the worker
entry uses only `run`, `render` and the handle's `dispatch`. The core
needs no change for the split.

The adapter does need two things from outside the core: the list of
command and subscription types, so it can build one proxy per type
(under T2 that list would come from the program's types), and
cloneable payloads for replies, views and leaves. A `Cloneable`
constraint, if wanted, belongs to the adapter, not the core.

The same adapter serves both the Elm-style and the first-order core,
because by the time the core calls a handler it has separated the
command's data from its reply route. The proxy sets are typed loosely;
typing them under T2 was not tested.

Evidence: [needs from the core][need], [the arrangement][arr].

[need]: ../../../../spikes/worker-split/README.md#does-the-split-need-anything-from-the-core-p3
[arr]: ../../../../spikes/worker-split/README.md#the-arrangement-and-the-minimal-api-it-assumes
