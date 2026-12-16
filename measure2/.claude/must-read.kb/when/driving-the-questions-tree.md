# When driving the questions tree

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable. Amended 2026-12-15,
> unit 025 follow-up: the stops, the drop reasons and what is not a stop, as
> the code now has them. Amended 2026-12-16, unit 029: the `transcripts` stop.

A turn is one call of `uv run ratchet drive`, from `measure2/`, with nothing
carried from the turn before. What it does inside a turn, and what each stop
is, is `uv run ratchet drive --help`.

- Exit 0: a run was launched, recorded and committed, and no stop was printed.
  Call again.
- Exit 1: a stop, named in the JSON, after the `ran` line if a run was
  launched. Ask the owner, with that output.

The driver does no role's work itself: a record you wrote would rest on
nobody's bounded, checked run. One drive per tree: a second turn on a tree
that is being driven stops on `locked`.

## What is ready

Five actions, three roles: `propose`, `work`, `decompose` (the work role, on
an answer to a question whose `result-form` is null), `compose`, `accept`.
A node whose last two runs of its role left it as they found it is stalled:
it is not offered again until something is added to it (the owner's note, a
new answer), and when every ready action is stalled the stop is `nothing-ready`,
naming them.

## The stops

- Before a launch: `locked`, `lint` (the committed record has problems; no
  run), `limit` (no spend left, or no limit), `nothing-ready`, `transcripts` (the
  transcripts kept for the tree take ten times what its runs on record should;
  see below), `launch` (the box or `claude` would not start).
- After a launch (the run is recorded and committed first): `judge` (judging
  what the run left raised; nothing is carried and the record says
  `judge-failed`), `lint` (what the run left fails lint, after its one
  resume), `check` (an accepted verdict whose `check` failed its rerun),
  `commit` (git refused).

Every run's transcripts are kept, in `measure2/transcripts/`, for audit; the
driver never removes one. At twice the expected size (runs on record times an
allowance, in files and in bytes) `drive` and `ratchet status` print a warning
on stderr and go on; at ten times `drive` stops on `transcripts` before
launching and `ratchet status` exits 1. Only the owner moves or removes records.

Not stops: a run that failed (`run-failed` on the `ran` line) or hit its time
or dollar bound (`stopped-by`), which is recorded with nothing carried and
exits 0; a tripwire that has fired, since the driver runs none (`uv run
tripwires` does). A run record marked `uncosted` was charged its cap, or its
told tokens, because no bill could be read.

Each path a run left that was not carried is in the record's `dropped`, with
a reason: `changed`, `removed`, `ignored`, `not-addable`, `two-endings`,
`too-large`, `refused` (the working tree or git refused it), and, for the
whole of the additions, `run-failed`, `lint`, `check`.

## What goes to the owner

Every stop is asked, never acted on: nothing is repaired, retried, reverted
or re-done by hand. A run's files that were not carried are not in the tree,
and are not to be put there; a `lint` stop after a launch leaves the tree as
it was and the next turn may go on. Raising a limit or fixing a record is the
owner's to rule, on the record. Write the question with the output that
raised the stop; alert per the repository's `blocked-on-the-owner` occasion
only when nothing can go on.
