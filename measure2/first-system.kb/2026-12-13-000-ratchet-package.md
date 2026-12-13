---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - first-system.kb/CLAUDE.md
  - first-system.md
  - packages/tripwires/
  - ../trash/measure2-ratchet-single-file/ratchet.py
---

# `ratchet`: the tool that reads the record tree

**Parent:** <https:../first-system.md> (wave 1)

## Problem Statement

Build the `ratchet` package: schemas for every record, the derived states and
next actions, the lint, and the command line, all as the plan's sections
Records, Derived, Lint and Command line state them. Consumers: the driving
session (reads `next`, `spend`, `lint` output and writes run records), the
tripwire register (its rows are shell commands over `ratchet` output, so
keep the JSON lines flat and `jq`-friendly), and three role agents who read
the schemas to learn what to write. Write each schema's `description`s for
that last reader.

Prior art: `../trash/measure2-ratchet-single-file/ratchet.py`, a never-run
single-file draft of an earlier shape. The plan wins wherever they differ
(the draft keeps the finding inside `answer.yaml`, has unnumbered run
records, no `spend`, and a `tripwires` subcommand that is now its own
package). Mirror `packages/tripwires/` for packaging and style.

Decided:

- Modules under `src/ratchet/`: `tree.py` (read the directory into values),
  `derive.py` (pure: states, next actions, spend; no filesystem, no git),
  `lint.py`, `git.py` (everything that shells out), `cli.py`. Schemas are
  package data in `src/ratchet/schema/<record>.jsonschema.yaml`, one per
  record kind, each closed (`additionalProperties: false`).
- Tests in `tests/` build small trees in `tmp_path`; a tree that needs git
  makes its own repository there. One test per answer state, per next
  action, per lint rule (a passing tree and the smallest tree that breaks
  the rule), and per subcommand exit code.
- See each lint-rule test fail before it passes: write the test first, or
  disable the rule and watch it fail. Say in the Final report which tests
  you did not see fail.

Settle and report: anything in the plan's shapes that turned out ambiguous or
unworkable, with the choice you made.

**Scope (only these files):** `packages/ratchet/**`, `uv.lock`, this file.

## Steps

- [x] schemas, one per record kind, plus the shared `given`
- [x] `tree.py`, `derive.py`, with tests (states, next actions, spend)
- [x] `lint.py`, tests first (passing tree; smallest breaking tree per rule)
- [x] `git.py`, `cli.py`, with a test per subcommand exit code
- [x] black, basedpyright, final report, commit

## Decisions

Where the plan's shapes were ambiguous or silent:

- `run.ended`: the plan lists it but `record-run` takes no flag for it; it is
  the time the record is written. `<n>` counts from 1.
- Propose runs are recorded in the `q=` directory, work and accept runs in
  the `a=`. Lint's `record` rule refuses a run record of another role there,
  and `record-run` refuses to write one (an enforcement the plan lacks).
- An unknown file in a `q=`/`a=` directory is a `record` error (it has no
  schema). Root files other than `spend-limit.yaml` are ignored.
- `result-form` is required and nullable, so underdefined is always explicit;
  the `underdefined` rule fires only on an explicit null.
- YAML timestamps load as strings, so every record is a JSON value and the
  schemas say `type: string` for times.
- Printed paths are `--root` as given joined with the path beneath it, so a
  `next` line's path feeds `record-run` from the same directory.
- `checks` runs every answer's `check`; it disagrees when a holding or
  failing answer's check exits nonzero (a refutation's check also exits 0).
  A check that cannot run or overruns 60 s reports `exit: null`.
- `edits-after-acceptance`: the verdict commit is the oldest commit adding
  `verdict.yaml`; after it, any modification, deletion or rename (not
  addition) under the answer's directory, or of its `question.yaml`, counts.
- An `{answer}` given must name an answer in the loaded tree.
- Tests are `test_*` (the workspace's pytest config, outside scope, does not
  collect `Describe*`/`it_*`); `tests/` is a package so basedpyright accepts
  the helper import. A second package's `tests/__init__.py` would collide.

## Open Questions

- Should `ended` record how the run ended (finished, over budget, crashed)
  instead of when? The plan's CLI gave no way to say how.
- `git.py` also runs `check` (the brief: "everything that shells out").
  Should it be named for what it holds (`shell.py`)?

## Final report

Checks, from `measure2/`: `uv run pytest packages` 59 passed;
`uv run black --check packages` clean; `uv run basedpyright packages`
0 errors (97 warnings, mostly unknown types from untyped YAML).

Results live in `packages/ratchet/`: schemas in `src/ratchet/schema/`, the
interfaces in each module's docstrings, the lint rules in `lint.py`'s.
`uv.lock` needed no change.

Every lint-rule test was seen failing with all rules disabled; the
passing-tree test, by removing `need.yaml` from the known records; every
state and next-action test, against a stub. Exit-code tests were seen
failing by mutating `cli.py`. Not seen failing: `test_lint_exits_zero_on_a_clean_tree`,
`test_spend_exits_one_once_spent_reaches_the_limit[under]`,
`test_record_run_exits_one_where_the_role_is_not_run[not-q-or-a]`, and the
first (passing) assertions of the underdefined and edits-after-acceptance
tests.
