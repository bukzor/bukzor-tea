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

<!-- links -->

[class]:
  ../../../../python/docs/dev/claims.kb/design/principles/solve-the-class-not-the-case.md
[defer]:
  ../../../../python/docs/dev/claims.kb/design/principles/what-churns-is-deferred.md
[grouped]:
  ../../../../python/docs/dev/claims.kb/design/principles/code-is-grouped-by-property.md
[kinds]:
  ../../../../python/docs/dev/claims.kb/design/principles/kinds-are-counted-and-folded.md
[layers]:
  ../../../../python/docs/dev/claims.kb/design/principles/a-formal-layer-and-a-fast-layer.md
[level]:
  ../../../../python/docs/dev/claims.kb/design/principles/a-concern-lives-at-the-highest-level-that-can-address-it.md
[prior]:
  ../../../../python/docs/dev/claims.kb/design/principles/the-prior-art-is-honored.md
[probe]:
  ../../../../python/docs/dev/claims.kb/design/method/contending-forms-are-built-and-compared.md
