---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - .claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md
  - measure/formalization.md
  - measure/formalization.certification.d/structure.rule.md
  - measure/formalization.certification.d/untold.rule.md
  - measure/test/examples/threshold-judging/README.md
  - measure/test/examples/threshold-judging/VERDICTS.md
---

# `held-out-pairs`: the second packet's pairs, built after the rule froze

**Parent:** <https:../moves.md>; step 2 of
`/.claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md`

## Problem Statement

The owner wants a held-out test of the amended counting rule: a second
small packet, its model verdicts committed before the owner judges. The
rules froze at 75838a3 (`structure.rule.md`, `untold.rule.md`); build the
pairs now, by the todo's "Principles for choosing the pairs": prefer a
verdict the cone forces (`formalization.md`, the cone's theories); prefer
where the amended rule (GLUE) and the rule it replaced count differently;
include a split inside one concern, a cut crossed by three or more users
needing both halves (SEPARATION_ALWAYS), and a pair inside each of GLUE's
two gaps as step 1 left the rule reading them. Small and plain, differing
in one counted thing or two pulling opposite ways, about twenty minutes of
the owner's judging; a dozen at most. The first packet's pairs and the
owner's principles from them are in `threshold-judging/`.

Each pair goes under `measure/test/examples/held-out/<slug>/`, its sides
`a/` and `b/` by a draw from Python's `secrets` that you do not print or
report, each recorded with `rows.json` and `diagnostics.json` like any
case. The slug names the difference, never a verdict. A table
`held-out/README.md` gives for each pair what differs, which principle it
serves, and the cone reading you expect only as "forced", "permitted" or
"open", never which side; the model's verdicts are `simple-f11n`'s to
commit (step 4). Do not write the owner's packet or its key: the
coordinator draws them later.

The blind counters of step 3 will see only the pairs' code, unlabelled:
keep comments and names free of what is being tested.

No moves test reads `held-out/`; keep it so. `pnpm run check` clean but
`checker/excluded-file` and the known todos.

Scope: `measure/test/examples/held-out/` and this file.
