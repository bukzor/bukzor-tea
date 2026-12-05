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
- [x] [007](rationalize.kb/2026-12-05-007-second-reviews-findings.md): those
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

## State, 2026-12-05

Done by its own criterion: the second review (006) found no fault in the design
and only small things, which 007 applied. Commits `72323b1..4acbb48`, on
`python/`. The checks pass, apart from the ten replay tests that wait on new
traces. Every unit was accepted by the coordinating session, none yet reviewed
by the owner, so `rationalize.kb/` is kept until they have looked.

## For the owner

Agent decisions, each vetoable, most consequential first:

1. A reply names its command and an event names its subscription (002, 003).
   `Request`, `response_as`, `Inbox`, `Kind`, `decode` and the wrapper message
   classes are gone.
2. Every command is answered, a `Command[None]` too, so a program matches
   replies it has no use for (`ask.py`).
3. `step` assumes, unchecked, that a program's message type lists the reply or
   event it is about to be given (`is_message_by_assumption`, `tea/loop.py`).
   Three ways to remove it failed; 003's Open Questions say how.
4. `step` passes on an event from a subscription the program no longer holds,
   though it drops a response nobody is owed (003).
5. Not touched, because the owner has ruled or has it open: a `start`/`step`
   split, `Watch` and held commands, `World` (004's Open Questions and findings
   6 and 16). `Response` beside `Reply` wants the owner's ear.
6. The acceptance criteria above are still a draft.

## Owed elsewhere

`spec/`, the ledger and the traces follow the Python, and are other writers'.
Not yet handed to the coordinator (`generalized-mvc-boss`): the design above
is unruled, and the spec should not follow it before the owner has.

- A trace's `edge_out` entry is `{"number", "command"}`: no `response_as`.
  Every command is owed a response, with outcome `null` for a `Command[None]`.
  A response of the wrong type for its command is an error, not dropped.
- `level_out.subscriptions` are `"KeyDowns"`, `"Asks"`, `{"Watch": "Now"}`.
- `edge_in` for an event is `{"event": {"subscription", "value"}}`, the
  subscription written as the previous line's subscriptions wrote it; so no
  event is on a first line.
- `ask` has no `Ask` or `Answer` message; it subscribes to `Asks`.
- The spec's `Reply(tag)` is the Python's `Response`; its pump rule 4 compares
  views by data equality where the Python uses `==`; `ask.py`, `loop.py` and
  `pump.py` cite sections still written in the `Dispatch` design.
