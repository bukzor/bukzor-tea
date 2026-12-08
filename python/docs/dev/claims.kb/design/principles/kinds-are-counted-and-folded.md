---
label: FOLD_KINDS
standing: user
why:
  - ../goals/simpler-not-smaller.md
  - ../owner-goals/cares.md
  - ../owner-goals/formal.md
---

# Kinds are counted from first principles, then folded

The measure of a design is how many kinds of thing it has. Find the
natural number of kinds first, then try each fold: put two that look
alike under one type, and ask what goes wrong. A fold that breaks nothing
is taken.

> [!@bukzor] a6eaef15 line 953: "These look suspiciously similar, to me. Is
> there opportunity to unify? or rather, what goes wrong if we attempt to
> reuse types across them?"

> [!@bukzor] a6eaef15 line 2371, of a brief that named "the one kind" of module:
> "this phrase makes me nervous. I'd rather that you/they determine the
> natural number of module-kinds from first principles, then work to
> minimize them. The *ideal* number is zero, although i can't imagine how
> that could happen."

> [!@bukzor] a6eaef15 line 1527: "we've been folding cases, types,
> functionalities together pretty well to simplify?"

Each kind is a case in every proof and a word in every reader's head, so
this is "rigorous and simple" (`CARES`) made countable. The order matters:
a count fixed in advance ("the one kind") is a guess. Folding is weighed
against [one duty per kind][duty]: a fold that leaves one kind doing two
jobs is undone.

[duty]: one-duty-per-kind.md
