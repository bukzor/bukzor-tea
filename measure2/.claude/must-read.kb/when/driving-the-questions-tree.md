# When driving the questions tree

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable.

A turn is one call of `uv run ratchet drive`, from `measure2/`, with nothing
carried from the turn before. What it does
inside a turn, and what each stop is, is `uv run ratchet drive --help`.

- Exit 0: a run was launched, recorded and committed. Call again.
- Exit 1: a stop, named in the JSON. Ask the owner, with that output.

The driver does no role's work itself: a record you wrote would rest on
nobody's bounded, checked run.

## What goes to the owner

Every stop is asked, never acted on: nothing is repaired, retried, reverted
or re-done by hand, including files a run left uncommitted. A `lint` stop
means the tree has problems; after a launch, the run, unless it also failed,
was already resumed once for those under its own directory, and its files
are left uncommitted. The first turn that finds the tree clean commits them
before it launches; until then each turn stops on `lint` before launching.
Raising a
limit, granting an upgrade or fixing a record is the owner's to rule, on the
record. Write the question with the output that raised the stop; alert per
the repository's `blocked-on-the-owner` occasion only when nothing can go on.
