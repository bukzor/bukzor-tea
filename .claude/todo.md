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
    - [x] The owner's rulings of 2026-12-08 (the ledger's
          PAIR_AND_PARALLEL): `Par` is `MachinePair`, the row of two of
          `MachineParallel`, with places as indexes. Landed in the Python
          at `aabeb8b`; the account is restated for it at `ef6a265`.
    - [x] How an event reaches its part, a view's inputs included: chosen
          by `python-rationalize` with the kernel's answer, and landed
          2026-12-08 at `483190f` (the ledger's VIEWS_PLACED).
    - [ ] The ledger: each `// re-evaluate` note resolved, and the owner's
          rulings in the Python plan filed. A design claim that
          `docs/dev/formalization.md` or the Python's own ledger
          (`python/docs/dev/claims.kb/design.md`) now states is cut to a
          pointer, so each fact keeps one home. Unit 020 names where the
          ledger and the account differ in labels (its Final report). After
          the account's restating for `3cab9bb` (in at `b940238`): unit
          025, launched 2026-12-08.
    - [ ] The account, by the coordinator, when the kernel's stage 3 is
          reviewed: LEAN_OWES to what the kernel then has (it replays all
          seven traces since `f11ecdb`), and HOLD_SOUND to the spec's
          law 7 as corrected at `4d1b327`.
    - [~] The Lean, by the kernel session, as a plan of its own in three
          stages (unit 023). Stages 1 and 2 are done and reviewed; stage
          3, the traces, is released of `3cab9bb`, where `Run.step` has
          changed under stage 1.
    - [~] The TypeScript binding and its page, unit 024, by the session
          `typescript-port`, launched 2026-12-08 of the Python at
          `7876410`; its reference is `3cab9bb`, where 063 is in and the
          wire changed. Stage 1 is done and reviewed (`d7c8d51`). The page's README then says, for the owner, what
          bringing it into `my-own-shadertoy` would take, and how its host
          decides `preventDefault` and editable targets.
- [x] Build counter-plus-HTTP, with the size comparison against Elm's
      (TEA_ALT_PROOF). Built in the Python on 2026-12-07 by the session
      `python-rationalize`, at `8eab863` (the ledger's TEA_ALT_SIZED). The
      TypeScript's is owed with its port.
- [ ] The owner's verdict on the canvas, as the Python and the spec now have
      it: `docs/dev/unruled.kb/01-does-the-canvas-solve-the-keyboard-problem.md`.
- [ ] The owner's ruling on fractions, on which the Python's one equality
      waits: `docs/dev/unruled.kb/02-may-a-program-carry-a-fraction.md`.

- [ ] A blind pair on the package cut of `python/tea`: by hand, from the
      import graph, by `python-rationalize` after its unit 067; and by
      method, from `layering/policy.md`, by `python-layering` on the frozen
      tree, `e6049de` (its sprint's last step). Neither sees the other's
      first. Owed by the coordinator: the comparison when both exist.

## Later

We haven't (yet) decided where to place these in the task queue.
Please read and consider slotting them.

- [ ] What stands between the built slice and a generalized MVC: the open
      claims the ledger's GAPS_LATER lists.
- [ ] What the remaining domains need built, thirty items sorted by how far
      each reaches into the core:
      <https:ideas.kb/2026-12-04-000-what-the-remaining-domains-need-built.md>
