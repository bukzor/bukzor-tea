# Rationalize the Python

The owner's instruction of 2026-12-05, to session `tea-reply-routing-solution-space`:

> your goal is minimality, rationality for the code at hand. aggressively
> refactor, rename until everything "makes sense" lines of python should "read
> into english" as sensical statements.
>
> repeatedly review code for rationality and minimality, then use subagents to
> improve.

Their examples, and how every unit applies them, are in
[`rationalize.kb/CLAUDE.md`](rationalize.kb/CLAUDE.md). That instruction makes
this session the writer of `python/` while the plan is open.

## Route

Fix, then review, then fix what the review finds, until a review finds nothing
worth a unit.

- [x] [001](rationalize.kb/2026-12-05-001-zero-type-errors.md): the type
      checker passes, so later units have a check to keep.
- [x] [002](rationalize.kb/2026-12-05-002-reply-names-its-command.md):
      `Request.response_as` goes; a reply names the command it answers.
- [x] [003](rationalize.kb/2026-12-05-003-event-names-its-subscription.md):
      the same for subscriptions; no class is a value, on the wire or off it.
- [x] [004](rationalize.kb/2026-12-05-004-review-by-the-reading-test.md): a review of all of `python/` by the reading test and the minimality
      rule, as findings. Later units come from it.
- [x] [005](rationalize.kb/2026-12-05-005-layout-then-names.md): the review's
      findings, as ruled: layout, then names and docstrings.
- [x] [006](rationalize.kb/2026-12-05-006-second-review.md): a second review.
  It found no fault in the design, and small things only.
- [ ] [007](rationalize.kb/2026-12-05-007-second-reviews-findings.md): those
      small things.

## Acceptance criteria

> [!DRAFT] agent-authored 2026-12-05, vetoable: read off what `python/` holds
> today, not ruled by the owner.

What `python/` must do. Code that none of these needs is deleted
(`rationalize.kb/CLAUDE.md`, Minimality).

1. State `Machine`, the one shape of a program and of its stateful parts, as an
   interface the type checker checks.
2. Run a program: the loop's pure `step`, and the pump that calls it.
3. Hold the spec's two example programs, `ask.py` (commands and their
   outcomes) and `canvas.py` (parts with state, a level-input, subscriptions),
   each readable beside `spec/`.
4. Replay every trace under `spec/*/traces/` and report the first divergence.

## Done when

A review by the reading test finds nothing worth a unit, and the checks in
`README.md` pass, apart from the replay tests that wait on new traces.

## Owed elsewhere

`spec/`, the ledger and the traces follow the Python, and are other writers'.
Each unit's Final report says what the wire became; the coordinator
(`generalized-mvc-boss`) is told at close.
