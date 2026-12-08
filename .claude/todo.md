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
    - [x] The ledger followed the Python, of `3cab9bb` (unit 025,
          `3185e84`, reviewed): no `// re-evaluate` note is left, five of
          the owner's claims are amended on their quoted words, and twenty
          claims the account or the Python's own ledger states are
          pointers. Left open in it: LEVEL_OUTPUT_NAME.
    - [x] The Lean, by the kernel session, as a plan of its own in three
          stages (unit 023), each done and reviewed. It replays the seven
          traces of `3cab9bb`, and traces drawn at random from the Python.
          The spec's law 7 is proved from the streams' heads; its clause on
          a later start is false of `Sampled`, and the spec's to mend
          (`python/.claude/postbox/from/mealy-kernel/`).
    - [x] The TypeScript binding and its page, unit 024, by the session
          `typescript-port`, each stage done and reviewed (`cd0dd6d`):
          `pnpm check`, `pnpm test` (63) and `pnpm page:check` (2) pass
          in a clean export. `typescript/page/README.md` is for the
          owner.
- [x] Build counter-plus-HTTP, with the size comparison against Elm's
      (TEA_ALT_PROOF). Built in the Python on 2026-12-07 by the session
      `python-rationalize`, at `8eab863` (the ledger's TEA_ALT_SIZED). The
      TypeScript's is owed with its port.
- [ ] The owner's verdict on the canvas, now a page they can run:
      `docs/dev/unruled.kb/01-does-the-canvas-solve-the-keyboard-problem.md`.
- [ ] The owner's ruling on fractions, on which the Python's one equality
      waits: `docs/dev/unruled.kb/02-may-a-program-carry-a-fraction.md`.

- [ ] A blind pair on the package cut of `python/tea`. The first cut is
      made: by hand, from `layering/policy.md` as it read, by
      `python-rationalize` (its unit 068, `fe4ccb1`). The second, by method,
      by `python-layering` on the frozen tree, `e6049de`, is not made, and
      the pair is weaker than it was set up to be, twice over. The policy
      has moved: `layering/policy-claims.md` governs, with the owner's
      rulings since the first cut. And that session has seen the subjects of
      the first cut's commits, which name its packages. When it cuts, and
      from which policy, is the owner's (that file's BLIND_CUT). Owed by the
      coordinator: the comparison when both exist. Held by the coordinator
      until then, or until the owner ends the blind: what the first cut
      found the policy did not answer
      (`python/.claude/rationalize.kb/2026-12-08-068-cut-into-packages.md`,
      Decisions 2 and Open Questions).

## Later

We haven't (yet) decided where to place these in the task queue.
Please read and consider slotting them.

- [ ] What stands between the built slice and a generalized MVC: the open
      claims the ledger's GAPS_LATER lists.
- [ ] A strict standard library for Python (`bkz.strict.stdlib.*`), with a
      runtime package and a typing package: the layering sprint's probes
      show it possible, and the sprint does not build it
      (`/layering/python-claims.md`, STDLIB; `/layering/python-strict.md`).
      Nobody owns it. `python-layering` recommended to the owner that it be
      parked outside the sprint; not ruled.
- [ ] What the remaining domains need built, thirty items sorted by how far
      each reaches into the core:
      <https:ideas.kb/2026-12-04-000-what-the-remaining-domains-need-built.md>
