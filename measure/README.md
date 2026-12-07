# What a reader must resolve, per part

A scorer of a Python package's design, from its syntax and the standard library
alone. What it measures, and the properties it must keep, are the brief's:
[`../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md`][brief].
This file holds the model that approximates it.

    uv run python -m scorer score DIR          # a row per part, each column, a summary
    uv run python -m scorer compare OLD NEW    # each part's change, between two trees
    uv run python -m scorer calibrate          # how many labelled pairs each column ranks rightly

The checks:

    uv run basedpyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q

`prototype.py` is the first sketch, kept until the package supersedes it.

## The model

> [!DRAFT] agent-authored 2026-12-07 by the session `design-scorer`, vetoable.

A **part** is a function or method (rung 1). A class is the sum of its
methods. Module-level and class-level code outside a function is no part yet.

A part is scored by what it names **directly**, never transitively. A reader
of `a` who meets a call to `b` must resolve `b`'s interface, not `b`'s body:
the body is `b`'s own cost. A transitive count charges `b`'s body to every
caller, so it rises when a part is split, against the first property.

Within a part, the score is the sum over its **components**: the pieces of
its body that share no data (no local, parameter, attribute of `self`, or
output). Within a component, input and output multiply:

    component = (1 + what it tells apart) × (1 + where it gives)
    part      = Σ components + what it names
    package   = Σ parts

This is the target's shape. A part that tells apart `A × B` and gives `O` has
`|O|^(|A|·|B|)` behaviours; split into `A → O₁` and `B → O₂` it has the sum
of two smaller logarithms. So:

- A split along a cut that little crosses lowers the score: one product
  becomes two smaller ones, plus the names the cut adds.
- A merge of two parts that share nothing leaves two components: the score
  is unchanged, so never lower.
- A concern moved whole, unchanged, is one component wherever it lives: the
  score is unchanged. Under a plain product per part it would fall when moved
  into a lighter part, which is why components exist.

What a component tells apart, at rung 1: its branch points (`if`, `match`
arms, handlers, comprehension filters, `isinstance`), its mentions of
`object`, and the attributes of `self` it reads. Where it gives: its exits
(`return`, `yield`, `raise`, a call whose result is dropped), and the
attributes of `self` it assigns. Each is a column, a function whose docstring
names the quantity it stands in for; a better approximation replaces one.

## Labelled pairs

`scorer/pairs.tsv`: two revisions of a package, which the owner judged
simpler, and their words. A pair the scorer ranks wrongly is marked either a
defect of the scorer or a question for the owner. A change to the scorer is
kept if `calibrate`'s count does not fall.

[brief]: ../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md
