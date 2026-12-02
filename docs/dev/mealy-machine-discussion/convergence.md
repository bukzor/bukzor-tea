# Convergence on the proved kernel

> [!@bukzor] 2026-12-02, sensatim: the destination is the state of
> `wip/mealy-lake-project`; get there by small steps, not monolithic work.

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

Not in this plan:

- Splitting the file, pinning the toolchain, adding `lakefile.toml`.
- Type-checking `MealyKernelTest.lean`, which needs the Lake project.
- Section 10 (exporters, D-013).
- Laws the branch does not have (the monoidal structure of `∥`, retiming across
  a stateful machine).

## Success criteria

- `lean MealyKernel.lean` exits 0 and still prints `"0 0 1 0 0 1 1"`.
- Its only `sorry`s are section 10's and any the branch also leaves open.
- Every law's status in `docs/laws.md` matches what `lean` checked.
- `prettier --prose-wrap always --check` passes on every `.md` here.
