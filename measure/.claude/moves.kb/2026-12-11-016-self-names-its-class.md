---
managed-by: Skill(llm-subtask)
status: done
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

## Steps

- [x] Fix 2: the default configuration blind to its surroundings (`src/program.ts`)
- [x] Fix 1: `self`/`cls` name their class (`src/parts.ts`, `src/components.ts`)
- [x] Re-record, check, `calibrate`, `recertify`

## Decisions

- **Why the `.venv` was found.** basedpyright passes over a `pyproject.toml`
  with no `[tool.pyright]`/`[tool.basedpyright]` section and keeps searching
  upward (`service.ts`, `_getExtendedConfigurations`). The default project's
  empty `pyproject.toml` was one, so the root's (5f81968: `venv = ".venv"`,
  `typeCheckingMode = "all"`) applied. Now the overlay holds a
  `pyrightconfig.json` of `{}`: found first in the project itself, ahead of
  any ancestor's `pyrightconfig.json`, and it ends the search. Every case's
  config has a section, so no row changed by it.
- **An unread `self` names its class, on its own.** The brief supposed an
  unread annotation names nothing; the scorer charges it once on its own
  (SIGNATURE_BY_USE). Matched: method and function score alike, `self` read
  or not (`parts.test.ts`).
- **`self.x` reads `self`.** `mentions` keyed `self.x` apart from `self`, so
  `properties.test.ts` "one class holding both" failed (15 against 16):
  `__init__`'s two components shared one charge. `mentions` now matches a
  key's base; it only homes signature names, which no `self` carried before.
- `cls` (class method, `__new__`) names the class; a static method's first
  parameter does not, read from the checker's function type.

## Final report

Gate KEPT_IF holds: `pnpm run check` 648 pass, 0 fail, 6 todo (5 misses and
`checker/excluded-file`); every property passes.

Verdicts: one changed, `equal/method-or-function` 10 → 12 now 12 = 12,
removed from `DISAGREE`; none lost; moves 38 of 43. Totals moved,
before/after was → now, each ranked as before: `cut/good-customer-and-its-address`
35/29 → 40/33; `degrees/bad-checked-to-localized` 20/26 → 21/26;
`degrees/good-restated-to-checked` 23/20 → 23/21;
`drop-or-defer/drop-good-cache-option` 27/11 → 31/13;
`generalize/good-one-notify` 39/23 → 40/24;
`lift-or-lower/lower-bad-redaction-in-store` 22/23 → 24/25;
`lift-or-lower/lower-good-retries` 26/21 → 28/24;
`re-represent/good-entry-as-signed-amount` 32/20 → 33/20;
`re-represent/good-light-as-literal` 23/10 → 24/10;
`restrict/good-ids-as-ints` 20/14 → 25/19. Unjudged: no row changed (none
holds a method); totals as fixed at abde0a3.

`calibrate`: score 4 of 5, unchanged; `names` 5 → 3, `heaviest` 1 → 2.
`recertify measure/formalization.md`: all pass, 52 of 87, unchanged; it reads
the `judged.tsv` snapshot, which does not see this change.

Owed elsewhere (not edited): `formalization.md` JUDGE_FORCES's third bullet,
and a new `judged.tsv` snapshot at this commit; `claims.md` NAMES and
`README.md` "The model": `self`/`cls` name the class as the annotation
would, and `self.x` reads `self`; `simpler.md` TOLD_OR_READ loses the tie
pair's objection; `moves.md`: 016 done, 38 of 43. Not mine, left alone:
`test/examples/unjudged/PACKET.md` modified, `PACKET.after.md` untracked.
