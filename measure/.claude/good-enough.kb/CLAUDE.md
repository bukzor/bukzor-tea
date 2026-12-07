# Sub-agent handoffs for the scorer, good enough to use

Each file here is one sub-agent's unit of work toward the parent plan,
`../good-enough.md`, run by the session `design-scorer` (the coordinator, for
these units). It carries both directions of the handoff: the coordinator's
brief, then the agent's own record and report. Belongs here: work one agent
can finish in one sitting (≤60 min), scoped to named files. Does not belong:
the model (`measure/README.md`), or work spanning waves.

A handoff file holds only what has no other home: what the unit was asked,
how far it got, what it chose and still doubts. The model, interfaces and
findings live in their own homes, and a handoff file links to them, never
copies them.

## Protocol

1. The coordinator writes the file before launch, named
   `YYYY-MM-DD-NNN-slug.md`: frontmatter `required-reading:` and
   `blocked-by:`; a **Problem Statement** (goal, scope as a file list,
   decisions already made). The launch prompt is only "do the task in
   {{path}}".
2. The agent works from the file and keeps it current: **Steps** as
   checkboxes, `[~]` on starting one and `[x]` on finishing it; **Decisions**
   with reasons; **Open Questions**. At the end, a **Final report**: check
   results, deviations from the brief, and where each result lives. `status:`
   stays `open` while it works; at the end it sets `status: done`, commits its
   unit, and replies with the path only.
3. Once done, the file is a frozen record: a correction is a new unit.

## Every agent, every task

- Read first: the repo's `CLAUDE.md`, `measure/README.md` (save what your
  brief tells you to skip), then the brief's `required-reading:`. Python style is `~/.claude/reference.kb/python/style.md`;
  tests follow `~/.claude/must-read.kb/before/writing-tests.md`.
- Stay inside the brief's file list. Sibling agents run concurrently on
  other files; never edit theirs, the stubs you don't own, or the plan.
- An interface you produce is documented where it is defined (docstrings,
  types), not restated in your report. A stub's signature you own may change
  with a stated reason in Decisions; one you consume may not.
- Commit your scope's paths and your handoff file with a path-scoped commit:
  `git commit-files PATHS -- -m MSG` (message ends with the
  `Co-Authored-By:` line your harness gives). Siblings share the index: never
  stage, unstage or commit a path outside your scope; on an `index.lock`
  collision, retry. Do not push: the coordinator pushes on accepting.
- The runtime is the standard library only; `pytest` and the checkers are dev
  dependencies. Python 3.14. Tests sit beside their module, `x_test.py`, with
  `Describe*` classes and `it_*` functions. Tests are properties and cases,
  never a snapshot of scores on a real package.
- From `measure/`, finish with the checks clean on your files:
  `uv run basedpyright && uv run ruff check . && uv run ruff format --check . && uv run pytest -q`.
  A sibling's test that fails because its module is still a stub is not
  yours; name it in your report.
- The package under study is `python/tea`; read it, never edit it. Its
  history: `git l -- python`.
- Run builds and checks in the foreground. Never end your turn waiting on a
  background job.
- Scratch goes in the repo's `trash/` (ignored by git).
- The brief (frontmatter inputs, Problem Statement) is the coordinator's;
  edit only your own sections, in place, ≤60 lines.
