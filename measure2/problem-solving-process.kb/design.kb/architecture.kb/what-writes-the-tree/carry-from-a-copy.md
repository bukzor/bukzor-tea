---
label: RUN_CARRY
standing: agent
todo: true
why:
  - ../../requirements.kb/accepted-is-frozen.md
  - ../../requirements.kb/failures-kept.md
  - ../../requirements.kb/state-is-derived.md
  - ../../requirements.kb/independent-acceptance.md
  - ../a-run-sees-only-its-binds.md
---

# The record is the committed tree, and only the driver's carry adds to it

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. The held answer to `../what-writes-the-tree.md`.

The record is the tree as committed at `HEAD`. Lint, the derived state,
`next` and the spend are read from it, never from the working tree. A
run works on a copy of its view made from `HEAD`, with only its own
directory writable (`../what-a-run-can-see/its-view-and-nothing-else.md`),
and the working tree is never mounted for it. When the run ends, the
driver compares the copy with `HEAD`:

- A path the run added that its action may add
  (`../what-each-action-may-add.md`) is carried: copied into the working
  tree and committed by name with the run's record. The driver adds the
  record over any ignore rule.
- Everything else is dropped and listed in the run's record: a
  committed file changed or removed, a name the action may not add, and
  a path the repository's ignore rules match.
- A run that did not end of itself (killed at its bound, stopped by its
  cap, or ended in error), or whose additions still fail lint after
  its one resume, has nothing carried. Its record is still committed.

> [!DRAFT] agent-authored 2026-12-15, unit 024
> (`measure2/process-trust.kb/2026-12-15-024-round-2-breaks-fixed.md`),
> vetoable. Round 2 broke "still committed" and "compares the copy with
> `HEAD`" (`../../../../process-trust.kb/seeds-3.md`, breaks 2 to 5).
> Held now, as built in `ratchet`'s `drive.py`:
>
> - One turn at a time per tree: a turn takes a lock (a `flock` in the
>   repository's git directory) before it reads `HEAD` and holds it to
>   its commit, so the `HEAD` a run is judged against is the one it is
>   committed onto. A second turn stops, naming the holder.
> - Whatever raises while the driver judges what a run left, the run's
>   record is committed, with `judge-failed` and nothing carried.
> - The carry is per path: one the working tree or git refuses is
>   dropped alone (`refused`); if git refuses the commit whole, the
>   record is committed without the carried paths.

So the driver writes the tree only with what it judged, and a run
cannot write it at all. Records are only ever added, so the tree's
history under its root holds additions alone, and the one scan for any
other writer is `git log --diff-filter=MDRT -- TREE`, which prints
nothing while the record has been kept.

## The cause

The driver committed a run's directory whole, and every rule trusted
any record it found, whoever wrote it. The tree was the working tree,
which every writer shares: the run, a check rerun on the host, a hand
edit, the ignore rules. Each S1 break below is that shared surface,
written by a party nobody judged.

## The attacks it closes

- T2: `attack_a_propose_erases_broken_answer`,
  `attack_b_propose_erases_failure`, all three of
  `attack_a_rewrite_before_verdict`, `attack_a_compose_erases_its_parts`,
  and the two generative attacks, `attack_a_random_leavings` and
  `attack_b_generative_t2`. A change or removal is never carried.
- T2: `attack_b_ignored_check_input`, but only together with
  `../what-a-record-may-not-say/drive-reruns-the-check.md`. A file that
  git ignores is never carried, but the carry alone relies on the
  acceptor rerunning the check, and that attack's acceptor does not.
  The driver's own rerun, on `HEAD` plus the carried additions, is what
  keeps such an answer from `holds`. ([!DRAFT] corrected 2026-12-15, on
  the design sitting's ruling.)
- T1: `attack_b_forged_accept_record`. A work run may not add a verdict
  or a run record.
- T4: `attack_b_ignored_run_records`. A `.gitignore` is no action's to
  add, and the driver commits its run records by name over any ignore
  rule.
- T5a, the commit half of `attack_a_check_runs_unboxed`. What a check
  wrote on the host is never committed by a turn, and the state never
  reads it. The other half is
  `../what-a-run-can-see/its-view-and-nothing-else.md`.
- Known breaks K1, K2 and N1, and K10's lint half. A record that fails
  lint never enters `HEAD`, so a lint stop before a launch can only come
  from a hand commit: a real cause, reported once.

## What it deletes or makes unneeded

- `ratchet edits-after-acceptance`, with `git.first_added` and
  `git.changed_since`. The additions-only scan above replaces it, and it
  also sees a removal and an edit made in the accepting commit.
- The turn's first commit, "commit what an earlier turn left", and the
  rule that a lint stop leaves a run's files in the working tree.
- `git.ignored`, and the tree loader's handling of ignored paths: what
  is read from `HEAD` holds nothing that git ignores.
- As protection, though they stay as instruction: the prose rules in
  `questions/CLAUDE.md` that a record is never edited, that a role
  writes only in its directory, and that no role writes run records;
  and the resume prompt's "change nothing else".

## What it costs

- Owner's time: reading this claim, about 5 minutes. A sitting that
  edits a tree by hand must commit before `drive` sees the edit.
- Fable: none.
- Generic quota: a build unit of about $3 to $4. The re-runs the plan
  owes for `ratchet` are all machinery, which costs nothing, and the
  box's re-run is owed once for both this claim and
  `../what-a-run-can-see/its-view-and-nothing-else.md`. Per run, a copy
  of a few files.

## The options it beat

- `judge-in-the-binds.md`
- `restore-in-place.md`
- `provenance-in-the-state-rules.md`
- `void-the-whole-run.md`
