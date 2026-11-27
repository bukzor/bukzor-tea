---
label: SPLIT_TEARDOWN
standing: agent
why:
  - ../findings.kb/split-adapter-teardown.md
---

# A split adapter must stop its interpreters when the other side vanishes

Addendum A.1 should say that an adapter that runs interpreters apart
from the core tears them down itself when the core's side goes away
without calling `stop`.

> [!DRAFT] agent-authored 2026-11-27, vetoable

A.1 ends its handler contract with:

> A handler replies at most once. A source replies any number of times.

and F9 promises that `stop` tears down every live subscription. When
`update` runs in a worker that is terminated, no `stop` is ever sent, and
the sources on the other side keep running ([finding][f]). F9 assumes
the core and the interpreters share one side of the boundary.

Proposed addition after that sentence in A.1:

> An adapter that runs interpreters in a different realm from the core
> stops them itself when the core's side ends without `stop`.

This holds whatever is ruled on [the worker-split guarantee][d]: the
adapter's duty exists wherever someone builds a split.

[f]: ../findings.kb/split-adapter-teardown.md
[d]: ../decisions.kb/worker-split-guarantee.md
