---
label: LAYERS_PROVEN_EQUAL
standing: user
todo: true
why:
  - ../principles/a-formal-layer-and-a-fast-layer.md
  - a-dense-source-is-sampled.md
---

# The fast layer is proved equal to the formal one

What a host does for speed is proved to give the traces the formal
definition gives: first, that reading each dense source before every
event equals stepping the `Sampled` machine at each of the source's
moments.

> [!@bukzor] a6eaef15 line 1460: "a very formal layer and a less-formal but fast
> layer, with a (ideally, proven) equivalence relation between them"

The spec now states it in one sentence small enough to prove
(`/spec/README.md`, "Events and sources": "A host may leave out any event
that no subscription held at its turn could tell was left out, and no other:
the program is then given what the streams of every event would give it"),
and the
host refuses a subscription that can tell. The proof is the formalization's to
hold
(`/python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`).
