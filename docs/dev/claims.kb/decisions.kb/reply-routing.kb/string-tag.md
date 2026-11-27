---
label: REPLY_ROUTING_STRING_TAG
standing: open
why:
  - ../../findings.kb/routing-type-machinery-size.md
  - ../../findings.kb/routing-error-texts.md
  - ../../findings.kb/constructor-tag-message-envelope.md
  - ../../findings.kb/pyright-strict-typing.md
  - ../../findings.kb/mypy-strict-typing.md
  - ../../findings.kb/standalone-update-inference.md
  - ../../findings.kb/core-node-names-collide.md
---

# The route is a string tag, or a template, written inline

A route is data written where it is used. `tag("Step", cmd)` routes a
reply `r` to `{type: "Step", value: r}`. `wrap({type: "Counter", id},
cmd)` routes to `{type: "Counter", id, value: ...}`, and covers keyed
children, which `tag` alone cannot; `tag(k, c)` is `wrap({type: k}, c)`.
This is the spec's "first-order" branch.

What it keeps:

- A command tree is plain data, as with the constructor tag.
- No declaration per routed variant: the tag is written inline.
- The command's type records the route. Nothing in the acceptance
  programs used that.

What it costs:

- In TypeScript, the largest types: 128 lines, with a recursive type to
  dig leaves out of nested routes for T2 ([type size][size]).
- A misspelt tag is reported nine levels deep, with a misleading hint
  ([errors][errors]).
- A routed message carries its payload in `value` ([envelope][env]).
- In Python it is the worst fit: pyright needs a `LiteralString` bound
  and hand-declared variance ([pyright][pyright]), and mypy can neither
  keep the literal nor narrow on it ([mypy][mypy]).
- String tags share a namespace with the core's own node names, so a
  user command named `batch` would be misrouted unless the core
  namespaces its tags.

What it would change in `SPEC.md` if chosen:

- F6: replace "`map`" with "`wrap`" (and `tag` as its shorthand) for
  commands and subscriptions.

[size]: ../../findings.kb/routing-type-machinery-size.md
[errors]: ../../findings.kb/routing-error-texts.md
[env]: ../../findings.kb/constructor-tag-message-envelope.md
[pyright]: ../../findings.kb/pyright-strict-typing.md
[mypy]: ../../findings.kb/mypy-strict-typing.md
