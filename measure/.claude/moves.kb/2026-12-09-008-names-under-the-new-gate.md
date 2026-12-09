---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/claims.md
  - measure/README.md
  - measure/test/examples/README.md
  - measure/.claude/moves.kb/2026-12-09-007-names-retried.md
  - measure/src/columns.ts
  - measure/src/components.ts
  - measure/src/properties.test.ts
  - measure/src/moves.test.ts
---

# `names-under-the-new-gate`: LOOKUPS back, SIGNATURE_BY_USE per element

**Parent:** <https:../moves.md>

## Problem Statement

The owner has demoted the real project's pairs: `calibrate` is reported,
never a gate (the design ledger, `measure/claims.md`: REAL_MOVES_DEMOTED,
KEPT_IF). Both of 007's changes failed only on `calibrate`'s pair 022, or
on a reading since changed. One commit apiece, each revertible alone.

1. **LOOKUPS under SHARED_NAME**: re-apply 007's 88b5de2 (`git revert
   2ead142`). Then `pnpm run record:examples`; update
   `measure/test/examples/README.md`'s tables and `DISAGREE` for the pairs
   it moves (007 saw `lift-bad-stripping` agree, `cut/good-report-flag`
   tie); `measure/README.md` "The model" gains the column, in a sentence or
   two.
2. **SIGNATURE_BY_USE under RETURN_ELEMENTS as the ledger now holds it**:
   one output per element. A returned tuple's elements stay separate
   components, and each element's component pays the names of its own
   element's type, never the whole annotation's: `tuple[A, B]` charges `A`
   to the first and `B` to the second; `Sequence[Source]` charges each
   element `Source`; an outside type pays nothing (SHARED_NAME). Start from
   007's f1abd79 if it serves, undoing its one-output join. 006's four
   `BY_USE` property tests leave todo, and 007's five merges must pass.

Scope: `measure/src/` (any module and its tests), `measure/README.md`
("The model" only), `measure/test/examples/README.md` (the tables only),
recorded `rows.json` under `measure/test/examples/`, and this file. Not
`measure/claims.md` or `measure/formalization.*`.

Decisions already made:

- Gates (KEPT_IF): `pnpm run check` clean, the properties hold, and the
  moves' agreement (24 of 26, the 3 ties equal) does not fall. A change
  failing one is reverted and reported with the numbers. Record the gates,
  and `calibrate`'s numbers as a report, after each commit in Steps.
- LOOKUPS's weight is 1; do not tune it.

## Steps

- [x] Baseline at 6588e06: check 461, 454 pass, 7 todo; moves 24 of 26,
      ties equal; calibrate 5 of 5 (022 268 → 267).
- [x] LOOKUPS under SHARED_NAME (commit "LOOKUPS back"): 88b5de2's tree
      re-applied (its revert, 2ead142, reversed), the examples recorded;
      no row differs from 88b5de2's. **Gates hold**: check 465, 458 pass,
      7 todo; properties hold (the same 4 `BY_USE` todos); moves 24 of 26,
      ties equal (27 = 27 each), swapped: `lift-bad-stripping` agrees
      (14 → 16), `cut/good-report-flag` ties 20 = 20 and enters `DISAGREE`,
      `bad-config-as-tuple` 22 = 22. Calibrate, reported: 4 of 5, 022
      349 → 358.
- [x] SIGNATURE_BY_USE per element (commit "SIGNATURE_BY_USE per
      element"): 007's per-use homing, without its one-output join; the
      tuple split kept. columns tests red, then green; each new case also
      seen red under a mutation of the code it pins. **Gates hold**: check
      471, 468 pass, 3 todo (the known three); the properties hold, 006's
      four `BY_USE` tests un-todoed and 007's five merges passing; moves
      24 of 26, ties 27 = 27, `DISAGREE` unchanged. One row moves:
      `generalize/bad-registry-of-one` after 21 → 22 (still agrees).
      Calibrate, reported: 4 of 5, 022 349 → 362 (names 160 → 159, lookups
      81 → 94).

## Decisions

- By use applies to lookups as well as names: both are counted by one
  function, and SHARED_NAME rules a signature's outside operation (a
  default `json.loads`, a decorator) per component as it does a name.
- Element types are read from the annotation's syntax: `tuple[A, B]` of a
  display as long, `tuple[A, ...]`; a split yield looks in the first type
  argument (`Iterator[tuple[A, B]]`). Any other annotation, and every
  component returning other than a split element, pays it whole; what
  holds the elements (`tuple`, `Iterator`) goes to each component paying
  any of it.
- Each unread parameter is its own component for names; decorators and
  type parameters go once on their own where the body has no component.

## Open Questions

- `bad-registry-of-one`'s move is a COMPONENT defect, exposed by by-use:
  a nested `def put` does not join the later `return put`, since a
  definition's name is no mention (`isName`), so the return annotation's
  `Operation` is paid twice. COMPONENT says a local written joins; a fix
  is its own unit, gated like these.

## Final report

Both changes kept, one commit apiece, each revertible alone. Final gates:
`pnpm run check` 471 tests, 468 pass, 0 fail, 3 todo (`checker/excluded-file`,
`cut/good-report-flag`, `bad-config-as-tuple`); the properties hold, none
todo; moves 24 of 26, the 3 ties equal. Calibrate, reported only: 4 of 5,
022 349 → 362. Model: `measure/README.md` "The model" (lookups; the
signature by use). Tables: `measure/test/examples/README.md`. Code:
`measure/src/columns.ts` (`perComponent`, `returnHomes`). Deviation: none. Scratch: `trash/008/`.
