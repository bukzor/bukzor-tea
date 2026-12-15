---
label: TREE_WRITERS
standing: open
holder: agent
why:
  - the-driver-is-a-program.md
  - ../requirements.kb/state-is-derived.md
---

# What writes the tree besides the run that owns the change?

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: held
> meanwhile, the review's cause C1 ([failures], section 2). `drive`
> judges the tree by what is on disk and treats every change as the
> last run's, but other writers change it: the per-turn tripwire step
> runs every answer's `check` after the commit, stand-ins repair trees
> in place, records are written by hand, and runs write outside the
> directory they were given. Its predictions are P1 to P4 there.

Acting on it: `measure2/driver-script.kb/2026-12-13-007-delete-what-no-case-called-for.md`
deletes the tripwire step, the one automatic writer. Closed by a case
showing each remaining writer either removed or seen by `drive`.

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: the answer now held is `what-writes-the-tree/carry-from-a-copy.md`.
> The trust attacks of round 1 broke T2 through the run itself, which
> this question's first answer counted as the owner of its change: a
> run rewrote or removed committed records in its own directory, and
> `drive` committed them. The answers it beat are beside it in
> `what-writes-the-tree/`. Closed by the round-1 attacks on T2 passing
> once the carry is built, with the additions-only scan printing nothing
> on `questions/`.

[failures]: ../../../process-trials.kb/what-the-failures-share.md
