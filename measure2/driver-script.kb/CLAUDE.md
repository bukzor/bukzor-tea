# Sub-agent handoffs for the driver as a script

Each file here is one sub-agent's unit of work toward the parent plan,
`../driver-script.md`. It carries both directions of the handoff: the
coordinator's brief, then the agent's own record and report. Belongs here:
work one agent can finish in one sitting (≤60 min), scoped to named files.
Does not belong: design (`../problem-solving-process.kb/`), or work
spanning waves (split it).

A handoff file holds only what has no other home: what the unit was asked,
how far it got, what it chose and still doubts. Design, interfaces and
findings live in their own homes, and a handoff file links to them, never
copies them.

## Protocol

1. The coordinator writes the file before launch, named
   `YYYY-MM-DD-NNN-slug.md`: frontmatter `required-reading:` and
   `blocked-by:`; a **Problem Statement** (goal, scope as a file list,
   decisions already made for it).
2. The agent works from the file and keeps it current: **Steps** as
   checkboxes, marked `[~]` on starting one and `[x]` on finishing it, so an
   interrupted unit can resume where it stopped; **Decisions** with reasons;
   **Open Questions**. At the end, a **Final report**: check results,
   deviations from the brief, and where each result lives. `status:` stays
   `open` while it works; at the end it sets `status: done`, commits its
   unit, and replies with the path only.
3. While open, a later instruction is an in-place edit of the brief, and the
   message is just "reread PATH". An edit cannot take back what the agent has
   read: to withdraw something (a leak, a bias, a wrong premise), stop the
   agent, edit, and start a fresh one. Once done, the file is a frozen record.

## Every agent, every task

- Read first: the brief's `required-reading:`. Paths are relative to
  `measure2/` unless they start with `/` or `~`.
- Stay inside the brief's file list. Other sessions work this repository at
  once; never edit their files or the parent plan. Never read
  `measure/held-out/`.
- Never launch a run on `questions/`, and write nothing there: each run on
  that tree is a record the process rests on. Try things on a tree of your
  own under `trash/`, with `ratchet --root`.
- Where the plan and your judgment differ, say so in Decisions and follow
  the plan unless it cannot work; then deviate and report it.
- An interface you produce is documented where it is defined (docstrings,
  types, schema), not restated in your report.
- Git: every command names its paths. Stage as you finish each step
  (`git add PATHS`); before handing back, commit your scope and your handoff
  file with `git commit-files PATHS -- -m MSG`. Never `git stash`, never a
  bare commit. On an `index.lock` collision, retry. Do not push.
- Python: run everything from `measure2/` through its own uv workspace
  (`uv sync`, `uv run ...`). Do not touch the repository root's
  `pyproject.toml`, `packages/` or `.pre-commit-config.yaml`.
- Finish with, from `measure2/`, all clean: `uv run pytest packages`,
  `uv run black --check packages`, `uv run basedpyright packages` (0 errors;
  warnings allowed).
- Run builds and checks in the foreground. Never end your turn waiting on a
  background job.
- Scratch goes in the repository root's `trash/` (gitignored), never `/tmp`.
- What you put in `trash/` you remove before you report, all but the small
  files your report cites (results, logs, patches). A clone of this
  repository is about 19,000 files once `uv` has made its `.venv` (13,500
  of them): never keep one past your unit, never hold more than two at
  once, and to try many variants of the code use one clone and apply each
  patch in turn, not a clone per variant. Run test suites one at a time,
  not in parallel copies. ([!DRAFT] agent-authored 2026-12-16, 25182370,
  vetoable. Why: on 2026-12-15 this sitting's units left about 55 clones,
  a million files, in `trash/`, and the disk's metadata filled; the owner:
  "this is happening because usage under trash/ is getting out of control
  ... we need this to stop happening.")
- The brief (frontmatter, Problem Statement) is the coordinator's; edit only
  your own sections, in place, ≤60 lines.
