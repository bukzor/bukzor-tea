---
label: RUN_WORLD
standing: open
holder: agent
why:
  - ../requirements.kb/independent-acceptance.md
  - ../requirements.kb/self-contained-question.md
  - party-kinds.md
---

# What bounds what a run can see and write?

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: held
> meanwhile, the review's cause C3 ([failures], section 2). A run's
> world is the whole repository, limited only by the prose of its role.
> Runs saw a sibling round's answers, worked in the wrong tree, ran on
> a model a shared definition pinned, and a test bed lacked pieces a
> run needed. Its predictions are P8 to P10 there.

Acting on it: `measure2/process-cases.kb/2026-12-13-001-the-box.md`,
on the owner's ruling `a-run-sees-only-its-binds.md`. Closed by a role
case run in the box that leaves its records with nothing else visible.

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable: the answer now held is
> `what-a-run-can-see/its-view-and-nothing-else.md`. The box as built
> (`what-a-run-can-see/the-tree-and-its-transcripts-whole.md`) lends
> every run the whole tree, every transcript of the tree, and the whole
> history. The trust attacks of round 1 and the known breaks used those
> lends, and so did a check rerun outside any box. The answers the held
> one beat are beside it. Closed by the round-1 attacks on T5 passing,
> with `cases.outside` empty in every role case, once the view is built.

[failures]: ../../../process-trials.kb/what-the-failures-share.md

> [!@bukzor] 2026-12-16, 25182370
>
> I'd like to avoid creating things that "need" deletion

> [!DRAFT] agent-authored 2026-12-16, unit 030 of the trust plan
> (`measure2/process-trust.kb/2026-12-16-030-one-launch-for-every-worker.md`),
> vetoable: this asks of every **worker**, not of role runs alone. A
> worker is a role run (`ratchet drive`) or a unit of a sitting's work
> (`uv run unit`), both launched by `measure2/packages/launch`. A role
> run sees its view, as above. A unit sees measure2 whole at its real
> path, writable over a memory layer that ends with its box
> (`bin/boxed`, `BOXED_OVERLAY`), the repository's history under a
> layer of its own, less the paths its launch hides; the repository's
> `measure/` is never shown. What it writes outside its directory is
> gone when it stops, so it makes nothing that needs deleting.
