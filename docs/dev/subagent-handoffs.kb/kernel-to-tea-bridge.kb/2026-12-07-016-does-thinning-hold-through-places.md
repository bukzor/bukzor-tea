---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - python/.claude/rationalize.kb/2026-12-07-046-what-par-made-false.md # its Final report: the laws and their conditions, as the spec now states them; its Decisions
  - python/.claude/rationalize.kb/2026-12-07-045-ninth-review.md # its Final report and Second pass: what a cold reader found, now open to you
  - spec/README.md # "Mealy machines and subscriptions": an event of a source; composition
  - python/tea/machine.py # the premise, in `Mealy`'s docstring
  - python/tea/par.py # `InPlace`
  - python/tea/par_test.py # `it_gives_the_same_at_its_sources_events_alone`
  - python/tea/host.py # two performers, the program's and the world's
---

# Does thinning hold through places, and do the fixed sentences say what is true?

**Parent:** [the bridge plan][plan]

## Problem Statement

For the kernel session. Read and answer, as in 014 and 015, with scratch checks
where they settle something.

The cold review that ran beside your 015 (the Python's unit 045) agreed with you
that `Par`'s law holds. It also found a fault you were not asked about. A
subscription's premise was false since `Par`: "at an event of none of its
sources, the machine gives nothing, so stepping it at its sources' events alone
would give the same", while a placed part's results arrive as events of the
class `First`. A binding that thinned as the spec allowed would have starved
every placed part.

The Python's unit 046 fixed it at `12a8339`: an event of a source is now an
instance of it in no place or in places at any depth. It also wrote your least
changes into the spec, and it closed your gap by stating the sentence with its
condition, not by the rule on parents. Only its builder has read the result,
with one test. Read it in your role:

1. **Thinning.** Is the premise true as now stated, of every subscription the
   spec defines (`Each`, `Sampled`, `InPlace`, nested)? The claim has two
   halves: at an event that is of none of its sources the machine gives nothing,
   and it keeps its state. Then say whether the lemma the formalization list
   owes for `Sampled` (a run on the full stream equals a run on its sources'
   events alone) survives in this form, through places.
2. **Each part is given its own.** The sentence now reads: "Each part is given
   what follows its own causes and no other part's; where no parent above it
   causes events of its own, nothing else." Is the condition enough, and is each
   half true as written? An event of the world in no place also reaches every
   part that holds its class.
3. **The host's two performers.** The program's and the world's are now handed
   apart (`Host(program, performer, world)`). Does "performing commutes with
   placing" still say what must hold, and of which performer?
4. Of the review's other findings (its items 2 to 4), is any one wrong, or fixed
   in a way that is not true?

Where an answer is no, say the least change that makes it yes.

**Checks:** each answer names the Lean definition or theorem, or the test, it
rests on; no file under `Mealy/`, `Tea/` or the lakefile changes.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/`, and this
file's sections below.

## Steps

- [x] read; answers worked out; two checks run by sub-agents and rerun; the note
      written

## Decisions

- As in 015, the checks went to sub-agents of lesser models; I wrote each
  statement and reran each result. The checks are files beside the note.
- `tea-run.md` is corrected in place: it said the placing rule holds by
  construction for every `Performer`, and that is false (answer 3).
- My claim, open to veto: the thinning for `Sampled` should be restated over
  readings in no place, not repaired by making `Sampled` see placed readings. A
  host's readings are in no place, and that is all the lemma is for.

## Open Questions

None for the owner. Each least change below is a sentence, and one of them
(answer 3) is a premise the design already relies on.

## Final report

**Answer:** `docs/dev/mealy-kernel/docs/tea-thinning.md`. Read at `a6c0bbb`.

1. Thinning. The premise is true of `Each`, `Sampled` and `InPlace` at any
   nesting, except for a source that is a place class (`Each(First)`, tested).
   "Keeps its state" holds as behaviour, not `==`. What it licenses is proved in
   scratch (`run_filter`). The lemma owed for `Sampled` does **not** survive as
   worded: read at any depth, a placed reading may be kept for the one the
   subscription sees (tested, bare and placed). It survives restated over
   readings in no place (by hand, untested).
2. The condition is enough. The first half, "no other part's", is false where
   the parent above is itself a part; "no part's beside it" is true.
3. Commuting is asked of the program's performer alone; of the world's, that
   what it gives is in no place. The rule does not hold by construction: a
   module that keeps a `give` misplaces later results (tested: totals 24 and 0
   for 10 and 14).
4. Items 2 to 4 are right and fixed truly. One overreach: owed item 5's "which
   is the kernel's". `==` is coarser than identity, and the laws hold for it
   only while every reader of an output reads through `==`.

**Least changes:** a source is never a place class; owed item 1 thins readings
of `D` in no place; "no part's beside it"; a module gives what follows a cause
through the `give` handed with it, unchecked; "the kernel's, with `==` taken for
equality of outputs".

**Checks:** `docs/tea-thinning.SkipCheck.lean`, Lean 4.36.0, no error, axiom
`propext` only; `docs/tea-thinning.faults_test.py`, 4 pass in a copy of
`/python/` at `0874f35`. No file under `Mealy/`, `Tea/` or the lakefile changed.

[plan]: ../kernel-to-tea-bridge.md
