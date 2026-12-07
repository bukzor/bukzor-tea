---
managed-by: Skill(llm-subtask)
status: not-started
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

- [ ] Confirm on the latest pyright, in a scratch directory outside any
      project's configuration, and on the pyright playground if it helps.
      Reduce further if it reduces.
- [ ] Search the upstream tracker (`microsoft/pyright`) for an existing
      report, open or closed, and for a maintainer's statement that this is
      intended.
- [ ] Draft the report as the skill directs. It names no person, project or
      repository of the owner's: the case above stands alone.
- [ ] Send it by the skill's rule for sending, and record the issue's
      address here.
- [ ] Tell `python-rationalize` by a pointer to this file. Its test
      `it_fails_naming_a_cause_no_module_performs` (`python/tea/host_test.py`)
      fails the checks when pyright closes the gap, which is the signal to
      delete the run-time assertion in `python/tea/host.py`.

## Success Criteria

- [ ] The gap is reported upstream, or shown to be known or intended, with
      the address recorded here.
