---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md
  - python/.claude/rationalize.kb/2026-12-06-035-sixth-review.md # the findings, by number; "A second arena's author writes"
  - trash/035/ # drain/, broadcast/, order/ and order_case.out, boundary.out, thinning.out and its script
  - python/tea/host.py
  - python/tea/pump.py
  - python/tea/testing.py
  - python/tea/sampling_test.py
  - spec/README.md
---

# The host owns the turn and its modules

**Parent:** [the plan](../rationalize.md) (thirty-sixth)

## Problem Statement

The sixth review found the design sound, its four candidate folds not worth
taking, and five faults at one place: the boundary between a host and what an
arena's author writes. Fix them as one unit, by the review's numbers, from
its probes but written to be read cold.

1. **A result given late is never taken.** `Host.give` only appends, and the
   arena drains. Make the host own draining: `give` drains, and a drain
   asked for while one runs does nothing more than the one running will. An
   arena's author then never names the pump. The spec's two statements that
   the host calls `drain` follow. A test with a performer that gives after
   its drain has ended.
2. **Two modules of one cause: the second silently replaces the first.** So
   a clock and a pointer cannot each be a module with its own `Read`
   performer, and one arena-wide function has to merge them, which is time
   special again by another door. As the review's probe: every performer of
   a class the cause is of performs it, and a cause nobody performs fails
   with a message that names it. `Read` asks each sync performer of it, and
   a host with no dense source needs none. This replaces the rule unit 033
   added (the first class in the cause's method resolution order): the
   coordinator's ruling, [!DRAFT] 2026-12-07, vetoable by the owner, on the
   ground that the owner wants a dense source to be "just one of innumerable
   edge-sources" and modules to be "modular, reusable". Show it with a test
   of two dense sources as two modules.
3. **Pump rule 3's order has a reason nobody wrote down.** Keep the order.
   State the reason in the spec and at the rule (the world is brought to
   what the call shows and holds before what the call caused is performed,
   so a cause acts on the world its state describes), and pin it with the
   review's case.
4. **The thinning statement with several dense sources.** Reword as the
   review's probe checked it ("at least the latest reading before each event
   it is taken at"), in the spec and the test, and reword the host's claim
   to match. Extend the exhaustive test to two dense sources if it stays
   fast.
5. **A `Hold` performer that gives at once crashes the host while it is
   made.** Fix with 1, as the review suggests, or otherwise; a test.
6. The review's small ones: a wrapper that turns a sync performer into a
   plain one (`recorded`); two stale statements in the spec.

After this unit the review's account of "a second arena's author writes"
should be true in its second form: modules, each self-contained, and
`host.give`. Say in your Final report what such an author writes for the
asker, in full, as a list, and whether any of it is the library's to own.

Commits that each pass the checks, the spec and regenerated traces in the
commit that changes them. The record last.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

- [x] Read the brief's reading and the 035 probes. Checks clean at the
      start: 38 passed.
- [x] Commit 1 (findings 1, 5): `give` drains; a drain within a drain does
      nothing more; the first `Hold` and `Show` at the first drain. Red first.
- [x] Commit 2 (2, 6): every performer of a class the cause is of performs
      it; `Read` asks each sync performer of it; `recorded` goes; the spec's
      stale statements.
- [x] Commit 3 (3): rule 3's reason, stated and pinned.
- [x] Commit 4 (4): the thinning reworded; the test over two dense sources.
- [~] The record.

## Decisions

## Open Questions

## Final report
