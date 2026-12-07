---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md
  - python/.claude/rationalize.kb/2026-12-07-037-seventh-review.md # finding 1, and "Small, by hand", every item
  - trash/037/ # boundary.py and boundary.out, case B
  - python/.claude/todo.md # its item "What a pump does when a function stated to be total raises"
  - docs/dev/claims.kb/decisions.kb/failure-policy.kb/ # the three policies weighed for the earlier design; frozen evidence, read only
  - python/tea/pump.py
  - python/tea/host.py
  - spec/README.md
---

# A pump that failed says so

**Parent:** [the plan](../rationalize.md) (thirty-eighth)

## Problem Statement

The seventh review found one fault worth a unit, and the owner had asked the
same question the same morning, of the one thing a peer's survey of the prior
art found with no support at any level: "What a pump does when a function
stated to be total raises", "probably highest priority?" (the owner,
2026-12-07, as `python/.claude/todo.md` records it).

Today: an exception from `update`, `view`, `subscriptions`, a subscription's
machine or a performer leaves a drain with `draining` still set. The first
error reaches whoever called `give`. Every later `give` appends and returns:
no error, nothing taken, for good.

**The rule to build** (the coordinator's, [!DRAFT] 2026-12-07, vetoable by
the owner; it is the earlier design's front-runner, fail-stop, less what a
host's owner can do for itself):

- A pump whose drain raised has failed. The error goes to whoever called
  `give`, as now. From then on the pump takes nothing, and says so: every
  later `give` raises, naming the first error as its cause.
- The pump does nothing else on failing. It does not stop the sources, clear
  the queue, or give the program the failure. Each of those is a policy of
  whatever owns the host, expressible with events and performers as they
  are; the owner, of such things: "Bringing higher-level concerns into a
  lower-level system that can already be addressed at a higher level is not
  an addition of capability; it's a conflation of responsibility."
- The state of a failed pump is that of the last call that returned. Say
  what a monitor has recorded at that point, and whether a trace of a failed
  run replays to the same failure; if the least true statement needs a
  record, say so under Open Questions and do not build one.

**Amended 2026-12-07 10:55, while you run.** The owner, on reading the rule
above:

> [!@bukzor] 2026-12-07: "in python, we model 'total functions' as functions
> that raise AssertionError when out of supported bounds. ideally our types
> mean that we don't need such assertions, but if the pump handles
> assertionerror appropriately, it can treat the rest as 'total'. only
> non-assertionerror exceptions should count against totality. Pretty
> sure..."

The coordinator's reading ([!DRAFT], vetoable): this changes what the spec
says, not what the pump does.

- A function "stated to be total" (`update`, `view`, `subscriptions`, a
  machine's `step`, and whatever else the spec so states) is total on the
  bounds it supports, and outside them it asserts. An `AssertionError` is
  therefore an outcome the model has: the function was handed what it does
  not support. The spec states the pump's rule for it, the rule above: the
  pump has failed, takes nothing more, and says so. This is what the
  formalization is told (a function with a domain; a run that leaves it
  ends, failed), so that everywhere else it may take the functions as total.
- Any other exception is a breach of the stated totality: a defect in the
  function, outside the model. The spec promises nothing of the program
  then, and says so in a sentence. The pump still must not go silent, so in
  the Python it does the same thing: fails, and says so. Do not catch one
  kind and let the other differ in behaviour unless your probe shows a
  reason; if it does, say what under Decisions.
- A performer is not stated to be total (it acts on the world). Say which
  side of this line its exceptions fall on, and why.
- Where the library itself asserts (`host.py`, a cause nobody performs; the
  performers' `isinstance` checks), say whether each is of this kind: a
  bound the types could not carry. If one is a bound the types could carry,
  name it in the Final report (the owner: "ideally our types mean that we
  don't need such assertions"); do not fix it here.

**Amended again, 11:05.** The owner confirmed the reading above ("the first
reading is right; you nailed it"), and then, of the last bullet:

> [!@bukzor] 2026-12-07: "to the contrary, an assertionerror that
> could/should be a typechecking error 'should' be counted as a poor-typing
> defect. as mentioned, ideally we have no need for asssertions, but given we
> don't have dependent types i don't know that's feasible."

So there are three kinds, not two, and the spec's statement must not bless
the third as a bound:

1. an assertion of a bound Python's types cannot carry: an outcome the model
   has;
2. an assertion of a bound the types could carry: a defect of typing, to be
   fixed by typing it, after which the assertion goes;
3. any other exception: a breach of totality.

In the Final report, list every `assert` and every raise under `python/`
outside the tests, each as kind 1 or kind 2, and for each of kind 2 say what
typing would carry it and what it would cost. Still do not fix them here: a
unit follows from your list. Word the spec so that it speaks of kind 1 only.

State it in the spec where the pump's rules are (a sixth statement, or a
sentence: yours to judge), in `drain`'s docstring, and in a test for each
kind of thing that can raise if they differ in any way, one if they do not.
Probe first in `trash/038/` whether "the drain under way" has any other way
to end early than an exception.

Then every item of the review's "Small, by hand" that is in your scope:

- `Read` is asked of sync performers, not dispatched like a cause: the
  spec's sentence, and whatever else says otherwise.
- `python/README.md`'s list of what is "inside `tea/`".
- The spec's "a test's host has the doubler".
- `Host.perform`'s `give` parameter, which only tests use.
- The canvas's untested rows (help, "resume" while running, an unbound key):
  a test for each, or a trace, whichever the spec's tables are better
  checked by.
- `Log`'s docstring.

Not yours: the plan's "For the owner" list and criterion 4 (the
coordinator's).

Commits that each pass the checks; the failure rule alone in the first. The
record last. In the Final report: the rule as you stated it, in one
sentence, and what the formalization would have to be told of it (in the
Lean a total function cannot raise).

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`.

## Steps

- [x] Read cold; checks at the start: 43 passed.
- [x] Probe, `trash/038/probe.py` (`.out` beside; from `python/`, `PYTHONPATH=.`).
- [x] Commit 1, the rule: `pump.py`, two tests, the spec (with 10:55's totality).
- [x] 2: `Read` asked, not performed; a test's host. 3: `Host.perform`'s `give`.
- [x] 4: the canvas's untested rows. 5: README's list; `Log`'s docstring.
- [x] 6: a mealy machine's step stated total. 7: the spec speaks of kind 1 only (11:05).
- [x] The record.

## Decisions

- No other way for a drain to end early: sync code returns or raises. A
  nested drain returns at once and does not end the outer one.
- `Failed`, the pump's own exception, so a host's owner tells "failed before"
  from the first error; `__cause__` is that error. Catches `BaseException`: a
  `KeyboardInterrupt` mid-drain leaves half a turn as surely.
- One test for the rule: every kind reaches the same clause. A second, as it
  differs: a reader raising at a give outside any drain fails nothing.
- The canvas's rows by a test, not a trace: a new trace binds the TypeScript
  and the Lean, their writers' cost. Each assertion seen red under a mutant.
- Deviation: 10:55 came before commit 1, so it is in commit 1, not after it.

## Open Questions

- A failed run's trace replays clean, not to the failure (probe): reproducing
  it needs a record of the raising call. Not built.
- A reader raising at an outside give leaves earlier readers' readings queued
  without their event (probe: `Time(now=0)`); an `Each` of a dense source is
  later given one extra. Gathering a give's readings before appending fixes it.
- The guard is not thread-safe: a give from another thread after the drain's
  last look at the queue waits for a later give.

## Final report

Checks: pyright 0, ruff, format, 46 passed. Wire and traces unchanged.

**The rule:** a drain that raises fails the pump: the error goes to whoever
had it drain, the pump does nothing else, and every later drain raises
`Failed` from it. **The formalization is told:** a function's domain is a
bound its types cannot carry (kind 1); the pump's step is partial, and a run
handed a message outside `update`'s domain, or a performer's failure, ends
failed and absorbs every later event; kind 3 is outside the model. The
functions stay total on their domains.

**Asserts and raises** outside tests (kind 1 unless said):
- `host.py:45,62`, performers' `isinstance`: kind 2, never fails (the host
  filters first). Carried by `Performer[Cause]` doing the `isinstance` as
  control flow behind a non-generic protocol; ~10 lines, the asserts go.
- `host.py:102`, a cause nobody performs: kind 2 only by redesign. Python's
  types cannot check a tuple of modules covers `Caused | Hold | Show`; one
  exhaustive `match` per host could, at the cost of modular, program-free
  hosts. I'd treat it as kind 1.
- `trace.py:72`, `update`'s result in `replay`: kind 2. Carried by typing
  the state as `State` and narrowing each message by a guard supplied with
  the machine; a guard per program.
- `trace.py:32,34`, `wire.py:81,84`, `wire.py:80` (`ValueError`), and the
  implicit unpacking, `KeyError` and `TypeError` of reading: a file's content.
- `wire.py:44` (`ValueError`): bare names unique across modules.
- `wire.py:65`, `encode` of a non-wire value: a bound could reach the top
  level, not a dataclass's fields.
- `pump.py:87,97`: the rule itself.
