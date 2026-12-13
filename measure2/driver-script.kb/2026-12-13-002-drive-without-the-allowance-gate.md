---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - driver-script.kb/CLAUDE.md
  - driver-script.kb/2026-12-13-000-ratchet-drive.md
  - driver-script.kb/2026-12-13-001-young-gate-reads-nothing.md
  - problem-solving-process.kb/design.kb/architecture.kb/the-gate-may-stop-for-anothers-pace.md
  - problem-solving-process.kb/design.kb/architecture.kb/spend-counts-every-party.md
  - packages/ratchet/src/ratchet/drive.py
  - packages/ratchet/tests/test_drive.py
---

# `ratchet drive` without the allowance gate

**Parent:** [the plan](../driver-script.md)

## Problem Statement

`ratchet drive` calls `claude-usage-rate` before each launch and stops when
the account's projected pace is over. The owner, 2026-12-13: "you weren't
meant to rely on claude-usage-rate, itself. only as prior art to convert
tokens to dollars." The gate is the one place the process relies on it. It
measures every session on the account, so it cannot tell the pass's draw
from anyone else's, and the dollar limit already bounds what the pass
itself is billed. Take the gate out.

Decided for this unit:

- The command no longer runs `claude-usage-rate`, and has no `--since`. A
  turn is `ratchet drive`, with no argument carried from the turn before.
- The `allowance` stop, the `allowance` and `since` fields of the run line,
  and everything that existed only for them go, with their tests and their
  stand-in. The docstring and `--help` describe the turn as it now is, with
  its steps renumbered.
- Nothing replaces the gate. The spend limit is the bound.
- A caller mid-pass may still pass `--since` once, from habit. Let argparse
  reject it; do not accept and ignore it.

**Scope (only these files):** `packages/ratchet/` and this file. The
driving occasion and the ledger are being edited by another agent now;
leave them.

## Steps

- [x] Remove `allowance()`, `YOUNG`, `PROJECTED`, `re` and the turn's gate from `drive.py`; renumber the docstring.
- [x] Drop `--since` from `cli.py`, and the `since` parameter of `drive.turn`.
- [x] Remove the allowance tests and the `claude-usage-rate` and `ago` stand-ins; add one test that `--since` is rejected.
- [x] Checks; commit.

## Decisions

- `--since` is rejected by argparse (unrecognized argument), pinned by one test.

## Open Questions

None.

## Final report

- `uv run pytest packages`: 70 passed. `black --check`: clean. `basedpyright`: 0 errors (124 warnings, existing kind).
- No deviations. Result in `packages/ratchet/src/ratchet/{drive,cli}.py` and `tests/test_drive.py`: net about 70 lines removed.
- The run line is now `ran, path, record, agent, minutes, tokens, dollars`; the `allowance` stop is gone. The driving occasion (`driving-the-questions-tree.md`) may still mention `--since` and `allowance`; it was out of scope.
