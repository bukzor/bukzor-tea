---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, 2026-12-07: the three kinds of failure
  - python/tea/ # every module outside the tests; the tests as needed
  - python/ask.py
  - python/canvas.py
  - python/traces.py
  - spec/README.md
  - python/.claude/rationalize.kb/2026-12-07-047-tenth-review.md # finding 1: the form of a find
  - python/.claude/rationalize.kb/2026-12-07-049-eleventh-review.md # finding 1
  - python/.claude/rationalize.kb/2026-12-07-051-twelfth-review.md # its unit
  - python/.claude/rationalize.kb/2026-12-07-052-a-class-named-is-a-class-of-events.md # landed: what it mended, and its remark that a trace read back holds a class as its name, a string
  - measure/README.md # read only
---

# What the types admit that the code cannot take, swept

**Parent:** [the plan](../rationalize.md) (fifty-third)

## Problem Statement

Four cold reviews in a row each found one fault of the same class, one at a
time: something an author can write that the type checker passes and the
code cannot take. An event holding a list (047). An event class not frozen
(049). A place class or a subscripted generic where a class of events is
named (051). The owner, when the coordinator proposed one sweep in place of
more reviews: "it may be cost-saving to create an agent with that sole
focus". This is that agent. It has one question and no other.

> [!@bukzor] 2026-12-07: "an assertionerror that could/should be a
> typechecking error 'should' be counted as a poor-typing defect. as
> mentioned, ideally we have no need for asssertions, but given we don't
> have dependent types i don't know that's feasible."

The three kinds: an assertion of a bound Python's types cannot carry (an
outcome the model has); one they could carry (a defect of typing); any
other exception from a function stated to be total, or a silent wrong
answer (a breach).

**Pass 1, find.** Unit 052 has landed, so you work on the real tree, and
you are the sole writer of `python/` and `spec/` while you run. In this pass
change nothing but this file; probes go in `trash/053/`.

Go by the surface an author touches, exhaustively, not by suspicion:

- Every parameter and field of everything `tea/tea.py` exports, and of
  everything a host's author uses from `tea/host.py`, `tea/changes.py`,
  `tea/pump.py`, `tea/browser.py`, `tea/clock.py`, and a tool's author from
  `tea/monitor.py`, `tea/trace.py`, `tea/wire.py`.
- For each, write down its declared type, and then every kind of value that
  type admits: `type[...]` (a subclass, an abstract class, a generic
  subscripted, a place class, a union, a protocol, `object` itself);
  `object` and `Hashable` (unfrozen, mutable inside, hashing by identity,
  unequal to itself, a class not an instance); `Sequence` (a string, a
  generator passed where iterated twice, a list mutated later, empty, a
  duplicate); `Callable` (one that raises, returns `None`, keeps what it
  was handed, is called re-entrantly); a dataclass's own fields; a type
  parameter left to inference or given `Any`, `Never`, a union.
- For each admitted kind the code does not obviously take, write the
  smallest program that passes the checker, run it, and record what
  happens: right; an assertion that names what the author did; another
  exception; or a silent wrong answer.

Report a table, one row per find, worst first: where (file and line); what
an author writes; what happens; which of the three kinds; the mend (a type,
with what it costs an author to read and write; else an assertion and its
message; else a sentence, with why nothing stronger is worth it); and
whether 052 already mends it. Then the rows you tried that are fine, as a
count by parameter, so the sweep's coverage is on the record. Each find has
its probe and output under `trash/053/`.

Commit this file with the table (`status: open` still). Then go on, without
waiting, to pass 2.

