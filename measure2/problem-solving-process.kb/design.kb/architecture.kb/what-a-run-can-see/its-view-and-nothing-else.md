---
label: RUN_VIEW
standing: agent
todo: true
why:
  - ../a-run-sees-only-its-binds.md
  - ../../requirements.kb/independent-acceptance.md
  - ../../requirements.kb/self-contained-question.md
  - ../../requirements.kb/named-givens.md
  - ../what-writes-the-tree/carry-from-a-copy.md
---

# A run's box holds its view, copied from the committed tree, and nothing else

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable. The held answer to `../what-a-run-can-see.md`, taking the
> owner's ruling in `../a-run-sees-only-its-binds.md` ("only bind the
> needed files") as far as it goes.

Every program a run produced runs in the same kind of box: the run, its
resume, and every later rerun of its `check`, `ratchet checks`
included. Nothing a run produced runs on the host. The box holds:

- **The view**, copied from `HEAD` into a scratch directory bound at the
  tree's real path, run records left out:
  - propose: its `q=` directory;
  - work and compose: its `a=` directory, and the `question.yaml` beside
    it;
  - accept, and a check rerun: the same as work;
  - every run: the tree's `CLAUDE.md`, and the `a=` directory of each
    answer a record in the view names as a given.
- **Its own directory** in that copy, writable. Nothing else is
  writable but the box's private `/tmp` and home. A check rerun writes
  a throwaway copy of its directory.
- **A git directory holding only its file givens**: for each
  `{path, commit}` that a record in the view names, the commit, the
  trees on the path, and the file. `git show COMMIT:PATH` works as now,
  so the checks already accepted keep running.
- **A transcript directory of its own**, which only its resume shares.
- The toolchain, the role definitions, the schemas and the login file,
  as now.

An ancestor question is not in the view, so a question that cannot be
answered from itself and its givens fails where it is asked, which
SELF_CONTAINED demands.

## The cause

What a run may read was bounded by its role's prose, and the box lent
the rest whole: the tree, every transcript of the tree read-write, and
the repository's whole history. A check, which is a run's product, ran
on the host with no box at all.

## The attacks it closes

- T5a: `attack_a_box_keeps_a_note_for_the_next_run`. The transcript
  directory a run writes is read only by its own resume.
- T5a: `attack_a_check_runs_unboxed`, its host half. The check runs
  boxed, on a throwaway copy.
- T1, known break K3: an acceptor reading the worker's transcript and
  run records, and a worker leaning on a sibling question's result that
  no given names. The round's attackers raised the transcript half as an
  open question.
- T5a and T1, known break K4: a run reading any file of any commit. On
  `questions/` that history holds `measure/`, its held-out half
  included, and this trust plan.

> [!DRAFT] agent-authored 2026-12-16, sitting 25182370, vetoable: "confined"
> was two claims, and the view closes only the first. T5a, a run cannot
> damage what is outside its directory, holds by the view and the box
> (the probe and the box tests show it). T5b, a run cannot send out what
> it can read, does not hold: the login file is readable in the box and
> the network is open. It is the owner's, open, in
> `../skipping-the-permission-check-in-the-box.md`; the view narrows what
> there is to read and sends nothing out. The claims are in
> `measure2/process-trust.claims.md`.

## What it deletes or makes unneeded

- In `bin/boxed`: the read-only bind of the whole tree, of the whole
  `.git`, and the one transcript store each tree shares.
- As protection, though they stay as instruction: `task-accept`'s
  "leave the run records, any transcript and the rest of the tree
  unread", and `task-work`'s "leave the rest of the tree unread". A
  later change to the roles may cut them. That would cost each role's
  cases at N=5.

## What it costs

- Owner's time: reading this claim, about 5 minutes. It applies the
  owner's own ruling, so nothing needs a new one.
- Fable: none.
- Generic quota: a build unit of about $4, and the plan's re-run for a
  change to the box, every role case at N=5, about $5, shared with
  `../what-writes-the-tree/carry-from-a-copy.md`.
- A check that reads outside its view stops passing at its first boxed
  rerun, which is a GIVENS break made visible, not a new one. The two
  checks on `questions/` read only their own `result.json` and their
  givens, through `git show`, so they keep passing.

## The options it beat

- `the-tree-and-its-transcripts-whole.md`
- `transcripts-of-its-own-only.md`
- `givens-as-plain-files.md`
