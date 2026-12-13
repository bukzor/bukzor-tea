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

[failures]: ../../../process-trials.kb/what-the-failures-share.md
