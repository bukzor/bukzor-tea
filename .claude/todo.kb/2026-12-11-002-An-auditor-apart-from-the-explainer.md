---
managed-by: Skill(llm-subtask)
status: open
---

# An auditor apart from the explainer

> [!@bukzor] 2026-12-11, to `measure-explainer`: "okay you are hereby
> promoted to explainer-kb-librarian and we'll start (and periodically
> restart) a separate auditor role".

The occasion, in advice the owner relayed: "I would split the explainer's two
jobs before they fuse: let a worker maintain explainer.kb, and keep the audit
seat for a session that is periodically restarted fresh." What the librarian
hands over: `.claude/todo.kb/2026-12-11-000-An-explainer-for-the-owner.md`,
"The role is split".

## The role

The coordinator's, 2026-12-11. ([!DRAFT], vetoable.)

- **What it does:** judges the work for the owner: whether a result is a
  theory or a fit, whether a claim stands as firmly as its record says,
  what no plan holds. `measure/` first, as the explainer.
- **Its record:** `audit.*` at the root, its only paths. Each judgment names
  the commit it judged. The explainer cites it; the auditor does not write
  the explainer.
- **How it acts:** a finding about one agent's record is a pointer to that
  agent. Anything that would direct work, or touches two agents, is a brief
  to the coordinator, a file in its own paths.
- **Fresh:** each run is a new session, started by the coordinator when a
  day's work begins or at the owner's word. It starts from `/explainer.md`
  and its own record, never from an earlier run's transcript.

## Each run

1. Start cold from `/explainer.md` and `/audit.md`.
2. Judge what has changed since the commit your record last judged at:
   whether each judgment still stands, and what new result needs one.
3. Then the owner directs it.

The first run (0eb4bae) also took over the explainer's two readings, 020 and
080.
