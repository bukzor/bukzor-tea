---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - .claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md
  - measure/formalization.md
  - measure/formalization.certification.d/structure.rule.md
  - measure/formalization.certification.d/untold.rule.md
  - measure/test/examples/threshold-judging/README.md
  - measure/test/examples/threshold-judging/VERDICTS.md
---

# `held-out-pairs`: the second packet's pairs, built after the rule froze

**Parent:** <https:../moves.md>; step 2 of
`/.claude/todo.kb/2026-12-11-001-A-held-out-test-of-the-amended-rule.md`

## Problem Statement

The owner wants a held-out test of the amended counting rule: a second
small packet, its model verdicts committed before the owner judges. The
rules froze at 75838a3 (`structure.rule.md`, `untold.rule.md`); build the
pairs now, by the todo's "Principles for choosing the pairs": prefer a
verdict the cone forces (`formalization.md`, the cone's theories); prefer
where the amended rule (GLUE) and the rule it replaced count differently;
include a split inside one concern, a cut crossed by three or more users
needing both halves (SEPARATION_ALWAYS), and a pair inside each of GLUE's
two gaps as step 1 left the rule reading them. Small and plain, differing
in one counted thing or two pulling opposite ways, about twenty minutes of
the owner's judging; a dozen at most. The first packet's pairs and the
owner's principles from them are in `threshold-judging/`.

Each pair goes under `measure/test/examples/held-out/<slug>/`, its sides
`a/` and `b/` by a draw from Python's `secrets` that you do not print or
report, each recorded with `rows.json` and `diagnostics.json` like any
case. The slug names the difference, never a verdict. A table
`held-out/README.md` gives for each pair what differs, which principle it
serves, and the cone reading you expect only as "forced", "permitted" or
"open", never which side; the model's verdicts are `simple-f11n`'s to
commit (step 4). Do not write the owner's packet or its key: the
coordinator draws them later.

The blind counters of step 3 will see only the pairs' code, unlabelled:
keep comments and names free of what is being tested.

No moves test reads `held-out/`; keep it so. `pnpm run check` clean but
`checker/excluded-file` and the known todos.

Scope: `measure/test/examples/held-out/` and this file.

## Steps

- [x] Read the brief's required reading, at 06c1329
- [x] Draft the pairs; score each design and ask the cone (z3, over
      `test_price_cone`'s four pairings of counts) before fixing the set
- [x] Write the sides by `secrets`, record them, write `held-out/README.md`
- [x] `pnpm run check`; commit

## Decisions

- Eight pairs, six forced, one open, one forced tie. Each reading was
  computed, not guessed: the scorer's rows for part, case and use, my own
  count of the rest by the frozen rules, and `standing` over the cone of
  the ranked pairs by each pairing of counts. Scratch, not for step 3's
  counters: `trash/020/` (`designs.py` holds both designs of each pair
  and my hand counts; `cone.py` the query).
- Each GLUE gap gets a 2 by 2 pair built so that the two readings of the
  gap force opposite verdicts, which makes it the sharpest test of the
  freeze.
- The three-user cut: the callers unpack the bundle's pair, which the 55's
  untold counters counted per site. Counted, that forces the reading. If
  it is not counted, the reading is forced by one structure count and open
  by the other. The only way to avoid the unpack is a record type, which
  adds a kind that nothing counts, so I kept the unpack and stated the
  caveat in the README. Two, four and five callers were scored and left
  out (README, "Kept out").
- `sum-in-composer-or-callee` differs in nothing counted. It tests whether
  the counts are complete where the glue moves into a callee.
- The pyproject's first line is neutral ("held-out (moves unit 020), side
  a"), since the blind counters see the code.

## Open Questions

- None blocking. The README's "forced" reports my count, and simple-f11n's
  reading will rest on the blind counts. Where the counters part on a gap
  or on the unpacks, the two readings can differ.

## Final report

- Pairs: `measure/test/examples/held-out/<slug>/{a,b}/`, eight of them,
  recorded. The table, with what differs, the principle, and the reading
  expected: `measure/test/examples/held-out/README.md`.
- `pnpm run check`: 710 tests, 0 failing, 17 todos. These are the 16 known
  moves misses and `checker/excluded-file`. Every held-out case passes
  `examples.test.ts` and `program.test.ts`. No moves test reads
  `held-out/`.
- No deviations from the brief. The draw is not recorded or reported.
