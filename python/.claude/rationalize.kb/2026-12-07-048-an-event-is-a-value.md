---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # the owner's rulings, 2026-12-07: the three kinds of failure; the two sentences
  - python/.claude/rationalize.kb/2026-12-07-047-tenth-review.md # its Final report, all of it
  - trash/047/ # the review's probes, each with its output
  - docs/dev/mealy-kernel/docs/tea-thinning.md # the kernel session's reading of unit 046; read only
  - docs/dev/mealy-kernel/docs/tea-thinning.faults_test.py # its tests of three false sentences, kept to be lifted; read only
  - python/tea/ # run.py, machine.py, host.py, par.py, sampling.py, pump.py
  - spec/README.md
  - python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md # read only: its item on `Sampled`'s thinning, which mend 2 corrects; say the corrected sentence in your report
---

# An event is a value; a give is whole; and five sentences

**Parent:** [the plan](../rationalize.md) (forty-eighth)

## Problem Statement

The tenth review (047), cold, and the kernel session's reading of unit 046
(`tea-thinning.md`) were kept apart. Thinning holds through places and is
proved. Between them: three findings, five sentences, three more by hand.

**From the review, by its numbers.**

1. A well-typed event the spec admits crashes the run: a frozen dataclass
   with a list in it is unhashable, and `run.py` keys messages and
   subscriptions in dicts. Two honest mends: require what the run needs
   (an event is a value: immutable all through, compared by `==`, hashable),
   or need less (give "each once" by equality alone). The coordinator leans
   to the first, vetoable by you with a reason: an event that holds a list
   can be changed after it is given, so it was never a value, and a trace
   of it is not a record. If the first: state it where an event is defined
   (spec and `machine.py`); by the owner's three kinds this is a bound the
   types cannot carry, so it fails as an `AssertionError` that names the
   event, at the earliest point that is cheap, not as a `TypeError` from
   inside a turn; and say how deep the check goes and what it costs per
   event. If the second reads better and costs nothing a reader pays for,
   take it and say why. Either way the spec's sentence and the code agree,
   and a test pins the review's case.
2. `Host.give` of several events is not whole: a read that raises at the
   second leaves the first queued. Make the spec's sentence true in the
   simplest way: read for every event before appending any, or give one
   event at a time if nothing needs several. A test.
3. The program's performer must carry an `ask` the host never calls. Type
   that parameter by what the host uses of it.

**From the kernel's note, its five mends**, each a sentence in the spec or
a docstring; lift its three tests into the suite in this project's style,
each beside the sentence it pins:

1. A source is never a place class.
2. `Sampled` thins readings in no place.
3. "No other part's" becomes "no part's beside it".
4. Commuting with placing is not by construction: it is asked of the
   program's performer, and of the world's that what it gives is in no
   place. If either can be checked cheaply where it is asked (the world's
   `give` refusing a placed event, say), probe it and say what it costs;
   build it if it reads as well.
5. "Which is the kernel's" becomes "the kernel's, with `==` taken for
   equality of outputs".

**By hand, from the review:** its three false sentences ("Every test ...
runs on it"; "only they are machines", twice; what a pump holds).

**What a host's author did not expect** (the review's list): `Hold` names
every class held, `Started` and a performer's results among them, so a
source picks out its own; the constructor runs the program's first drain;
a module of a cause and of `Hold` splits across the two performers. For
each: a sentence where the author meets it, or a change if one is plainly
better and small. Say which you chose for each and why.

The traces under `spec/` should not change; if one does, stop and say why.
Score `python/tea` before and after (`measure/README.md`; the scorer now
leaves tests out).

Commits that each pass the checks: the review's 1, 2 and 3 each alone, then
the sentences with their tests. The record last. Do not push. In the Final
report: every sentence about a law that you changed, old beside new.

**Scope (only these files):** `python/**` except `.claude/` (this file
excepted); `spec/**`; `trash/048/**` (untracked).

## Steps

- [x] Read; checks pass (61); scored before (`trash/048/score-before.out`).
- [x] Review 1: an event is a value, asserted as the pump appends it.
- [x] Review 2: a give is whole.
- [x] Review 3: the program's performer typed by `perform` alone.
- [x] The kernel's five sentences and tests; three by hand; the host's three.
- [x] Scored after (`trash/048/compare.out`); this record.

## Decisions

- Review 1, the first mend: a list in an event can change after it is given,
  so it was never a value. `is_value` hashes (a walk of the event, once per
  event); `Pump.append` asserts it, so it fails outside any turn, naming the
  event. It refuses lists, dicts, sets, unfrozen dataclasses at any depth;
  it passes an object that hashes by identity.
- Review 2: `append(*events)` takes all or none, so a refused value is whole
  too. One event per give was not taken: it would drain between a moment's
  events and reorder every trace.
- Of the world, only its readings are asked to be in no place, and asserted
  (`Host.read`): that is all a lazy reader needs. Its other events may be
  placed, as an arena addresses a part by `host.give(First(...))`.
- The three a host's author meets: each a sentence (`Hold`, `Host`, spec),
  none a change. A `Hold` per source would make the host know sources; a
  `start()` beside the constructor is a second step the owner refused.
- A place class as a source: a sentence; asserting it needs `par` in `machine`.

## Open Questions

- Thinning's property test draws host streams, where a placed reading is never
  the latest; with placed events (`trash/048/`) it took 10 s and did not tell
  the wordings apart. The two lifted cases pin it.

## Final report

Checks: basedpyright 0, ruff clean, 68 tests pass. Traces and wire unchanged.
Score 310 to 318: `Host.read` +4 and `Pump.append` +1 (the two assertions),
`is_value` +2, the world's protocol +2, `give` -1.

Sentences about a law, old / new (`spec/README.md`):

- Source: "a class of events that a host can give" / that, and never a place
  class: no event is of one, and `Each(First)` gives at events of no source.
- Thinning: "keep every event not of `D`, and of the readings of `D` at least
  the latest before each event of `X`" / "keep every event that is not a
  reading of `D` in no place, and of the readings of `D` in no place at least
  the latest before each event of `X`", of `Sampled` alone or in places.
- Each part: "no other part's" / "no part's beside it"; owed 5, "another
  part's causes" / "the causes of a part beside it".
- Placing: "each performer module's rule ... by construction" / asked of the
  program's performer, kept by a `Performer` of modules that give through
  the `give` handed with their cause, unchecked; the world's readings in no
  place, asserted.
- `≈`: "which is the kernel's" / "the kernel's with `==` taken for equality
  of outputs"; a parent must not tell apart what `==` holds equal.
- Events: "a frozen dataclass instance" / "a value, of a frozen dataclass".

Owed to the formalization list, its item on `Sampled`'s thinning: "keep
every event that is not a reading of `D` in no place; of the readings of `D`
in no place, at least the latest before each event of `X`, `X` at any depth".
