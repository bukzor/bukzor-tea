---
managed-by: Skill(llm-subtask)
status: done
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

- [x] 1. The fault (1, with 5): test, fix, removals, names. Commit
      "Sampling gives an event only if the program holds it then".
- [x] 2. Names, homes, docstrings (2, 3, 4, 6, 7, pyproject). Commit
      "names, homes and docstrings, by the third review".
- [x] 3. The pump's test (8). Commit "the pump's test holds only the pump's".

## Decisions

- A second fault, under finding 1: while an event waits for its reading,
  `Sampling` held the reading's source only through the program's own
  subscriptions. A program that dropped the `Sampled` subscription left the
  reading to be dropped by `step`, and everything behind the wait stuck. So
  `Sampling.subscriptions` also holds the source of each event waiting. The
  one new test (`it_gives_an_event_only_if_the_program_holds_it_at_its_turn`)
  was seen red for each fault alone: stuck (the second poke missing), then
  given (`Sampled(200, Tick(8))`).
- An event waiting whose subscription is dropped is not dropped early: its
  reading is already caused, and would go to the next event waiting on that
  source. It is dropped at its turn, like any other.
- With `Waiting.subscription` gone, `SamplingState.held` is `tuple[object,
  ...]`: what it holds is checked when given, not before. `is_waiting` went
  too (`isinstance` narrows).
- Finding 5: the pair is `Reading, At` (the type parameters, since `reading:
  Reading` reads true), so `reading_and_at`, and `Sampling` holds the reading's
  class before the event's. `Waiting.source` keeps `Read.source`'s name: they
  hold the same value.
- Finding 7: rather than reword the pump's docstring around a mismatch, its
  comments take the spec's numbers, 4 (reconcile) before 3 (perform); the spec
  allows either order.
- Finding 8: `DescribeStep`'s matching test went to `tea/machine_test.py`,
  where matching now lives, written against `tea`'s classes, not the canvas's.
  `tea/loop_test.py` still imports `ask` for a program.
- Finding 4: the sampling test's machine is `Witness`.

## Open Questions

- None for the owner from this unit.

## Final report

Checks: pyright 0, ruff clean, format clean, pytest 19 passed. The probe
(`trash/017/probe.py`) no longer shows the paused clock given a frame's time.
Deviations: the second fault and its fix (Decisions); finding 7 by numbering.
The wire is unchanged; `vocabulary`'s and `decode`'s error messages say
"dataclasses"/"class". `spec/` owes: `Sampled`'s meaning now says each event is
given only if held at its turn, and that the source of an event waiting is
held; the pump's rule 4 is done before rule 3 here.
