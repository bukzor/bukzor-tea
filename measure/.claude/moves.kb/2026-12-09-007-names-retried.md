---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/claims.md
  - measure/README.md
  - measure/.claude/moves.kb/2026-12-09-006-names-and-writes.md
  - measure/src/part.ts
  - measure/src/parts.ts
  - measure/src/columns.ts
  - measure/src/components.ts
  - measure/src/properties.test.ts
  - measure/src/moves.test.ts
---

# `names-retried`: SIGNATURE_BY_USE and LOOKUPS again, under two answers

**Parent:** <https:../moves.md>

## Problem Statement

Unit 006 built and reverted two changes, for one cause: a name several
components share was paid by each (its Final report). The design ledger,
`measure/claims.md`, now answers that cause. Retry both, one commit apiece,
each revertible alone, starting from 006's commits (`git revert` of its
reverts 3269c06 and 3e0429e is a fine start).

1. **SIGNATURE_BY_USE under RETURN_ELEMENTS** (the ledger's two claims). A
   returned tuple is one output: the statements computing its elements are
   one component (COMPONENT joins through the returned tuple), and the
   return annotation is paid once. 006 charged each element's component
   the whole annotation, which moved pair 022 from 268 → 267 to 268 → 269.
   Decorators and type parameters go to each component; an unread
   parameter's annotation counts on its own. Un-todo 006's four property
   tests.
2. **LOOKUPS under SHARED_NAME.** Count an outside operation (a member or
   function outside the package that a part calls or reads: `str.strip`,
   `json.loads`, `len`) and a constant index into a fixed-length tuple, once
   per component. An outside *type* named in an annotation (`str`, `float`,
   `Literal`, `Sequence`) is not a lookup; it is left to the widths work.
   006's split failure (13 against 12) came from those types.

Scope: `measure/src/` (any module and its tests), `measure/README.md`
("The model" only), `measure/test/examples/README.md` (the tables only),
recorded `rows.json` under `measure/test/examples/`, `src/moves.test.ts`'s
`DISAGREE`, and this file. Not `measure/claims.md` or
`measure/formalization.*`.

Decisions already made:

- Gates, as 006's: `pnpm run check` clean; the properties hold;
  `pnpm -s scorer calibrate` 5 of 5 by `score`; the moves' agreements (24
  of 26, the 3 ties equal) do not fall. A change failing a gate is reverted
  and reported with the numbers. Record the gates after each commit in
  Steps. LOOKUPS's weight is 1; do not tune it.
- Report pair 022's numbers for change 1 whatever they are, and for each
  change which moves pairs enter or leave `DISAGREE`.
- After each change, `pnpm run record:examples`.

## Steps

- [x] Baseline at 4d19fc9: check 461, 454 pass, 7 todo; calibrate 5 of 5
      (022 268 → 267); moves 24 of 26, ties equal.
- [x] SIGNATURE_BY_USE under RETURN_ELEMENTS (commit "SIGNATURE_BY_USE
      under RETURN_ELEMENTS"): components and names tests red, then green.
      **Calibrate 5 of 5, 022 268 → 265.** Moves 24 of 26, ties equal, none
      in or out of `DISAGREE`. **Properties fail**, five merges written as
      one function returning a tuple: "doing both" 1 against 2, "both name
      one definition" 6 against 7 (both passed before), and 006's by-use
      merges 2 < 4, 2 < 4, 3 < 4. Reverted next, the four `BY_USE` tests
      kept as todos, their reason updated. Check back to 461, 454, 7.
- [x] LOOKUPS under SHARED_NAME (commit "LOOKUPS under SHARED_NAME"):
      006's column, less any outside name inside an annotation. parts tests
      red, then green. Properties hold (006's split, 13 against 12, passes).
      Moves 24 of 26, ties equal, swapped: `lift-bad-stripping` agrees
      (14 → 16) and leaves `DISAGREE`; `cut/good-report-flag` ties 20 = 20
      and enters it; `bad-config-as-tuple` 22 = 22. **Calibrate 4 of 5**,
      022 349 → 358. Reverted next; check 461, 454, 7; calibrate 5 of 5.

## Decisions

- One output: no statement is split per element, a yielded tuple included
  (else a split yield pays the return annotation per element, the shape
  RETURN_ELEMENTS rules out); the `Unit` wrapper goes with it.
- By use: a return annotation no component returns counts on its own, as
  an unread parameter's; decorators and type parameters go to each body
  component, once where the body has none (not to the annotations' own
  components, which would charge a decorator per unread `self`).
- Lookups: every outside name in an annotation is excluded, by pyright's
  `isWithinTypeAnnotation` (a parameter's, the return's, a variable's),
  not only those that are types: `Annotated`'s metadata goes too.

## Open Questions

- RETURN_ELEMENTS against MERGE_KEEPS: as one output, a merge written as
  `return x, y` joins two straight-line concerns into one component, so
  their paths multiply (1 × 1) where they were summed (1 + 1). This is
  about components, not names: the merge fails with no names at all. Two
  ways out: the property tests' merges are not "sharing nothing" once
  their results share an output (then the tests are wrong, and so is
  SHARE_NOTHING's reading), or one output joins the elements for names
  only, which fails the return-annotation merge (3 < 4).
- 022 under LOOKUPS: +12 of its +10 net is `reference.py`, the formal
  reference the pair adds (`Reference.update` 0 → 7). That is PAIR_022's
  question again ("the right thing for the formalism"): whether a
  reference implementation is design a reader resolves.

## Final report

Neither change kept; each is a commit then its revert, to re-apply by
reverting the revert. SIGNATURE_BY_USE under RETURN_ELEMENTS fixes
calibrate (022 268 → 265, right by 3) but fails MERGE_KEEPS five times.
LOOKUPS under SHARED_NAME fixes the split property and MISS_STRIP but
fails calibrate (022 349 → 358) and loses `cut/good-report-flag`.
Final gates, as at the start: check 461 tests, 454 pass, 7 todo (3 known,
4 `BY_USE`, their reason updated); calibrate 5 of 5, 022 268 → 267; moves
24 of 26, ties equal. No README or table changed: nothing kept changes the
model or a verdict. Deviation: a yielded tuple is one output too (see
Decisions). Scratch: `trash/007/`.
