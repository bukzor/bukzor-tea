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
