---
managed-by: Skill(llm-subtask)
status: open
blocked-by: []
required-reading:
  - docs/dev/subagent-handoffs.kb/kernel-to-tea-bridge.kb/CLAUDE.md
  - docs/dev/formalization.md # whole: the file you restate. EQUALITIES, U_EQUAL and FAITHFUL_EQ first
  - docs/dev/formalization.kb/CLAUDE.md # how the account is read
  - python/.claude/rationalize.kb/2026-12-08-070-equal-tells-true-from-one.md # the unit that moved the Python: its record has the spec's changed sentences, old beside new
  - docs/dev/claims.kb/generalized-mvc.md # `grep -n -A20 PROGRAM_FRACTIONS`: the owner's ruling that 070 follows; and the head note, which names the commit
  - trash/8329ddb/ # a clean export of `python/` and `spec/` at the new commit, where its checks pass
---

# The account follows the Python's equality

**Parent:** [the bridge plan][plan]

## Problem Statement

The formal account, `docs/dev/formalization.md`, is of the Python and `spec/`
at `3cab9bb`. The Python has moved to `8329ddb`, by its unit 070 (`5ace4cf`,
`aaf22d0`, `46a28e0`), on the owner's ruling that a program may carry a float
(the ledger's PROGRAM_FRACTIONS): the run's equality is now `key`, in
`tea/core/machine.py`, which tells `True` from `1` from `1.0` and admits a
float. The run counts each message once by it, `Changes` compares views by
it, and the spec's `≈` is folded into it. It agrees with the trace's `same`
wherever both speak (`tea/record/wire_test.py`). No trace and nothing of the
wire changed.

The coordinator reran the Python's checks in `/trash/8329ddb/python`: pyright
0, ruff clean, 153 passed, the layering holds. With `key` made to return a
whole value bare, three tests fail: the two faults and the wire's agreement.

Restate the account of `8329ddb`, as you restated it of `3cab9bb`:

1. **What 070 changes in it.** EQUALITIES said three equalities and proposed
   one; U_EQUAL waited on it; FAITHFUL_EQ is a premise of the laws read of
   the Python ("nothing tells apart what `==` holds equal"). Say what stands
   of each now: what `key` discharges goes, and what is still premised is
   said of `key`. Follow each claim that leans on them. A simplification the
   account asked for and the Python has taken is recorded as taken, with what
   it cost (the unit's record).
2. **Every `S:` reference**, since the spec's text moved under them, and each
   test and script the account cites.
3. **The head**, which names the commit, and the checks' paths.

Whether the Lean states anything otherwise than the Python does now is a
finding for the coordinator, in your report: the kernel has not followed 070,
and its files are not yours. The same for a sentence of the spec that the
account now contradicts.

Then, in the ledger, as a commit apart: the head note's commit and its
sentence on what has changed since, and PROGRAM_FRACTIONS's last sentence,
which says such an equality "is not" ruled out where the Python now has it.
Touch no other claim there.

**Checks:** the account's check, re-pointed at the new export
(`trash/bridge-020/check.py`; copy it and what it reads to
`/trash/bridge-028/`), passes, with every `T:` name still built
(`trash/bridge-020/lean/build-cited.lean`); 400 lines or fewer;
`python3 -I trash/bridge-025/check.py` is as clean as it is now;
`llm.kb-validate docs/dev` passes.

**Scope (only these files):** `docs/dev/formalization.md`; in
`docs/dev/claims.kb/generalized-mvc.md`, the head note and
PROGRAM_FRACTIONS; this file's sections below; scratch in
`/trash/bridge-028/`.

## Steps

- [x] Read: 070's record, `key`, the spec's changed sentences; the scripts and
      the check moved to `trash/bridge-028/` and run at `8329ddb`
- [~] The account restated: the equality's claims, each `S:`, the head
- [ ] The ledger's head note and PROGRAM_FRACTIONS, a commit apart
- [ ] The checks; the report

## Decisions

## Open Questions

## Final report

[plan]: ../kernel-to-tea-bridge.md
