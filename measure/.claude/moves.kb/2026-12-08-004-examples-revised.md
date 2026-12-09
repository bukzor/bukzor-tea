---
managed-by: Skill(llm-subtask)
status: open
blocked-by:
  - measure/.claude/moves.kb/2026-12-08-003-paths.md
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/.claude/moves.kb/2026-12-08-001-examples.md
  - measure/.claude/moves.kb/2026-12-08-002-judge.md
  - ~/.claude/skills/formalize/claims.kb/presentation.md
  - ~/.claude/skills/formalize/claims.kb/presentation/
  - measure/test/examples/README.md
  - measure/src/moves.test.ts
---

# `examples-revised`: the judge's verdicts, applied; the gaps it found, filled

**Parent:** <https:../moves.md> (M1)

## Problem Statement

A judge (unit 002, on `fable`, at the owner's request) read unit 001's 23
pairs blind, then against their labels: keep 21, fix one, drop one, and five
gaps. Apply its verdicts, as the coordinator has accepted them, and fill the
gaps. Unit 001's brief governs everything it does not change below: layout,
meaning held fixed, the first line, sizes, agreement as tests, the README's
"Moves" table.

Scope: `measure/test/examples/moves/`, `measure/src/moves.test.ts`,
`measure/test/examples/README.md` ("Moves" only), this file. Do not change
the scorer.

Decisions already made:

- **Pair 17** (`degrees/good-checked-to-localized`) becomes a bad
  application, before simpler, by the judge's argument: rename it
  `degrees/bad-checked-to-localized`, and its first lines say why.
- **Pair 11** (`generalize/good-one-notify`): the judge's fix, a notifier
  with a body worth sharing, repeated by the three in before.
- **Ties**: two or three pairs that a knowledgeable reader calls equal, which
  the scorer must too: one differing only by a renaming, one only by the
  order of definitions or of independent statements, one by an equivalent
  idiom if you find one that is plainly no simpler. Under
  `moves/equal/<slug>/`; `moves.test.ts` asserts equal totals for them.
- **The gaps** the judge named, a pair each where you can make the verdict
  obvious at a glance, and none where you cannot (say so):
  - a bad drop, deferral, restriction or lift whose cost is the capability
    lost or a second purpose harmed, not the rule moved into callers (which
    five pairs already show);
  - re-representing well in a second domain, not the traffic light;
  - a cut of a kind, one half of which folds into a kind already there.
- **Every new or changed pair is judged blind again** before the scorer is
  tuned against it (unit 005, after this). So keep their first lines in
  `pyproject.toml` only, never in the code, and list them in your Final
  report.

## Steps

## Decisions

## Open Questions

## Final report
