---
managed-by: Skill(llm-subtask)
status: open
---

Work here is briefed by the coordinator (`docs/dev/subagent-handoffs.kb/`). This
list says what is owed; the detail is at each site it points to.

- [~] The design, reshaped in the Python by the owner with the session
      `python-rationalize`: `python/.claude/todo.md`. It is settled there first
      (the ledger's PYTHON_REFERENCE).
- [~] A scorer for what a reader must resolve, per part: good enough to use
      since 2026-12-07, in `/measure/` (its `README.md` says how to run it),
      by the session `design-scorer`. Its next increments, and two questions
      for the owner, are on its entry.
      <https:todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md>
- [ ] How to layer Python: a sprint the owner runs with the session
      `python-layering`, in `/layering/`, then brought back to `/python/` as
      one unit. <https:todo.kb/2026-12-07-001-How-to-layer-Python.md>
- [ ] The formalization follows the Python, once that session hands over:
      `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`.
      The coordinator turns it into units.
    - [ ] The ledger: each `// re-evaluate` note resolved, and the owner's
          rulings in the Python plan filed.
    - [ ] The Lean, by the kernel session. `lake test` is reported failing
          since the traces changed.
    - [ ] The TypeScript binding and its page. `pnpm test` fails four cases
          since the traces changed.
- [ ] Build counter-plus-HTTP, with the size comparison against Elm's
      (TEA_ALT_PROOF). The owner asked for it beside the canvas. It is built
      with the composition operation, as that plan's acceptance test:
      `python/.claude/todo.kb/2026-12-07-000-Composition-is-an-operation.md`.
- [ ] The owner's verdict on the canvas, as the Python and the spec now have
      it: `docs/dev/unruled.kb/01-read-the-spec.md`.

## Later

We haven't (yet) decided where to place these in the task queue.
Please read and consider slotting them.

- [ ] What stands between the built slice and a generalized MVC: the open
      claims the ledger's GAPS_LATER lists.
- [ ] A candidate second report to pyright, unconfirmed: it infers a frozen
      dataclass's type parameters invariant from Python 3.13 on, counting
      `__replace__`, which costs the Python two `# noqa: UP046`. Named in
      `python/.claude/todo.kb/2026-12-07-001-Report-the-pyright-inference-gap-upstream.md`
      (Progress), whose first report is filed. Confirm it first; filing
      upstream needs the owner's word.
- [ ] What the remaining domains need built, thirty items sorted by how far
      each reaches into the core:
      <https:ideas.kb/2026-12-04-000-what-the-remaining-domains-need-built.md>
