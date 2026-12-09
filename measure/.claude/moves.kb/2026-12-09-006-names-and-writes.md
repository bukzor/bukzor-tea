---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/claims.md
  - measure/README.md
  - measure/test/examples/README.md
  - measure/src/part.ts
  - measure/src/parts.ts
  - measure/src/columns.ts
  - measure/src/components.ts
  - measure/src/properties.test.ts
  - measure/src/moves.test.ts
---

# `names-and-writes`: a signature's names by use, writes per attribute, lookups

**Parent:** <https:../moves.md>

## Problem Statement

Three changes the design ledger, `measure/claims.md`, decides and marks
`(todo)`. Make each, one commit apiece, so each can be reverted alone.

1. **SIGNATURE_BY_USE** (answering MERGE_SIGNATURE and MOVE_GAPS's second
   case). A part's signature names today count once per part, so merging
   two parts whose signatures name one definition lowers the score by 1,
   against MERGE_KEEPS (with SHARE_NOTHING's reading). Instead a signature's
   names belong to the components that use them: a parameter's annotation
   and default to each component that reads the parameter, the return
   annotation to each component that returns, decorators and the rest to
   the part once. Amended while you run (the design ledger, 2026-12-09): a
   parameter no component reads counts its annotation on its own, as a
   component of its own for names; charged to the part once, two parts
   each with an unread `cfg: Config` pay `Config` once merged. Add that
   merge to the failing property tests. First write the failing cases as property tests
   (`src/properties.test.ts`): a merge of two parts whose signatures name
   one definition, and a move into a part whose signature names what the
   concern names. Then the fix.
2. **WRITES_PER_ATTRIBUTE**. A path's weight counts each attribute of `self`
   it assigns once; today `columns.ts` counts each assignment ("an attribute
   assigned by two statements on one path counts twice"). The
   formalization's note: per attribute, a block carries, per attribute, how
   many of its paths assign it (`measure/formalization.md`, WRITES_COUNTED);
   read that claim, and nothing else of that file is yours to follow.
3. **LOOKUPS** (for MISS_STRIP and MISS_TUPLE). A member outside the package
   that a part names (`str.strip`, `len`, `json.loads`) and a position in a
   value of a fixed-length tuple type (`config[2]`) are lookups a reader
   resolves, counted as names are: once per component, as PER_COMPONENT
   counts. Keep them a column of their own, `lookups`, beside `names`, and
   add it to the composite; the rows' `names` lists stay the package's
   definitions. The checker gives both (an outside declaration; a
   subscript's base type).

Scope: `measure/src/` (any module and its tests), `measure/README.md`
("The model" only), `measure/test/examples/README.md` (the tables only),
recorded `rows.json` under `measure/test/examples/`, `src/moves.test.ts`'s
`DISAGREE`, and this file. Not `measure/claims.md` or
`measure/formalization.*`: the coordinator updates the claims on receipt.

Decisions already made:

- Each change is kept only if: `pnpm run check` is clean; the properties
  hold (with the new ones); `pnpm -s scorer calibrate` ranks 5 of 5 by
  `score`; and the moves' agreements (24 of 26, the 3 ties equal) do not
  fall. One that fails is reverted and reported with what it broke. Record
  the gates' numbers after each commit in Steps.
- After each change, `pnpm run record:examples`; a table row that changes
  verdict says so; a moves pair that changes agreement leaves or enters
  `DISAGREE`, reported.
- LOOKUPS's weight is 1, as a name's. If it fails a gate at 1, say which and
  by how much; do not tune it.

## Steps

- [x] Baseline at a83f787: check 456 tests, 453 pass, 3 todo; calibrate
      `score` 5 of 5 (022 by 268 → 267); moves 24 of 26, ties equal.
- [x] SIGNATURE_BY_USE, commit "SIGNATURE_BY_USE, a signature's names by
      use": four property tests red (3 < 4 twice, 3 < 4 unread, 6 < 7
      move), then green. Gates: check 463, 460 pass, 3 todo; moves 24 of
      26, ties equal (two after sides rose, both still agreeing);
      **calibrate 4 of 5**: 022 goes 268 → 269. Reverted in the next commit,
      which keeps the four tests as todos (`BY_USE`); gates back at
      baseline (check 460, 453 pass, 7 todo; calibrate unchanged).
- [x] WRITES_PER_ATTRIBUTE, commit "WRITES_PER_ATTRIBUTE": a path's
      weight per attribute, WRITES_COUNTED's block (a pair of paths assigns
      an attribute unless neither half does). Its case red (2 !== 1), then
      green. Gates: check 461, 454 pass, 7 todo; calibrate unchanged, 5 of
      5; moves unchanged, 24 of 26, ties equal; no `rows.json` changed.
- [ ] LOOKUPS: a `lookups` column, and in the composite.

## Decisions

- SIGNATURE_BY_USE: "reads the parameter" is any mention of its name in
  the component, nested scopes included, as a component's data keys are.
  "Returns" is a `return`, `yield` or `yield from` outside a nested
  scope; a return annotation where no component returns goes to the part.
- 022's fall is the rule as written, not a defect: `Each.step` and
  `Sampled.sources` return split tuple displays, and each element's
  component pays the return annotation's name (+1 each). Attributing a
  `tuple[...]` annotation's arguments per element would not save it:
  `Sampled.sources` is `Sequence[Source]`, and 022 would tie at best.
- Fixed in passing (kept): `columns.test.ts`'s `part` dropped a return
  annotation's names, its parent being the function node.

## Open Questions

## Final report
