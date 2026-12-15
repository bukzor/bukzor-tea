---
label: TASK_AGENT_TOOL
standing: open
holder: agent
why:
  - a-sub-agent-may-start-sub-agents.md
  - a-decomposition-is-an-answer.md
  - ../requirements.kb/independent-acceptance.md
---

# Should a task role be given the Agent tool?

Held meanwhile: no. The `task-*` roles list no `Agent` tool.

> [!DRAFT] agent-authored 2026-12-15, 25182370, vetoable: the tree is
> where the process splits work. A role run that hands pieces to
> sub-agents splits where the tree cannot see: the pieces get no
> acceptance run and no record. Withholding the tool keeps the split in
> the `q=` directories, where `task-work` poses sub-questions.

> [!@bukzor] 2026-12-15, 25182370, answering why the task roles have no
> `Agent` tool
>
> ah okay, gotcha. it's a way to ensure the system is used.

That reading is the owner's understanding of the held answer, and no
ruling to keep it.

The weaker form, a fan-out that only reads, in `task-propose` and
`task-accept`, is also untested.

An unchecked premise: whether a headless run's `total_cost_usd`
includes its sub-agents. Without it, a granted run's cost is unknown.

Closed by the "too big" and "compose" role cases, run with and without
the `Agent` tool on `task-work` once the box lands. If granted runs
still pose sub-questions, and cost or pass rate improves, grant it.
