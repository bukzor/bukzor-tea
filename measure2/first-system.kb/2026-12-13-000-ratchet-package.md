---
managed-by: Skill(llm-subtask)
status: open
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

## Decisions

## Open Questions

## Final report
