# Report: mutation pass on `packages/record` (unit 2026-12-16-mutation-record)

## Where I departed from the brief, and why

- **Test command.** `uv run pytest` cannot run here: from the measure2 root and from `packages/record`, uv tries to build `record` and fetch hatchling from pypi, and there is no network. I ran `measure2/.venv/bin/python -m pytest packages/record -q -p no:cacheprovider` instead (pytest 9.2.0; `record` imports from `packages/record/src`, checked). Same tests.
- **Bytecode.** My first batch used the in-tree `__pycache__`. Afterwards the unmutated suite failed 41 tests, which was stale bytecode, not the source. That batch is discarded. The runner now gives each mutant its own `PYTHONPYCACHEPREFIX` and checks the unmutated suite is green first.
- **Step 1 ordering.** I read every source file before any mutation. I did not write the behaviour list to a file first; `mutants.py` (written before the first mutation) encodes it. The list below is my reading of the sources.
- **Mutant count and spread.** 101 mutants: derive 42, lint 23, tree 15, cli 10, git 4, run_record 3, isolated_git 3, schemas 1. The schema file is small and got one mutant; I did not weight it further.
- **Partial pre-test run.** The run of the suite without my new file (`PRE_HOLES=1`) was cut off after 15 mutants (`pre_holes.tsv`). I could not complete it in the time left.
- **Not run:** `uv run cases`, `claude`, `ratchet drive`.
- **Not finished:** the source tree at the end is as committed. `changes.patch` holds the test file and an earlier `derive.py` mutant; I did not reapply the mutant. I reapplied only the test file, as instructed.

## Step 1: behaviours the claims rest on

- **answer_state (derive.py).** `broken` verdict wins. `holds` = valid `accepted` verdict and valid `supported` finding. `fails` = valid `accepted` and valid `refuted`. A finding or verdict that does not parse or fails its schema counts as absent. Otherwise `worked` (finding, no verdict), `decomposed` (sub-questions, no finding), else `proposed`.
- **question_state.** Answered iff some answer holds.
- **ready / next.** `propose` only if no live answer (`proposed`, `decomposed`, `worked`). `accept` on `worked`; `compose` on `decomposed` once every sub-question is answered; `work` or `decompose` on `proposed`, `decompose` only when `result-form` is null. Nothing beneath `holds`, `fails`, `broken`.
- **stalled.** The last two runs of a role on a node have `saw` equal to the node's current digest. Runs are ordered by number, not name.
- **spend.** Limit = last row of `spend-limit.yaml`, its first unit. Amounts must be finite, non-negative, not bool. `uncosted` = records with no `billed.dollars` or marked `uncosted: true`. `remaining` = limit − spent.
- **lint rules.** `record` (schemas; run role must be held by its directory; each directory has its own record). `shape` (q/a alternation). `finding-evidence` (executable `check`, `result.json`). `underdefined` (answer with finding has every sub-question answered). `verdict-runs` (work and accept runs; no agent in both). `givens` (commit and path exist; answer given must hold; ruling only in a root question).
- **schemas.** Verdict `accepted` requires `check-exit: 0`; finding enum is `supported`/`refuted` only; run schema requires fields and forbids extras; numbers finite.
- **Reads from HEAD.** `tree.committed` and `cli.run` read HEAD, never the working tree. `git.committed_files` reads blobs of mode 100644/100755/120000. `edits-after-acceptance` uses `git log --diff-filter=MDT`.
- **digest.** Covers paths, modes, contents; run records left out.

## Mutants: results

Final batch (`results.tsv`, the trusted one; baseline green first): 101 mutants.
- **Killed:** 95 (by the suite as it stood at the start of that batch, which already contained my holes file).
- **Survived:** 6, of which 4 are equivalent (below) and 2 are holes (I01, I03), fixed by new tests and killed in a re-run.

Equivalent, set aside:
- **D03** (`accepted` with `finding is not None` → fails): finding is only `supported`/`refuted` after schema validation, so `refuted` is the only case reached.
- **D07** (`worked` when a finding exists, drop the no-verdict test): with a valid verdict (`accepted` or `broken`) and a valid finding, the earlier branches always decide.
- **D08** (`decomposed` without the no-finding test): same reason; a valid finding is always caught by the earlier `worked`/`holds`/`fails`/`broken` branches.
- **D39** (`record.get("tokens", 0)`): a missing `tokens` is 0 either way.

Holes (survived, now killed by new tests):
- **D32.** `dollars()` treats a `billed` mapping with no `dollars` as zero and so not uncosted. Killed by `TestUncostedIsTheRunsWithNoDollars` in the new file. The control test with dollars present passes.
- **L17.** `field(own)` is checked against `files` not `records`, so an unparseable `question.yaml` also reports "has no question.yaml". Killed by `TestAnUnparseableRecordIsReportedOnlyAsUnparseable`, with a control test for a missing `question.yaml`.
- **I01.** `kept_in_trash` matches invocation names with `search` not `fullmatch`. Killed by `TestWhatIsKeptInTrashIsOnlyInvocationNames`.
- **I03.** `added` crashes when the store vanishes after the snapshot. Killed by `TestAddedWithNoStoreIsNothing`.

Claims affected by survivors: none remain. The four equivalents are not behaviour differences under the schemas.

Killed-at-once count: I cannot give it exactly. The partial pre-test run covers only 15 mutants (D01–D15 area; all killed by the existing suite). For the other 86, the final batch's first-failing-test tally shows only D32 and L17 were first caught by the new file. So the other mutants were killed by existing tests, except that the new file's later tests could in principle have caught some after an earlier failure. I did not separate them.

## Tests added

`packages/record/tests/test_record_mutation_holes.py` (6 tests, all passing on unmutated source; full record suite 359 passed):
- `TestUncostedIsTheRunsWithNoDollars`: 2 tests (billed without dollars is uncosted; with dollars is costed).
- `TestAnUnparseableRecordIsReportedOnlyAsUnparseable`: 2 tests (one problem, "does not parse"; control: missing question gives "has no question.yaml").
- `TestWhatIsKeptInTrashIsOnlyInvocationNames`: 1 test.
- `TestAddedWithNoStoreIsNothing`: 1 test.

The file was restored from `changes.patch` after the environment reset, and the suite was rerun against it.

## Things in the source I think are wrong (not fixed)

- `lint.py` header and `derive.py` (`ROLE` comment) refer to `carry.judge.WRITE_SETS`, which is not in `packages/record`; the reference is stale here.
- `derive.answer_state` docstring says "the first state of the plan's table", which is not in this package.
- `isolated_git.py` (I03 area): `added` with no store returns `[]` only when the store was absent at snapshot time; a store removed mid-run raises. Probably acceptable, but the code does not say so.

## Other state

- `results.tsv` (final batch, rewritten from scratch, then appended with the re-runs of D32, L17, I01, I03 after their tests were added) and `pre_holes.tsv` (partial) are in this directory, with the runner `run_mutants.py` and `mutants.py`. The discarded first batch is not in either file.
- Untracked files in the repo that are not mine (corpus, trials, `process-trust.kb/mutation-*.md`, `result.json`) were already there.
- The source tree at stop: `git status -- packages/record/src` is empty; nothing under `src` is mutated.
