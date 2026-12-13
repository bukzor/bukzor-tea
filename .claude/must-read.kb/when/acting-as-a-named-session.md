# When acting as a named session, or changing a path your task did not name

> [!@bukzor] 2026-12-02, sensatim: the session `generalized-mvc-boss` is
> appointed boss of the other agents. It coordinates and instructs them, spawns
> separate agents, and may replace them.

> [!@bukzor] 2026-12-03, sensatim: the ledger's writer may amend a `!` claim to
> match what the owner now means (a retcon), keeping the owner's sense.

> [!@bukzor] 2026-12-07, sensatim: the coordinator determines each agent's
> license on initiative, the changes it may make on its own, and tells the
> agent. For anything outside its license an agent asks the coordinator what to
> do. Only the coordinator changes an agent's license.

The coordinator directs them as the owner would, by
`docs/dev/subagent-handoffs.kb/owner-modus-operandi.md`. The licenses below are
its own. ([!DRAFT] agent-authored 2026-12-07 by the coordinator, vetoable.)

Several agents work this tree at once. Each of them may, without asking:

- Do what the owner tells it. Where that goes beyond its license, it sends the
  coordinator a pointer afterwards.
- Read anything, and name the commit it read.
- Change its own paths (the table below) on its own judgment, itself or by
  sub-agents it launches.
- Write scratch in `/trash/`, and notes for the Python's session in
  `/python/.claude/postbox/from/<its name>/`.
- Commit and push what it wrote. The index is shared, so every `git add` and
  every commit names its paths (`git commit-files PATHS -- -m MSG`).
- Point another agent at a commit or a file.

For anything else it sends the coordinator what it would do and why: a message
to `generalized-mvc-boss`, with a file for anything long. That covers a change
to another agent's path, an instruction to another agent, a review of another
agent's work, and work that a todo list
(`/.claude/todo.md`, `/python/.claude/todo.md`) gives to someone else or does
not hold. When the owner rules on something beyond its paths, it quotes them in
its own record and points the coordinator there, and the coordinator files the
ruling in the ledger.

| Agent                | Its paths                                                                                                                                                                         | Its work                                                                                                                                                                                                                                         |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| the coordinator      | `docs/dev/claims.kb/generalized-mvc.md`, `docs/dev/subagent-handoffs.kb/`, `/.claude/`, the root `CLAUDE.md`, `measure/CLAUDE.md` and `measure/goals.md`, `.gitignore`, `.envrc`; `docs/dev/formalization.*`; `docs/dev/unruled.kb/`, where the owner answers in place          | The plans, the ledger, and where anything unowned goes                                                                                                                                                                                           |
| `python-rationalize` | `python/`, `spec/`                                                                                                                                                                | The design, with the owner (`python/.claude/rationalize.md`), settled 2026-12-07; and counter-plus-HTTP, as a unit of that plan. What a change costs the ledger, the Lean or the TypeScript goes on `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`, unasked. A change to `python/tea/`, or a law the spec gains or changes, is pointed out to the coordinator as it lands, since the formalization now follows the Python |
| `mealy-kernel`       | `docs/dev/mealy-kernel/`                                                                                                                                                          | Upkeep of the kernel and of `Tea/`, which follows the Python (the bridge plan's unit 023, done 2026-12-08)                                                                                                                                                  |
| `typescript-port`    | `typescript/`                                                                                                                                                                     | Upkeep of the TypeScript binding and its page (the bridge plan's unit 024, done 2026-12-08)                                                                                                                                                                 |
| `design-scorer`      | `measure/` but the coordinator's, nobody's and the next row's, and its todo entry                                                                                                                                                    | The scorer sprint, with the owner: `/.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md`                                                                                                                         |
| `simple-f11n`        | `measure/formalization.*`, its predictions in `measure/held-out/`, and lines of `measure/held-out.seals`; `packages/`, and the root `pyproject.toml`, `uv.lock` and `.pre-commit-config.yaml` | The scorer's formalization, with the owner (`measure/formalization.rebuild.md`); and the repository's own tools, `recertify` first (`../after/amending-a-certified-ledger.md`) |
| `explainer-kb-librarian` | `explainer.*`, and its todo entry | The owner's one overview: what is known and how firmly, true of the records, `measure/` first. Never reads `measure/held-out/` (`measure/CLAUDE.md`), so it never spoils; judges no agent's work: `/.claude/todo.kb/2026-12-11-000-An-explainer-for-the-owner.md` |
| `auditor`            | `audit.*` | Judges the work for the owner, a fresh session each run; never reads `measure/held-out/`: `/.claude/todo.kb/2026-12-11-002-An-auditor-apart-from-the-explainer.md` |
| `python-layering`    | `layering/`, and its todo entry                                                                                                                                                   | The layering sprint, with the owner: `/.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md`                                                                                                                                                    |
| a sub-agent          | the file list of its handoff file, and that file's record beneath the brief                                                                                                       | Its brief, and no more than its parent may. It commits, and its parent pushes on accepting                                                                                                                                                       |
| any other session    | none                                                                                                                                                                              | Notes                                                                                                                                                                                                                                            |
| nobody               | `docs/dev/SPEC.md`, the rest of `docs/dev/claims.kb/`, `docs/dev/design-space-exploration.*`, `spikes/`, `measure/clean-room/`, frozen as evidence                                                        | The earlier TEA-spec effort                                                                                                                                                                                                                      |
