---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "From the reconciled account"; "Vetoable, not waiting", item 6
  - docs/dev/formalization.md # RUNS; NOT_SIMPLE's GATE; UNDETERMINED's U_REHELD; LAWS' ERASE; read only
  - python/docs/dev/claims.kb/design/principles/a-rule-is-removed-by-a-change-of-presentation.md
  - python/docs/dev/claims.kb/design/architecture/a-subscription-is-a-mealy-machine.md
  - python/tea/core/run.py
  - python/tea/core/run_test.py
  - spec/README.md # what is held, and when a subscription's machine starts again
  - spec/held-again/
---

# "Held" is one notion

**Parent:** [the plan](../rationalize.md) (sixty-fifth)

## Problem Statement

The reconciled account (`/docs/dev/formalization.md`, GATE) finds that the
run judges what is held twice: at each message, and again as the event
ends. So a subscription dropped and taken up again within one event keeps
its machine, while across two events it starts again (U_REHELD), and two
conforming bindings could differ. Its simpler statement, which this unit
takes: a subscription's machine is kept only while the subscription is
held at every call of the event. "Held" is then one notion, and one dropped
and taken up within an event starts again. The account prices it at two
lines of `run.py`.

Do not take the other form the account names (held judged once, as the
event is taken): it breaks the spec's rule that a program is not given a
message from what it just dropped.

Land it:

- `tea/core/run.py`, and a test in `run_test.py` for each side: dropped
  and taken up within one event starts again; held through every call
  keeps its machine. See each fail before the change or by mutation.
- A test for ERASE, which has none: `Monitor(name, P)` gives what `P`
  gives, monitored or not, of a sink that returns. Beside the monitor.
- The spec's sentences on what is held, old beside new in your report;
  the traces regenerated (`uv run python traces.py`), with the lines
  changed by file. If `spec/held-again/` does not exercise the case within
  one event, add a script to it that does.
- `python/README.md` and the plan's acceptance criteria where they state
  the old rule; an item on
  `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
  saying that `Run.step` changed, how, and that U_REHELD is closed.

If it costs much more than the account's two lines, or changes any trace
but `held-again`'s, stop and report why before landing.

**Scope (only these files):** this file; `python/**` except
`python/docs/**` and `.claude/rationalize.md`'s sections other than
"Acceptance criteria"; `spec/**`.

## Steps

## Decisions

## Open Questions

## Final report
