---
managed-by: Skill(llm-subtask)
status: done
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
- [x] The account restated: the equality's claims, each `S:`, the head
- [x] The ledger's head note and PROGRAM_FRACTIONS, a commit apart
- [x] The checks; the report

## Decisions

- EQUALITIES is recorded as landed with two equalities, `key` and `same`. The
  account asked for one, `same`; the owner's ruling excludes it, and says so.
- What `key` discharges goes: `True == 1`, and `≈`'s own equality. What is
  still premised, FAITHFUL_EQ says of `key`, with the two cases Python tells
  apart: a view's tuple and list; `0.0` and `-0.0`.
- The ports followed while I worked (the kernel at `4d29f0f`, the TypeScript at
  `798d599`), so the head note says they are of `8329ddb`; the brief says the
  kernel had not. No Lean source changed, so the build stays `dea5f7c`.
- Beyond the brief: ONE_LAYER said the layers' equivalence is unproved beside
  HOLD_SOUND, which cites its proofs. It says proved.
- Cut to fit: the three new tests' names, their files being cited; and
  CLASS_ON_WIRE's sentence on `same`, which EQUALITIES holds.

## Open Questions

- None for the owner.

## Final report

Checks: `python3 trash/bridge-028/check.py` passes, 399 lines, each test cited a
test at `8329ddb`; the 39 names of `lean/build-cited.lean` print their axioms
in the kernel's build; `trash/bridge-025/check.py` prints what it did, the
ledger one line longer; `llm.kb-validate docs/dev`, 0 errors. Commits:
`708977b` the account, `d8a4bfd` the ledger. Scripts:
`trash/bridge-028/at-8329ddb/`.

Findings for the coordinator, none of them in a file of mine:

1. The spec contradicted, S:596-597: "Of values the wire writes, `same` holds
   equal what the run does, but two classes of one bare name". Also a value of
   a subclass of `int` or `str`, as a `StrEnum`'s member: a value, written
   plain, `same` as its plain value, not `key`-equal, and read back plain. So
   a trace holding one replays against another message than the run was
   given. The wire's test has no such value. The account: EQUALITIES,
   WRITABLE, and the script's U_EQUAL.
2. The spec, older than 070: S:743-745 and S:752-753 call the congruences
   "checked by Lean on a scratch file outside the build". The build has them.
3. The Lean states nothing otherwise than `key` where both speak. Its prose:
   `docs/tea.md` has `key` differ from Lean's equality at a tuple and a list
   alone; it also holds `0.0` and `-0.0` equal. `docs/tea-places.md`, lines 38
   and 123, still says the Python has no strict, structural equality.
4. The ledger, untouched: PYTHON_SETTLED says `3cab9bb` "is the commit that the
   account, the ports and this ledger are of", against the head note now.
   LEDGER_FOLLOWS, TEA_REWRITTEN and two `certified` notes name it as history.
5. The spec moved after `8329ddb` (`dd2aff4`, a float in a trace): at HEAD each
   `S:` past 600 is five lines on. The account stays of `8329ddb`, as briefed.

What I would remove: the account's `S:n`. Every restatement moves all of them,
and a section's name would survive the spec's edits.

[plan]: ../kernel-to-tea-bridge.md
