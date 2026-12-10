# What a reader must resolve, per part

A scorer of a Python package's design, in TypeScript on basedpyright's parser
and checker (`src/`). What "simpler" must mean, the properties any measure
keeps included, is [`simpler.md`](simpler.md); the sprint's brief is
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

The design as claims, governing where they and this prose differ:
[`claims.md`](claims.md).

> [!DRAFT] agent-authored 2026-12-07 by the session `design-scorer`, vetoable.

A **part** is a function, method or lambda, wherever it stands (rung 1). A
class is the sum of its methods. A nested function or lambda is a part of
its own; in the part around it, a nested `def` that captures a local binds
its name and reads what it captures, and one that captures nothing is named
where it is called, as a module-level function would be. Module-level and
class-level code outside a function is no part yet.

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
counts once for each component that names it: components are read apart,
so a merge of parts that share nothing, or a component moved whole, keeps
the count (2026-12-08; once per part, two parts that both called `log` cost
one name less merged). The signature's names go to the components that use
them: a parameter's annotation and default to each component that reads
the parameter, the return annotation to each that returns, an element of a
returned tuple paying only its own element's type (`tuple[A, B]` charges `A`
to the first), and decorators and type parameters to each. What no
component uses counts on its own. A **lookup** outside the package is counted as a
name is: an operation a part calls or reads (`str.strip`, `json.loads`,
`len`), and a constant position in a fixed-length tuple. An outside type in
an annotation is no lookup; its width prices it (below).

Within a part, the score is the sum over its **components**: the pieces of
its body that share no data (no local, parameter, attribute of `self`, or
output). Within a component, the score is the cases it tells apart, each
weighted by what that case gives:

    component = Σ over its paths (1 + attributes of self assigned on the path)
    part      = Σ components + what it names + what it looks up
    package   = Σ parts

This is the target's shape. The logarithm of a part's behaviours is a sum,
over the cases it tells apart, of what each case may give. The cases are the
**paths** through the component, counted acyclically: sequential branches
that both continue multiply (`if a … if b …` is four cases), a branch that
exits adds the paths that reach it (a guard first in a part is one more
case, and `assert c` is the guard `if not c: raise`; a statement the
checker finds never completing, as a call that never returns or a loop
never left, exits the paths that would go on past it; a `raise` a handler
or a swallowing manager catches at once is no exit, but the way into the
handler, the manager an empty one), arms add, a loop is its body's cases (whether it runs at all tells
nothing apart), and a comprehension counts as the loop it abbreviates. A
conditional expression and `and`/`or` count as the branches they abbreviate,
and a test reaches each arm by the paths on which it holds or fails: `a or b`
is two cases, as `a if a else b`, and `if a or b: … else: …` three, as
`if a: … elif b: … else: …` (2026-12-08). So:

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
attributes assigned, the names, the lookups and the contracts (WIDTHS' CONTRACT
in [`claims.md`](claims.md)). Columns shown beside them for
calibration (branch points, mentions of `object`, attributes read) feed
nothing until calibration earns them a place. A mention of `object` costs
nothing by itself: an input never inspected is like a type parameter, and one
told apart by `isinstance` already counts in the paths.

## What counts as simpler: changes of presentation

> [!@bukzor] 2026-12-08, of the moves in the formalize skill's ledger
> `claims.kb/presentation.md` (bukzor-agent-skills `3dc145d`): "to me, each
> of these is a 'simplification' / it would be excellent if our scorer
> would/could make them quantitative".

> [!DRAFT] agent-authored 2026-12-08 by the session `design-scorer`,
> vetoable: the rest of this section.

The theory's cost is a **rule that names several kinds**: "a case in every
proof about each kind it names, and a thought in every reader of each". Its
order: eliminated, below localized (stated once, the rest derived), below
checked, below restated. The model sees a rule only where code tells cases
apart, and a kind only where a function names it. Where a rule lives in
types, laws or tests, the model sees the move's costs and none of its gain.

Scored on the theory's own examples (`compare`, total, the scorer at `c3f854b`):

| move         | example                                                 | total          | what the model saw                                                                                                 |
| ------------ | ------------------------------------------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------ |
| cut          | 043, the pump cut along purity (`82c2b79~1`..`2753cec`) | 282 → 286      | the new parts and seam; the heaviest part fell, 35 → 25                                                            |
| re-represent | 066, places as indexes (`8532f9b`..`30b92c6`)           | 408 → 433      | the asserts and the row of N; not `First`, `Second`, `Anywhere` or eight type parameters gone, which live in types |
| generalize   | 022, Each and Sampled one kind (`pairs.tsv`)            | ranked wrongly | `reference.py` added; the kinds folded unseen                                                                      |

Each move, and what the model would need to weigh it:

| move         | its gain                            | its cost                                | the model today                                              | needs                                                               |
| ------------ | ----------------------------------- | --------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------------- |
| fold         | the rules telling two kinds apart   | a kind doing two jobs                   | the branches that went, if code; not the kind                | kinds as parts                                                      |
| cut          | the rules saying which job is meant | the seam, more parts                    | the seam always; the gain if it was branches                 | kinds as parts; the split threshold                                 |
| lift, lower  | the rule gone above the layer       | the equivalence, proved or tested       | zero for a whole move, by the third property; tests unscored | a reader per layer: one layer's parts and the interfaces it imports |
| generalize   | the special case's rules            | the rule for instances nobody asked for | the cost                                                     | kinds as parts; a type parameter free (rung 2)                      |
| restrict     | the narrowed-away cases             | what they served                        | the branches that went, if code                              | widths (rung 2)                                                     |
| re-represent | the rule true by construction       | what must now be asserted               | the asserts only                                             | kinds as parts; widths                                              |
| drop, defer  | the rule, with its capability       | the capability                          | the gain, as any deletion                                    | nothing; but see below                                              |

