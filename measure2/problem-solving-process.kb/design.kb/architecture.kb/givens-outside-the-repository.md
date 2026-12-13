---
label: GIVENS_OUTSIDE_THE_REPOSITORY
standing: open
holder: agent
why:
  - ../requirements.kb/named-givens.md
  - ../requirements.kb/rerunnable-check.md
---

# How is evidence that no commit pins given?

Held meanwhile: the question's text names where the evidence is, and
its result form requires every value drawn from it in `result.json`.

A given is a file at a commit, an accepted answer, or a ruling. The
second question (`measure2/questions/q=read-footprint-tells-sides-apart`)
rests on 80 transcripts under `~/.claude/projects/`, which are none of
those, so its check can be rerun only while they stay on disk.

Closed by a kind of given that pins such evidence (a digest, or a copy
committed by a first sub-question), or by a ruling that the meanwhile
form is enough.
