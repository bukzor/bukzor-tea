--- # workaround: anthropics/claude-code#13003
git-caution: personal
---

# bukzor-tea

A generalization of MVC that applies to any subsystem, with a TEA-style library
as its first use. The design is one claim ledger,
`docs/dev/claims.kb/generalized-mvc.md`; its `!` claims are the owner's goals.

## Who writes where

> [!@bukzor] 2026-12-02, sensatim: the session `generalized-mvc-boss` is
> appointed boss of the other agents. It coordinates and instructs them, spawns
> separate agents, and may replace them.

> [!@bukzor] 2026-12-03, sensatim: the ledger's writer may amend a `!` claim to
> match what the owner now means (a retcon), keeping the owner's sense.

The coordinator directs them as the owner would, by
`docs/dev/subagent-handoffs.kb/owner-modus-operandi.md`.

Several agents work this tree at once. Each path has one writer, and everyone
else only reads it.

| Path                                                                                                    | Writer                                                                                                               |
| ------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `docs/dev/mealy-kernel/`                                                                                | the kernel session, `mealy-kernel`                                                                                   |
| `docs/dev/claims.kb/generalized-mvc.md`, `docs/dev/subagent-handoffs.kb/`, this file, `.gitignore`      | the coordinator                                                                                                      |
| `docs/dev/unruled.kb/`                                                                                  | the coordinator, and the owner, who answers in place                                                                 |
| `python/`, `spec/`                                                                                      | the session `python-rationalize`, by the owner's instruction, while its plan `python/.claude/rationalize.md` is open |
| `typescript/`                                                                                           | the agent whose open handoff file lists the path                                                                     |
| `docs/dev/SPEC.md`, the rest of `docs/dev/claims.kb/`, `docs/dev/design-space-exploration.*`, `spikes/` | nobody: the earlier TEA-spec effort, frozen as evidence                                                              |

A handoff file is the one exception: the coordinator writes its brief, and the
agent it is assigned to writes the record beneath.

The index is shared, so every `git add` and every commit names its paths
(`git commit-files PATHS -- -m MSG`).

## Current work

`docs/dev/subagent-handoffs.kb/` holds the plans in flight, and says how agents
are briefed and how a live session is woken. `docs/dev/unruled.kb/` holds what
waits for the owner.

Since 2026-12-05 the owner reshapes the design in the Python, with the session
`python-rationalize`: its plan, its todo list and its peers' notes are under
`python/.claude/`. The ledger's head note says how to read the ledger meanwhile,
and `.claude/todo.md` lists what is owed.
