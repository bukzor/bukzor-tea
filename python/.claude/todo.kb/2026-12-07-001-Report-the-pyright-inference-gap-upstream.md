---
managed-by: Skill(llm-subtask)
status: done
---

# Report the pyright inference gap upstream

**Priority:** when a session takes it; nothing waits on it
**Complexity:** small: confirm, search for a duplicate, draft, send
**Context:** the owner, 2026-12-07, asked whether to report it: "yes. make a
separate tmux-window+claude-session for that." Filed by the session
`python-rationalize`, for that session. Load `Skill(upstream-reporting)`
before anything else.

## Problem Statement

Pyright accepts a call whose arguments admit no solution for the function's
type variable, and refuses the same value against the same type when it is
returned. Found by this repository's eighth review (unit 041): its claims
below are that review's, to be confirmed before anything is sent.

## Current Situation

The clean case, 30 lines, no other error (a copy of the repository's
untracked `trash/041/gap.py`):

```python
from typing import Protocol


class A: ...


class H: ...


class S: ...


class Out[T](Protocol):  # covariant
    def get(self) -> T: ...


class In[T](Protocol):  # contravariant
    def put(self, t: T, /) -> None: ...


def host[C](program: Out[C], performer: In[C | H | S]) -> None: ...


def probe(program: Out[A], performer: In[A | H]) -> In[A | H | S]:
    host(program, performer)  # expected an error: no C fits; pyright accepts it
    return performer  # pyright refuses it, rightly
```

No `C` makes `Out[A] <: Out[C]` and `In[A | H] <: In[C | H | S]`: the second
needs `S <: A | H`. The review reports: pyright 1.1.414 and basedpyright
1.40.2 accept the call and refuse the return; mypy 2.4.1 refuses both; it
happens only when a fixed member of the union is missing and another member
is shared (`trash/041/gap-variants.py`), and a missing member of `C` itself
is always refused.

## Implementation Steps

- [x] Confirm on the latest pyright, in a scratch directory outside any
      project's configuration, and on the pyright playground if it helps.
      Reduce further if it reduces.
- [x] Search the upstream tracker (`microsoft/pyright`) for an existing
      report, open or closed, and for a maintainer's statement that this is
      intended.
- [x] Draft the report as the skill directs. It names no person, project or
      repository of the owner's: the case above stands alone.
- [x] Send it by the skill's rule for sending, and record the issue's
      address here: https://github.com/microsoft/pyright/issues/12118
- [x] ~~Tell `python-rationalize` by a pointer to this file. Its test
      `it_fails_naming_a_cause_no_module_performs` (`python/tea/host_test.py`)
      fails the checks when pyright closes the gap, which is the signal to
      delete the run-time assertion in `python/tea/host.py`.~~ Moot (from
      `python-rationalize`, verified): commit 4cabfcc makes the host take a
      protocol and deletes both; nothing in `python/` waits on the report.

## Success Criteria

- [x] The gap is reported upstream, or shown to be known or intended, with
      the address recorded here.

## Progress (2026-12-07, session `pyright-gap-report`)

- Confirmed on pyright 1.1.414 (latest) and basedpyright 1.40.2, default and
  strict config, in a scratch directory. Reduced to one parameter:
  `def f[C](x: In[C | S])` with contravariant `In`, called with `In[A | B]`,
  is accepted (C solved as `A | B`). The same shape is refused through
  `Callable[[C | S], None]`, with `In[A]`, and as a plain assignment.
  mypy 2.4.1 refuses all four. Repro: `/trash/pyright-gap-report/repro.py`.
- No duplicate in microsoft/pyright, open or closed. Nearest, all distinct:
  #11846 and #10703 (contravariant/union false *positives*), #11374 (Protocol
  bound with Self), #3844 and #5768 (closed, fixed).
- Sending is the owner's: pyright's AI_POLICY.md accepts no agent-filed
  issues. Its AI-assisted form needs the reporter's own words ("Your
  description and goal", and an explanation after the AI disclosure) and
  their review checkbox. Draft: `/trash/pyright-gap-report/issue.md`;
  prefilled form link: `/trash/pyright-gap-report/url.txt` (5 KB, checked
  under GitHub's length limit). The owner has no push permission on
  microsoft/pyright, so `gh issue create` would drop the `ai-assisted` label:
  the form link is the route.
- From `python-rationalize`, unconfirmed by it or here: pyright may infer a
  frozen dataclass's type parameters invariant from Python 3.13 on, counting
  `__replace__` (covariant at `--pythonversion 3.12`). A candidate second
  report; see `python/.claude/rationalize.kb/2026-12-07-044-par.md` line 116.
- Filed by the owner 2026-12-07 through the AI-assisted form:
  https://github.com/microsoft/pyright/issues/12118 (label `ai-assisted`,
  read back intact). Enrolled in `upstream-replies`.
- The candidate second report is closed, 2026-12-08: it reproduces, and pyright
  had closed it as intended (microsoft/pyright#10464, #11011; the coordinator's
  finding). `python/tea/machine.py`, at `Value`, cites it.
