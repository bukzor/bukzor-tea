# What the design's principles decide for the Lean

> [!DRAFT] agent-authored 2026-12-08 by the session `python-rationalize`, on the
> owner's instruction of that day (`user-prompts.md`, last entry); vetoable.

The rules the design is decided by are claims of one ledger, written for the
Python: `/python/docs/dev/claims.kb/design.md`. A principle is stated there,
with the owner's words, and nowhere here. This file says what each one that
carries decides for the Lean, and links it. `CLAUDE.md`'s working rules 10 to 13
are the ones that bind; each names its section here.

## Already decided here

These carry, and the kernel had answered to each before the ledger was written.
Nothing changes.

| Principle                 | What answers to it here                                                                                |
| ------------------------- | ------------------------------------------------------------------------------------------------------ |
| [kinds][kinds]            | D-003: four constructors, delay and feedback merged. Working rule 1.                                   |
| [level of concern][level] | Working rule 1: a new feature is a derived form first. D-011: nondeterminism is a sibling.             |
| [class, not case][class]  | D-014, sums in place of bits, and D-015, on the owner's ruling against overfitting.                    |
| [two layers][layers]      | D-010, D-016, D-017: a rewrite found any way at all is kept only where a proof or `decEq` confirms it. |
| [deferral][defer]         | D-013: tools deferred until a need appears.                                                            |
| [prior art][prior]        | D-002: causal commutative arrows (`background.md`).                                                    |
| [grouping][grouped]       | D-012: one library per layer, imports one way.                                                         |
| [build both][probe]       | D-008: state, test, prove.                                                                             |

Not carried, since they are about Python: the public interface as
`{package}/{package}.py`, sibling tests, and `AssertionError` as the mark of a
bound.

## The Lean is the formal layer

By [two layers][layers] and the ledger's [`CARES`][cares] ("formalism is
rigorous and simple, implementation is useful and usable"), the two halves have
two homes. The `Tea` library says what `/python/tea/` means, in definitions
small enough to prove things about; the Python does the work, and is right as
far as it matches. So:

- The Lean is not asked to be fast, or to run a program. A definition bent
  toward how the Python computes a thing is a defect here.
- The Python is the reference for what is meant ([`PYTHON_REFERENCE`][pyref]);
  the Lean is the reference for whether it holds. Where the two differ, the
  difference is a finding for the Python's session, sent as a file, before
  either is changed.
- What a host does for speed, and the Python's pump holds as state, is the
  Lean's to prove equal to the plain definition ([proved equal][equal]).

## A statement reads as a sentence

By [the reading test][reads]: a definition's name and type, and a theorem's
statement, can be read aloud as a true sentence about the thing, and for the
`Tea` library as a sentence the spec could hold. A statement that needs its
proof read to be understood is restated, or split. `docs/tea.md` already maps
each definition to its paragraph of the spec; the rule asks the same of each
theorem. Working rule 10.

## Simpler, which is not smaller

By [simpler, not smaller][simpler]: a law is stated in its simplest form, on the
record `Machine`, and a dense statement is split into more, simpler lemmas even
where that is more lines. The owner said the same of this formalization:

> [!@bukzor] 2026-12-08 (`../machine-parallel.md`): "As long as we can assert
> such things at runtime, and the formal proofs are simple and rational then
> it's good enough."

Working rule 11.

## A premise is a hypothesis

In the Python a bound is carried by a type where a type can carry it, and
asserted where none can ([types][types], [totality][total]); a few rules are
only stated, and nothing checks them ([premises][premises]). In Lean every one
of those is the same thing: a named hypothesis of the theorem that needs it, or
a field of the structure. So the Lean is where the Python's premises are
counted:

- A theorem about the Python's behaviour takes as hypotheses exactly what the
  Python asserts or assumes on that path, each named for the Python's check.
- A hypothesis the Python neither checks nor states is a finding for the
  Python's session.
- A premise never lives in a comment or a docstring alone.

Working rule 12.

## The port adds no kind

By [kinds][kinds] and [one duty per kind][duty]: the Python's kinds were counted
and folded, and the count is part of the design. The formalization has the same
ones (an event, a mealy machine, a tea machine, a subscription as a machine, a
place, a performer), each a definition, and no other. A kind the proofs want and
the Python lacks, such as an address beside an event, is first tried as a
derived form (working rule 1); if it cannot be, it is a finding for the Python's
session and a decision in `decisions.md`, since it claims the Python's count is
wrong. Working rule 13.

