---
status: done
---

# Build packet `reads-1`: six pairs to test READ_FOR_ONE's frozen count

Read first: the repository's `CLAUDE.md`; `measure/CLAUDE.md` (all of it,
"Held out" above all); `measure/.claude/moves.kb/CLAUDE.md` (its protocol
binds you, but this file is your handoff file, and you commit here, not
there); `measure/simpler.md`, READ_FOR_ONE and the claims beside
JUDGED_WITH_CALLERS; `measure/formalization.certification.d/reads.rule.md`
(frozen at 7a56298); how unit 020 and 023 built their pairs
(`measure/.claude/moves.kb/2026-12-11-020-held-out-pairs.md`,
`2026-12-12-023-premise-pairs.md`, and `measure/test/examples/held-out/`,
`premise-test/`).

## Problem Statement

Build six pairs under `measure/held-out/reads-1/<slug>/`, laid out as
`premise-test/`'s: `a/pkg/*.py`, `b/pkg/*.py`, each side's
`pyproject.toml` (its comment naming only the packet and side), a
`premise.md` whose first line is exactly one of premise-test's two
sentences, and each side's `rows.json` and `diagnostics.json` from the
scorer as it stands (run it as `pnpm run record:examples` does; do not
change `measure/src/`).

1. `bundle-or-split--3-users-need-both--library`: counts as
   `test/examples/held-out/bundle-or-split--3-users-need-both` by every
   rule, the premise a library.
2. `named-or-bare--1-site--library`: counts as
   `test/examples/held-out/named-or-bare--1-site`, the premise a library.
3. to 6. Four pairs where READ_FOR_ONE's count (by `reads.rule.md`, your
   own hand count) and the scorer's totals rank the sides differently,
   or one ties where the other does not. At least one whole codebase and
   one library among them, and moves other than a cut among them (lift or
   lower, re-represent, drop or defer, generalize or restrict).

Every pair: fresh domains and names, none a judged pair's, so the owner
does not recognise a twin; nothing in any file names a side's merit or a
move's direction; names out of the test (no pair turns on a name's
quality). Each side small enough to judge in a minute or two.

Keep your hand counts and any working in `measure/held-out/reads-1/work/`.
Write `measure/held-out/reads-1/README.md`, a table: pair, what differs,
its twin if any, premise. Do not draw the packet nor write a key.

Commit only inside the held-out repository: `git -C measure/held-out add
reads-1 && git -C measure/held-out commit -m ...`. Touch nothing in the
outer repository, and push nothing. Keep this file's Steps, Decisions,
Open Questions and Final report current, as the protocol says; then
`status: done`, commit, and reply with this file's path only.

## Steps

- [x] Read the listed reading, outer repository at b382826
- [x] Draft candidates in `work/designs.py`; score them; hand-count by
      `reads.rule.md`; keep the four that part from the scorer
- [x] Draw sides by `secrets`, build, `pnpm run record:examples` on each
      side; `work/check.py` for totals and twins
- [x] `README.md`, `work/counts.md`; commit here

## Decisions

- Pairs 3 to 6 each part by a different road: `__all__` narrowed (READ
  ranks, the scorer ties, since it does not read `__all__`); a formatting
  composer present or absent (the scorer ranks, READ ties, since no
  library reader enters a composer); two functions or one with a flag
  (READ ranks, the scorer ties); four chained steps whole or split, the
  whole codebase (opposite ranks: the scorer's paths multiply, READ's arms
  add and the split's reader pays for the names and parts).
- Dropped a candidate, rounding in the callee or in three callers: the
  scorer and READ ranked it alike.
- Twins mirror their judged pair's shape line for line in a fresh domain
  (kitchen, sales); `work/check.py` finds the rows equal as multisets.
- `pyproject.toml`'s comment is `# reads-1, side a.` and no more.

## Open Questions

- "Counts as its twin by every rule": callers.rule and reads.rule read the
  premise, which is the one thing that differs, so they differ by design;
  every premise-free count matches (`work/counts.md`).

## Final report

- Pairs: `measure/held-out/reads-1/<slug>/{a,b}/`, each with `premise.md`
  (one of premise-test's two sentences), rows and diagnostics recorded
  (no diagnostics on any side). Table: `README.md`.
- Hand counts and judgment calls: `work/counts.md`. Every ranking claimed
  holds under each judgment call's other reading.
- `measure/src/` untouched; the outer repository's status clean; nothing
  pushed; no packet drawn, no key. `pnpm run check` not run: nothing it
  reads changed.
