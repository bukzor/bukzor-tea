--- # workaround: anthropics/claude-code#13003
git-caution: personal
---

# bukzor-tea

A generalization of MVC that applies to any subsystem, with a TEA-style library
as its first use. The design is one claim ledger,
`docs/dev/claims.kb/generalized-mvc.md`; its `!` claims are the owner's goals.
Why `python/` and `spec/` are shaped as they are is a second ledger, the
Python's own, `python/docs/dev/claims.kb/design.md`, which cites the first for
those goals.

## Licenses on initiative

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
| the coordinator      | `docs/dev/claims.kb/generalized-mvc.md`, `docs/dev/subagent-handoffs.kb/`, `/.claude/`, this file, `measure/CLAUDE.md` and `measure/goals.md`, `.gitignore`, `.envrc`; `docs/dev/formalization.*`; `docs/dev/unruled.kb/`, where the owner answers in place          | The plans, the ledger, and where anything unowned goes                                                                                                                                                                                           |
| `python-rationalize` | `python/`, `spec/`                                                                                                                                                                | The design, with the owner (`python/.claude/rationalize.md`), settled 2026-12-07; and counter-plus-HTTP, as a unit of that plan. What a change costs the ledger, the Lean or the TypeScript goes on `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`, unasked. A change to `python/tea/`, or a law the spec gains or changes, is pointed out to the coordinator as it lands, since the formalization now follows the Python |
| `mealy-kernel`       | `docs/dev/mealy-kernel/`                                                                                                                                                          | Upkeep of the kernel and of `Tea/`, which follows the Python (the bridge plan's unit 023, done 2026-12-08)                                                                                                                                                  |
| `typescript-port`    | `typescript/`                                                                                                                                                                     | Upkeep of the TypeScript binding and its page (the bridge plan's unit 024, done 2026-12-08)                                                                                                                                                                 |
| `design-scorer`      | `measure/` but the coordinator's, nobody's and the next row's, and its todo entry                                                                                                                                                    | The scorer sprint, with the owner: `/.claude/todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md`                                                                                                                         |
| `simple-f11n`        | `measure/formalization.*`, its predictions in `measure/held-out/`, and lines of `measure/held-out.seals`; `packages/`, and the root `pyproject.toml`, `uv.lock` and `.pre-commit-config.yaml` | The scorer's formalization, with the owner (`measure/formalization.rebuild.md`); and the repository's own tools, `recertify` first (below) |
| `explainer-kb-librarian` | `explainer.*`, and its todo entry | The owner's one overview: what is known and how firmly, true of the records, `measure/` first. Never reads `measure/held-out/` (`measure/CLAUDE.md`), so it never spoils; judges no agent's work: `/.claude/todo.kb/2026-12-11-000-An-explainer-for-the-owner.md` |
| `auditor`            | `audit.*` | Judges the work for the owner, a fresh session each run; never reads `measure/held-out/`: `/.claude/todo.kb/2026-12-11-002-An-auditor-apart-from-the-explainer.md` |
| `python-layering`    | `layering/`, and its todo entry                                                                                                                                                   | The layering sprint, with the owner: `/.claude/todo.kb/2026-12-07-001-How-to-layer-Python.md`                                                                                                                                                    |
| a sub-agent          | the file list of its handoff file, and that file's record beneath the brief                                                                                                       | Its brief, and no more than its parent may. It commits, and its parent pushes on accepting                                                                                                                                                       |
| any other session    | none                                                                                                                                                                              | Notes                                                                                                                                                                                                                                            |
| nobody               | `docs/dev/SPEC.md`, the rest of `docs/dev/claims.kb/`, `docs/dev/design-space-exploration.*`, `spikes/`, `measure/clean-room/`, frozen as evidence                                                        | The earlier TEA-spec effort                                                                                                                                                                                                                      |

## Waiting on the owner

> [!@bukzor] 2026-12-12, to the coordinator: "please do `alert` me if someone
> is waiting on me. and/or teach them to do so".

An agent runs `alert "<what it needs, in one line>"` from its own pane when
it is blocked on the owner: nothing in its licence can go on until the owner
acts, as with a permission prompt or a question that has no default. It does
not alert for a finished run awaiting direction, or for a question in
`docs/dev/unruled.kb/` that states what silence does: it goes on by that
default ("vetoes are not 'waiting for you'"). Nor does it alert when the owner
has just written to it. The alert names its window and flags it in tmux's
status bar. ([!DRAFT] the coordinator's wording, vetoable.)

## Certified claims

A ledger `X.md` may have a pytest project beside it, `X.certification.d/`,
whose test `test_<label>` (or `test_<label>__<detail>`) certifies the claim
LABEL; the ledger names no test. `recertify [X.md ...]`
(`packages/recertify/`, in `.venv` by `uv sync`, on the path by `.envrc`) reruns
them after any amendment, and fails on a failing test or one whose claim is
retracted or gone. ([!DRAFT] agent-authored 2026-12-09 by
`design-scorer-lean`, at the owner's direction, vetoable.)

## Current work

`docs/dev/subagent-handoffs.kb/` holds the plans in flight, and says how agents
are briefed and how a live session is woken. `docs/dev/unruled.kb/` holds what
waits for the owner. `explainer.md` says, for the owner, what is known and how
firmly, `measure/` first.

From 2026-12-05 the owner reshaped the design in the Python, with the session
`python-rationalize`: its plan, its todo list and its peers' notes are under
`python/.claude/`. It settled on 2026-12-07, and the formalization now follows
it: `docs/dev/formalization.md`, from the accounts in
`docs/dev/formalization.kb/`. The ledger followed on 2026-12-08, as its head
note says, and `.claude/todo.md` lists what is owed.
