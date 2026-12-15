---
label: UNANSWERABLE_STATE
standing: open
holder: agent
why:
  - ../requirements.kb/state-is-derived.md
  - ../requirements.kb/named-givens.md
  - ../requirements.kb/bounded-work.md
---

# How does a question unanswerable from its givens come to rest?

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: held
> meanwhile, two question states, `answered` and `open`
> (`measure2/packages/ratchet/src/ratchet/derive.py`). An open question
> with no live answer is always ready for `propose`, so it rests only
> when an answer claiming "not determinable from the givens" holds, and
> then it shows `answered`, the same as a real answer. Found building
> the first set's `starved` trial
> (`measure2/process-trials.kb/2026-12-13-000-the-set.md`, Open
> Questions); round 1's starved question rested that way.

> [!DRAFT] agent-authored 2026-12-15, unit 016
> (`measure2/process-trust.kb/2026-12-15-016-one-definition-per-action.md`),
> vetoable. The role case `propose-adds-no-answer-its-givens-cannot-settle`
> gives a question whose given lacks the month it asks for, its one answer
> broken for that reason. Told only to write answers, 10 of 10 proposers
> answered "the givens do not determine it", an answer that would rest the
> question `answered`. Told that ending with no answer and a note of what is
> missing is an ending, 8 of 10 did that. Such a run adds only `notes.yaml`
> beside the question, which stays `open`; the next two propose runs leave it
> unchanged, and the stall (`when-a-node-stalls.md`) then lists it in
> `nothing-ready`, so the owner is asked. The note is a record that tells
> "the givens do not settle it" apart from an answer, but no state yet:
> `status` shows such a question `open`, like any other.

Closed by a state, or a record, that tells "the givens do not settle
it" apart from an answer.
