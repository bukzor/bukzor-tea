---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md
  - python/.claude/rationalize.kb/2026-12-07-037-seventh-review.md # finding 1, and "Small, by hand", every item
  - trash/037/ # boundary.py and boundary.out, case B
  - python/.claude/todo.md # its item "What a pump does when a function stated to be total raises"
  - docs/dev/claims.kb/decisions.kb/failure-policy.kb/ # the three policies weighed for the earlier design; frozen evidence, read only
  - python/tea/pump.py
  - python/tea/host.py
  - spec/README.md
---

# A pump that failed says so

**Parent:** [the plan](../rationalize.md) (thirty-eighth)

## Problem Statement

The seventh review found one fault worth a unit, and the owner had asked the
same question the same morning, of the one thing a peer's survey of the prior
art found with no support at any level: "What a pump does when a function
stated to be total raises", "probably highest priority?" (the owner,
2026-12-07, as `python/.claude/todo.md` records it).

Today: an exception from `update`, `view`, `subscriptions`, a subscription's
machine or a performer leaves a drain with `draining` still set. The first
error reaches whoever called `give`. Every later `give` appends and returns:
no error, nothing taken, for good.

**The rule to build** (the coordinator's, [!DRAFT] 2026-12-07, vetoable by
the owner; it is the earlier design's front-runner, fail-stop, less what a
host's owner can do for itself):

- A pump whose drain raised has failed. The error goes to whoever called
  `give`, as now. From then on the pump takes nothing, and says so: every
  later `give` raises, naming the first error as its cause.
- The pump does nothing else on failing. It does not stop the sources, clear
  the queue, or give the program the failure. Each of those is a policy of
  whatever owns the host, expressible with events and performers as they
  are; the owner, of such things: "Bringing higher-level concerns into a
  lower-level system that can already be addressed at a higher level is not
  an addition of capability; it's a conflation of responsibility."
- The state of a failed pump is that of the last call that returned. Say
  what a monitor has recorded at that point, and whether a trace of a failed
  run replays to the same failure; if the least true statement needs a
  record, say so under Open Questions and do not build one.

State it in the spec where the pump's rules are (a sixth statement, or a
sentence: yours to judge), in `drain`'s docstring, and in a test for each
kind of thing that can raise if they differ in any way, one if they do not.
Probe first in `trash/038/` whether "the drain under way" has any other way
to end early than an exception.

Then every item of the review's "Small, by hand" that is in your scope:

- `Read` is asked of sync performers, not dispatched like a cause: the
  spec's sentence, and whatever else says otherwise.
- `python/README.md`'s list of what is "inside `tea/`".
- The spec's "a test's host has the doubler".
- `Host.perform`'s `give` parameter, which only tests use.
- The canvas's untested rows (help, "resume" while running, an unbound key):
  a test for each, or a trace, whichever the spec's tables are better
  checked by.
- `Log`'s docstring.

Not yours: the plan's "For the owner" list and criterion 4 (the
coordinator's).

Commits that each pass the checks; the failure rule alone in the first. The
record last. In the Final report: the rule as you stated it, in one
sentence, and what the formalization would have to be told of it (in the
Lean a total function cannot raise).

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

## Decisions

## Open Questions

## Final report
