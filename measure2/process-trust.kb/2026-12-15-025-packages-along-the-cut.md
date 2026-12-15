# Unit 025: packages along the cut

Protocol: `../driver-script.kb/CLAUDE.md`. Work in a clone of your own:
`git clone` this repository to repo-root `trash/copies/unit-025`, branch
`unit-025`, and work in its `measure2/`. Commit there; do not push the
branch and do not touch the main tree. Never read under `measure/` nor
under repo-root `trash/process-trust/`.

## Why

The owner, 2026-12-15: "i'd like to see a cut of 'deliverables' such that
you can deliver and i can "kick the tires on" parts of the system while
the rest is in flux ... packages/ might help there. perhaps." The cut is
the ledger claim
`problem-solving-process.kb/design.kb/architecture.kb/the-cut-into-deliverables.md`;
read it. Today `packages/ratchet` is one package and `drive.py` holds
the carry, the launch, the bound, the stall and the bill together, so
nothing enforces the cut.

## What to make

A pure move: no behaviour changes, no test's assertions change. Split
`packages/ratchet` so that import direction enforces the cut:

| package | holds | may import |
|---|---|---|
| `box` | `bin/boxed` (kept at its path or wrapped), the probe, the box tests | nothing of ours |
| `record` | schemas, `tree`, `derive`, `lint`, the read-only git it needs; the commands `status`, `next`, `lint`, `spend`, `runs`, `edits-after-acceptance` | nothing of ours |
| `carry` | what a run may add: the write sets, judging a copy against them, committing what is carried; a command of its own, `carry` (or `ratchet carry`), that takes a copy and an action and prints what would be carried and what dropped, with reasons, changing nothing | `record` |
| `drive` | order, launch (through `box`), bound, stall, bill, lock; `drive`, `checks`; `cases` | `record`, `carry`, `box` |

These names and edges are the sitting's draft; where the code says a
different cut is the natural one, take it and say why. Keep the `ratchet`
command and every subcommand working as now (one entry point that
dispatches is fine), and `uv run cases`, `uv run tripwires`.

Each package: its own `pyproject.toml` in the uv workspace, its own
tests directory holding the tests that need nothing downstream of it,
and one test that pins what it imports (as `test_record_demo.py` now
does for the record). The attack tests go with the package whose claim
they attack. `deliverables/box.md` and `deliverables/record.md` keep
working (a test reruns the record page; keep it green); add
`deliverables/carry.md`, a try-it page for the new `carry` command, on a
demo copy made for the purpose, every command run by you.

## The witness

Before the move, record `uv run pytest packages -q` (expect 319 passed,
20 xfailed) and the list of test ids. After: the same ids pass and the
same ids are expected failures, plus only your new import pins and the
carry page's test; `uv run cases machinery` passes; `uv run ratchet
--root questions lint` prints nothing; black and basedpyright clean;
`uv run cases -n 2` over the role cases as a smoke test (under $2).
Commit in steps that each pass, so a bad step can be dropped.

## Report

Append below (in the clone): the cut as built and where it differs from
the table; anything that would not move cleanly (a cycle, a function
serving two packages) and what you did; test counts before and after;
dollars; the branch's last commit subject.

## Steps

- [x] Clone at repo-root `trash/copies/unit-025`, branch `unit-025`; witness
  before: 322 passed, 20 xfailed (the brief expected 319; three tests were
  added since it was written). Ids kept in the main tree's `trash/unit-025/`.
- [x] 1. `record`: schemas, tree, derive, lint, read-only git, its commands
  (325 passed, 20 xfailed: +3 record pins)
- [x] 2. `carry`: write sets, view, judge, commit what is carried
  (326 passed, 20 xfailed: +1 carry pin)
- [x] 3. `box` and `drive` (the rest of `ratchet`, which goes)
  (328 passed, 20 xfailed: +2 pins; `cases machinery` passes; `lint` silent)
- [x] 4. `carry` command and `deliverables/carry.md`, with its test
  (338 passed, 20 xfailed: +10 page tests; every block also run by hand)
- [~] 5. Paths in pages; witness after; cases smoke run; report
