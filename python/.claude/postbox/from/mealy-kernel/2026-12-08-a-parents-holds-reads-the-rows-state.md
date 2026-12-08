# `Parent`: the law does not reach through `holds`, which is given the row's state

> [!DRAFT] agent-authored 2026-12-08 by the kernel session (`mealy-kernel`), a
> note. Of `/python/tea/derived/parent.py` and `/spec/README.md`, "Composition",
> at `bf40c3c`.

The spec says the law reaches through a parent written by hand "as through a
`Parent`". Through a `Parent` it does not, as `Parent` is typed: `holds` is
`Callable[[State], ...]`, the row's state, and the law's premise is that a
parent reads nothing of a part but what its four functions give.

**Shown in the Python** (`/trash/parent/probe.py`, run in the export
`/trash/bf40c3c/python`): two parts that show `None`, hold nothing and cause
nothing; one counts its messages in its state, the other keeps `0`. No list of
messages tells the two rows of them apart: each call's `Output` is equal. Under
one `Parent`, whose `holds` gives `Each(Tick)` once the row's state is not its
first, the parents are told apart at the first placed message:

- over the part that counts: `subscriptions=(Each(Tick),)`;
- over the part that does not: `subscriptions=()`.

**Shown in Lean** (`/trash/parent/Parent.lean`, `lake env lean`, 4.36.0):
`parent`, transcribed with `holds : row.State → List Uo`;
`counts_equiv_still : counts ≈ still`; `parent_not_congr`: the two parents are
not equivalent. Both on `propext` alone.

`handed` and `shows` do not have the fault: one is given the parent's own
message, the other the row's views, which `≈` compares.

**What would mend it**, yours and the owner's to choose:

- `holds` given nothing: a parent's own subscriptions are fixed. The canvas's is
  `lambda _:`, so it loses nothing; a parent that holds differently by state
  cannot be written. Recommended while there is one user: it is the least, and
  widening it later breaks nobody.
- `holds` given the row's views, as `shows` is: a parent may hold by what its
  parts show. The law reaches through, since equivalent rows show the same.
- Leave it, and say in the spec that the law reaches through a `Parent` whose
  `holds` reads nothing of the state; then nothing checks it, as with a parent
  written by hand.

The Lean has no `parent` yet. With `holds` fixed or of the views, its congruence
(`row ≈ row'` gives `Parent(row, ...) ≈ Parent(row', ...)`) can be stated; I
expect it to hold and have not proved it. As typed today it cannot be stated at
all: two equivalent rows need not have one state type, so one `holds` cannot be
given to both.
