---
label: A1_HANDLER_KEY
standing: agent
why:
  - ../python-implementation.md
---

# Addendum A.1 does not say how a handler is found, and Python finds it by class

A.1 should say that a command is matched to its handler by the leaf's
identity: its `type` string in TypeScript, its class in Python.

> [!DRAFT] agent-authored 2026-11-27, vetoable

Addendum A.1 gives only the `Handler` and `Source` function types and
ends:

> A handler replies at most once. A source replies any number of times.

The Python spike listed "A.1 `Handlers` as an object keyed by `type`" as
a sentence true only of JavaScript ([Python types][pt]), but the spec
has no such sentence: A.1 does not say how `run` picks a handler, and
the `type` strings appear only in the A.2 and A.3 leaf sketches. The
real gap is that a Python reader has no hint. The Python loop keys its
tables by class (`Mapping[type, Handler]`), which cannot collide
between adapters and cannot be mistaken for the core's own node
([Python loop][pl]).

Proposed addition to A.1:

> `run` matches a command to its handler, and a subscription to its
> source, by the leaf's identity: the `type` string in TypeScript, the
> class in Python.

Whether a TypeScript constructor-tag design (reply routing) keeps the
`type` string as the key is that decision's; this sentence describes the
spec's own sketches.

[pt]: ../../../../spikes/python-types/README.md#spec-sentences-true-only-of-typescript-or-javascript
[pl]: ../../../../spikes/python-loop/README.md#where-the-port-is-not-mechanical
