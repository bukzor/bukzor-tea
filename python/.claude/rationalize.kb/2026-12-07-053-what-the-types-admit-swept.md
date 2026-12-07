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

## Decisions

## Open Questions

## Final report
