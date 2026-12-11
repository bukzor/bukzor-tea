---
managed-by: Skill(llm-subtask)
status: open
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.kb/2026-12-11-015-what-no-price-ranks.md
  - measure/.claude/moves.kb/2026-12-11-017-name-measures.md
  - measure/simpler.md
  - measure/test/examples/threshold-judging/VERDICTS.md
  - measure/formalization.rebuild.md
---

# `naming-session`: the naming discussion as an interactive session for the owner

**Parent:** <https:../moves.md>

## Problem Statement

The owner, 2026-12-11: "please convert the naming discussion to an
interactive session for me."

The naming discussion is units 015 and 017 (their Final reports), the
claims filed from them in `measure/simpler.md` under NAME_TELLS
(MUTE_NOT_WORDS, TELLING_UNCOUNTED, NAME_NEED, NAME_FLOOR, TIES_BAND,
TIE_EXACT, LONG_UNJUDGED; LAYOUT_OUTSIDE, RESPELL_HIDES, SPELLING_OR_MEANING,
RESPELL_OR_REPRESENT), and `simple-f11n`'s answer to 017 (the Route of
`formalization.rebuild.md`: a short name taken as a fact traced; what would
admit it is unjudged pairs of short names, counted before their verdicts).

Build a session the owner runs in a terminal, stdlib Python only:
`python3 measure/naming-session/session.py`. It walks them through the
discussion a step at a time, each step a screenful at most, in plain
English, with the code that shows it; a coinage is defined at first use.
Steps are of three kinds:

- **Explain**: one finding, and how sure we are of it. Enter to go on.
- **Ask**: one question only the owner can answer (the open `?` claims,
  first TIE_EXACT and what "told" means in NAME_TELLS), with the options,
  what each would mean for the measure, and the agent's recommendation
  marked as such. Free text accepted.
- **Judge**: a small pair of names or snippets, differing only in naming,
  sides in a random order drawn at run time with `secrets`, never shown or
  echoed; answered A, B or equal, and whether it was plain. Choose these
  where 015 and 017 say a verdict would decide something: a short name
  alone in its scope against a long one, short names among many, padded
  names (LONG_UNJUDGED), a name that meets its bits and tells nothing.
  A handful; the whole session about twenty minutes.

Answers append to `measure/naming-session/answers.md` as they are given,
each with its step and a timestamp; the draws go to a separate
`answers.key.md`, which the session never prints. The session resumes
after the last answered step if rerun, and `--from N` restarts at a step.
A test feeds it scripted input and checks the answers and key files.

Scope: `measure/naming-session/` and this file. Edit no ledger: report
what the answers, once given, would close.