**Pass 2, mend**, worst first, by the owner's order of preference: a type
where a type can say it at a price an author would pay; else one assertion
where the value enters, with a message that names what the author wrote and
what to write instead; else a sentence. One commit per mend or per group of
like mends, each passing the checks, each with a test seen failing first
(a refusal in `tea/host_refused.py`'s style for a type; a test of the
assertion's message otherwise). Where two mends want the same assertion,
make it one. Do not mend what is fine, and do not add a check for a value
no author would plausibly write: say so in the table instead. The traces
under `spec/` should not change; the spec's sentences follow the code in
the same commit. Score `python/tea` before and after (`measure/README.md`),
and for each point added say what it refuses.

In the Final report: the table again with a last column, what was done; the
count of the fine rows; and one sentence on whether any surface is left
unswept, and why. The record last, `status: done`. Do not push.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/053/**` (untracked).

## Steps

- [x] Read: the brief's required reading; checks pass (72); score before,
      `trash/053/score-before.out` (336).
- [x] Pass 1, find: probes and outputs in `trash/053/` (`admits.py`,
      `event_type.py` by the checker; `runtime.py`, `tools.py`, `fine.py` run
      from `python/` with `PYTHONPATH=.`; `.out` beside each).
- [x] Commit the table.
- [ ] Pass 2, mend, worst first; score after.
- [ ] Final report; `status: done`.

## Decisions

- Kinds as briefed: 1 an assertion of a bound types cannot carry; 2 one they
  could carry; 3 any other exception from a total function, or a silent
  wrong answer. "Done" is filled in pass 2.
- The table sits here once, and gains its last column in pass 2.

## Open Questions

## Final report

Worst first. `.out` names the probe's output in `trash/053/`.

| # | Where | An author writes | What happens | Kind | Mend | 052? | Done |
|---|---|---|---|---|---|---|---|
| 1 | `host.py:202,377`, `pump.py:119`, `testing.py:330` (`Hashable`) | `host.give(Frame)` for `Frame()`; `give(None)` from an `Optional`; `give("frame")` | dropped, silently: no subscription holds a class, `None` or `str` (`runtime.out`) | 3 | a type, `Event`: hashable, with dataclass fields; it refuses all three (`event_type.out`). An author writes nothing new; `give(*events: Event)` reads truer | no | |
| 2 | `host.py:247` | `Performer(Read, reads)`, a dense source as a plain performer | never handed `Read`: the source is never read, silently (`tools.out`) | 3 | an assertion as it is made, naming `SyncPerformer(Read, ...)`; a type needs an overload per constructor, which 052 judged too dear | no | |
| 3 | `machine.py:53` | `Each(HasN)`, `Performer(HasN, f)`, `HasN` a protocol | `TypeError` from `Each.step`, a total function, at the first event (`runtime.out`) | 3 | the assertion 052 made refuses a protocol too | in part | |
| 4 | `loop.py:13`, `run.py:35,67` | a subscription of their own, a plain class, or a dataclass not frozen | the plain class's machine starts again at every call: `(1, 1, 1)` for a count; the other, `TypeError` at `begin` (`runtime.out`) | 3 | an assertion where an output is made, that each subscription is a value compared by `==`. Typing `Subscription` hashable refuses nothing: an author subclasses it (`event_type.out`) | no | |
| 5 | `trace.py:65` | `replay(CANVAS, records(CANVAS, ..., "canvas", "clock"))`: two monitors' records in one list | `TypeError` (unpack `None`) from the machine's `update` (`tools.out`) | 3 | an assertion: every record is of one monitor | no | |
| 6 | `machine.py:110`, `sampling.py:43` | `Each(object)` where placed events arrive at its level | given the placed value: the spec's "placed ones ... it gives nothing" is false of it (`runtime.out`) | 3 | a sentence: plausible only as a catch-all, at a parent by hand | no | |
| 7 | `wire.py:66` | an event holding an `Enum` or a `frozenset`, written | `AssertionError(Colour.RED)`: names the value, not what the wire writes (`tools.out`) | 1 | the message says what the wire writes | no | |
| 8 | `wire.py:83` | an event with a `field(init=False)`, read back | `TypeError` from `decode` (`tools.out`) | 3 | a sentence: no event here has one | no | |
| 9 | `trace.py:32,34` | `from_json` of a line `as_json` never writes | `ValueError` or `KeyError` naming the kind (`tools.out`) | 3 | none: only a hand-made trace; the `KeyError` names it | no | |
| 10 | `run.py:39` | a subscription of their own that gives a list | `TypeError`, unhashable | 3 | none: the spec says each message it gives is a value; rarer than 4 | no | |

Fine, tried, by parameter (each `.out` or the checker): `Each.source` 6
(subclass, abstract class; a NewType, a union, a type alias refused by the
checker; a generic or place class asserted, 052); `Sampled.source`/`at` the
same, and 2 more (`at` the source or below it, which it never takes at, as
stated); `Performer.cause` 3 (a union refused by the checker; `object`, given
each cause unplaced; place and generic, 052); `give` 4 (nothing; a placed
event to no `Par`, dropped as stated; a dataclass not frozen, refused; a
frozen one holding a list, asserted, 048); `SyncPerformer.gives` 3 (`()`; a
placed reading, asserted; an unhashable, refused); `Machine.view` 1 (a view
not equal to itself: a redundant `Show`, harmless); `Machine.subscriptions` 1
(one twice); `Par` 1 (`Par(a, a)`); `monitoring` 1 (no name); `replay` 1 (a
generator). 23 in all. Known and not this unit's: a source no module runs
(049), a subscription naming its sources wrongly (052, Open Questions 1).
