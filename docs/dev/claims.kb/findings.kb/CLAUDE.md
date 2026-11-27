# Findings

One file per empirical result a decision or an amendment cites. What a
finding is: `../findings.md`.

- Belongs: a result with a command that reproduces it today, from a
  spike or from a pinned source read for prior art.
- Does not belong: a recommendation (`../decisions.kb/`), a spec edit
  (`../spec-amendments.kb/`), an argument with no run behind it (it goes
  in the body of the candidate it supports, as an argument), or a result
  nothing cites.

Frontmatter: `label`, `standing: bare`, `verify:` (the exact command,
starting from the repository root). No `why:`: a finding rests on its
command.

Body: the result in one or two sentences first, then the detail a
decision needs, then a reference-style link to the README section. Name
the file for what was measured, not for the outcome, so the name stays
true if a re-run changes the answer.
