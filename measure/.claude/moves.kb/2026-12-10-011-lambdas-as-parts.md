---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/claims.md
  - measure/README.md
  - measure/src/moves.test.ts
---

# `lambdas-as-parts`: every function or lambda a part, nested ones included

**Parent:** <https:../moves.md> (the new gate)

## Problem Statement

Build PART and LIFT_FREE as the design ledger (`measure/claims.md`) now
states them: a function, method or lambda is a part wherever it stands, a
nested one included. In the part enclosing it, a nested definition is a
statement that binds its name and reads the enclosing locals it captures.

This should close two filed defects (the todo entry
`.claude/todo.kb/2026-12-07-000-*.md`): a nested `def put` not joining a
later `return put`, which pays `bad-registry-of-one`'s return annotation
twice; and a closure's cases counting nowhere. It should also catch some
of RED_TEAM's misses, the pairs `re-represent/bad-functions-as-lambdas`
(10 → 0) and `generalize/bad-rule-table` (5 → 4). Report what each pair
scores after the change, fixed or not. Neither is a target to tune for.

What the ledger leaves to you:

- How a captured local is priced: as a name, or as nothing beyond the
  join.
- Whether a lambda's parameters are annotated by the `Callable` its binding
  declares.

Choose what the properties force. Where they force nothing, choose the
simplest, and say which you chose under Decisions.

The gate is KEPT_IF: the property tests hold, and the examples' agreement,
the adversarial pairs included, does not fall. Add a property test for
LIFT_FREE beside the others, `properties.test.ts`, with its case. Report
`pnpm -s scorer calibrate`; it is no gate. If the gate fails, revert the
scorer change and report why, as units 006 and 007 did.

Scope: `measure/src/` (the scorer and its tests), new cases under
`measure/test/examples/properties/`, the re-recorded `rows.json` and
`diagnostics.json` files, `DISAGREE` in `measure/src/moves.test.ts` (a
fixed miss leaves it), and this file. Not the ledger, the README or the
plan: report what they should say.

## Steps

- [ ] Read PART, COMPONENT, SIGNATURE_BY_USE and the part-finding code
- [ ] Nested definitions bind and capture; the `put` defect closed
- [ ] Every function or lambda a part; LIFT_FREE's property test
- [ ] Re-record, `pnpm run check`, the gate; `calibrate` reported
- [ ] Final report; commit
