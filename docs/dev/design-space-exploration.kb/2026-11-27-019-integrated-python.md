---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ./CLAUDE.md
  - ../SPEC.md
  - ../claims.md
  - ../claims.kb/decisions.md
  - ../claims.kb/decisions.kb/reply-routing.md
  - ../claims.kb/decisions.kb/reply-routing.kb/constructor-tag.md
  - ../claims.kb/decisions.kb/subscription-identity.md
  - ../claims.kb/decisions.kb/child-routing-declaration.md
  - ../claims.kb/decisions.kb/failure-policy.md
  - ../claims.kb/decisions.kb/dispatch-synchrony.md
  - ../claims.kb/decisions.kb/resource-home.md
  - ../claims.kb/decisions.kb/draw-placement.md
  - ../claims.kb/decisions.kb/line-budget.md
---

# `integrated-python`: do the front-runners compose into one Python core?

**Parent:** <https:../design-space-exploration.md> (wave 5)

## Problem Statement

The claim ledger now holds nineteen open decisions. Most have a front-runner,
an agent's recommendation the user has not ruled on. Each front-runner was
tested alone, in a spike that invented whatever core it needed, so nobody
knows whether they fit together. Three combinations in particular have never
been built: declared children over constructor-tag routing (the port was
written over string tags); fail-stop in TypeScript (built only in Python, and
it needs some way to resurface an error outside an adapter's stack); and a
subscription-owned resource under a core with typed routing. The user is
about to rule, and "these compose" or "these two fight" is evidence they
should have first. A sibling unit is doing the same in the other language.

Build one Python core that takes every front-runner at once: constructor-tag
routing; subscription identity by request and route; the reply type on the
leaf; fail-stop with a recorded error; a synchronous drain; cancel functions;
late replies dropped. Put the declared-children combinator beside it as a
separate module that uses only the core's public surface. Then write, against
that core: acceptance program 1 (a counter nested two levels deep, the
innermost issuing a command with a reply), once with hand-written routes and
once with declared children; and a cut-down program 2 in which a
subscription owns a fake device and each frame message emits one draw command.
Check with pyright strict, ruff and pytest. The instance is owned by one
thread and the handle is a context manager, as the Python loop spike found;
in Python the constructor tag is the message class.

This is a test of the recommendations, not an implementation of them. Where
two of them conflict, or one turns out worse in company than it looked alone,
that is the finding: say which decision it bears on and stop bending the code
to hide it. Read the candidate files of any decision you touch, including the
ones you are not taking, so you can tell when a rejected candidate would have
fit better.

Questions to settle and report:

- Does every front-runner survive? For each that needed changing to fit,
  what changed and why.
- Declared children over constructor tags: does the combinator still derive
  the parent's message type and write every route, and are its errors still
  one line? What does a keyed child list look like?
- Fail-stop: after a throw from `update`, from a handler, and from inside a
  reply made in an adapter's own `try`, where does the error surface and
  what state is the instance in?
- The owned resource: is it destroyed on stop and on fail-stop, and does the
  draw command's link to the device type-check, or is it only a name?
- Size: lines of the core alone and of the combinator alone, counted both
  ways the line-budget decision describes.
- Which open decisions with no front-runner (node brand, reserved node
  names, stale child replies) did the build force an answer to, and what
  answer?

**Scope (only these files):** `spikes/integrated-python/`, this file.

## Steps

- [x] Read the brief, required reading, and the candidates of every decision touched
- [x] Core `tea.py`: routing types, `into`/`at`, handler sets, typed loop
- [x] `declared.py` over the public surface only
- [x] Program 1 by hand and declared, keyed list; program 2 with a fake device
- [x] Tests (fail-stop, identity, late replies, device lifetime) and `type_checks.py`
- [x] pyright strict, ruff, pytest clean; line counts; README; commit

## Decisions

- Keyed constructor tag is `at(Row, id)`, a frozen dataclass that builds
  `Row(id, payload)`: the Python form of a template with an id, and still data.
- Declarations are per child (`child(Counter, counter)`), not a name-keyed
  dict: Python has no mapped types, and a per-child object types
  `model.get(COUNTER)`. `Kept` keys children by constructor class, so the
  model holds no declaration object.
- The combinator normalizes its batches (`_all`) rather than the core's
  `batch`, keeping the core unchanged; the mismatch is reported.
- No-instance for stale child replies, start-in-constructor for the handle,
  optional brand: the cheapest answer, each reported as forced.

## Open Questions

- Should the core's `batch` drop `NONE` and unwrap a lone node, so that
  hand-written and declared parents compare equal without help?
- Should Python's `Program` take `Msg` explicitly, given that pyright solves
  it only from routed positions?

## Final report

pyright strict 0 errors, ruff check and format clean, pytest 24 passed;
`mutate.py` watches 7 guards go red. All front-runners compose; none
conflicts. Against expectation: the core is 313 formatted / 239 non-blank
lines; an unrouted message type is inferred `Never` (core and combinator);
the `value` envelope rule does not apply in Python; the node-brand hole
exists in Python through the public `Batch`. Device destroyed on stop,
fail-stop and late arrival; its link to draws is only a name. No deviation
from the brief's scope. Findings: `spikes/integrated-python/README.md`;
expected errors: `type_checks.py`; tests: `*_test.py`.
