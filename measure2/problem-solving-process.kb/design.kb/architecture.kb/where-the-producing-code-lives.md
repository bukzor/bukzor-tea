---
label: PRODUCING_CODE_HOME
standing: open
holder: agent
why:
  - ../requirements.kb/failures-kept.md
  - ../requirements.kb/rerunnable-check.md
  - ../requirements.kb/results-are-data.md
---

# Where does the code that produced a result live?

Held meanwhile: an `a=` directory holds only the named records. The lint
error stands, since records are never edited: `uv run ratchet lint` rejects
`measure.py` and `table.py` in
`questions/q=read-footprint-tells-sides-apart/a=no-majority-exceed-spread/`
with rule `record` ("not a record a a= directory holds"), and
`ratchet drive` stops with `stop: lint`.

Ground: the first pass's work run needed no helper, so the gap did not show.
The second question's work run did, and wrote its code beside the
`result.json` it produced. `.claude/agents/task-work.md` lists what a work
run ends in (`result.json`, `check`, `finding.yaml`) and `questions/CLAUDE.md`
says nothing else is written, so the run had no place to put it. The process
keeps a failed answer with its evidence so the attempt is not paid for
twice; a `result.json` whose producing code is gone can be checked for
consistency (`check`) but not re-derived.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: keep the code, in
> one named place in the `a=` directory that lint admits whatever it holds,
> and tell the work role so. The alternative, telling the role to leave no
> such file, loses the derivation.

Waiting for the owner: the ruling on that, and on what becomes of the two
files already there (moving them edits a record).

Closed by the owner's ruling, with lint and the role definition then
agreeing.
