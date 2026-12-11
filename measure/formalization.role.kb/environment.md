# Environment: what bites

- A session's shell may not have the repository's direnv environment: its
  tool shells are non-interactive and keep what the launching process had.
  Check `echo ${PYRIGHT:-unset}`. Where it is unset, prefix with
  `direnv exec .`: `direnv exec . pyright --version` must say basedpyright.
  A bare `.venv/bin/pyright` is then stock pyright, which ignores the "all"
  setting, so its clean run proves little.
- `direnv exec . recertify measure/formalization.md` reruns every certified
  claim; it runs `uv run pytest` in `measure/formalization.certification.d/`,
  which has its own `pyproject.toml`, `uv.lock` and `.venv`.
- The commit hook is `packages/git-hooks/pre-commit`, symlinked into
  `.git/hooks`. It runs black and pyright over the commit's own paths, only
  under `packages/` and `measure/formalization.certification.d/`, and sets
  `PYRIGHT=basedpyright` itself. It is not the hook `pre-commit install`
  writes, which stashes every agent's unstaged work.
- Git: several agents share one index. `git commit-files PATHS -- -m MSG`
  always; a new file is `git add -- PATH` first; never a bare commit, never
  a stash. `git push origin main` pushes whatever peers have committed too.
- `judged.tsv` is a snapshot: `uv run python snapshot_judged.py REVISION >
  judged.tsv` in the certification directory. It was taken at d699461.
  Retake it when `design-scorer` commits new columns or files a new pair; a
  new pair also needs its blind counts in the four count files.
- Breaking a check on purpose: `sed` one line of the model into a copy under
  `trash/simple-f11n/mutants/NAME/tests/`, run `uv run pytest --rootdir
  .../NAME -c /dev/null` on the copy from the certification directory, and
  require a failure. A mutation that survives wants an assertion.
- Scratch is `trash/simple-f11n/` (ignored by git): the sub-agents' briefs
  and reports under `briefs/`, the blind copies of the pairs under `blind/`,
  the cone explorations `cone_*.py`.
- The blind pass lives outside this repository, at
  `~/claude/blind/simpler-formalize-2026-12-10/`: `formalize-simpler.md` (the
  approved model and the tooling theory; staged there, never committed) and
  `formalize-simpler.compared.md`.
