---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Baseline at a83f787: check 456, 453 pass, 3 todo; calibrate 5 of 5
      (022 268 → 267); moves 24 of 26, ties equal.
- [x] SIGNATURE_BY_USE (commit "a signature's names by use"): four
      property tests red (3 < 4, 3 < 4, 3 < 4 unread, 6 < 7 move), then
      green. Check 463, 460 pass; moves 24 of 26 (two after sides rose,
      still agreeing); **calibrate 4 of 5**, 022 268 → 269. Reverted next,
      the four tests kept as todos (`BY_USE`).
- [x] WRITES_PER_ATTRIBUTE (commit "WRITES_PER_ATTRIBUTE"): WRITES_COUNTED's
      block, a pair of paths assigning an attribute unless neither half
      does. Red (2 !== 1), then green. Check 461, 454 pass, 7 todo;
      calibrate and moves unchanged; no `rows.json` changed. Kept.
- [x] LOOKUPS (commit "a lookups column"): `Part.lookups` from the checker,
      counted as `names`, in the composite at 1. Red (`[]`; `0 !== 5`),
      then green. **Split property fails**, 13 against 12; **calibrate 4
      of 5**, 022 405 → 424; moves 24 of 26 but swapped: `lift-bad-stripping`
      agrees (19 → 21), `cut/good-report-flag` misses (27 → 28: each cut
      function repeats `Sequence`, `str`, `append`, `sum`, `join`);
      `bad-config-as-tuple` 28 = 28. Reverted next.

## Decisions

- By use: a parameter is read where its name is mentioned (nested scopes
  too); a component returns by `return`, `yield`, `yield from`; a return
  annotation no component returns goes to the part.
- 022's fall is the rule, not a defect: `Each.step` and `Sampled.sources`
  return split displays, each element paying the return annotation (+1
  each). Per-element `tuple[...]` would not save it (`Sequence[Source]`).
- Kept: `columns.test.ts`'s `part` dropped return annotations' names.
- Lookups: a function, class, type alias, special form or module/class
  variable resolved outside the package, keyed by module
  (`builtins.str.strip`); a position is a constant index into a fully
  fixed tuple type, keyed as the checker prints it (`Page[0]`).

## Open Questions

- Both failures are one shape: what one part paid once, several parts or
  components each pay again (a tuple's return annotation per element, a
  builtin per split function). Whether a reader resolves `str` or a
  shared annotation per package, part or component decides both.
- 022 alone decides SIGNATURE_BY_USE, by 1 (268 → 267, by use 268 → 269);
  PAIR_022 is open. The ledger's 722c65d amendment (decorators and type
  parameters per component) is untried on 022.

## Final report

Kept: WRITES_PER_ATTRIBUTE. Reverted, each as a commit then its revert
(revert the revert to re-apply): SIGNATURE_BY_USE, with the brief's
unread-parameter amendment (calibrate), and LOOKUPS (split property,
calibrate). Kept from them: the `BY_USE` todo tests, the helper fix.
Final gates: check 461, 454 pass, 7 todo (3 known, 4 `BY_USE`); calibrate
5 of 5 and moves 24 of 26, ties equal, both unchanged. No README or table
changed: nothing kept changes a verdict or the model's prose.
