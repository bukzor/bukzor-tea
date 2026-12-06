---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last of them especially
  - python/tea/sampling.py # Sampled, and Sampling: the reference
  - python/tea/pump.py
  - python/tea/loop.py
  - python/tea/machine.py # Machine, Program, Holding, Each
  - python/tea/monitor.py # records: how two runs are compared
  - python/pump_test.py # the test host and its modules
  - python/canvas.py
  - python/.claude/rationalize.kb/2026-12-06-020-two-layers-two-types.md # what Program and Holding are for
---

# A fast pump, and the reference it must equal

**Parent:** [the plan](../rationalize.md) (twenty-first)

## Problem Statement

The owner, 2026-12-06, on three options that "gesture the same direction: a
very formal layer and a less-formal but fast layer, with a (ideally, proven)
equivalence relation between them":

- on the edge-only layer becoming an internal detail: "i like the sound of
  this. but also, recall the idea was to have Sampled be a reference, and the
  pump actually simulates it more efficiently?"
- on the pump serving `Sampled` directly: "To the extent that it matches the
  formalized (or, formalizable) definition, yes. But only to that extent."

So `python/` gets both layers and the relation between them.

- **The reference stays.** `Sampling` is the definition of what `Sampled`
  means: a pure machine that needs no help from its host. It is no longer how
  a program is run.
- **The pump serves `Sampled` itself.** A program is handed to the pump as it
  is written; nobody wraps it. When the pump has an event that a held
  `Sampled` is read at, it takes the reading there and then and gives the
  program the sample. A starting point, yours to better: the pump performs
  the same `Read(source)` the reference causes, requires the host's module to
  answer at once, and pairs the answer, so the fast path is the reference's
  round trip with the waiting cut out, and the host needs no new kind of
  module.
- **The relation is tested.** For the same program and the same script of
  host events, the program is given the same messages in the same order, and
  shows the same views, whether it runs on the pump as written or as
  `Sampling(program)` on a pump that is asked only for plain subscriptions.
  Monitors make this a comparison of records. Cover the canvas's scripted run
  and the cases the reference's own tests hold (a key and a frame waiting
  together; a subscription dropped while a reading is awaited). Where the two
  differ, that is a finding, not something to paper over: say which is right.
  The proof belongs to the formalization, later.

Then apply the minimality rule to what unit 020 added for a layering users no
longer see (`Program`, `Holding`, the extra type parameters): keep what the
reference or the relation still needs, delete the rest, and say which.

`canvas.py` should read as it does or better, with no `tea.Sampling(...)`
around it. State the relation in `Sampling`'s docstring and the pump's, in
words the formalization can turn into a theorem.

Commits that each pass the checks. The record last.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

- [x] `arrivals` and `served` out of `Sampling`, shared with the pump (1/3)
- [x] The pump serves `Sampled`; `Program`, `Holding` go; canvas unwrapped (2/3)
- [x] The relation tested and stated; divergences probed (`trash/021/`) (3/3)

## Decisions

- The reading comes back by the queue: the pump causes `Read(source)`, asserts
  exactly one event was appended, of `source`'s class, and pops it. No new kind
  of module. All of an event's readings are taken before any of its arrivals is
  given, as `Sampling` causes its `Read`s before the program's own causes.
- The host is handed `served(...)`, what it runs, and reconciled only when that
  changes. `interpret` takes `Caused | Read`, so every host answers `Read`
  (`host.py` already says every host offers it); the asker's test modules
  raise on one.
- Deleted (minimality): `Program`, `Holding`, `Monitor`'s `Held`. Kept:
  `Output`'s `Message` (types the program's subscriptions); `Sampling`
  returning `Each` only; `ask.py`'s `Each` annotation (true, free).
- The relation compares the monitored `update` records (message and state)
  and the last view drawn. Views drawn differ in number: `Sampling` gives
  several messages at one reading and the host draws the last (rule 4 allows).
- `monitor_test` gives the canvas its samples directly; same records.

## Open Questions

- Two findings: the two differ (probes `trash/021/divergence.py`, `...2.py`),
  as `Sampling`'s docstring states. (1) A tick and a poke together; the tick's
  sample makes the program hold the time at each poke. The pump gives that
  sample; `Sampling` judged the poke on arrival, before the tick's sample, and
  drops it. (2) The tick's sample causes a doubling; the poke makes the program
  hold `Doubled`. `Sampling` performs the doubling after the poke, so its
  result is given; the pump performs it first, and the host drops it. **The
  pump is right in both**: it treats each message as a program holding no
  `Sampled` is treated (judged at its turn; what it causes performed before the
  next message), and `Sampling`'s answer depends on how long a reading took.
  Proposed: amend `Sampling` to match, which makes the relation unconditional.
  Not done: it changes the definition.
- A third difference, excluded by the relation's hypothesis: `Sampling` reads
  at arrival, and also for events it later drops; the pump reads at the turn.
  With a moving clock, readings differ. The formalization needs a model of
  when a dense source is read.
- Not tested by the relation: an event held both plainly and by a `Sampled`.
  Its order comes from `arrivals`, shared by both.

## Final report

Checks clean on each commit's tree: pyright 0, ruff, format; pytest 25 passed
(5 new). Relation tests seen red under mutation: the pump pairing the oldest
queued event (4 fail), `Sampling` skipping its turn check (2 fail). The wire is
unchanged. Owed by `spec/`: the pump serves `Sampled` and interprets `Read`;
rule 3's "an interpreter that answers at once has still only appended" no
longer holds for a `Read` the pump causes, whose answer it takes back.
