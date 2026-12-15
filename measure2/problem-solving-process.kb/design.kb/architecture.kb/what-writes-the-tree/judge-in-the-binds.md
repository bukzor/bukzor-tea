---
label: CARRY_BY_BINDS
standing: agent
verdict: rejected
why:
  - carry-from-a-copy.md
---

# The box's binds alone decide what a run may write

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: declined in favour of `carry-from-a-copy.md`.

The answer: bind writable only the files a role may write, so that the
kernel refuses everything else.

Declined because a run's records are new files, and a bind needs a path
that exists before the launch. Binding the directory and refusing names
inside it needs an overlay, whose upper layer marks a removal with a
whiteout that someone must still read and judge. That is the same
judgment as the carry, made harder, and it still writes the working
tree, so the ignore rules and the other writers stay.
