---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the acceptance criteria
  - python/.claude/rationalize.kb/2026-12-05-006-second-review.md # its Final report: the findings, and which are worth doing
---

# The second review's findings

**Parent:** [the plan](../rationalize.md) (seventh, and expected last)

## Problem Statement

Unit 006 found nothing wrong in the design, and a short list of small things
that do not read true. Apply the ones it marks worth doing. Leave the ones it
marks not worth doing. Each finding's reason is what binds you; where its
suggested wording does not read true in place, choose better and say so in
Decisions. Behavior and the trace's JSON do not change.

One caution: a finding deletes `replay.py`'s argv branch as beyond the
criteria. `README.md` lists `uv run python replay.py` among the checks; keep
the two in agreement, whichever way that falls.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

- [x] Findings 1-7 applied (pump_test, replay, replay_test, canvas)
- [x] Checks run; commit

## Decisions

- Finding 3: deleted the argv branch; README's bare `uv run python replay.py` stays true, unchanged.
- Finding 4 wording: "the world reading whose time the paused clock shows".
- Finding 6 wording as suggested. Findings 8-11 left (marked not worth). 12 left: outside the unit's 1-7 and cosmetic.
- `parse_level` parameter and `parse_ask_level`/`parse_canvas_level` renamed in replay_test.py imports too.

## Open Questions

None.

## Final report

pyright 0 errors; ruff check and format clean; pytest 10 failed, 8 passed: the same ten stale-trace replays. `replay.py` runs. Wire unchanged. Nothing newly owed beyond 006's note (spec pump-equality sentence).
