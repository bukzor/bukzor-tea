---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last block especially
  - python/.claude/rationalize.kb/2026-12-06-030-two-endpoints-probed.md # the table, the recommendation, the two open questions
  - trash/030/E1/ # the probe to build from: tea/, the tests, its spec/
  - trash/030/base/ # what the probe started from, for a diff
  - python/tea/ # all of it
  - spec/README.md
---

# Edges only, and one kind of host module

**Parent:** [the plan](../rationalize.md) (thirty-first)

## Problem Statement

Unit 030 built two endpoints in `trash/030/` and recommended `E1`: edges
only, with the pump minting causes for its level-outputs. Land it in
`python/` and `spec/`, from the probe, as code a reader meets cold: the probe
proved the shape, and was not written to be read.

What E1 is:

- A dense source is an edge source of which a host gives only some events.
  Nothing in the pump, the host, the loop or the machine names `Time`, a
  clock, or density.
- The pump runs the mealy machine of each subscription the program holds. It
  is what `Reference` was; there is one run, so the relation between two runs
  and its premise are gone, with `reference.py`, `Pump.serve` and `read`.
- The pump causes `Run(sources)` and `Show(view)` when those level-outputs
  change, before what the program caused. So a host module is one kind, a
  performer of a class of cause: `Pump(program, perform)`,
  `Host(program, performers)`.
- An `Each` of a dense source gives the program whatever the host gives of it.

Settle the probe's two open questions; the coordinator's answers, [!DRAFT]:

1. **Where the reading before each event comes from.** From the source that
   gives the event: an arena's sources know when their events happen (a
   browser's carry a timestamp), so a source gives the reading, then the
   event. Not from a rule in the pump or the host, which would name density
   again. Say it in the spec where a source is defined, and make the test
   world do it in one place. If that reads as a duty every module's author
   must remember, say so and offer the alternative you would take.
2. **The reading before `Started`.** The clock is a source like any other: a
   performer of `Run` that gives its reading when it is started. If that
   restores "a reading before `Started`", keep it; otherwise say what
   `Sampled(Time, at=Started)` gives and that it is defined.

**Amended 2026-12-06 22:45, while you run, for open question 1.** The owner
recalls the analogy they gave when `Sampled` was first proposed: "we can
declaratively configure a mealy machine for such things, but the engine
implements such things 'in hardware' -- think oscilloscope settings
pre-processing raw voltage." Read against that, the coordinator's draft
answer 1 is on the wrong side: it makes every other source's author emit
readings, where the analogy has the settings (the held `Sampled`
subscriptions) handed to the engine, which does the sampling. So prefer, if
it can be had:

- the cause the pump mints when what is held changes carries the settings,
  not only the sources named, so that the dense source's own performer is
  told "sampled at these events" and gives a reading just before each;
- no other module's author does anything for a dense source's sake.

The difficulty is the trigger: a performer does not see other sources'
events. Find where the wire goes without the pump or the host naming
density, and without an answer needed within the turn (that is the fast path
the owner has put off). One place every event passes is the host's `give`.
If the trigger cannot be wired cleanly, say exactly why, fall back to
readings given at one place (not by each source's author), and put the
choice under Open Questions for the owner.

Whatever you choose, state the thinning statement in the spec as what it is
in the analogy: that the engine implements the settings. It is a statement
about `Latest` alone.

The owner ruled for this endpoint, 2026-12-06: "Sounds good. Let's go." And
held one thing for later, so do not build it: "I do want to *eventually*
support a fast-path for events that can be caused then "awaited inline", as it
were. But it seems to be causing problems to try to put it in now". Leave no
hook for it; if something you write would make it harder later, say so under
Open Questions.

Not to do: 024/c's repair. The case it repairs (a `Sampled` taken up at a
reading of its own source) is defined behaviour now; the spec states it.

The spec follows in the same commits: "The reference" and obligation 1 go;
what is owed in their place is the thinning statement of 030's table, row 5,
in words a formalizer can turn into a lemma. Traces regenerated if they
change; 030 found they do not.

Names are yours, by how a host's author and the spec read them: `Run` and
`Show` are the probe's. Commits that each pass the checks. The record last.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

- [x] Read all; checks green at the start (39); the amendment of 22:45 read.
- [x] `Time` and `Instant` to `tea/clock.py`, a move only.
- [x] Edges only: the pump runs the machines; `reference.py`, the host's
      clock and `read` go; spec's "The reference" and obligation 1 go, and
      the thinning lemma, tested on `Sampled`'s machine, is owed instead.
- [x] One kind of module: the pump causes `Hold(subscriptions)` and
      `Show(view)`; the arena implements the settings; the clock, started,
      gives its reading.
- [x] The record.

## Decisions

- Q1, as amended: `Hold(subscriptions)` carries the settings; the arena's
  performer of `Hold`, the module that runs the sources, gives a reading just
  before each event a held `Sampled` is taken at. That module gives those
  events, so it is the trigger: no hook in the pump or host. Built in the
  test world (`World.happening`).
- Q2: kept. The clock, started by a `Hold`, gives its reading, so
  `Sampled(Time, at=Started)` gives `Sample(Time(0), Started())` again.
- `Hold`, not `Run`: it carries subscriptions, and pairs with the record
  `Held` as `Show` does with `Showed`. Caused when the held set changes.
- The pump hands performers its queue (`perform(caused, give)`): a performer
  of `Hold` gives while the pump is made, before `Host.pump` exists. So
  `Give` moves to `pump.py` and `Host.give` goes.
- The thinning lemma reads "at least those [readings] just before an event of
  `X`", so the clock's start reading is covered; tested on `Sampled` alone.
- Relation tests became counts, as in the probe. `Tally` moved into
  `trace_test.py`, its one user. The pump's rules gained a fifth, for the
  machines kept and started.

## Open Questions

1. Performers' results get no reading: `Sampled(Time, at=Doubled)` gives the
   reading from the latest stamped event, however old. Before 031 the host
   stamped every event, but it named the clock. To fix this, a performer
   whose result's time matters gives a reading first. Or the owner picks a
   generic place where every event passes, the pump's `append`, and lets it
   read a source. That brings back the reader kind.
2. In-flight settings: settings apply when an event is given, not at its turn.
   A `Sampled(D, at=X)` taken up after an `X` was given has no reading for
   it (new case, 3 messages, where all-events stamping gives 4). A coarser
   option: the arena stamps every event while the clock runs. That loses only
   when the clock itself newly starts. I took the analogy's per-`at` form.
   The owner's call.
3. Fast path: nothing here makes it harder that I can see. No hook left.
4. Owed elsewhere: `rationalize.md` acceptance criterion 4 still names the
   reference and "the pump is tested equal to it". The formalization's list
   needs the relation replaced by the thinning lemma (spec obligation 1).

## Final report

Checks: pyright 0, ruff clean, 39 tests pass. Commits: clock move; edges only
(reference, relation, premise, host clock and `read` go; spec retconned);
one kind of module (`Hold`/`Show`, settings sampled by the arena, clock gives
its reading on start). Traces regenerated each time and unchanged, so the
wire did not change. Deviations: `Run(sources)` became `Hold(subscriptions)`
by the amendment. Performers are handed the pump's queue. Count tests: one
case added; `TimeAtEveryEvent` goes 8, 7, then back to 8.
