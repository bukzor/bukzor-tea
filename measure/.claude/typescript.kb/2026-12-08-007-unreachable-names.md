---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
