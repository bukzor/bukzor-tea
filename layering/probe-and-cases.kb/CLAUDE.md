# Handoffs for the probe and the cases

> [!DRAFT] agent-authored 2026-12-08 by the session `python-layering`, vetoable.

Each file here is one agent's unit of work toward the parent plan,
`../probe-and-cases.md`. It carries both directions of the handoff: the
coordinator's brief, then the agent's own record and report. Belongs here:
work one agent can finish in one sitting (60 minutes or less), scoped to named
files. Does not belong: the policy itself (`../policy.md`, `../benefits.md`,
`../python-claims.md`), which only the coordinator edits.

A handoff file holds only what has no other home: what the unit was asked, how
far it got, what it chose and still doubts. Findings live in the page your
scope names, and the handoff file links to them and never copies them.

## Protocol

1. The coordinator writes the file before launch: frontmatter
   `required-reading:`, then a **Problem Statement** with the goal, the scope
   as a file list, and the decisions already made.
2. The agent works from the file and keeps it current: **Steps** as
   checkboxes, `[~]` on starting one and `[x]` on finishing it; **Decisions**
   with reasons; **Open Questions**. At the end, a **Final report**: check
   results, deviations from the brief, where each result lives, and what you
   would now remove or simplify. It sets `status: done`, commits its unit, and
   replies with the path only. The coordinator pushes.
3. While a file is open, a later instruction is an in-place edit of the brief,
   and the message is "reread" and the path.

## Every agent, every task

- Read first: the repo's `/CLAUDE.md`, then the brief's `required-reading:`.
  You are a sub-agent of `python-layering`; your paths are your brief's file
  list. Everything else is read-only, `python/` included.
- The policy is a claim ledger. `!` is the owner's ruling, `+` the
  coordinator's choice, `?` open, `?+` and `?!` an answer held while evidence
  is owed, bare a consequence. Cite a claim by its label.
- You are gathering evidence, for and against. A finding that the policy
  costs more than it buys, or that a claim fails, is as wanted as one that it
  holds. Say which, plainly, with what you saw.
- A brief is the coordinator's best guess and no ruling. Deviate with the
  reason in Decisions. The owner's own words, quoted in the policy, outrank
  it.
- Where the policy doesn't answer something your case needs, choose, record
  the choice in Decisions, and list the gap in your page under a heading
  "What the policy didn't answer". Never edit the policy.
- "Package" means a distribution, the `pip install` sense; say "module" or
  "submodule" for the import sense.
- A document says what holds now. How it came to say so goes in the commit
  message, and not in the document. Write for a reader who was not here:
  plain sentences, findings before detail, a label only beside the words it
  stands for.
- Make file changes with the Edit and Write tools, so each change is legible;
  no scripted rewrites of prose.
- Commit your scope's paths as you finish each step, and your handoff file
  before handing back, with `git commit-files PATHS -- -m MSG` (a new file
  needs `git add PATH` first). Never commit bare, and never stage or commit a
  path outside your scope. On an `index.lock` collision, retry. Do not push.
- Python is 3.13 with `uv`; the type checker is `basedpyright`. Run checks in
  the foreground. Never end your turn waiting on a background job.
- Scratch goes in `/trash/layering-NNN/` at the repo root, by your unit's
  number.
- The brief (frontmatter, Problem Statement) is the coordinator's; edit only
  your own sections, in place, in 60 lines or fewer.
