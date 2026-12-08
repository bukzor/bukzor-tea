---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - measure/.claude/typescript.kb/2026-12-08-005-parity.md
required-reading:
  - measure/.claude/typescript.kb/CLAUDE.md
  - measure/.claude/typescript.md
  - measure/src/parts.ts
  - measure/src/parts.test.ts
  - measure/test/examples/README.md
  - measure/test/examples/names/unreachable-code/
  - measure/.claude/typescript.kb/2026-12-08-005-parity.md
---

# `unreachable names`: a name in code the checker judges unreachable

**Parent:** <https:../typescript.md> (wave 5)

## Problem Statement

The checker gives no declarations for a name in code it judges unreachable:
after a `return`, under a false `sys.version_info` test, under
`if not TYPE_CHECKING:` (unit 005's Open Questions; the case
`test/examples/names/unreachable-code/`). A reader reads that code, and the
last two run, so `parts.ts` loses edges the Python scorer had.

Decisions already made:

- A name in unreachable code resolves by scope, as pyright's binder sees it
  (the scope of the node, then outward; the symbol's declarations, landed as
  `parts.ts` lands any): the edges the Python scorer had there come back.
- An attribute in unreachable code is resolved only where its base resolves
  without types (a module, a class, an import's alias); otherwise it names
  nothing, and a case shows that limit.
- Reachable code is untouched: the fallback runs only where the checker
  judges the node unreachable, never as a second opinion.

Re-record the cases this changes (`pnpm run record:examples`), review the
diff (only `names` and the score of the parts with unreachable code), and
update the case's row in `test/examples/README.md`.

**Scope (only these files):** `measure/src/parts.ts`, `measure/src/parts.test.ts`,
`measure/test/examples/` (the cases' recordings, a new case if the attribute
limit needs one, the README's rows), and this file.

## Steps

Read at commit `b72258a`.

- [x] `src/parts.test.ts`: names in unreachable code, by scope and through a module, class or alias; the limit; seen red
- [x] `src/parts.ts`: the fallback, only where the checker judges the node unreachable
- [x] re-record; review the diff; the case's row in `test/examples/README.md`
- [x] checks clean; commit

## Decisions

- **Gate:** `AnalyzerNodeInfo.isCodeUnreachable(name, reader)`, the very test by which `getDeclInfoForNameNode`
  returns nothing; reachable names take the checker's path unchanged (python/tea at HEAD: `score` identical before
  and after).
- **A name** in unreachable code: `getDeclInfoForNameNode(name, /* skipUnreachableCode */ false)`, which for a
  plain name is the evaluator's own scope lookup (`lookUpSymbolRecursive`), forward references as it treats them.
- **An attribute** there: not that call's member path, which resolves the base by its type (mutation A: `self.other`
  and `c.method` named). Instead the base's symbol by scope (`lookUpSymbolRecursive`), kept where a declaration
  resolves to a class or a module (an import's alias followed), its type from `getInferredTypeOfDeclaration`; the
  member by `lookUpClassMember` (so a base class's member is found, by the MRO) or `ModuleType.getField`. A
  submodule an `import a.b` implies has no declaration: its symbol's synthesized type, if a module.
- **Internals taken**, beyond 001-004's: `analyzerNodeInfo.isCodeUnreachable`, `typeUtils.lookUpClassMember`,
  `types.isInstantiableClass`/`isModule`/`ModuleType.getField`, `symbol.Symbol` (`getSynthesizedType`,
  `getDeclarations`), and the evaluator's `lookUpSymbolRecursive`, `getInferredTypeOfDeclaration`, and
  `getDeclInfoForNameNode`'s second parameter.
- **The attribute limit is shown by a unit test**, not a new example: `parts, unreachable code` / "names no attribute
  whose base resolves only through types" (`self.other`, `c.method`). An example would repeat it at 1-2 s a run.
- **Red:** the first two tests failed on the stub (nothing named); each branch was then seen red under a mutation of
  the compiled module (`trash/007/`): A, the checker's member path in place of the structural one (the limit test);
  B, no class holders; C, no implied submodule; D, no fallback for names.

## Open Questions

## Final report

`pnpm run check` in `measure/`: tsc and prettier clean, 263 tests, 262 pass, 1 todo (`checker/excluded-file`,
known); three new in `src/parts.test.ts` (`parts, unreachable code`). Re-recorded (88 s): two `rows.json` changed,
in `names` and the score only, each back to the Python scorer's rows from before unit 005:
`names/unreachable-code` (`m.after_return`, `m.for_older_python` name `m.LIMIT`, score 1 -> 2) and
`regression/several-declarations` (the unreachable `lib.helper` names `lib.LIMIT`, 1 -> 2). No `diagnostics.json`
changed. `test/examples/README.md`: the case's row, and a row under prior weaknesses. Deviations: no new example for
the attribute limit (a Decision). The code: `measure/src/parts.ts` (`declarer`).