## A proof that is cited is built

By [loud failure][loud] and [a check outlives the checker's word][check]: a
proof is evidence only while something reruns it. Four checks sit beside notes
and outside the build (`tea-run.RunCheck.lean`, `tea-thinning.SkipCheck.lean`,
`tea-view-inputs.Check.lean`, `../machine-parallel.RowCheck.lean`), and
`/docs/dev/formalization.md` cites their theorems. A change to `Mealy/` can
break one and nothing will say so.

> [!TODO] Every theorem another file cites is built by `lake build`: the four
> checks join a library of their own (D-012: one library per property), or their
> theorems move into `Tea/` with the port.

Until then a citation of one gives the date and toolchain it was last run on
(working rule 7). `CLAUDE.md`, "Next steps", item 5.

## Nothing kept without a use

By [minimality][minimal] and [incremental cost][cost]: code stays when it is
useful now or clearly useful once the present case is generalized a little, and
what it cost to write is no reason. `Tea/` formalizes the spec as it stood
before `a577375`, a design that no longer exists, and `lake test` fails on it.
Its proofs are of that design; which of them the port can reuse is not known.

> [!QUESTION] Is `Tea/` ported in place, or deleted and written again from
> `/docs/dev/formalization.md`? The port's brief decides (O-008). Until it does,
> nothing is added to the old `Tea/`.

## Done is said after the examples replay

By [done after the prior art's examples][done]: the Python was called finished
by a reviewer, and the next program built on it found a fault in composition.
For the Lean the same test is a trace: the port is done when `lake test` replays
every trace under `/spec/*/traces/`, the counter beside the book included, and
the theorems the formal account cites are built. A proof of a law does not
license the word while an example does not replay. `CLAUDE.md`, "Next steps",
item 6.

[cares]: ../../../../python/docs/dev/claims.kb/design/owner-goals/cares.md
[check]:
  ../../../../python/docs/dev/claims.kb/design/principles/a-check-outlives-the-checkers-word.md
[class]:
  ../../../../python/docs/dev/claims.kb/design/principles/solve-the-class-not-the-case.md
[cost]:
  ../../../../python/docs/dev/claims.kb/design/principles/decide-on-incremental-cost.md
[defer]:
  ../../../../python/docs/dev/claims.kb/design/principles/what-churns-is-deferred.md
[done]:
  ../../../../python/docs/dev/claims.kb/design/method/done-is-said-after-the-prior-arts-examples-are-built.md
[duty]:
  ../../../../python/docs/dev/claims.kb/design/principles/one-duty-per-kind.md
[equal]:
  ../../../../python/docs/dev/claims.kb/design/architecture/the-fast-layer-is-proven-equal.md
[grouped]:
  ../../../../python/docs/dev/claims.kb/design/principles/code-is-grouped-by-property.md
[kinds]:
  ../../../../python/docs/dev/claims.kb/design/principles/kinds-are-counted-and-folded.md
[layers]:
  ../../../../python/docs/dev/claims.kb/design/principles/a-formal-layer-and-a-fast-layer.md
[level]:
  ../../../../python/docs/dev/claims.kb/design/principles/a-concern-lives-at-the-highest-level-that-can-address-it.md
[loud]:
  ../../../../python/docs/dev/claims.kb/design/principles/failure-is-loud.md
[minimal]:
  ../../../../python/docs/dev/claims.kb/design/goals/nothing-is-kept-without-a-use.md
[premises]:
  ../../../../python/docs/dev/claims.kb/design/architecture/every-premise-is-checked.md
[prior]:
  ../../../../python/docs/dev/claims.kb/design/principles/the-prior-art-is-honored.md
[probe]:
  ../../../../python/docs/dev/claims.kb/design/method/contending-forms-are-built-and-compared.md
[pyref]:
  ../../../../python/docs/dev/claims.kb/design/owner-goals/python-reference.md
[reads]:
  ../../../../python/docs/dev/claims.kb/design/goals/lines-read-into-english.md
[simpler]:
  ../../../../python/docs/dev/claims.kb/design/goals/simpler-not-smaller.md
[total]:
  ../../../../python/docs/dev/claims.kb/design/principles/total-by-assertion.md
[types]:
  ../../../../python/docs/dev/claims.kb/design/principles/types-carry-the-bounds.md
