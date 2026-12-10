---
label: MANY_PRESENTATIONS
standing: user
why:
  - ../owner-goals/cares.md
  - ../owner-goals/formal.md
---

# A layer may have many presentations

A layer is one meaning, and it may be written down in several ways. Each way
is a presentation, as in a change of presentation ([PRESENTATION][]). Each
picks its own kinds and rules for its own purpose, and all of them mean the
same thing. One is chosen as the reference. Every other presentation is right
exactly as far as it is shown equal to the reference, ideally by proof.

> [!@bukzor] a6eaef15, 2026-12-10: "i tihnk we need a deeper definition, that
> a layer may have multiple representations/presentations/implementations.
> \"fast\" and \"formal\" are nicknames of two choices we've made till now."

> [!@bukzor] a6eaef15, 2026-12-10: "they are two
> presentations/representations/implementations of one layer. At the same
> time, after a implemenation is fixed, they do act as \"a layer\"."

> [!@bukzor] a6eaef15 line 1460: "Note all three of my comments gesture the same
> direction: a very formal layer and a less-formal but fast layer, with a
> (ideally, proven) equivalence relation between them"

> [!@bukzor] a6eaef15 line 1460, of the pump serving `Sampled` directly: "To the
> extent that it matches the formalized (or, formalizable) definition,
> yes. But only to that extent."

> [!@bukzor] a6eaef15 line 855: "we can declaratively configure a mealy
> machine for such things, but the engine implements such things "in hardware"
> -- think oscilliscope settings pre-processing raw voltage."

"Formal" and "fast" are nicknames for the two presentations chosen so far.
The formal one is the reference, also called the definition: the spec, and
the Lean, which are small enough to prove things about. The fast one is what
a host does, which may do the work another way where that is quicker, as when
it reads a dense source instead of being given each of its events. Keeping
them apart answers both halves of `CARES`. The formalism stays simple because
speed is not its job, and the implementation stays useful because it is free
to be fast.

> [!DRAFT] agent-authored 2026-12-10, `python-rationalize`, vetoable: the
> wording, and "presentation" as the word, of the owner's three. It is the
> word [PRESENTATION][] already uses for one way of writing down a meaning.
> A change of presentation replaces one presentation with another; this
> claim keeps several side by side, and pays for an equivalence between
> them.

[PRESENTATION]: a-rule-is-removed-by-a-change-of-presentation.md
