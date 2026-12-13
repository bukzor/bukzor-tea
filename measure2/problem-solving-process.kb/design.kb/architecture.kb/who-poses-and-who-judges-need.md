---
label: WHO_POSES
standing: open
holder: agent
why:
  - ../requirements.kb/surrogate-judges-need.md
  - ../requirements.kb/self-contained-question.md
  - what-starts-the-work.md
  - party-kinds.md
---

# Who poses a root question, and who writes its need record?

Held meanwhile: the session the owner is talking to poses the question
and writes `need.yaml` as `by: surrogate`, quoting the owner's words
with their address. A need record goes to the owner only when no ruling
of theirs covers the question.

In the first pass a handoff unit posed the first question and the
driving session judged it needed. The driving session did both for the
second, with no bounded view and nobody checking: the one judgment in a
pass that no task and no acceptor looks at.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: a
> sub-question gets no need record: no role and no driver writes one
> (`measure2/questions/CLAUDE.md`; `drive.py`). So the first
> decomposition into more than three sub-questions fires the tripwire
> "the owner answers every question" (P5 in
> `measure2/process-trials.kb/what-the-failures-share.md`), and who
> judges a sub-question needed is as open as for a root question.

Closed by a sitting defined for it, or by the second pass showing the
posed question was not the weak point.
