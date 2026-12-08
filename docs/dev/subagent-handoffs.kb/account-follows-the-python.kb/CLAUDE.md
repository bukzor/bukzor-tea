# Handoffs for the account's following of the Python

> [!DRAFT] agent-authored 2026-12-02 by the coordinator, vetoable.

Each file here is one agent's unit of work toward the parent plan,
`../account-follows-the-python.md`. It carries both directions of the handoff: the
coordinator's brief, then the agent's own record and report. Belongs here: work
one agent can finish in one sitting (60 minutes or less), scoped to named files.
Does not belong: design (`../../claims.kb/generalized-mvc.md`), or work spanning
waves.

A handoff file holds only what has no other home: what the unit was asked, how
far it got, what it chose and still doubts. Design, interfaces and findings live
in their own homes, and a handoff file links to them and never copies them.

## Protocol

1. The coordinator writes the file before launch, named
   `YYYY-MM-DD-NNN-slug.md`: frontmatter `required-reading:` and `blocked-by:`,
   then a **Problem Statement** with the goal, the scope as a file list, and the
   decisions already made.
2. The agent works from the file and keeps it current: **Steps** as checkboxes,
   marked `[~]` on starting one and `[x]` on finishing it, so an interrupted
   unit can resume where it stopped; **Decisions** with reasons; **Open
   Questions**. At the end, a **Final report**: check results, deviations from
   the brief, where each result lives, and what you would now remove or
   simplify, in your work or around it. `status:` stays `open` while it
   works. At the end it sets `status: done`, commits its unit, and replies with
   the path only. The coordinator pushes.
3. While a file is open, a later instruction is an in-place edit of the brief,
   and the message is "reread" and the path. Once done, a small correction is
   a message to the same agent while it still holds the context, and it amends
   its record; a larger one is a new unit.

## Every agent, every task

- Read first: the repo's `/CLAUDE.md`, then the brief's `required-reading:`.
- A brief is the coordinator's best guess and no ruling. Deviate from it with
  the reason in Decisions. The owner's own words outrank it.
- Build what was asked, in steps small enough to review in one read. More than
  that goes on a branch of its own, named in the Final report; work that cannot
  be reviewed is sent back to be cut down.
- Stay inside the brief's file list. Other agents run at the same time on other
  files; never edit theirs, the parent plan or the ledger. When the cause of
  your problem lies outside the list, tell the coordinator at once: it can
  widen the list while you run.
- The owner reads Python fluently and does not read Lean. Prose and Python are
  written to be read by them; Lean is written to be checked.
- A document says what holds now. How it came to say so goes in the commit
  message, and not in the document (the owner's standing rule, "No revision
  scarring", in `~/.claude/must-read.kb/before/editing-documentation.md`).
- Write each finding into its home, the doc your scope names. When there is
  none, the Final report is its home; name the gap in Open Questions.
- An interface you produce is documented where it is defined (docstrings, types,
  schema), not restated in your report.
- Your recommendation stands on its merit. Act on it, and record it in
  Decisions as your own claim, open to veto. Only two things wait in Open
  Questions for the owner: what the owner wants or meant, and a choice that is
  costly to undo.
- Commit your scope's paths as you finish each step, and your handoff file
  before handing back, with `git commit-files PATHS -- -m MSG`. Never commit
  bare, and never stage, unstage or commit a path outside your scope. On an
  `index.lock` collision, retry.
- Finish with the checks your brief names, clean, on the files you touched.
- Run builds and checks in the foreground. Never end your turn waiting on a
  background job, except a live session waiting on its postbox.
- Scratch goes in `/trash/account-NNN/`, by your unit's number. `/trash/NNN/`
  is the Python plan's.
- The brief (frontmatter inputs, Problem Statement) is the coordinator's; edit
  only your own sections, in place, in 60 lines or fewer.
