---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - driver-script.kb/CLAUDE.md
  - driver-script.kb/2026-12-13-004-a-malformed-record-goes-back-to-its-run.md
  - .claude/agents/task-propose.md
  - .claude/agents/task-work.md
  - .claude/agents/task-accept.md
  - questions/CLAUDE.md
---

# Why runs write malformed records

**Parent:** [the plan](../driver-script.md)

## Problem Statement

Two runs on two models (Sonnet in round 1, Haiku in unit 004's trial)
wrote a record that failed lint: prose with an unquoted `: ` in a YAML
list, read as a mapping; and under it in the Haiku run, a `notes.yaml`
of the wrong shape. The owner reads two such errors as evidence of an
ergonomics problem: the records are hard to write right. Unit 004 made
the driver send a malformed record back; this unit asks why it was
malformed, and what the cheapest change is that makes it hard to write
wrong.

Find out and report, changing nothing:

- What a run is told about each record's shape: where, how exactly, and
  with or without an example. Whether it is told the schemas exist, and
  whether it can check its own record before it ends (which command,
  from which directory, with the tools the role has).
- Every malformed or resumed record on disk: `resumed: true` in any
  `run.*.yaml` under `questions/`, `trials-1-sonnet/` and repo-root
  `trash/004-tree/`, and the git history of `trials-1-sonnet/` (the
  reverted accept). For each: which record, which field, what kind of
  error (YAML syntax, schema shape, missing field).
- Which fields hold free prose that a run writes by hand, per schema.
- Options, each with what it costs to build and what it costs a run:
  at least (a) a line and example in the role definitions, (b) a
  command a run calls to check its records before it ends, (c) records
  written through a command instead of by hand, (d) a format in which
  prose cannot change the structure. Recommend one, with the reason,
  preferring whatever removes text or code over whatever adds it.

**Scope (only this path):** this file. Read `trials-1-sonnet/` but
write nothing there; a round is running on it.

## Steps

- [x] What a run is told; what it can check.
- [x] Every malformed or resumed record; prose fields; options.

## Decisions

- Evidence is Sonnet only: the Haiku trial tree (`trash/004-tree/`) had no
  `questions/CLAUDE.md` and no schemas (haiku's own note says so), so its
  wrong-shaped `notes.yaml` says nothing about ergonomics.
- Recommend (a), as one edit in `questions/CLAUDE.md`.

## Open Questions

- The pre-resume text of the two resumed Sonnet records is lost (the resume
  rewrote the files before the commit; the resume prompt is not stored).
  Should the run record keep the lint problems sent? Not needed here.

## Final report

**Told.** Prompt: `Your directory: PATH`. Each role file: "Read
`questions/CLAUDE.md` and the schemas it points to before writing"; that
file: "Read the schema of each record before writing it". No example of any
record, nothing on YAML quoting, no mention of `ratchet lint`. Roles have
Bash and run in `measure2/`, so `uv run ratchet --root TREE lint` works,
but it lints the whole tree and no role is told of it.

**Records (all Sonnet, 3 of 18 runs on `trials-1-sonnet/`).**
- accept, `largest-region-by-order-value/a=totals-by-region`, first run
  (reverted, 79da5446): `verdict.yaml` `tried[2]` holds `... Result: east
  ...` as a plain scalar; YAML syntax (mapping where a string is wanted).
- Same answer, second accept (4b251f3e): `resumed: true`, clean now.
- work, `products-below-reorder-level/a=sum-per-product` (7d9bea75):
  `resumed: true`, clean now. Which file, which error: lost (see above).
- Haiku, `trash/004-tree/`: `verdict.yaml` and `notes.yaml` unquoted `: `,
  then `notes.yaml` a mapping, not a list (confounded, above).
- `questions/` holds no resumed record and lints clean. No missing-field
  error anywhere.

**Quoting is a coin toss.** Of 6 Sonnet verdicts, 3 quote every `tried`
item (clean) and 3 leave them plain; the plain ones with a `: ` failed.

**Hand-written prose, per schema.** answer: `claim`, `approach`. finding:
`summary`. verdict: `tried[]`, `evidence`. notes: every item. question:
`question`, `result-form`; given: `ruling`. The hazard is prose as a plain
scalar or list item: `tried[]` and `notes[]`. Single-string fields
(`evidence`, `summary`) come out as `>-` blocks and have not failed.

**Options.**
- (a) Text. A line and a six-line example verdict (double-quoted `tried`
  items; "a `: ` or leading `[ { & * # > |` in prose changes the YAML:
  double-quote it or use `>-`") in `questions/CLAUDE.md`, which all three
  roles read: one file, not three. Cost to run: none. Weakness: advice, not
  enforcement. `trials-1-sonnet/CLAUDE.md` is a frozen copy; not touched.
- (b) Self-check. `ratchet lint` limited to one directory (about 10 lines in
  `cli.py`) plus a sentence per role. Cost to run: a Bash call and a retry
  in its own context, instead of a resume. Adds code and text; needs (a)'s
  sentence anyway.
- (c) Write through a command. One command per record, prose by flag or
  stdin: large, and shell-quoting prose full of backticks is worse than
  YAML. Reject.
- (d) Structure prose cannot change. JSON only moves the hazard to `"` and
  newlines. Safe form: `tried` and `notes` as one `>-` string each. Schema,
  lint, derive and tests change, and old records would fail while "written
  once" forbids rewriting them. Not now.

**Recommendation: (a).** It adds no code, costs a run nothing, and meets the
measured cause (an unprompted choice of plain over quoted scalars). Unit
004's resume already bounds the damage at about one resume in six runs. Add
(b) only if a quoting error survives (a) in the next round.
