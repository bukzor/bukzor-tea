---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - measure/.claude/moves.kb/CLAUDE.md
  - measure/.claude/moves.md
  - measure/simpler.md
  - measure/test/examples/README.md
  - measure/formalization.moves-derived.md
  - measure/formalization.rebuild.md
  - measure/formalization.md
---

# `pairs-at-thresholds`: small pairs for the owner to judge, each at one threshold

**Parent:** <https:../moves.md> (the new gate)

## Problem Statement

The owner, 2026-12-11, of testing the theory on settled decisions of the
Python design: "that's both laborious and underdetermined. I'd rather see
minimalistic, small, and \"obvious\" examples. in other words, more
\"pairs\"?" And: "rather than listing what it should choose, help extract
principles that help decide what pairs should be built".

Choose and build small pairs for the owner to judge. The 43 judged pairs
fix no threshold of the formalization's theory (`formalization.md`,
THRESHOLDS_OPEN; THREE_QUANTITIES and its children; the one-page theory is
`formalization.moves-derived.md`, "By one theory"). `simple-f11n` proposed
six (`formalization.rebuild.md`, "the pairs to judge next"), one of which
carries the theory's first committed prediction: two concerns that share
nothing, in one part against two, simpler cut wherever a user needs only
one of them, a tie where nothing uses either. Build that one, and a ladder at the scorer's price of an untold fact
(UNTOLD_PRICE in `measure/claims.md`, 2 names, with 3 as admissible):
one side leaving one undisputed fact untold (an unannotated parameter),
the other telling it at a cost of extra names, two settings whose
verdicts differ between a price of 2 and of 3. The rest is
your choice, by these principles (written for this unit by the session
"Cone overview" at the owner's word; [!DRAFT], vetoable):

- One difference: the sides differ in one counted thing, or in two that
  pull opposite ways, and in nothing else. The smallest instance is best.
- Know each pair's job before it is judged: a measurement (both verdicts
  admissible today; the verdict bounds a ratio) or a test (the theory
  commits, and the judge can refute it). A pair whose verdict is forced
  and that nobody would doubt does neither.
- Aim at disagreement: between the theory, the scorer's columns (which
  price a part; the theory does not), FOUNDATION's prices, and what a
  reader finds plain.
- Seek the strange consequences: a tie where one side looks plainly worse,
  a cost where one looks plainly better.
- Obvious to the owner, undecided by the theory.
- Ladders: where a difference has a number in it (users, users crossing a
  cut, cases), build the two ends, and a setting between only where the
  ends disagree.
- Each clause of the theory alone before any clause twice.
- Counts no counter would dispute: stay clear of a constant copied against
  a name used, where the blind counters parted.
- Stop when no verdict would change what the theory says of some move at
  a small instance. A dozen pairs at most.

Each side is a dozen lines or so, one package, in the style of the moves
pairs. Each pair goes under `measure/test/examples/unjudged/<slug>/`, its
sides `a/` and `b/`, assigned by a coin you record, each recorded with
`rows.json` and `diagnostics.json` like any case. The slug names the
difference, never a verdict. A table `unjudged/README.md` gives, for each
pair: what differs, its job (measurement or test) and why, which accounts
it sets against each other, and the scorer's verdict from its recorded
totals. Write the owner's packet, `unjudged/PACKET.md`: the pairs in a
random order, each side's code inline as A and B, nothing else said of
them, and for each the question "A simpler, B simpler, or equal; and was
it plain?". The theory's predictions are `simple-f11n`'s to commit before
the owner reads the packet; do not write them.

No moves test reads `unjudged/`; keep it so. `pnpm run check` has one
failure known and not yours (`program.test.ts`, "resolves imports among the
sources, and only among them, with no Python environment": the checker now
finds the repository's `.venv`); it must be the only one.

Scope: `measure/test/examples/unjudged/` and this file. Not the scorer, the
ledgers or the plan: report what they should say.

## Steps

- [x] Read the required reading, the plan and `measure/README.md`, at 98503f4. Then the amendment at 51bac5a.
- [x] Chose 10 pairs by the principles, and later 2 for the amendment's ladder. Flipped a coin for each and shuffled the packet order.
- [x] Built and recorded the 24 cases. The table is in `unjudged/README.md`, the packet in `unjudged/PACKET.md`.
- [x] `pnpm run check`: 1 failure, the known `program.test.ts` one. 7 todos, all known. Every `unjudged/` case passes.

## Decisions

- I picked the pairs by these rules:
  - each clause of the theory is set at its smallest instance
  - a ladder only where the theory or the scorer decides the ends apart: users of the bundle (0, 1 or 2 crossing), entangled cases (2x2, 2x3, 3x3), users of a shared rule (2, 4)
  - I left out the pairs listed under the README's table
- The required pair is three rungs. Its "nothing uses either" and "each user needs one" are both the theory's committed case. "One user needs both" is the other end of the cut's ladder. The user-needs-one rung is `fold/bad-unrelated-into-one` again in new code: its unpack and dummy arguments are what UNNEEDED_TRACED charges, so it cannot be built without them.
- No pair copies a constant. Each rule uses `0`, or numbers that appear once in the package.
- Every slug is `X-or-Y--setting`, and heads puts X at `a/`. The first 10 coins were drawn in a fixed order before the slugs were renamed (scratch: `trash/014/coins.txt`). They came up 8 tails out of 10, so in the packet A is usually the side with the move applied. I kept the draw: it was honest, and it says nothing of any verdict.
- The packet order of 10 was redrawn as an order of 12 when the brief was amended. Nothing had used the first order.
- Each case's `pyproject.toml` first line gives what differs and no prediction. The README for `test/examples/` asks for a claim and a prediction there, and the brief forbids the prediction.
- The ladder at UNTOLD_PRICE uses an unannotated parameter of a package class. Annotating it costs the class's name and one name per field read. That is 2 or 3 names against one fact untold, so each rung's scorer verdict differs between prices 2 and 3.

## Open Questions

- None blocking.

## Final report

Results: 12 pairs, 24 cases under `measure/test/examples/unjudged/`, with `README.md` and `PACKET.md`. Check: only the known failure. The scorer's verdicts on each pair are in the README.

Deviation: two pairs beyond the first ten, from the amendment at 51bac5a. That makes 12, the brief's maximum.

What the ledgers and the scorer's docs should say (not done here, as scoped):

- `formalization.md`, CHOICE_IS_USE's note "the scorer already counts an argument written among its names": a literal `floor=True` counts no name. `kept-or-lowered--2-of-3` ties 9 = 9, with names 3 = 3.
- `README.md`, "The model": a rule of one conditional shared by k callers scores 2k + 2 against 2k restated, so the scorer never favours sharing it. A part's own path prices a part, which the theory does not do. This is the disagreement `restated-or-shared--*` aims at.
- `simpler.md`, FIXED_BUNDLE_PRICE: the scorer has no bundle price. Two concerns sharing nothing, with no user, tie 3 = 3.
- For `simple-f11n`: the pairs are ready for the commitment its rebuild plan owes (each pair's three quantities, and the verdict as forced, open or a tie), before the owner reads `PACKET.md`.
