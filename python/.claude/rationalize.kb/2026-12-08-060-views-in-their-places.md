---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's two sentences and three kinds of failure, 2026-12-07; "Vetoable, not waiting" item 20
  - python/.claude/rationalize.kb/2026-12-07-059-views-in-their-places-with-the-walk-kept-once.md # the form, built and compared; its Final report
  - trash/059/P/ # the built form: port it from here, and its tests of the hard cases
  - python/.claude/rationalize.kb/2026-12-07-058-a-views-inputs-placed-probed.md # gap 2: names qualified on collision, trash/058/collision/
  - docs/dev/mealy-kernel/docs/tea-view-inputs.md # the law in the kernel session's words; read only
  - python/tea/
  - python/canvas.py
  - python/counter.py
  - python/traces.py
  - spec/README.md
  - python/README.md
  - measure/README.md # read only
---

# Views in their places

**Parent:** [the plan](../rationalize.md) (sixtieth)

## Problem Statement

Land the chosen form (the plan's vetoable item 20) in the real tree. An
input a part's view names is given to that part alone, because `Par` shows
each part's view in its place and whoever shows a placed view gives what
follows it in that place. `trash/059/P/` is this, built against the tree as
it still stands, with tests of the hard cases: port it, do not redesign it.

- **The law, in the spec.** "Each part is given what follows its own
  causes" becomes its own outputs, what it causes and what it shows. One
  rule, `Placed.within(give)`, for a placed view and a placed cause. State
  what nothing checks as premises where the author who must keep each will
  read it: an arena gives what follows a placed view through `within`; a
  hand-written parent keeps each part's view in its place or routes what
  follows it itself.
- **The limit 059 found.** An arena that unwraps a place by `.value` gives
  to everyone, silently, and the checker cannot tell. Try to close it at a
  fair price (can what a place holds be reached only through `within`,
  with a parent's legitimate unwrapping given its own plain name?). If
  nothing is worth it, the premise above stands, said plainly.
- **The vocabulary read by place**, as built; and names qualified on
  collision only if still needed for a parent that unwraps two `View`s:
  weigh it, and if its price in `wire.py` is more than that case is worth,
  leave the case refused with a message that says what to do.
- **Two counters side by side** become a test in the real tree, with the
  other hard cases from `trash/059/P/`. The canvas gains nothing it does
  not need.
- **The traces**: 17 lines of two traces are expected to change, in views
  only. Any other line that changes is a finding.
- **`tea/host_refused.py`** is a fixture the type checker reads, not
  design: rename it so its name says it is test support (the scorer's
  rule, `measure/README.md`, "The model"), with `pyproject.toml`'s exclude
  and the test that copies it.
- The README: a host's `Show` module with `within`, in the three-line host.

Score `python/tea` before and after. Commits that each pass the checks:
the form with its tests, spec and traces together; the rename; the
sentences. The record last. Do not push. In the Final report: every spec
sentence about a law or a premise that changed, old beside new; the trace
lines changed, counted by file; and what you decided on `.value` and on
collision, each with its reason.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/060/**` (untracked).

## Steps

## Decisions

## Open Questions

## Final report
