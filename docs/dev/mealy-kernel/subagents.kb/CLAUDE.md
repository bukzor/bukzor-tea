# Sub-agent handoffs of the kernel session

> [!DRAFT] agent-authored 2026-12-07, vetoable.

Each file here is one sub-agent's unit of work toward the parent plan,
`../subagents.md`. It carries both directions of the handoff: the coordinator's
brief, then the agent's own record and report. A handoff file holds only what
has no other home; it links to design, code and findings, never copies them.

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

## How every unit here works

- Never weaken a statement silently, never add an axiom (rule 4 of
  `../CLAUDE.md`). If a statement turns out false, say so in Open Questions with
  the counterexample, and stop.
- Commit in small steps, each leaving `lake build` passing and every law of
  `lake test` agreeing. `lake test` also replays the traces under `/spec/`,
  which another session may be changing: `lake test -- DIR` replays an export's.
  One commit does one thing.
- A proof that will not close after a fair attempt stays `sorry`, with the
  helper lemmas that did close committed, and the obstacle described in the
  Final report. A partial result honestly reported is a good outcome.
- Check that a result is free of `sorry` with `#print axioms` in a scratch file
  under the repo-root `trash/`, and report its output.

## Every agent, every task

- Read first: `llm-must-read-ls ~` and the files it lists whose occasion arrives
  (git, Bash, editing documentation, making code changes), then `../CLAUDE.md`,
  then the brief's `required-reading:`.
- Scope: the brief's file list, your handoff file, and `../claims.md`. Nothing
  else; the coordinator owns the plan and `../CLAUDE.md`.
- `../claims.md` is what other projects read the kernel's facts from. Its header
  gives the rule: update a claim in the same commit as the change that affects
  it, keeping its label. Before each commit, check whether a claim there is
  touched by it.
- No new design. Lean 4.36.0 is installed (`lean`, `lake`). Report only what was
  run (`../CLAUDE.md` rule 7).
- Edit with the Edit and Write tools, not `sed` or scripts, so the user can
  follow each change.
- Docs: lists over prose tables; state the current truth with no trace of what
  it replaced; no first person. After editing a `.md`, run
  `prettier --prose-wrap always --write PATH` and re-read before editing again.
- Git: every command names its paths. Never `git stash`, never bare
  `git add`/`git commit`. Commit with
  `git commit-files PATHS... -- -m 'mealy-kernel: ...'`, the message
  single-quoted and ending with a `Co-Authored-By:` line for your own model. Do
  not push. On an `index.lock` collision, retry.
- Scratch goes in the repo-root `trash/` (already gitignored).
- Run checks in the foreground. Never end your turn waiting on a background job.
- The brief (frontmatter, Problem Statement) is the coordinator's; edit only
  your own sections, in place, ≤60 lines.
