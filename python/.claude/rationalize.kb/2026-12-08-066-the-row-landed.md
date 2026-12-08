---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - python/.claude/rationalize.kb/CLAUDE.md
  - python/.claude/rationalize.md # "Vetoable, not waiting", items 11, 12, 20, 22
  - python/.claude/rationalize.kb/2026-12-08-061-a-row-of-machines-probed.md # its record; its trees are trash/061/{base,row}
  - docs/dev/mealy-kernel/machine-parallel.md # the kernel session's blind answer: the same form, and the law as flattening; read only
  - python/docs/dev/claims.kb/design/architecture/a-composite-is-a-machine.md
  - python/README.md
  - spec/README.md # "Composition"
---

# The row landed: `MachinePair` and `MachineParallel`, places as indexes

**Parent:** [the plan](../rationalize.md) (sixty-sixth)

## Problem Statement

Unit 061 probed it and the kernel session answered blind; both take the
same form: a place is an index, `Placed(i, value)`; `MachineParallel(p0,
..., pn)` is a row; `MachinePair` is the row of two. Land 061's `row/` in
the real tree, in two steps a reviewer reads apart:

1. The rename alone (`trash/061/base`): `Par` becomes `MachinePair`
   everywhere in `python/` and `spec/`. No trace changes. One commit.
2. The row (`trash/061/row`): places as indexes, the row, the pair as the
   row of two, the wire and the regenerated traces, the spec's
   "Composition". Commits as small as read well.

The trees were built on `121de42`; `python/` and `spec/` code has not
changed since, but check, and port by hand anything that has. Decided, do
not reopen:

- `MachinePair` stays, as the owner's word for the row of two.
- No aliases for places: an author writes `tea.Placed[Literal[0], M]`.
- The law in the spec is the kernel's flattening, stated once: a row that
  holds a row at index `k` is the row of all the parts, `Placed(k,
  Placed(i, x))` becoming `Placed(k + i, x)` and each later index moving up
  by the inner row's length less one. Say what the Python shows of it (the
  test of a row of three beside a pair of pairs) and what is the Lean's
  (`row_succ`, `row_one`, `row_congr`, scratch, in the kernel's file).
- An event the world gives at a place past the row's end is held by no
  part and dropped, as any event no subscription gives. Add it to the
  unchecked rules listed in
  `python/docs/dev/claims.kb/design/architecture/every-premise-is-checked.md`.

Then make true again what names the old form: `python/README.md`, the
ledger claim `a-composite-is-a-machine.md` (its body says `Par`, `First`,
`Second`; keep its label and `why:`), the plan's acceptance criteria 3 and
4, and `python/.claude/todo.kb/2026-12-06-000-The-formalization-follows-the-Python.md`
(an item for what the Lean, the ledger and the TypeScript now owe: the
names, the indexes, the changed trace lines by file). Do not rewrite the
plan's history or done handoff files.

One thing to examine and report, not just carry over: the row's body is
typed by a protocol of `Callable[..., ...]` members and its exactness lives
in overloads of `__new__`. Say plainly what a wrong overload would let
through, and name the test that would catch it; if a plainly typed body for
the two-part case costs under twenty lines, build it and say what it cost.

**Scope (only these files):** this file; `python/**` except `.claude/rationalize.md`'s
sections other than "Acceptance criteria"; `spec/**`.

## Steps

Read at `7dab0f8`; `python/` and `spec/` code unchanged since `121de42`, so
the trees were ported whole. Checks pass at each commit: 104 tests, then 118.

- [x] The rename alone, from `trash/061/base`: 18 files, no trace
- [x] The row, from `trash/061/row`, its tests moved beside what they test
- [x] Each overload stated by `assert_type`; every new test seen red by
      mutation (`trash/066/mutate.py`, and by hand for the overloads)
- [x] The spec's "Composition", the README, the claims, criteria 3 and 4,
      the formalization todo

## Decisions

- No `At0`..`At2` even inside `par.py`: an error then names
  `Placed[Literal[0], M]`, as an author writes it.
- `hard_test.py` and `row_refused.py` go. Their cases land in `par_test.py`
  (run assertions, refusals via `tea/test_par_refused.py` written with the
  fixtures), `machine_test.py`, `counter_test.py`, `book_test.py`,
  `ask_test.py` (the law). Dropped as already covered: the key held by five
  parts, and the arena unwrapping by `.value` in a row of three.
- `Row` (the state's alias) is `States`; `_check` is
  `_assert_one_state_per_part`.

## Open Questions

None.

## Final report

A wrong overload let through anything its signature says. Swapping a
pair's message types (index 0 typed as part 1's) makes the checker accept a
part-1 message at index 0, which the run hands to part 0: silently wrong or
a crash inside the part. Dropping a cause from the union hides an
unperformed cause from the checker (055's run-time assertion still names
it). 061 said the property test holds the overloads to the body; it cannot,
as the runtime never reads a signature. Swapping the row-of-two overload's
message types, or typing the row of three's index 2 as part 0's, passed
every test and `test_par_refused.py`. So I added
`par_test.py::DescribeTheTypeOfARow`, `assert_type` of each overload against
the exact type; each mutation fails basedpyright at its line. The run tests
(`counter_test`'s middle of a row of three, `book_test`'s three unlike
parts) hold the body to the same places.

A plainly typed two-part body: not built. The typed `Par` body it would
restore was 52 lines against the subclass's 16, so about +35, over twenty;
and the pair would stop being the row of two by definition, needing a test
of its own that it equals one.

The wire: `{"Placed": {"place": 0, "value": V}}`, a view a list of those,
`{"InPlace": {"place": 0, "subscription": S}}`; 61 trace lines change
(ask two-side-by-side 32, counter-and-book 17, canvas run-pause-step 8,
key-and-frame-together 4). Deviations: the test layout above; the claim's
title is now "A row of machines side by side is a machine".
