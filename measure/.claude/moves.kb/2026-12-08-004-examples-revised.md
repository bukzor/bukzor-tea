---
managed-by: Skill(llm-subtask)
status: done
blocked-by:
  - measure/.claude/moves.kb/2026-12-08-003-paths.md
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/.claude/moves.kb/2026-12-08-001-examples.md
  - measure/.claude/moves.kb/2026-12-08-002-judge.md
  - ~/.claude/skills/formalize/claims.kb/presentation.md
  - ~/.claude/skills/formalize/claims.kb/presentation/
  - measure/test/examples/README.md
  - measure/src/moves.test.ts
---

# `examples-revised`: the judge's verdicts, applied; the gaps it found, filled

**Parent:** <https:../moves.md> (M1)

## Problem Statement

A judge (unit 002, on `fable`, at the owner's request) read unit 001's 23
pairs blind, then against their labels: keep 21, fix one, drop one, and five
gaps. Apply its verdicts, as the coordinator has accepted them, and fill the
gaps. Unit 001's brief governs everything it does not change below: layout,
meaning held fixed, the first line, sizes, agreement as tests, the README's
"Moves" table.

Scope: `measure/test/examples/moves/`, `measure/src/moves.test.ts`,
`measure/test/examples/README.md` ("Moves" only), this file. Do not change
the scorer.

Decisions already made:

- **Pair 17** (`degrees/good-checked-to-localized`) becomes a bad
  application, before simpler, by the judge's argument: rename it
  `degrees/bad-checked-to-localized`, and its first lines say why.
- **Pair 11** (`generalize/good-one-notify`): the judge's fix, a notifier
  with a body worth sharing, repeated by the three in before.
- **Ties**: two or three pairs that a knowledgeable reader calls equal, which
  the scorer must too: one differing only by a renaming, one only by the
  order of definitions or of independent statements, one by an equivalent
  idiom if you find one that is plainly no simpler. Under
  `moves/equal/<slug>/`; `moves.test.ts` asserts equal totals for them.
- **The gaps** the judge named, a pair each where you can make the verdict
  obvious at a glance, and none where you cannot (say so):
  - a bad drop, deferral, restriction or lift whose cost is the capability
    lost or a second purpose harmed, not the rule moved into callers (which
    five pairs already show);
  - re-representing well in a second domain, not the traffic light;
  - a cut of a kind, one half of which folds into a kind already there.
- **Every new or changed pair is judged blind again** before the scorer is
  tuned against it (unit 005, after this). So keep their first lines in
  `pyproject.toml` only, never in the code, and list them in your Final
  report.

## Steps

- [x] Read the brief, its required reading, and the README and test at
      `dbf4ea8` (003 accepted)
- [x] Pair 17 renamed a bad application; its first lines, and its code
      without the docstring that argued the old label
- [x] Pair 11, a notifier with a body worth sharing
- [x] The ties, under `moves/equal/`; `moves.test.ts` asserts equal totals
- [x] The gaps: a pair each where the verdict is obvious, or why not
- [x] Record; the README's "Moves"; `pnpm run check` clean; commit

## Decisions

- **Pair 17.** Besides the rename and first lines, after's `colour` lost its
  docstring ("the only statement that exactly one is"): it argued the old
  label in the code, and the pair is judged blind again. Totals unchanged.
- **Pair 11.** Each team notifier now shortens the summary, tags the subject
  and signs the body; after, one `notify` given a `Team(name, address)`.
  Every mail sent is the same.
- **Ties.** One invoice package is all three befores. The idiom is a `match`
  for an if/elif/else; a comprehension for a loop was rejected, since a
  reader calls the comprehension simpler, so it is no plain tie.
- **Gaps.** A second purpose harmed: `lower-bad-redaction-in-store`, a
  lowering the audit and the leak check opt out of. The capability lost:
  none, as I cannot make it obvious. A drop's after is its before less code;
  whether that was worse rests on what the capability was worth, which the
  code does not show; where it does show, it is callers rebuilding it, the
  shape five pairs already have. Second domain:
  `good-entry-as-signed-amount` (debit and credit to a signed amount). A
  half folding into a kind already there: `good-customer-and-its-address`.
- **The test.** A pair under `equal/` is a tie. Red seen by giving one tie a
  branch (25 against 26, "neither is simpler"); restored.

## Open Questions

- Two new agreements are narrow: `lower-bad-redaction-in-store` 16 → 17
  (the `raw=True` each opting-out caller passes is unseen) and
  `good-one-notify` 23 → 21. Tuning should not lean on them.
- The redaction pair may read to the judge as a kind left doing two jobs
  (a store with a flag) as much as a lowering; I take that to be the cost
  the brief asked for, the second purpose paying.

## Final report

`pnpm run check`: 456 tests, 453 pass, 0 fail, 3 todo
(`lift-bad-stripping`, `bad-config-as-tuple`, `checker/excluded-file`).
26 pairs, 24 agree; the 3 ties equal (25 each). All 58 moves cases record
no diagnostics. Table and misses: `measure/test/examples/README.md`, "Moves".

For blind judging (unit 005), first lines in each `pyproject.toml` only:

- changed: `degrees/bad-checked-to-localized`, `generalize/good-one-notify`;
- new: `equal/renamed`, `equal/reordered`, `equal/match-for-elif`,
  `cut/good-customer-and-its-address`,
  `re-represent/good-entry-as-signed-amount`,
  `lift-or-lower/lower-bad-redaction-in-store`.

Deviations: none from the brief. No gap pair for a capability lost (above).
Scratch: `trash/moves-004/`.
