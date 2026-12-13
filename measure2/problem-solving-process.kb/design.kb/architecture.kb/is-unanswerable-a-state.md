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

Closed by a state, or a record, that tells "the givens do not settle
it" apart from an answer.
