---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
