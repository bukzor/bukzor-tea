# What a reader must resolve, per part

A scorer of a Python package's design, in TypeScript on basedpyright's parser
and checker (`src/`). What it measures, and the properties it must keep, are the brief's:
[`../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md`][brief].
This file holds the model that approximates it.

From here, once `pnpm install` and `pnpm run build:pyright` (the pinned
basedpyright, `pyright/version`) have run:

    pnpm -s scorer score TREE         # a row per part, each column, a summary
    pnpm -s scorer compare OLD NEW    # each part's change, between two trees
    pnpm -s scorer calibrate [PAIRS]  # how many labelled pairs each measure ranks rightly

A tree is a package's directory, or `REV:PATH` read from git (`HEAD:python/tea`,
or `HEAD:./../python/tea` from here); the package's import name is its last
component. `PAIRS` defaults to `pairs.tsv`.

The checks, and the examples' expectations recorded anew (`test/examples/`):

    pnpm run check
    pnpm run record:examples

## The model

> [!DRAFT] agent-authored 2026-12-07 by the session `design-scorer`, vetoable.

A **part** is a function or method (rung 1). A class is the sum of its
methods. Module-level and class-level code outside a function is no part yet.

**Test code is no part**: a test (`*_test.py`, `test_*.py`), and test
support by its name (`testing.py`, `fixtures.py`, `conftest.py`), as a module
or a namespace holding it (`testing/*`). It is not the design a reader of the
package resolves, and scoring it made a fixture moved out of a test file read
as added weight (units 043-046 of `python/`). Only names decide: a module is
never judged test code by what it imports.

> [!@bukzor] 2026-12-07, on test support by name: "also should include all
> submodules of a `testing` namespace"; on judging by imports: "This is bad:
> dwim, failsoft".

A part is scored by what it names **directly**, never transitively. A reader
of `a` who meets a call to `b` must resolve `b`'s interface, not `b`'s body:
the body is `b`'s own cost. A transitive count charges `b`'s body to every
caller, so it rises when a part is split, against the first property. A name
counts once for the signature that names it, and once more for each
component that names it and the signature does not: components are read
apart, so a merge of parts that share nothing, or a component moved whole,
keeps the count (2026-12-08; once per part, two parts that both called `log`
cost one name less merged).

Within a part, the score is the sum over its **components**: the pieces of
its body that share no data (no local, parameter, attribute of `self`, or
output). Within a component, the score is the cases it tells apart, each
weighted by what that case gives:

    component = Σ over its paths (1 + attributes of self assigned on the path)
    part      = Σ components + what it names
    package   = Σ parts

This is the target's shape. The logarithm of a part's behaviours is a sum,
over the cases it tells apart, of what each case may give. The cases are the
**paths** through the component, counted acyclically: sequential branches
that both continue multiply (`if a … if b …` is four cases), a branch that
exits adds the paths that reach it (a guard first in a part is one more
case), arms add, a loop is its body's cases (whether it runs at all tells
nothing apart), and a comprehension counts as the loop it abbreviates. So:

- A split along a cut that little crosses lowers the score: a product of
  cases becomes a sum, plus the composing part's path and a name for each
  part it calls. A product of k factors gains where it exceeds their sum by
  more than k + 1: from 3 × 4, or 3 × 3 × 3. 3 × 3 breaks even (9 against
  3 + 3 + 1 + 2), and 2 × 2 × 2 gains only where the composer is handed the
  values rather than calling for them. A name costs a case until widths
  (rung 2) price it by its signature. (Corrected 2026-12-08: this said the
  gain began at 3 × 3, which `properties/split-natural-3x3` refuted.)
- A merge of two parts that share nothing leaves their components, each
  naming what it named: the score is unchanged, so never lower.
- A concern moved whole, unchanged, keeps its paths and what they give, and
  as many paths reach it: the score is unchanged. A concern that multiplies
  with a host's branches is not unchanged when moved: it was entangled, and
  the move is a split.

Each quantity is a column, a function whose doc comment names what it stands
in for; a better approximation replaces one. The composite uses `paths`, the
attributes assigned, and the names. Columns shown beside them for
calibration (branch points, mentions of `object`, attributes read) feed
nothing until calibration earns them a place. A mention of `object` costs
nothing by itself: an input never inspected is like a type parameter, and one
told apart by `isinstance` already counts in the paths.

## Labelled pairs

`pairs.tsv`: two revisions of a package, which the owner judged
simpler, and their words. A pair the scorer ranks wrongly is marked either a
defect of the scorer or a question for the owner. A change to the scorer is
kept if `calibrate`'s count does not fall.

[brief]: ../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md
