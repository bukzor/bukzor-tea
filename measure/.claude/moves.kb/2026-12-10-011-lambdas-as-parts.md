---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read PART, COMPONENT, SIGNATURE_BY_USE and the part-finding code
- [x] Nested definitions bind and capture; the `put` defect closed
- [x] Every function or lambda a part; LIFT_FREE's property test (red at
      5 against 10 before the change)
- [x] Re-record, `pnpm run check`, the gate; `calibrate` reported
- [x] Final report; commit

## Decisions

- **A nested `def` that captures nothing binds no local and says nothing**
  in the part around it; a reference to it names it. Forced by LIFT_FREE:
  were its name a local, two components calling it would join, and part
  once it is lifted. One that captures (`put`, `name`) binds its name, so
  `def put` joins `return put`.
- **A captured local costs nothing beyond the join** (not forced; simplest,
  and what an unannotated parameter in its place would cost).
- **A lambda's parameters take nothing from its binding's `Callable`** (not
  forced; simplest): the annotation is the binding statement's.
- **Qualnames are Python's `__qualname__`** (`m.f.<locals>.g`,
  `m.<lambda>`); a local class's methods are parts by it. A nested part's
  code, its decorators and defaults included, is none of the enclosing
  part's (`ownNodes`, `OwnWalker`).

## Final report

The gate holds: `pnpm run check` 552 pass, 0 fail, 13 todos (12 moves and
`checker/excluded-file`; 14 before); the property tests hold, LIFT_FREE's
included (`src/properties.test.ts`, case `properties/lift-free`, 10 = 10).
Agreement rose, 27 to 28 of 40 pairs; none fell. `calibrate`: 4 of 5,
unchanged, 022 still 349 → 362.

- `generalize/bad-rule-table`: 5 → 9, fixed (each lambda a path); off
  `DISAGREE`.
- `re-represent/bad-functions-as-lambdas`: 10 = 10, still a todo: each
  lambda counts the cases its function did. Respelled on one line, it is
  RESPELL_OR_REPRESENT's question (`../../simpler.md`).
- `bad-registry-of-one`: 14 → 24 (was 22): `put` now joins `return put`,
  so `register` pays `Operation` once; `put` and `total`'s lambda are
  parts. `regression/nested-function-cases`: `outer` 2, `inner` 3.
- Recorded rows changed beside them: `cut/bad-point-in-x-and-y` (+1 each
  side, the `key=` lambdas), `parts/odd-definitions`,
  `paths/degenerate-bodies`, `regression/parameter-named-like-definition`.

Code: `src/components.ts` (`locals`, `free`, `captured`, `mentioned`,
`ownNodes`), `src/parts.ts` (`scopes`, `OwnWalker`, `path`), `src/part.ts`,
`src/columns.ts`; tests in `src/components.test.ts`, `src/parts.test.ts`,
each new assertion seen red against the old scorer.

What others should say (outside this file list): PART and LIFT_FREE in
`../../claims.md` built, PART's "binds its name" limited to a `def` that
captures something, and SIGNATURE_BY_USE's `put` todo closed; the todo
entry's two defects (`put`, a closure's cases) closed;
`regression/nested-function-cases`' first line and `test/examples/README.md`
(the "Parts" paragraph, the prior-weaknesses row, the adversarial table's
two rows) updated; `../../README.md`'s "A part is a function or method".
Left open: a lambda bound to a local of a function names nothing where a
nested `def` would name one; shadowing through comprehension and class
scopes is still matched by spelling.
