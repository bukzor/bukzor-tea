---
managed-by: Skill(llm-subtask)
status: open
---

- [~] <https:rationalize.md>: the Python made minimal and rational, by
      sub-agents
- [ ] <https:todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md>:
      for later, once the Python settles
- [ ] What a pump does when a function stated to be total raises. The one
      thing found with no support at any level: only the pump can catch it,
      and neither the spec nor `tea/pump.py` says. In the Python and the spec
      first: in the Lean a total function cannot raise, so the formalization
      has nothing to state until the spec does. Earlier evidence, frozen:
      `../../docs/dev/claims.kb/decisions.kb/failure-policy.kb/`. (The owner,
      2026-12-07: "probably highest priority?")
- [ ] <https:todo.kb/2026-12-07-000-Composition-is-an-operation.md>: the
      two-asker probe first
- [ ] A host is checked to have a performer for each class of cause its
      program causes, by the type checker; today a failed `assert` at run time
      (`Host.perform`). (The owner, 2026-12-07: honor the prior art's
      principles "especially where it move runtime indeterminism to
      type-checks".)
- [ ] <https:todo.kb/2026-12-07-001-Report-the-pyright-inference-gap-upstream.md>:
      a session of its own (the owner, 2026-12-07)

## Later

We haven't (yet) decided where to place these in the task queue.
Please read and consider slotting them.

- [ ] A fast path for a cause whose result is awaited inline, within the
      turn (the owner, 2026-12-06: "I do want to *eventually* support" it; it
      "seems to be causing problems to try to put it in now"). What went
      wrong the first time, as `Read`:
      `rationalize.kb/2026-12-06-030-two-endpoints-probed.md`, "`Read` before
      024".
- [ ] Dense sources read lazily, "called upon need" (the owner, 2026-12-06;
      "if it's going to cause complication and churn, save it for later").
      Unit 034's Final report says what each grade of it would take; the
      full form looks like the item above.

- [ ] Options not built, each expressible with events and performers as they
      are, so none needs support from the pump (the owner, 2026-12-07: "as
      'future improvement' options for formalization (and implementation)").
      Why each is expressible:
      `postbox/from/python-formalized-for-tea/001-principles-of-the-prior-art.md`.
    - [ ] Failure as a message: a performer gives an event of what failed.
    - [ ] Supervision and restart: a policy of whatever owns the host.
    - [ ] Many programs at once: a performer that gives to another pump.
    - [ ] Deferring a message in place of dropping it: the program keeps it.
