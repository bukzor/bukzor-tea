---
label: PRODUCING_CODE_HOME
standing: agent
why:
  - ../requirements.kb/failures-kept.md
  - ../requirements.kb/rerunnable-check.md
  - ../requirements.kb/results-are-data.md
---

# Where does the code that produced a result live?

Beside the answer's `check` and `result.json`, in its `a=` directory. An
`a=` directory holds, beside its named records, the files its `check`
runs and the code that produced its `result.json`. Lint admits any
regular file there; the named records are validated as ever, and what
may be a directory there is unchanged. `.claude/agents/task-work.md`
tells the work role to keep such code beside the check.

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable: the check names
> the code, and CHECK requires the check to rerun, so the code the check
> names must be where the check runs. Code that produced `result.json`
> is kept for the same reason the failed answer is: a `result.json`
> whose producing code is gone can be checked for consistency but not
> re-derived (FAILURES_KEPT).

Declined: a named sub-directory for such code. Moving the two files
already beside `result.json` in
`questions/q=read-footprint-tells-sides-apart/a=no-majority-exceed-spread/`
edits a record and its `check`, for a tidiness no answer has yet needed.
One or two files beside the check is the case that has shown; a
directory waits for an answer that needs it.

Declined: telling the role to leave no such file. It loses the
derivation.
