# Convergence on the proved kernel

> [!@bukzor] 2026-12-02, sensatim: the destination is the state of
> `merged/mealy-lake-project`; get there by small steps, not monolithic work.

> [!DRAFT] the route below is agent-authored 2026-12-02, vetoable.

## Distance (measured 2026-12-02)

- `main`: one file, `MealyKernel.lean`, 402 lines, 25 theorems, 34 `sorry`. It
  runs under a bare `lean`.
- Branch: nine modules under `Mealy/`, about 650 lines, 35 theorems, one `sorry`
  (`decEquiv_correct`), built by Lake on the same toolchain.
- Already converged: `Ty`, the `Machine` name, `run` executing, the test library
  split off, the docs.
- Remaining: the `sorry`s (this plan), then the file split and the Lake project
  (a later plan).

## Route

Each step removes the `sorry`s of some sections of `MealyKernel.lean` by porting
from the branch. The file stays single and keeps passing a bare
`lean MealyKernel.lean` after every commit, so each step is reviewable alone.
The steps share the file, so they run in sequence.

- [x] [definitions: sections 1, 2, 4](convergence.kb/2026-12-02-001-definitions.md)
- [x] [equivalence: section 5](convergence.kb/2026-12-02-002-equivalence.md)
- [x] [laws: section 6](convergence.kb/2026-12-02-003-laws.md)
- [x] [normal form and passes: sections 7, 8](convergence.kb/2026-12-02-004-normalize-passes.md)

## Route, part 2: the layout

The proofs are ported. What remains is the branch's shape, and then the tests
the branch names but does not have.

- [x] [Lake project around the single file](convergence.kb/2026-12-02-005-lake-skeleton.md)
- [x] [split into modules](convergence.kb/2026-12-02-006-split.md)
- [x] [cost model and checked passes](convergence.kb/2026-12-02-007-cost-checked.md)
- [x] [test library](convergence.kb/2026-12-02-008-test-library.md)

Not in this plan:

- Section 10 (exporters, D-013).
- Laws the branch does not have (the monoidal structure of `∥`, retiming across
  a stateful machine).
- Proving `decEq_correct`; writing `dropDeadReg` and `minimize`.

## Success criteria

- `lake build` and `lake test` pass on the pinned toolchain.
- `git diff merged/mealy-lake-project -- Mealy/ Mealy.lean` shows only
  differences a handoff file accounts for.
- Every law's status in `docs/laws.md` matches what was run.
- `prettier --prose-wrap always --check` passes on every `.md` here.

## Record

Closed 2026-12-02 on the user's review. Commits `ccf32e8..a1f4922`; the handoff
files are in `git log -- convergence.kb/`.
