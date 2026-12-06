---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, the last of them especially
  - python/.claude/rationalize.kb/2026-12-06-021-a-fast-pump-and-its-reference.md # what the pump, the reference and their relation became
  - python/tea/machine.py
  - python/tea/sampling.py # the reference as it is: one machine that knows `Sampled`
  - python/tea/sampling_test.py
  - python/tea/pump.py
  - python/canvas.py
---

# Every subscription is a small machine

**Parent:** [the plan](../rationalize.md) (twenty-second)

## Problem Statement

The owner, 2026-12-06, on "every subscription is a small machine": "I think
this is the right thing for the formalism. But we still want to enable
separation of formal-definition from implementation." And, to "it makes
`Each` and `Sampled` one kind in the formal layer": "yes, plan it."

Today the reference, `Sampling`, is one machine that knows what a `Sampled`
is: a special case. Make it a general rule with no special case in it.

- **A subscription defines a small machine.** Given the plain events it asks
  its host for, it says, event by event, what its holder is given and what it
  causes. `Each(Ask)` is the trivial one: it asks for each `Ask`, gives each,
  causes nothing, and has no state. `Sampled(Time, at=Frame)` asks for each
  `Frame` and each `Time`; at a frame it causes `Read(Time)`; at the reading
  it gives `Sample(reading, frame)`.
- **The reference is one generic machine** that runs a program over the
  machines of the subscriptions it holds, and names no kind of subscription.
  A new kind (a debounce, a predicate) is then a new small machine and no
  change to the reference. Do not build one; say in your Final report, in a
  few lines, what a debounce would be here, to check the claim.
- **The fast layer stays separate.** How the pump serves a subscription is
  the implementation; the small machine is the definition; the relation unit
  021 tests is what joins them. The relation's test should now hold for any
  subscription the pump serves, stated once.

The owner asked: "if part of a Machine is its subscriptions, and subscriptions
are Machines... how do we avoid infinite regress there?" The coordinator's
answer, [!DRAFT] 2026-12-06, to be made true in the types or refuted:

- The owner's terms, 2026-12-06: "i'd term those 'mealy machine' versus 'tea
  machine'". A subscription's small machine is a **mealy machine**: what the
  Lean kernel defines (a state, and a step from an input to a state and
  outputs), with no view and no subscriptions. A program is a **tea
  machine**: a mealy machine with a view and subscriptions. Use these two
  terms in names and docstrings; "small machine" in this brief means the
  first.
- What a small machine asks of its host is not a subscription but a
  **source**: a class of events the host can give, a primitive, not a machine.
  So a program holds subscriptions, a subscription names sources, and a
  source names nothing. The types should make a regress unwritable, and the
  word "machine" should not name both things where a program reads it.
- `Each(Ask)` is then the identity over the source `Ask`, not a thing that
  asks for itself. If unit 020's `Program` ("holds only `Each`") survives
  unit 021, it is a candidate to be restated as "is handed sources".

**What unit 021 found** (its Open Questions; probes `trash/021/divergence.py`
and `divergence2.py`): the pump and the reference differ in two cases, and in
when a reading is taken. All three come from one thing: the reference lets
other events pass between asking for a reading and getting it, and so needs a
queue, judges an event when it arrives and not at its turn, and performs what
a message caused late. The pump does none of that. The coordinator's ruling,
[!DRAFT] 2026-12-06, vetoable by the owner: the definition changes, not the
pump. The owner allowed the pump to serve `Sampled` "to the extent that it
matches the formalized (or, formalizable) definition"; the definition worth
formalizing is the one in which a message is judged at its turn and what it
causes is performed before the next, as for a program that holds no `Sampled`.
So the new reference should make the relation hold without exceptions, both
probes becoming tests that pass, under whatever premise about the host it
needs (question 3), stated once.

Questions the design must answer; settle each and record it under Decisions:

1. **Where a small machine's state lives.** The reference must hold state for
   subscriptions of different kinds at once, and Python has no type for "some
   state, I do not know which". One way: a subscription steps to its own
   successor (the machine is its state), and the reference keeps, for each
   subscription the program holds, where it has got to. Others may read
   better. No `Any`, no cast.
2. **What happens to that state when the program stops holding the
   subscription, and when it holds it again.** The simplest rule (it is
   dropped; held again, it starts fresh) is right only if it gives the
   program what today's reference gives it. Today an event still waiting when
   its subscription is dropped is never given.
3. **Order between subscriptions.** Today one queue across all subscriptions
   keeps arrival order: an event waiting for its reading is overtaken by
   nothing. Small machines that run side by side have no such queue. Either
   order is by completion, or the host owes a law (a reading asked for is
   answered before any other event) under which the two orders are the same
   and the queue is unnecessary. If such a law is what makes the fast pump
   equal the reference, state it as the relation's premise, in words the
   formalization can turn into a hypothesis. This is the question most likely
   to shrink `sampling.py`; it is also the one most likely to be wrong, so
   show the case that decides it as a test.
