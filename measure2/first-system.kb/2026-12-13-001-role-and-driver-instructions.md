---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - 2026-12-13-000-ratchet-package.md
required-reading:
  - first-system.kb/CLAUDE.md
  - first-system.md
  - problem-solving-process.kb/design.md
  - packages/ratchet/src/ratchet/schema/
  - packages/ratchet/src/ratchet/cli.py
  - packages/tripwires/src/tripwires/register.py
  - first-system.kb/2026-12-13-000-ratchet-package.md
---

# The instructions each party reads, the tripwire register, the spend limit

**Parent:** <https:../first-system.md> (wave 2)

## Problem Statement

Write what each party to the process reads, and nothing it does not need.
The readers are fresh agents with no knowledge of this plan or the process
ledger; a role agent must be able to do its run from its definition, the
`questions/CLAUDE.md` it inherits, and the schemas. The process ledger is the
source of what each role owes; the plan's Roles section is the summary. From
the upstream handoff read only its Decisions and Final report, for where the
shipped tool departs from the plan; the tool wins.

Files, each with its one audience:

- `questions/CLAUDE.md`: every agent launched under `questions/`. Only what
  all roles share: where the schemas are, that a record is written once and
  never edited, what a given is, `notes.yaml` for anything noticed beyond the
  question, and to stay inside the directory the run was pointed at. Point at
  the schemas; do not restate them.
- `.claude/agents/propose.md`, `work.md`, `accept.md`: Claude Code agent
  definitions (check the frontmatter format with the claude-code-guide agent
  before writing). Each ≤40 lines of body: what the run is given, the one
  kind of thing it writes, when it stops, and what it replies with (the
  paths written, nothing else). State the view as the plan does: a worker is
  told the question and givens, not the plan for the whole tree; an acceptor
  is told to break the finding and is never shown how it was produced. Give
  the reason behind each rule in a clause, so the agent can judge the case
  the rule did not foresee.
- `.claude/must-read.kb/when/driving-the-questions-tree.md`: the session
  that drives. The loop in the plan's Roles section, as steps with the exact
  commands; how to launch each role (agent type, the one-line prompt naming
  the directory); how to get a run's agent id, minutes and tokens into
  `ratchet record-run`; when to run `tripwires`; that a fired row or an
  exceeded limit goes to the owner as a question and is never acted on.
  Include the `claude-usage-rate` gate from the plan's Scale section (run
  the command to see its output), and give each role definition a `model:`
  per that section: the cheapest that can do the role, never `fable`.
- `CLAUDE.md` (measure2's): add the `triggers:` line for that occasion,
  in the form the repository root's `CLAUDE.md` uses, and replace the "not
  built yet" sentence. This file binds every agent beneath it, so add
  nothing else.
- `questions/spend-limit.yaml`: one row, 500 000 tokens, `by: agent`, with a
  ground that says it is a draft awaiting the owner.
- `questions/tripwires.yaml`: one row per simplification below. Each
  `outgrown-when` is a shell command, run from `questions/`, that exits
  nonzero when fired, built from `ratchet` output, `jq` and `git`. A row whose
  condition no command can see yet says so with a command that always passes
  and an `upgrade` that names the record it would need. Run the register and
  show every row runs.

| simplification | outgrown when | upgrade |
|---|---|---|
| runs are launched by hand | `next` lists more than 5 actions | a driver script |
| budgets are recorded, not enforced | a run took over twice its budget | a timeout on launch |
| nothing stops an edit to an accepted answer | `edits-after-acceptance` finds one | a pre-commit gate |
| acceptor independence is by convention | an accepted answer is later broken, or lint finds one agent in both roles | an acceptor launched with no access to the worker's session |
| the owner answers every question | more than 3 questions lack `need.yaml` | a surrogate role |
| the driver picks the order | an answer fails with 3 or more accepted answers resting on it | cost and value estimates on questions |
| role prompts are prose | a role definition passes 40 lines | split the role |
| lint runs after the run | more than 1 run in 5 leaves a lint error | a hook that lints before the agent stops |
| the procedure is one occasion file | a second repository wants it | a skill |

Mark agent-authored standing text `[!DRAFT]` with date and `821bd063`.

**Scope (only these files):** the eight files named above, this file.

## Steps

- [x] Required reading; frontmatter format via claude-code-guide
- [x] `questions/CLAUDE.md`
- [x] `.claude/agents/{propose,work,accept}.md`
- [x] `.claude/must-read.kb/when/driving-the-questions-tree.md`
- [x] measure2 `CLAUDE.md` trigger
- [x] `questions/spend-limit.yaml`
- [x] `questions/tripwires.yaml`, run with `tripwires`
- [x] checks, commit

## Decisions

- Roles: `model: sonnet` (below the driver, never `fable`); `tools: Read,
  Grep, Glob, Bash, Write`: no `Edit`, since records are never edited, and
  no `Agent`, since whether a sub-agent can spawn is open (`NESTED_SPAWN`).
  Bash is for `git show COMMIT:PATH` (a given is the file at its commit).
- Agent id, tokens, minutes: the docs (per claude-code-guide) name only the
  agent id. Taken from what this session saw: the launch result's
  `agentId:`, the completion notice's `<usage>` (`subagent_tokens`,
  `duration_ms`). Unverified for a foreground launch.
- Allowance gate: skipped before the driver's first launch (no pace of its
  own yet; the whole-week line counts other sessions, per 153d6877).
- A lint error after a run: reported, and driving goes on; otherwise the
  "1 run in 5" tripwire could never be measured.
- `tripwires.yaml` needs an `underserves` field (`register.py`); the table
  gave none, so each names the requirement or cost the skip underserves.
- "accepted answer later broken": records are immutable, so read as a
  holding or failing answer whose check now exits nonzero (`ratchet checks`).
- "an answer fails with 3+ accepted answers resting on it": lint forbids an
  `{answer}` given that does not hold, so read as accepted answers beneath a
  `fails` answer in the tree (work spent before the refutation).
- Two rows (lint per run, second repository) always pass; their `upgrade`
  names the record each would need.

## Open Questions

- Should the role definitions say how to self-check with `ratchet lint`
  before stopping? Left out: the brief keeps "lint runs after the run".

## Final report

From `measure2/`: pytest 59 passed; black clean; basedpyright 0 errors;
`ratchet lint` clean; `ratchet spend` reads limit 500000.
`uv run tripwires questions/tripwires.yaml`: all 9 rows run, none fired.
On a fixture (`/trash/2026-12-13-001-tripwire-fixture/`) rows 1, 2, 4 (both
ways), 5, 6, 7 were seen firing; row 3 is `edits-after-acceptance`'s own
exit, covered by ratchet's tests. Role bodies: 31-33 lines.

Results: `questions/{CLAUDE.md,spend-limit.yaml,tripwires.yaml}`,
`.claude/agents/{propose,work,accept}.md`,
`.claude/must-read.kb/when/driving-the-questions-tree.md`, `CLAUDE.md`.