So the measure is helpful for a move only where the rules it removes were
written as branches. In this repository most are written as types and laws.

**Kinds as parts**: each class, protocol and type alias is a part, scored
by the package's kinds it names, with its signature's rules, as a function
is. A cross-cutting rule is then a statement naming several kinds,
eliminated when it is gone, localized when it is named instead of restated.

**Meaning held fixed**: the theory compares presentations of one meaning.
The score cannot tell a presentation from a redesign, so a dropped
capability always reads as simpler, and 066's row of N and 063's refusal
add capability beside their moves. A pair must say whether its meaning
changed.

## Widths: the entropy of an interface (rung 2)

The owner's asks are ENTROPY_ASK and RENORM_ASK in [`simpler.md`](simpler.md),
of a flag every caller of a lowered store must pass
(`moves/lift-or-lower/lower-bad-redaction-in-store`); and, 2026-12-09:
"float has a finite entropy".

> [!DRAFT] agent-authored 2026-12-09 by the session `design-scorer`,
> vetoable: the rest of this section.

A name costs the entropy, in bits, of the interface it names, in place of 1.
A type's entropy is that of the maximum-entropy distribution over its
values, given what the type says:

| type                                                 | bits                                                                 |
| ---------------------------------------------------- | -------------------------------------------------------------------- |
| a type parameter                                     | 0: it cannot be inspected                                            |
| `None`                                               | 0                                                                    |
| `bool`; `Literal` or enum of k                       | 1; log₂ k                                                            |
| `float`                                              | 64 (Python's is a double)                                            |
| a product (fields, tuple, parameters)                | the sum                                                              |
| a union                                              | log₂ Σ 2^Hᵢ (`bool \| None` is log₂ 3)                               |
| an unbounded type (`str`, `int`, `bytes`, `list[T]`) | its unit times each element's width: `str` ≈ 7 `len(str)`; see below |
| `object`                                             | the largest of the table, a cap                                      |

The renormalization is the mean size. Given only a mean length L, the
maximum-entropy distribution of lengths is geometric: long strings
exponentially rare, an infinite one of probability zero, and the entropy
finite. Over an alphabet of A characters, a `str` is
log₂(e(L+1)) + L log₂ A bits. Where both sides of a comparison keep the
same `str`, L cancels; where one narrows it (to a `Literal`, an enum, an
`int`), the gain grows with L, so a freeform string costs much.

The owner's ruling, UNITS_HELD in [`claims.md`](claims.md): each scale is a unit, left unset, one per unbounded type: `len(str)`,
`len(bytes)`, `len(list)`, `bits(int)`. A width, a part's score and a
package's are polynomials in the units with nonnegative coefficients: a
`str` of printable characters is ≈ 7 `len(str)` (log₂ 95 is 6.6; the
length's own entropy, logarithmic in `len(str)`, is dropped), a
`list[str]` 7 `len(list)` `len(str)`. A size an annotation bounds is a
number: `Annotated[str, MaxLen(8)]` is 56, comparable with 7 `len(str)`. A
comparison is decided at every value of the units when the difference's
coefficients share a sign, and otherwise reports where it turns
(`len(str)` > 3). A union of members in different units is their sum, an
overestimate by at most the narrower member. Rows are ordered as the units grow,
and `calibrate` counts only a comparison that holds at every value of them.

The owner's correction, of charging each caller the full entropy of every
interface it names: CALLS_LIMITED in [`simpler.md`](simpler.md). A call costs its caller the relative entropy of the arguments it passes
against the callee's interface: D(P_args ‖ U) = H(U) − H(P_args), where U is
the interface's maximum-entropy distribution. Arguments passed through from
the caller's own inputs, of the same type, cost 0. A constant costs the
parameter's full width; a default is the constant it stands for. Conditional
entropy, H(args | the caller's inputs), was declined: for deterministic code
it is always 0.

From the checker: H(U) from the declared parameter types, H(P_args) from the
inferred type of each argument expression (`True` is `Literal[True]`, 0
bits). So a string literal passed to a `str` parameter costs a freeform
string's width at every call, and the same call to a `Literal` or enum
parameter log₂ k. The name itself keeps its 1, for the interface chosen.
Proposed, since declared types price `print("done")` and a pass-through
wrapper `f(msg: str)` of it differently (the cap against a `str`), and
charge a message the width of a freeform string. A parameter has three
sets: the values its type declares ⊇ the values the callee accepts (the
rest reach an error) ⊇ the classes it tells apart (branches on). Its
interface carries a hidden contract, log₂ |declared| − log₂ |accepted|,
paid by each reader that names it; a call pays its choice relative to the
classes told apart. `print("done")`: all accepted, none told apart: 0. A
`mode: str` the callee splits two ways, raising otherwise: ≈ the width of a
`str` in contract, 1 bit of choice; as a `Literal`, 0 and 1. A parameter
passed on unconditionally inherits its callee's sets, so a pass-through
wrapper prices a call as its callee does. A library callee's sets are its
declared ones for finite types, and an unbounded type is all accepted and
none told apart.
Still unseen: a computed argument of the declared type (`x.strip()` is a
`str`, 0 bits). To be tested against the properties before it is trusted.

## Labelled pairs

`pairs.tsv`: two revisions of a package, which the owner judged
simpler, and their words. A pair the scorer ranks wrongly is marked either a
defect of the scorer or a question for the owner. A change to the scorer is
kept if `calibrate`'s count does not fall.

[brief]: ../.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md
