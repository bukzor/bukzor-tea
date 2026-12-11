---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/simpler.md
  - measure/claims.md
  - measure/README.md
  - measure/src/moves.test.ts
  - measure/src/program.ts
---

# `self-names-its-class`: a method's `self` names its class; the checker blind to the ambient `.venv`

**Parent:** <https:../moves.md> (After 014)

## Problem Statement

Two independent fixes, one unit since both are small and in `src/`.

1. **`self` names its class.** On `equal/method-or-function`, judged a tie,
   each function names `shapes.Rect` in its annotation while each method
   reaches the same class through `self` and names nothing, so the pair
   differs by 2 names; that one pair forces the price of a name to 0
   against all 42 others (`formalization.md`, JUDGE_FORCES). The reader of
   a method resolves `self`'s class as the reader of the function resolves
   its annotation (TOLD_OR_READ in `simpler.md`). Make a method's `self`
   name its class wherever the function's annotation would, per component
   as NAMES does. A `self` a component never reads names nothing, as an
   unread parameter's annotation would not; check that against how the
   scorer prices an unread annotated parameter today, and match it.

2. **The checker sees no Python environment under the default
   configuration.** Since 5f81968 (another session's, at the repository
   root), `checkPackage` without a configuration resolves `import pytest`
   from the repository's `.venv/lib/python3.14/site-packages`, and
   `program.test.ts` "resolves imports among the sources, and only among
   them, with no Python environment" fails. basedpyright fills
   `pythonPath` from a `.venv` under the project root when no venv or
   python path is set (`analyzer/service.ts`, near "defaultVenvPath"); why
   it reaches the repository root's from `measure/pyright/default-project`
   is not yet known. Find out, and make the default configuration see no
   environment whatever the surroundings, without editing anything outside
   `measure/`.

The gate is KEPT_IF, and `pnpm run check` clean but `checker/excluded-file`.
Report every pair whose verdict changes, both ways, the unjudged pairs'
totals before and after (their counts at abde0a3 are the ones fixed before
judging; re-recording them is expected), and `calibrate`. Run `recertify
measure/formalization.md` and report what changed; edit nothing of it. If
the gate fails for fix 1, revert fix 1 alone and report why.

Scope: `measure/src/`, new cases under `measure/test/examples/properties/`
or `regression/`, the re-recorded `rows.json` and `diagnostics.json`
files, `DISAGREE` in `measure/src/moves.test.ts`, and this file. Not the
ledgers, the README or the plan: report what they should say.
