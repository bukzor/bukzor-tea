---
label: DENSE_SOURCES
standing: user
why:
  - ../principles/solve-the-class-not-the-case.md
  - ../principles/a-concern-lives-at-the-highest-level-that-can-address-it.md
  - a-subscription-is-a-mealy-machine.md
  - ../owner-goals/level-dropped.md
---

# A source too dense to step on is sampled by a subscription

A source is the stream of all its events. A dense source is one whose
events come faster than user code should be called. A program reads one
with `tea.Sampled(Source, at=...)`, and is given a `tea.Sample` of its
latest reading at each event of `at`. Time is one such source among
others: the loop and the pump name neither it nor `Sampled`. A
subscription says only which sources it samples
(`Subscription.samples`, none by default).

> [!@bukzor] a6eaef15 line 855: "everything on a computure is inherently
> discretized, but their moments are much too dense for us to process as
> a mealy machine."

> [!@bukzor] a6eaef15 line 2618, of whether `Each` of a dense source means
> anything: "Yes. Why wouldn't it? ... It does have a meaning, just it
> may be infeasible to use."

So `Each(Time)` means a reading at every instant, which no host can
give. A host may leave out any event that no held subscription can tell
was left out. This one reads each dense source before every event, by
the world's `SyncPerformer(Read, read)`, and leaves out the rest: the
fast implementation of what a subscription that `samples` the source is given.
One that names the source and does not sample it, `Each(Time)`, is
refused as it is held. That the host does it this way is the agents'
choice (`/python/.claude/rationalize.md`, "Vetoable, not waiting", item 1).
