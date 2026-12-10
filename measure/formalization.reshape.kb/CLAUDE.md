# Sub-agent handoffs for reshaping the scorer's formalization

Each file here is one sub-agent's unit of work toward the parent plan,
`../formalization.reshape.md`. It carries both directions of the handoff: the
coordinator's brief, then the agent's own record and report. Belongs here:
work one agent can finish in one sitting (≤60 min), scoped to named files.
Does not belong: the formalization itself (`../formalization.md`), or the
scorer's design (`../claims.md`, `../simpler.md`).

A handoff file holds only what has no other home: what the unit was asked,
how far it got, what it chose and still doubts.

## Protocol

1. The coordinator, the session `simple-f11n`, writes the file before launch:
   frontmatter `required-reading:` and `blocked-by:`, and a **Problem
   Statement**. The launch prompt is only "do the task in PATH".
2. The agent works from the file and keeps it current: **Steps** as
   checkboxes, `[~]` on starting one and `[x]` on finishing it; **Decisions**
   with reasons; **Open Questions**. At the end, a **Final report**: check
   results, deviations from the brief, and where each result lives. It sets
   `status: done`, commits its unit, and replies with the path only.
3. While open, a later instruction is an in-place edit of the brief, and the
   message is "reread PATH". Once done, the file is a frozen record.

## Every agent, every task

- Read first: the repository's `/CLAUDE.md`, then the brief's
  `required-reading:`.
- Stay inside the brief's file list. Other sessions work this tree at once,
  `design-scorer` in the rest of `measure/`. Read anything; change only your
  scope.
- Before any git command, read
  `~/.claude/must-read.kb/before/git/running-ANY-git-command.md`, and before
  committing, `~/.claude/must-read.kb/before/git/commit.md`. The index is
  shared: every `git add` and commit names its paths
  (`git commit-files PATHS -- -m MSG`). Do not push; the coordinator pushes
  on accepting.
- The shell runs under `set -euo pipefail` and failglob, each command traced.
  Truncate a pipe with `sed -n '1,Np'`, never `head`.
- The certification check is `.venv/bin/recertify measure/formalization.md`,
  run from the repository root. Run it in the foreground.
- Write for the owner, who has said of this session's own formal vocabulary:
  "i'm not understanding most of that, honestly." Plain words, each term
  defined where it is first used, no table where a nested list will do
  (the owner: "please avoid markdown tables, prefer nested labelled bullet
  points").
- Scratch goes in `/trash/simple-f11n/`.
- The brief (frontmatter, Problem Statement) is the coordinator's; edit only
  your own sections, in place, ≤60 lines.
