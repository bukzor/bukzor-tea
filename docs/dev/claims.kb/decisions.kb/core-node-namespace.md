---
label: CORE_NODE_NAMESPACE
standing: open
why:
  - reply-routing.md
  - ../python-implementation.md
---

# How does the core tell its own nodes from a user's command?

The core needs three kinds of node of its own (`none`, `batch`, and a
routing node) beside the leaves that adapters define. When the nodes are
told apart by a string or a field that a user's leaf could also have, a
user command can be misread as a core node: a command named `none` is
silently dropped, and one named `batch` or `tag` throws inside the
drain ([the finding][fnd]). This touches the spec's F6, which names
`map`, `batch` and `none`, and F12, which says the core never inspects a
payload beyond what routing requires.

Python has no such collision: the loop routes by class, so this decision
is moot there. It waits on [reply routing][rr], because the answer
decides the shape of the nodes. The Elm-style spike's nodes already hold
the request in a field of its own, which is the third candidate.

| | [Namespaced types][ns] | [Reserved key][rk] | [Wrapped leaves][wl] |
|---|---|---|---|
| What a user may not use | a leaf `type` starting `tea/` | a `$` field in a request | nothing |
| The leaf is the adapter's plain request | yes | yes | no, the core wraps it |
| A collision is possible | only by breaking the rule | only by breaking the rule | no, by construction |
| Tested | not tested | named, not tested | shape used by the Elm-style spike; no collision test |

No recommendation. Each of the three rules out the collision, and none has
a measured cost. The evidence that would produce one is a probe of a user
request that breaks each rule, and a count of what the wrapper does to
test literals.

## Ruling

[fnd]: ../findings.kb/core-node-names-collide.md
[rr]: reply-routing.md
[ns]: core-node-namespace.kb/namespaced-types.md
[rk]: core-node-namespace.kb/reserved-key.md
[wl]: core-node-namespace.kb/wrapped-leaves.md
