# Sub-agent handoffs for the convergence plan

> [!DRAFT] agent-authored 2026-12-02, vetoable.

Each file here is one sub-agent's unit of work toward the parent plan,
`../convergence.md`. It carries both directions of the handoff: the
coordinator's brief, then the agent's own record and report. A handoff file
holds only what has no other home; it links to design, code and findings, never
copies them.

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

## The branch

- The destination is branch `merged/mealy-lake-project`, read with
  `git show merged/mealy-lake-project:./PATH` (run from this project's
  directory). Never check the branch out, merge it, or cherry-pick from it.
- Where `main` and the branch differ in a name or a statement, `main` wins: it
  is the reviewed text. Record a difference worth a ruling in Open Questions.
- Never weaken a statement silently, never add an axiom (rule 4 of
  `../CLAUDE.md`). A `sorry` that exists stays unless the brief says to close
  it.
- Commit in small steps, each leaving the brief's check passing. The user
  reviews commit by commit, so one commit does one thing.

## Every agent, every task

- Read first: `llm-must-read-ls ~` and the files it lists whose occasion arrives
  (git, Bash, editing documentation, making code changes), then `../CLAUDE.md`,
  then the brief's `required-reading:`.
- Scope: the brief's file list and your handoff file. Nothing else; the
  coordinator owns the plan and `../CLAUDE.md`.
- No new design. Lean 4.36.0 is installed (`lean`, `lake`). Report only what was
  run (`../CLAUDE.md` rule 7).
- Edit with the Edit and Write tools, not `sed` or scripts, so the user can
  follow each change.
- Docs: lists over prose tables; state the current truth with no trace of what
  it replaced; no first person. After editing a `.md`, run
  `prettier --prose-wrap always --write PATH` and re-read before editing again.
- Git: every command names its paths. Never `git stash`, never bare
  `git add`/`git commit`. Commit with
  `git commit-files PATHS... -- -m 'mealy-machine-discussion: ...'`, the message
  single-quoted and ending with a `Co-Authored-By:` line for your own model. Do
  not push. On an `index.lock` collision, retry.
- Scratch goes in the repo-root `trash/` (already gitignored).
- Run checks in the foreground. Never end your turn waiting on a background job.
- The brief (frontmatter, Problem Statement) is the coordinator's; edit only
  your own sections, in place, ≤60 lines.
