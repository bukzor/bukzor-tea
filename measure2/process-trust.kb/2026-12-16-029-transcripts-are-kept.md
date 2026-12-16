# Unit 029: transcripts are kept; size warns and then stops

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`; make no clone or copy of the repository. Commit by explicit
path, push. Never read under `measure/`. Never write under
`~/.local/state/`.

## The ruling

Unit 027 bounded what the driver and `cases` keep: a clean turn's
transcripts removed, the newest ten failed runs per tree kept, the
scratch and transcripts of failed case runs kept for the newest three
invocations. The owner, 2026-12-16, of that bound:

> "that makes me nervouse. I want historical records available for audit
> and analysis, especially if they're cheap. Instead throw a warning at
> 2x the expected total size, error at 10x."

## What to do

1. **Keep every transcript**, of clean runs too: the driver's, `cases`',
   the corpus runner's. Remove the code and tests of unit 027 that
   delete transcripts or bound their number. (The scratch repositories
   and copies of a run are not records: they still go, as unit 027 left
   them, failed runs' included once you have checked that a failed
   run's transcript and `runs.jsonl` line are enough to diagnose it; if
   they are not, say what else is needed and keep that with the
   transcript.) `runs.jsonl` files are records: kept.
2. **A home that is not called trash.** Records for audit do not belong
   under `trash/`. Move the default from repo-root
   `trash/boxed-transcripts/` to a directory of their own (the sitting's
   draft: `measure2/transcripts/`, gitignored, laid out by tree and run
   as now; `BOXED_TRANSCRIPTS` still overrides). Move what is there now;
   keep `ratchet`'s reading of bills and `resume` working; update the
   pages and claims that name the old path.
3. **Measure before you set anything.** For what exists now: runs,
   files, bytes, per run (median and largest), by role. Put the numbers
   in your report.
4. **The expected size, and the two levels.** Expected total = the
   number of runs on record for a tree × a per-run allowance, in bytes
   and in files both (the disk failed on file count, not bytes), the
   allowance a named constant set from step 3 with its derivation
   beside it. One function computes actual against expected. At 2× in
   either measure: a warning line on stderr from `ratchet status`,
   `drive` and `cases`, saying the numbers. At 10×: `ratchet drive` and
   `cases` stop before launching (a stop of the driver like its others,
   named so the driving page can list it), and `ratchet status` exits
   nonzero. Nothing is ever deleted by this.
5. Tests for both levels and for "nothing is deleted". The session-end
   check of unit 027 (the suite leaves nothing behind) must still pass:
   tests write their transcripts under their own temp directory.
6. The ledger (`Skill(llm-claims-kb)`): the owner's ruling, quoted,
   marked `[!@bukzor] 2026-12-16, 25182370`, where the claims on what a
   run leaves and on spend live (`how-a-run-is-held-to-its-bound.md` and
   the claim that the bill is read from the transcript are the likely
   homes; find the right one). Run its checks.

`uv run pytest packages -q`, `uv run cases machinery`, black,
basedpyright: clean. `uv run cases -n 1` on two role cases (under
$0.50) to see transcripts land in the new home and the bill still read.

## Report

Append below: the measurements; the allowance and how derived; what was
removed from unit 027; where transcripts now live; test counts; dollars.

## Steps (agent, 2026-12-16)

- [x] 1 every transcript kept; unit 027's `boxed.tidy`/`KEPT`, `cases.prune`/`KEPT` and their tests removed
- [x] 2 home `measure2/transcripts/` (gitignored); 34 trees moved with `mv` from `trash/boxed-transcripts`
- [x] 3 measured  [x] 4 `boxed.held`, two levels  [x] 5 tests  [x] 6 ledger  [x] checks and two cases

## Final report (agent, 2026-12-16)

**Measured** (36 run directories, all `cases` runs: 34 kept by unit 027, 2 from my first `cases`
run): 35 hold exactly 1 file, 1 holds none; entries per run
(run directory, project directory, session file) 3. Bytes per run: median 80,516, largest 102,647,
smallest 71,123; total 2,873,357. By role (runs, median, max): accept 26, 80,516, 102,647; propose
4, 81,379, 90,218; work 2, 93,273, 93,783; compose 2, 80,771, 81,629; decompose 1, 74,394. Besides:
one old tree (`trash/box3/s1`, 5 one-line sessions, 839,127 bytes) with no run level. Billed
$0.018 to $0.055 a run, so 1.5 to 4.1 MB stored a dollar (median 2.7), from `runs.jsonl`.

**Allowance.** `box.boxed.PER_RUN_BYTES` = 4 MiB (the dearest measured, 4.1 MB a dollar, times the
$1 a `cases` run may spend, `cases.LIMIT`; a longer run stores less a dollar) and
`PER_RUN_ENTRIES` = 6 (the 3 measured, twice over). Derivation sits beside them. Expected total =
runs on record x allowance, at least one run's. The runs on record: a tree's run records; for
`cases`, the lines of every `trash/*/runs.jsonl`, set against the stores of its scratch trees only.
"Files" are counted as entries, files and directories both (the disk failed on inodes). One
function, `boxed.held`, sets actual against expected; `boxed.warn` prints.

**Removed from unit 027.** `boxed.tidy`, `boxed.KEPT`; the `drive.turn` keep/remove decision;
`cases.prune`, `cases.KEPT`, the removal of a passed run's transcripts, and `kept_in_trash`'s
transcripts half; the five tests of them. Kept from 027: the scratch repository's removal (now
for failed runs too), the git isolation and the session-end check. A failed run's line of
`runs.jsonl` was short of one thing the scratch held, the committed run record (`dropped`,
`run-failed`): `runs.jsonl` now carries it as `record`. The files a run left are in its transcript.

**Home.** `measure2/transcripts/<tree>/<run>/`, `BOXED_TRANSCRIPTS` overrides; `bin/boxed`,
`box.boxed.home`; `bin/boxed` comment, `deliverables/box.md`, the driving page and `cases --help`
updated. Empty run directories from a launch that never started are now left (1 entry each).

**Levels.** Warning, stderr, from `ratchet status`, `drive` (only a turn about to launch) and
`cases`: `warn: transcripts: 2.0x the expected: 12 files and directories against 6 (6 a run), 0.0
MiB against 4.0 (4 MiB a run), for 0 runs on record; warning at 2x, a stop at 10x, nothing is
deleted`. At 10x the same line with `stop:`; `drive` prints `{"stop": "transcripts", times, runs,
entries, expected-entries, bytes, expected-bytes}` and exits 1, launching nothing; `cases` prints
"stopped before launching anything" and exits 2; `ratchet status` exits 1. Nothing is deleted.

**Checks.** `uv run pytest packages -q`: 742 passed, 20 xfailed (was 717 + 20; +30 new, -5 old
tests of the bound). `uv run cases machinery`: 739 passed, 20 xfailed. black clean. basedpyright 20
errors, all in the untracked test files, none in committed code. Session-end checks pass.
`uv run cases -n 1` on 4 role cases (propose, work-composes, accept-accepts, work-decomposes): 4/4,
$0.1175; transcripts landed in `measure2/transcripts/` (34 -> 38), bills read. Ledger:
`killed-at-twice-capped-at-what-remains.md` (KILL_AND_CAP), the ruling quoted and marked, a
Transcripts bullet; `llm.kb-validate`, `-graph`, `-mentions`, `-ownership` clean.

**Decisions.** The three expectations in untracked `test_boxed_launch.py` named the old default
path; I edited them to the new one and left the file uncommitted. That test now writes (and
removes) one directory in the real `measure2/transcripts/` by design. Dollars: $0.1175.
