---
status: open
blocked-by: []
required-reading:
  - subagents.kb/CLAUDE.md
  - tea-port.md
  - docs/tea.md # what the library is, and what differs from the Python on purpose
  - Tea/RunExamples.lean # yours
  - Tea/Run.lean # read only
  - /python/tea/run_test.py
  - /python/tea/run.py
  - /python/tea/fixtures.py
---

# Check each output of `Run` against the Python's, whole

**Parent:** [`Tea/` follows the Python](../tea-port.md)

## Problem Statement

`Tea/RunExamples.lean` checks, for ten cases of `/python/tea/run_test.py`, the
messages a program is given. It does not check what a run gives: at each event,
the list of outputs, each with what the call caused, the subscriptions then held
and the view.

For each case already there, add an example that pins the whole of
`(Run P).run events`: every output's `caused`, `subscriptions` and `view`. Take
the expected values from the Python, not from the Lean: write a script under the
repo-root `trash/016/` that runs the same program and events through
`tea.run.begin` and `Run.step` and prints each output, run it with
`/python/.venv/bin/python` from `/python/`, and transcribe. Report the script's
path and its output. The programs in the Lean file are transcriptions of the
fixtures; where one's view or causes were simplified so that only messages show,
restore what the fixture has, or say why it cannot be.

Rules for this unit, beside `subagents.kb/CLAUDE.md`:

- Do not change a definition or a statement outside your file list. If the Lean
  gives otherwise than the Python, do not mend it: stop and report the case,
  with both results. That is the finding worth most.
- Check with `lake build`. No `sorry` in your files at the end.
- Other units work on other files at the same time: touch no file but yours.

**Scope (only these files):** `Tea/RunExamples.lean`; this file's sections
below.

## Steps

## Decisions

## Open Questions

## Final report
