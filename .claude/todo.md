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
  - [x] A held-out test of the amended counting rule, by `simple-f11n` and
        `design-scorer`, verdicts committed before the owner judges.
        <https:todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md>
- [ ] An explainer for the owner, at `/explainer.*`, by the session
      `explainer-kb-librarian`: what is known and how firmly, `measure/`
      first. <https:todo.kb/2026-12-11-000-An-explainer-for-the-owner.md>
  - [~] An auditor apart from it, a fresh session each run, at `/audit.*`.
        <https:todo.kb/2026-12-11-002-An-auditor-apart-from-the-explainer.md>
- [x] How to layer Python: a sprint the owner ran with the session
      `python-layering`, in `/layering/`, closed 2026-12-09 (`c6cd70f`).
      <https:todo.kb/2026-12-07-001-How-to-layer-Python.md>
  - [x] The policy, its benefits, two small cases, and the probe of
        `/python/tea` (`/layering/python-tea.md`).
  - [x] The probe's first three changes are made in the Python (its unit
        072, `545cbe3`, verified: 163 passed); the account and this ledger
        name that commit.
  - [x] The probe's fourth change gives way: the owner's plan of record is
        the monitor's strict form, which keeps MONITORS (the policy's
        DATA_READ_TWICE; when it is worth building is unsettled).
- [x] The owner ruled what a layer's inside is, 2026-12-09: the layers it
      holds, hidden at every depth; a type made inside it is its own; a
      facade per kind of reader (`/layering/policy.md` at `83c25c5`, INSIDE,
      OWN_INSIDE, GROUP_FACADE; the account `/layering/layers-within-layers.md`).
- [x] What the layering owes `python/tea`: its unit 073, landed at `e049b06`
      (verified in a clean export: 167 passed, checks clean; the
      outside-import check fails on a probe). The TypeScript mirrors it.
  - [x] `tea`'s facades for running and for testing a program, and
        `layering.py` holding code outside `tea` to them: the account's
        "What would change", about 60 lines. Their names are open (the
        account's WORDS).
  - [x] A check in `layering.py` that no test group declares a layer that
        reaches its own (TESTS_NAME_NO_DEPENDENT): item 1 of
        `/python/.claude/postbox/from/python-layering/000-what-the-layering-sprint-hands-on.md`.
  - [x] A check in `layering.py` that a layer's modules import without a
        cycle (the policy's MODULE): item 3 of the same note. It passes today.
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
- [x] The owner ruled what waited for them, with the session `unruled-aide`
      (the bridge plan's unit 026, 2026-12-08). Nothing waits now.
    - [x] The canvas solves the keyboard problem: "yes", after their first
          look at the page (the ledger's CANVAS_ACCEPTED). A key-down stays
          `key` alone.
    - [x] A program may carry a float, unwisely, and a ratio of whole
          numbers (the ledger's PROGRAM_FRACTIONS). The Python's probed
          equality, which refuses a float, is ruled out.
    - [x] "level" and "edge" go (the ledger's LEVEL_OUTPUT_NAME).
    - [x] A trace should be able to hold a float: "able to: yes. wise: no."
          (the ledger's FLOAT_IN_TRACE). It rules what must be possible,
          and no written form for a float is owed.
- [x] The ledger drops "level" and "edge": the bridge plan's unit 027
      (`6865647`, reviewed).
- [x] The Python's equality tells `True` from `1` from `1.0` and admits a
      float: its unit 070, at `8329ddb` (verified in a clean export: 153
      passed; no trace or wire change). The spec says so.
- [x] The formalization follows it: the TypeScript (`798d599`, reviewed),
      the Lean (`4d29f0f`, nothing in Lean changed), and the account (the
      bridge plan's unit 028, `577543c`, reviewed).
- [x] The bridge plan is closed, 2026-12-08: all three success criteria are
      met.
- [x] The account follows the Python to `bf40c3c`: the wire refuses an
      enum's member, and `tea.Parent` (tentative), defined from a row. It
      cites the spec by section. Unit 001 of
      `docs/dev/subagent-handoffs.kb/account-follows-the-python.md`.
- [x] `tea.Parent`'s `holds` read its row's state, so congruence did not
      reach through a `Parent` (the kernel's finding). Mended in the Python
      at `2fce49f`: what a `Parent` holds of its own is a fixed value.
      Verified: 160 passed.
  - [x] The account follows (unit 002 of
        `docs/dev/subagent-handoffs.kb/account-follows-the-python.md`):
        PARENT_CONGR, proved in the kernel's build, `Tea.parent_congr`.
  - [x] The TypeScript follows (`96fd01a`, verified: 70 tests; its
        checker refuses a `holds` that is a function).
  - [x] The kernel follows (`d6e6df7`, built and tested): `Tea.parent`, its
        congruence, and its canvas written with it.
- [x] The bridge plan's unit files and schema are removed; they are in git
      at `006367e`. The kernel's docs cite them by that kind of pin.

- [x] A blind pair on the package cut of `python/tea`: ended by the owner
      before the second cut was made.

      > [!@bukzor] 2026-12-08: "recommendation(s) accepted", of the
      > coordinator's recommendation: end the blind; `python-layering` gets
      > the first cut's record, applies the policy as it is now ruled to
      > `python/tea`, and argues each difference from the Python's cut by
      > the claim that forces it.

      The first cut is `python-rationalize`'s unit 068 (`fe4ccb1`), by hand,
      from `layering/policy.md` as it read at `a4cca78`, in prose. Its
      record is released to
      `python-layering`:
      `python/.claude/rationalize.kb/2026-12-08-068-cut-into-packages.md`.
      Why the blind ended: the policy had moved under the pair
      (`layering/policy.md` is now its claims, with the owner's rulings
      since the first cut); `python-layering` had seen the subjects of the first
      cut's commits, which name its packages; and the record holds evidence
      that the policy's open claims wait for. No comparison is owed: the
      layering sprint's probe takes its place.

## Later

We haven't (yet) decided where to place these in the task queue.
Please read and consider slotting them.

- [ ] The monitor's strict form in `/python/tea` (the policy's
      DATA_READ_TWICE; `/layering/monitor.md`, candidate A′). [!@bukzor]
      2026-12-12: "agreed, not now; close 030 with that trigger": build it
      when `python/tea` next changes for another reason, so the account,
      the Lean and the TypeScript follow both at once, or when a user of
      monitoring needs it. Until then a monitor writes, inside
      `monitoring(...)`, to the sink a ContextVar names (candidate C).

- [ ] The TypeScript's layering is checked by nothing: with its record
      importing its host, `check` is clean and all 70 tests pass
      (`d30305a`). The Python's is declared and held by `layering.py`. A
      check there waits for the layering policy to settle
      (`/layering/policy.md`), and is `typescript-port`'s to build.
- [ ] What stands between the built slice and a generalized MVC: the open
      claims the ledger's GAPS_LATER lists.
- [ ] The Python `bkz.strict.stdlib`: a strict standard library, with a
      runtime package and a typing package. The layering sprint's probes
      show it possible (`/layering/python-strict.md`). Parked outside that
      sprint by the owner, 2026-12-08 (`/layering/python-claims.md`,
      PARKED). Nobody owns it.
- [ ] What the remaining domains need built, thirty items sorted by how far
      each reaches into the core:
      <https:ideas.kb/2026-12-04-000-what-the-remaining-domains-need-built.md>
