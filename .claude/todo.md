---
managed-by: Skill(llm-subtask)
status: open
---

Work here is briefed by the coordinator (`docs/dev/subagent-handoffs.kb/`). This
list says what is owed; the detail is at each site it points to.

- [x] The design, reshaped in the Python by the owner with the session
      `python-rationalize`: settled 2026-12-07 at `22d1c79` (the ledger's
      PYTHON_SETTLED).
- [~] A scorer for what a reader must resolve, per part: good enough to use
      since 2026-12-07, in `/measure/` (its `README.md` says how to run it),
      by the session `design-scorer`. Its next increments, and two questions
      for the owner, are on its entry.
      <https:todo.kb/2026-12-07-000-A-scorer-for-what-a-reader-must-resolve-per-part.md>
- [ ] How to layer Python: a sprint the owner runs with the session
      `python-layering`, in `/layering/`, then brought back to `/python/` as
      one unit. <https:todo.kb/2026-12-07-001-How-to-layer-Python.md>
- [~] The formalization follows the Python:
      `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`,
      as units of `docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.md`.
    - [x] The formal account, `docs/dev/formalization.md`: two accounts
          written blind, reconciled 2026-12-08 (units 018 to 020).
    - [~] What the account found for the Python: its NOT_SIMPLE (eight),
          UNDETERMINED (six), OWNER (three, WITNESS first) and unit 020's
          Final report. With `python-rationalize`, whose choices they are.
    - [~] The owner's rulings of 2026-12-08 (the ledger's
          PAIR_AND_PARALLEL): `Par` becomes `MachinePair`, and a
          `MachineParallel` of N parts is planned, with places as indexes
          if the probe and the proof bear it out. By `python-rationalize`
          and the kernel session (unit 022); nothing is ported before it.
    - [x] How an event reaches its part, a view's inputs included: chosen
          by `python-rationalize` with the kernel's answer, and landed
          2026-12-08 at `483190f` (the ledger's VIEWS_PLACED).
    - [ ] The ledger: each `// re-evaluate` note resolved, and the owner's
          rulings in the Python plan filed. A design claim that
          `docs/dev/formalization.md` or the Python's own ledger
          (`python/docs/dev/claims.kb/design.md`) now states is cut to a
          pointer, so each fact keeps one home. Unit 020 names where the
          ledger and the account differ in labels (its Final report). After
          the Python has landed PAIR_AND_PARALLEL.
    - [~] The Lean, by the kernel session, as a plan of its own in three
          stages (unit 023). `lake test` fails since the traces changed.
    - [ ] The TypeScript binding and its page. `pnpm test` fails four cases
          since the traces changed.
- [x] Build counter-plus-HTTP, with the size comparison against Elm's
      (TEA_ALT_PROOF). Built in the Python on 2026-12-07 by the session
      `python-rationalize`, at `8eab863` (the ledger's TEA_ALT_SIZED). The
      TypeScript's is owed with its port.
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
