# Sub-agent handoffs for the moves plan

Each file here is one sub-agent's unit of work toward the parent plan,
`../moves.md`, run by the session `design-scorer` (the coordinator, for
these units). It carries both directions of the handoff: the coordinator's
brief, then the agent's own record and report. A handoff file holds only what
has no other home; the model (`measure/README.md`), interfaces and findings
live in their own homes, and a handoff file links to them.

## Protocol

1. The coordinator writes the file before launch: frontmatter
   `required-reading:`, a **Problem Statement** (goal, scope as a file list,
   decisions already made). The launch prompt is only "do the task in
   {{path}}".
2. The agent keeps the file current: **Steps** as checkboxes (`[~]` started,
   `[x]` done); **Decisions** with reasons; **Open Questions**. At the end, a
   **Final report**: check results, deviations from the brief, where each
   result lives. Then `status: done`, commit, and reply with the path only.
3. Once done, the file is a frozen record: a correction is a new unit.

## Every agent, every task

- Read first: the repo's `CLAUDE.md`, `measure/README.md`, the parent plan,
  then the brief's `required-reading:`. A brief that limits what you may read
  (a blind judgment) governs over this list, until it lifts the limit. Tests follow
  `~/.claude/must-read.kb/before/writing-tests.md`.
- Stay inside the brief's file list.
- Commit only your scope's paths and your handoff file:
  `git commit-files PATHS -- -m MSG` (message ends with the
  `Co-Authored-By:` line your harness gives). Other sessions share the index:
  never stage or commit a path outside your scope; on an `index.lock`
  collision, retry. Do not push: the coordinator pushes on accepting.
- From `measure/`: `pnpm run check` clean at the end (one todo,
  `checker/excluded-file`, is known); `pnpm run record:examples` writes each
  case's `rows.json` and `diagnostics.json`, never written by hand.
- Run builds and checks in the foreground. Scratch goes in the repo's
  `trash/`.
- The brief (frontmatter, Problem Statement) is the coordinator's; edit only
  your own sections, in place, ≤60 lines.

## Models

Sub-agents run on Opus. A unit asks for Fable only with a reason Opus won't
do, which the coordinator `generalized-mvc-boss` weighs with the owner
(the owner, 2026-12-10, through it: "only use fable where absolutely
necessary").
