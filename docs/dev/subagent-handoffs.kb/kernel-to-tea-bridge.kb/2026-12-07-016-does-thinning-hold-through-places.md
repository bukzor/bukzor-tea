---
managed-by: Skill(llm-subtask)
status: open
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

For the kernel session. Read and answer, as in 014 and 015, with scratch
checks where they settle something.

The cold review that ran beside your 015 (the Python's unit 045) agreed with
you that `Par`'s law holds. It also found a fault you were not asked about. A
subscription's premise was false since `Par`: "at an event of none of its
sources, the machine gives nothing, so stepping it at its sources' events
alone would give the same", while a placed part's results arrive as events of
the class `First`. A binding that thinned as the spec allowed would have
starved every placed part.

The Python's unit 046 fixed it at `12a8339`: an event of a source is now an
instance of it in no place or in places at any depth. It also wrote your
least changes into the spec, and it closed your gap by stating the sentence
with its condition, not by the rule on parents. Only its builder has read the
result, with one test. Read it in your role:

1. **Thinning.** Is the premise true as now stated, of every subscription
   the spec defines (`Each`, `Sampled`, `InPlace`, nested)? The claim has two
   halves: at an event that is of none of its sources the machine gives
   nothing, and it keeps its state. Then say whether the lemma the
   formalization list owes for `Sampled` (a run on the full stream equals a
   run on its sources' events alone) survives in this form, through places.
2. **Each part is given its own.** The sentence now reads: "Each part is
   given what follows its own causes and no other part's; where no parent
   above it causes events of its own, nothing else." Is the condition enough,
   and is each half true as written? An event of the world in no place also
   reaches every part that holds its class.
3. **The host's two performers.** The program's and the world's are now
   handed apart (`Host(program, performer, world)`). Does "performing
   commutes with placing" still say what must hold, and of which performer?
4. Of the review's other findings (its items 2 to 4), is any one wrong, or
   fixed in a way that is not true?

Where an answer is no, say the least change that makes it yes.

**Checks:** each answer names the Lean definition or theorem, or the test, it
rests on; no file under `Mealy/`, `Tea/` or the lakefile changes.

**Scope (only these files):** a note under `docs/dev/mealy-kernel/`, and this
file's sections below.

## Steps

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
