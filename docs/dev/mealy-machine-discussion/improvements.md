# Improvements, round 2

> [!DRAFT] agent-authored 2026-12-02, vetoable.

Improve the existing sketch and docs. Do not implement the roadmap in
`CLAUDE.md` ("Next steps"): no Lake project, no proofs, no test harness.

## Candidates

Chosen:

- **Make the sketch run.** `import Plausible` blocks a plain `lean` check, and
  the sorried `Ty.denote` instances block `#eval`. Fixing both lets the running
  example of `docs/background.md` exist in Lean and be evaluated. Closes all
  four "Known issues" in `CLAUDE.md`.
- **Audit the three reference docs.** `tooling.md`, `project-factorization.md`
  and `background.md` predate D-014 and the goal ruling; the factorization doc
  is still a saved chat turn in the first person.
- **Rename `M` to `Machine`.** One letter names the central type, and every doc
  must explain it.

Not chosen, and why:

- **Cost model as a parameter (O-005).** A design change, not an improvement to
  what exists. Stays open.
- **State the laws marked "only needs writing down"** (monoidal structure of
  `∥`, retiming across a stateful machine). Cheap, but new content; next round.
- **Port proofs from `wip/mealy-lake-project`.** Implementation.

## Waves

Wave 1, parallel (disjoint files):

- [x] [runnable sketch](improvements.kb/2026-12-02-001-runnable-sketch.md)
- [x] [reference docs audit](improvements.kb/2026-12-02-002-reference-docs-audit.md)

Wave 2, after both:

- [x] [rename `M` to `Machine`](improvements.kb/2026-12-02-003-rename-machine.md)

## Success criteria

- `lean MealyKernel.lean` exits 0 with a bare toolchain, and its `#eval` of the
  detector prints the trace given in `docs/background.md`.
- No doc contradicts D-014 or the goal note in `CLAUDE.md`.
- `prettier --prose-wrap always --check` passes on every `.md` here.

## Record

Closed 2026-12-02 on the user's review. Commits `c87e4b9..2bbcf44`; the handoff
files are in `git log -- improvements.kb/`.
