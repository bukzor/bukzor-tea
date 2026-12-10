---
label: FORMAL_AND_FAST
standing: user
why:
  - ../owner-goals/cares.md
  - ../owner-goals/formal.md
---

# A definition says what is meant, and a fast implementation does it

The meaning of a thing is its formal definition, small enough to prove
things about. An implementation may do the work another way, and is right
exactly as far as it matches that definition.

> [!@bukzor] a6eaef15 line 1460: "Note all three of my comments gesture the same
> direction: a very formal layer and a less-formal but fast layer, with a
> (ideally, proven) equivalence relation between them"

> [!@bukzor] a6eaef15 line 1460, of the pump serving `Sampled` directly: "To the
> extent that it matches the formalized (or, formalizable) definition,
> yes. But only to that extent."

> [!@bukzor] a6eaef15 line 855: "we can declaratively configure a mealy
> machine for such things, but the engine implements such things "in hardware"
> -- think oscilliscope settings pre-processing raw voltage."

The definition and the implementation are two presentations of one
layer, not two layers.

> [!@bukzor] a6eaef15, 2026-12-10: "they are two
> presentations/representations/implementations of one layer. At the same
> time, after a implemenation is fixed, they do act as \"a layer\"."

This is how one design answers both halves of `CARES`: the formalism
stays simple because speed is not its job, and the implementation stays
useful because it is free to be fast.
