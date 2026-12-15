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
- [x] 2. `carry`: write sets, view, judge, commit what is carried
- [x] 3. `box` and `drive` (the rest of `ratchet`, which goes)
- [x] 4. `carry` command and `deliverables/carry.md`, with its test
- [x] 5. Paths in pages; witness after; cases smoke run; report

## Decisions

- The cut as built. `box` (`boxed.py`: `BOXED`, the `BOXED_*` names,
  `transcripts`; `bin/boxed` stays at its path). `record` (schemas, tree,
  derive, lint, read-only git, `run_record.py`, `cli.py` with every
  record command and `record-run`). `carry` (`view.py`, `judge.py`: write
  sets, `judge`, `judge_copy`; `commit.py`: `commit`, `stage`, `unstage`,
  formerly `carry`/`uncarry`; `cli.py`: `ratchet carry`). `drive`
  (`drive.py`, `lend.py`, `cases.py`, and `cli.py`, the `ratchet` entry
  point, which adds `checks`, `drive` and carry's subcommand to the
  record's). Each package's `test_*_imports.py` (the record's
  `test_record_demo.py`) pins the edges of the brief's table.
- Off the table: the view goes to `carry`, not the driver: judging needs
  what the run was lent, and the box may import nothing. `lend` and the
  check rerun's timer leave the record's git for `drive`, their one user.
  `record-run` stays in `record`: it writes a record and needs nothing else.
- Most attack tests stay with `drive`: they attack through whole turns on
  `test_drive.py`'s stand-ins. Moved: the pure `judge`/`view` tests and the
  role-definition test to `carry`; the real-box tests to `box`.
- Test directories are no longer packages (four `tests` packages would
  collide): their helpers are on pytest's `pythonpath` and pyright's
  `extraPaths`, so test file names are unique. Split by file:
  `test_cli` (`checks` tests to drive's `test_checks`), `test_carry`
  (`judge` tests to carry's `test_judge`), `test_box` (view tests to
  carry's `test_view`, the real box to box's `test_boxed`). No assertion
  changed; two monkeypatches aim at `carry.judge`; `drive.BOXED` stays the
  driver's patch point. The record pin's last test is restated as
  "imports no other package of ours".
- `bin/boxed` binds the schemas from `packages/record` at the box path
  `packages/ratchet/src/ratchet/schema`, which `questions/CLAUDE.md` names.
- `corpus/accept/{make,run}.py` import the new names (own commit).

## Open Questions

- Move the schemas' path in the box with `questions/CLAUDE.md`, which a
  unit may not write. Stale `packages/ratchet` paths remain in files not
  mine: `first-system.md`, four ledger claims under `architecture.kb/`,
  `process-trust.md`.
- Box tests build their trees with the record's test fixtures
  (`record_trees`, no package import); give the box its own if that
  matters.

## Final report

Witness: before 322 passed, 20 xfailed (319 of them ratchet's, 3
tripwires'); after 338 passed, 20 xfailed. Ids compared by test name: the
same pass, the same are expected failures; added only the four import
pins (+3 rows of the record's) and ten carry page tests; one record pin
renamed. `cases machinery` passes (335, 20 xfailed); `ratchet --root
questions lint` prints nothing; black clean; basedpyright 0 errors.
`cases -n 2`: 19/22 for $0.67, the three misses as on `main` (the
resumed-acceptor attack stops on lint by design; one decompose flake).
The page's blocks were also run by hand with the real `uv run ratchet`:
stdout as shown. Leftover: the owner's git-localhost-store now holds
entries for this clone and its `measure2/trash/try`.
