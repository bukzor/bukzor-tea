---
managed-by: Skill(llm-subtask)
status: done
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

- [x] Read; checks (72); score before, `trash/053/score-before.out`.
- [x] Pass 1, find: probes in `trash/053/` (`admits.py`, `event_type.py` by the
      checker; `runtime.py`, `tools.py`, `fine.py`, `two_monitors.py` run from
      `python/` with `PYTHONPATH=.`; `.out` beside each). Table committed.
- [x] Pass 2, mend, worst first: six commits, each passing the checks, each
      test seen failing first. Score after, `score-after.out`.
- [x] Final report; `status: done`.

## Decisions

- Kinds as briefed: 1 an assertion of a bound types cannot carry; 2 one they
  could carry; 3 any other exception from a total function, or a silent
  wrong answer. The table sits here once, with its last column.
- Row 5 corrected in pass 2: `tools.py` replayed one monitor's records
  against the wrong machine (the documented unchecked case);
  `two_monitors.out` is the real find, false divergences.
- `refuse_unless_class_of_events` is typed `type[object] | str`, what it is
  handed: `is_protocol` needs a class, and a trace read back names a class by
  a string.

## Open Questions

None.

## Final report

Checks: pyright 0, ruff, format, 78 passed. Traces and the wire unchanged.

| # | Where | An author writes | What happens | Kind | Mend | 052? | Done |
|---|---|---|---|---|---|---|---|
| 1 | `host.py`, `pump.py`, `testing.py` (`Hashable`) | `host.give(Frame)` for `Frame()`; `give(None)` from an `Optional`; `give("frame")` | dropped, silently (`runtime.out`) | 3 | a type, `Event`: hashable, with dataclass fields (`event_type.out`); an author writes nothing new | no | `Event` in `machine.py`; two refusals in `host_refused.py` |
| 2 | `host.py` `Performer` | `Performer(Read, reads)` | never handed `Read`: never read, silently (`tools.out`) | 3 | an assertion as it is made; a type needs an overload per constructor | no | asserted, naming `SyncPerformer(Read, read)` |
| 3 | `machine.py` `refuse_unless_class_of_events` | `Each(HasN)`, `Performer(HasN, f)`, a protocol | `TypeError` from `Each.step` at the first event (`runtime.out`) | 3 | the 052 assertion, widened | in part | refused, as it is named |
| 4 | `loop.py` `Output`, `run.py` | a subscription of their own: a plain class; a dataclass not frozen | its machine starts again every call, `(1, 1, 1)`; `TypeError` at `begin` (`runtime.out`) | 3 | an assertion where an output is made; a hashable `Subscription` refuses nothing, as authors subclass it | no | asserted, in `Output.__post_init__` |
| 5 | `trace.py` `replay` | two monitors' records in one list (`monitoring("a", "b", ...)`) | a false divergence at each `Showed` (`two_monitors.out`) | 3 | an assertion: one monitor | no | asserted, naming the monitors |
| 6 | `machine.py` `Each`, `sampling.py` | `Each(object)` where placed events arrive | gives the placed value; the spec said otherwise (`runtime.out`) | 3 | a sentence: only beside parts held by hand | no | spec sentence |
| 7 | `wire.py` `encode` | an event holding an `Enum` or `frozenset`, written | `AssertionError(Colour.RED)` (`tools.out`) | 1 | the message says what the wire writes | no | message; a test |
| 8 | `wire.py` `decode` | a `field(init=False)`, read back | `TypeError` (`tools.out`) | 3 | a sentence: no event here has one | no | docstring and spec |
| 9 | `trace.py` `from_json` | a line `as_json` never writes | `ValueError`/`KeyError` naming the kind | 3 | none: a hand-made trace only | no | none |
| 10 | `run.py` `Run.step` | a subscription of their own giving a list | `TypeError`, unhashable | 3 | none: stated, rarer than 4 | no | none |

Fine, 23, by parameter: `Each.source` 6 (subclass, abstract class; NewType,
union, alias refused by the checker; generic, place class asserted);
`Sampled` 2 more (`at` the source or below it, stated); `Performer.cause` 3;
`give` 4; `SyncPerformer.gives` 3; `Machine.view` 1 (not equal to itself: a
redundant `Show`); `Machine.subscriptions` 1; `Par` 1; `monitoring` 1;
`replay` 1. Known, not this unit's: a source no module runs (049); a
subscription naming its sources wrongly (052, Open Questions 1).

Score 336 to 349 (`score-compare.out`): +8 the name `Event` at eight parts
(refuses a class, `None` or a string as an event); +3 `Output.__post_init__`
(a subscription that is no value); +2 `Performer.__init__` (a plain
performer of `Read`). Rows 3, 5, 7 score nothing.

Unswept: `testing.py`'s and `fixtures.py`'s own parameters, as test support;
and `Pump` used without a host, whose `append` after a failure queues but
takes nothing, as stated. Every listed module's surface was swept.
