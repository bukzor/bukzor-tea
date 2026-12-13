---
label: ROLE_RULES_TREE
standing: open
holder: agent
why:
  - what-a-run-can-see.md
  - party-kinds.md
---

# Whose rules does a role read when it runs on a tree other than `questions/`?

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: held
> meanwhile, each role definition names `questions/CLAUDE.md`
> (`measure2/.claude/agents/task-*.md`), so a run on a trial or case
> tree is told the real tree's rules. The copies of that file in other
> trees drifted from it: round 2's tree said `>-` where
> `questions/CLAUDE.md` says `|` (P9 in
> `measure2/process-trials.kb/what-the-failures-share.md`). Found
> building the first set
> (`measure2/process-trials.kb/2026-12-13-000-the-set.md`, Open
> Questions).

Closed by one rules file whose path a run is given with its tree, or by
the owner ruling that every tree keeps `questions/`'s rules.