4. **One event, several subscriptions.** A program is given an event once,
   however many of its subscriptions give it (unit 020's rule). Say how that
   reads when each subscription gives independently.

5. **`step` and the reference.** `tea.step` gives a program an event if a
   subscription it holds matches; the generic reference does the same thing
   through each subscription's mealy machine. If they are one rule, make them
   one piece of code and say which name survives; if they are not, say what
   differs.

**Amended 2026-12-06 17:50, while you run: what `Sampled`'s mealy machine
is.** This brief gave it as "at a frame it causes `Read(Time)`; at the reading
it gives `Sample(reading, frame)`": two steps and a waiting state between
(call it A). A peer session, `tea-trajectory-review`, argues that A is the
wrong instance to generalize from
(`../postbox/from/tea-trajectory-review/022-read-a-level-at-an-edge.md`, a
peer's claim the owner has not ruled on; read it). Its argument holds: under
the host law of question 3 nothing can observe the waiting state, so the law
and the wait are one fact stated twice. The coordinator agrees A goes. Two
replacements; choose by building the reference's `Sampled` both ways if that
is what it takes, and record the choice and its reason:

- **B, the peer's:** a subscription's mealy machine is given each event
  together with a reading of the dense sources it names. One step, no state.
  It brings a second kind of input (a level) back into the formal layer,
  below the program.
- **C, the coordinator's, [!DRAFT]:** `Sampled`'s mealy machine is given
  every event of both its sources, as plain events. It remembers the latest
  reading; at each `at` event it gives `Sample(latest, event)`. One input per
  step, one kind of input, no `Read`, no level, and a subscription's machine
  causes nothing. This is the owner's own picture: "the only thing that makes
  time special is there's so many of them", and "we can declaratively
  configure a mealy machine for such things, but the engine implements such
  things 'in hardware'". The pump is that hardware: it does not give every
  tick, it reads at the event's turn. The relation's premise is then a
  property of the machine, not a law about ordering: a reading that is
  overwritten before any `at` event is unobservable, so a run with only the
  tick just before each `at` event equals the run with all of them. A
  debounce is natural here (it sees the ticks, so it can give after a quiet
  time with no event of its own to wake it); under B it cannot.

The coordinator prefers C. Either way: `Read` leaves the definition (the pump
may still use it to ask its host); questions 2 and 3 should dissolve, and say
so if they do; unit 021's two divergence probes pass as tests. If you have
already built A, do not land it; say how far you had got.

The goal is simpler, not smaller. The owner: "i don't know if 'smaller' is
the right goal. often making things simpler means more, simpler pieces, which
needs more lines". So judge the result by its pieces: each small machine
reads on its own, without the reference or the others; the reference reads
without knowing any of them; and no piece holds a case for another's sake.
Line count is not a criterion either way. Stop and report, without landing,
only if the general form cannot be had without a special case left in the
reference, or a piece cannot be understood alone.

`ask.py` and `canvas.py` should not change, or should read better. Names are
yours: settle them where programs and the reference's docstring read them.

Commits that each pass the checks. The record last.

**Scope (only these files):** `python/*.py`, `python/tea/**`, `python/README.md`,
this file.

## Steps

- [x] Every subscription is a mealy machine; `Sampled`'s is form C (1/3)
- [x] `Reference` replaces `Sampling`; the relation is one test, 7 cases (2/3)
- [x] The pump serves by its own rule; a host is handed sources (3/3)

## Decisions

- **C, not B.** Not built both ways: B gives `Mealy.step` a second input (the
  readings), so the reference, a tea machine run on a pump, needs a level
  input from it. C keeps one kind of input, `Read` out of the definition, and
  the subscription machines cause nothing. It costs the host premise (Q3). A
  was never built.
- **Q1.** The machine is its state. A subscription is its own machine at its
  first state; `Sampled` steps to `Latest(sampled, reading)`. The reference
  maps each subscription held to its machine (`had.get(s, s)`). No `Any`.
- **Q2, dissolved.** A dropped subscription goes with its machine; held again
  it starts fresh. A reading comes before every event, so it is never seen.
- **Q3, dissolved.** No wait, so no queue and no law about order: arrival
  order across events, subscription order within one. The premise is about
  supply: the host gives each dense source's reading just before each event,
  held or not. The test host's clock does that, and 021's probes pass.
- **Q4.** Each machine gives on its own; the reference gives each message
  once per event, in the order of the first that gives it. A tock (a kind of
  tick) sampled twice tests it.
- **Q5. One rule.** The reference gives each message by `step`, so it is
  judged at its turn. `step` keeps its name; `held` moves into `loop.py`.
- A host is handed `Source`s (`sources_of`, used by the pump and the
  reference), not `Each`. `tea.held` and `tea.Sampling` go; `tea.Reference`,
  `tea.Mealy` and `tea.Source` come in.

## Open Questions

- The premise still needs "no `Each` of a dense source". A program given a
  plain reading can start holding a `Sampled` at that reading; the fresh
  machine misses it, but the pump reads. Typing dense sources apart from the
  others would make such a program unwritable.
- `match` and a machine both say what a subscription gives. Nothing checks
  that every message a machine gives is one its subscription matches.
- `Sample` is invariant (its fields), so a `Sampled` taken at a subclass has
  to spell out its type arguments to be held (`reference_test.Twice`).
- A pump taking its reading from the queue's front survives as a mutant: the
  test host puts a same-moment reading before every event.

## Final report

Checks pass on each commit: pyright 0, ruff, format, pytest 26 passed. Six
mutants were run on the reference and the pump. Two of them showed gaps in
the cases, and two cases were added. The trace format is unchanged.
`ask.py` and `canvas.py` are unchanged. Deviation: every pump test's host
now ticks. Owed by `spec/`: a host is handed sources; `Read` is only the
pump's; the reference; `Time` as a stream that a host gives some readings of.

A debounce, `Debounced(KeyDown, quiet)`, would have the sources `KeyDown` and
`Time`. Its machine keeps the latest reading and the key-down still waiting,
with the reading taken at it. At a reading a quiet time later, it gives that
key-down. The reference does not change. But it gives at a reading, not at an
event, so a host that reads only just before events makes it late. The pump
would need hardware for it (a timer), and its relation a premise other than
`Sampled`'s.
