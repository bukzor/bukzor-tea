# Sub-agent handoffs for the round-2 improvements

> [!DRAFT] agent-authored 2026-12-02, vetoable.

Each file here is one sub-agent's unit of work toward the parent plan,
`../improvements.md`. It carries both directions of the handoff: the
coordinator's brief, then the agent's own record and report. Belongs here: work
one agent can finish in one sitting (≤60 min), scoped to named files. Does not
belong: design (`../docs/decisions.md`), or work spanning waves.

A handoff file holds only what has no other home: what the unit was asked, how
far it got, what it chose and still doubts. Design, interfaces and findings live
in their own homes, and a handoff file links to them, never copies them.

## Protocol

1. The coordinator writes the file before launch. The launch prompt is only "do
   the task in {{path}}".
2. The agent works from the file and keeps it current: **Steps** as checkboxes,
   marked `[~]` on starting one and `[x]` on finishing it; **Decisions** with
   reasons; **Open Questions**. At the end, a **Final report**: check results,
   deviations from the brief, and where each result lives. `status:` stays
   `open` while it works; at the end it sets `status: done`, commits its unit,
   and replies with the path only.
3. While open, a later instruction is an in-place edit of the brief, and the
   message is just "reread {{path}}". Once done, the file is frozen.

## Every agent, every task

- Read first: `llm-must-read-ls ~` and the files it lists whose occasion arrives
  (git, Bash, editing documentation, making code changes), then `../CLAUDE.md`,
  then the brief's `required-reading:`.
- **This round improves what exists.** The user stopped an earlier attempt for
  implementing the roadmap. Do not add a Lake project, proofs, a test harness,
  or new design. When in doubt, do less and say so in Open Questions.
- The user's ruling in `../CLAUDE.md` (general reasoning, not hardware) outranks
  every other doc.
- Stay inside the brief's file list. Sibling agents run concurrently on other
  files; never edit theirs or the parent plan.
- Edit with the Edit and Write tools, not scripts, so the user can follow.
- Docs: lists over prose tables; state the current truth with no trace of what
  it replaced; no first person. Mark any new normative text
  `> [!DRAFT] agent-authored 2026-12-02, vetoable.` After editing a `.md`, run
  `prettier --prose-wrap always --write PATH` and re-read before editing again.
- Lean: 4.36.0 is installed (`lean PATH`). There is no Lake project and none is
  wanted. Report only what was run (`../CLAUDE.md` rule 7).
- Git: every command names its paths. Never `git stash`, never bare
  `git add`/`git commit`. Commit with
  `git commit-files PATHS... -- -m 'mealy-machine-discussion: ...'`, the message
  single-quoted and ending with a `Co-Authored-By:` line for your own model. Do
  not push. On an `index.lock` collision, retry.
- Scratch goes in the repo-root `trash/` (already gitignored).
- Run checks in the foreground. Never end your turn waiting on a background job.
- The brief (frontmatter, Problem Statement) is the coordinator's; edit only
  your own sections, in place, ≤60 lines.
