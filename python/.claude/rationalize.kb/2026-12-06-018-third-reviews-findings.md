---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the acceptance criteria
  - python/.claude/rationalize.kb/2026-12-06-017-third-review.md # its Final report: the findings, by number
  - trash/017/probe.py # the probe that shows finding 1
---

# The third review's findings

**Parent:** [the plan](../rationalize.md) (eighteenth)

## Problem Statement

Unit 017 read the whole of `python/` cold. It found the design sound, one real
fault, and small things that do not read true. Apply its findings as ruled
here. Each finding's reason is what binds you; where its suggested change
does not read true in place, choose better and say so in Decisions.

In this order, a commit for each part, each passing the checks on its own:

1. **The fault** (finding 1, with 5). `Sampling` gives a program events it
   was holding without checking that the program still holds their class, so
   it breaks the rule `step` keeps, and it is the stated meaning of `Sampled`
   that any host must keep. First a test that fails for it, from the probe;
   then the fix; then what the fix makes unnecessary goes. Then the one pair
   of names (5).
2. **Names, homes and docstrings** (findings 2, 3, 4, 6, 7). Also the
   description in `pyproject.toml`, which still mentions a replay harness.
3. **The pump's test** (finding 8).

Not to be done: 12 (the reviewer's own verdict), and 13 (marginal).

Kept as they are, by the review: `tea/sampling.py`'s parts, the 17 exports,
`tea.UNSTARTED`, and `type[TimeAtFrame]` as a fiction only the checker reads,
whose cure is a held future improvement.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
`python/pyproject.toml`, this file.

## Steps

## Decisions

## Open Questions

## Final report
