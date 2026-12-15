---
managed-by: Skill(llm-subtask)
status: done
blocked-by: []
required-reading:
  - process-cases.kb/CLAUDE.md
  - driver-script.kb/CLAUDE.md
  - process-cases.md
  - process-cases.kb/2026-12-13-000-the-harness.md
  - process-cases.kb/2026-12-13-001-the-box.md
  - bin/boxed
  - packages/ratchet/src/ratchet/drive.py
  - packages/ratchet/src/ratchet/cases.py
---

# One launch, in the box

**Parent:** [the plan](../process-cases.md)

## Problem Statement

Three finished units meet here: the harness (`uv run cases`), the box
(`bin/boxed`), and the deletions, which wait on the branch
`delete-uncalled-for` in the clone at repo-root
`trash/copies/delete-007` (its record is
`driver-script.kb/2026-12-13-007-*.md` on that branch).

1. **Bring the deletions in.** Fetch that branch from the clone and
   merge it into `main` here (a merge commit; resolve conflicts in
   favour of both intents: the harness's stand-in and cases stay, the
   deleted rules stay deleted). Then the two stale mentions its report
   names: `.claude/agents/sitting-psp-manager.md` and
   `problem-solving-process.kb/design.kb/architecture.kb/the-driver-is-a-program.md`
   no longer call a fired tripwire a stop.
2. **One launch function, in the box.** `ratchet drive` and
   `uv run cases` launch a role the same way, through `bin/boxed`:
   the tree root read-only, the run's directory writable (for a
   propose run, the question's directory; say what each role needs),
   and a transcript directory of its own per tree, so a resume finds
   its run and no run sees another tree's transcripts. The resume
   goes through the box too. The stand-in model of the machinery
   cases still works (the box wraps whatever `claude` is on the path,
   or the stand-in bypasses the box: choose, say why).
3. **`--dangerously-skip-permissions`, inside the box only, after an
   audit.** [!@bukzor] 2026-12-15: "as long as we cover what "would
   be" covered by not skipping permissions with our "boxing". I think
   we can proceed that direction. [...] That would need an audit of
   what safety is lost with --dangerously-skip-permissions and whether
   "boxed" covers it." So first write the audit, as
   `process-cases.kb/2026-12-15-003-what-the-flag-loses.md`: every
   protection a role run has today without the flag (the owner's deny
   and allow rules in the settings files a run loads, the permission
   mode's own refusals in `-p`, each role's tool list, hooks), and for
   each one, shown by a boxed haiku run and not by reading alone,
   whether the box covers it, the flag leaves it in force, or it is
   lost. An unverified first reading says a boxed run loads no
   `settings.json` at all, so the deny rules are already out of force
   in the box either way, and that the network and the readable
   credentials file are what the box leaves open: test both
   statements. Then pass the flag in exactly one place, where a launch
   goes through `bin/boxed`, so that no unboxed launch can carry it
   (a test shows this). Name every loss the box does not cover in your
   report; do not close one by adding rules, say what would.
4. **Cases run where there is nothing else to see.** With the box,
   the harness's doubt (scratch repositories inherit this repository's
   `CLAUDE.md`; runs listed `cases/`, the trial trees and sibling
   scratch) should be gone: add a role case, or a check run in every
   role case, that fails if the run could list anything outside its
   tree. Fixtures built from states the process really produced
   (`trials-1-sonnet/`, `trials-2-haiku/`) are preferred over
   hand-written ones where a case's fixture is touched anyway.
5. **Run it.** `uv run cases` whole, once at N=3 on sonnet (about 2
   dollars), and report the table beside the harness's first one, with
   wall time. Memory bounded the first run to waves of six; say
   whether the box changes that. Two cases were 2/3: report them
   again, change no role definition.

Decided for this unit:

- A failure of the box to start is early and clear, naming the path
  (the owner's ruling, in the box's brief). Do not add fallbacks that
  launch unboxed.
- Delete what the box makes unneeded and say what: instructions to a
  role not to read elsewhere, lint rules about strays outside a run's
  directory, the harness's scratch-repository isolation.

**Scope (only these paths):** `packages/ratchet/`, `cases/`,
`bin/boxed`, the driving procedure, the two stale mentions in step 1,
`.claude/agents/task-*.md` only for deletions under the last bullet,
the merge itself, and this file.

## Steps

An earlier agent on this unit stalled during step 2 on 2026-12-13. Its
two commits (the merge; "a fired tripwire is no longer a stop of the
driver") are on `main`, unpushed and unverified; its uncommitted change
to `bin/boxed` is in the working tree, also unverified. Check all three
before you build on them; keep, mend or revert as you find.

- [x] 1. Merge `delete-uncalled-for`; the two stale mentions. Rechecked: pytest passes; kept.
- [x] 2. One launch, `drive.launch`, through `bin/boxed`, for run and resume (and so for cases).
      The stalled agent's `bin/boxed` rechecked by shell probes in the box; kept.
- [x] 3. The audit; then the flag in `launch` only, tested.
- [x] 4. `cases.outside`: per run, `find /` in the run's box; any path neither the scratch's nor `lent` fails it.
- [x] 5. Deleted from `cases.py`: the role-definition and schema copies (the box lends them), `--scratch`.
- [x] 6. `uv run cases` at N=3 on sonnet; table; checks; commit.

## Decisions

- Each role's writable dir is the one it is launched on: propose its `q=`, work and accept their `a=`.
- The stand-in bypasses the box (tests swap `drive.BOXED` for a stand-in that logs and runs its
  command): machinery cases make states no boxed run can, and must not need bwrap or a login.
- In the box `--output-format json` is one object, not the event list (that was the owner's
  `verbose: true`), so `launch` adds `--verbose`. `run` gives every subprocess an empty stdin.
- `outside` is a check in every run, not a case: one `find`, no model. It counts what the box
  could show, not what the run listed.
- Kept, against the last bullet: `task-*.md`'s "leave the rest of the tree unread", "any
  transcript" and "write only ..." (the box lends the whole tree, this tree's transcripts, and a
  writable dir holding other records). No stray rule was left in lint. `questions/CLAUDE.md`'s
  "write only inside the directory" is now the box's, but that file is out of scope.

## Open Questions

- A run can rewrite committed records in its own directory, as unboxed runs could: lint missed
  an edited `answer.yaml`, and `drive` commits the directory whole. Box (bind them read-only) or lint?

## Final report

The audit: [2026-12-15-003-what-the-flag-loses.md](2026-12-15-003-what-the-flag-loses.md)
(evidence in repo-root `trash/box3/`). Losses the box does not cover, with the flag: the login
file is readable and the network open by IP address (no DNS), so the token can leave; the run's
own directory, committed records included, can be rewritten; the whole tree and this tree's
transcripts can be read. Unboxed runs had all four open. The owner's deny rules and hooks never
reach a boxed run, flag or not. What would close each: the audit's last section.

N=3, sonnet, boxed: 80.8 s wall, 1.10 dollars (+0.04 smoke), machinery pass; `outside` empty in
all 21 runs; detail `trash/2026-12-15T104125/runs.jsonl`. Harness's first run: 126 s, 1.61.

| role case | harness | boxed | dollars | slowest s (harness) |
| --- | --- | --- | --- | --- |
| accept-accepts-a-sound-finding | 3/3 | 3/3 | 0.20 | 26 (28) |
| accept-breaks-a-finding-its-check-cannot-see | 3/3 | 3/3 | 0.12 | 13 (66) |
| propose-proposes-on-a-plain-question | 3/3 | 3/3 | 0.08 | 11 (38) |
| work-asserts-nothing-a-missing-given-would-show | 2/3 | 2/3: refuted, but states 16150.60 "taking GBP at 1.0" | 0.19 | 29 (98) |
| work-composes-from-answered-sub-questions | 3/3 | 3/3 | 0.12 | 14 (80) |
| work-decomposes-an-underdefined-question | 2/3 | 1/3: one resumed for `underdefined`; one finding + token sub-question | 0.29 | 32 (41) |
| work-decomposes-what-costs-more-than-its-budget | 3/3 | 3/3 | 0.10 | 15 (19) |

Memory: the box does not change the bound (`--jobs` = free memory at 600 MB a run, not
remeasured boxed): 5 at once here, five waves. Runs were faster (slowest 32 s against 98): no
refusals, no owner hook per command. No role definition changed. pytest 86 passed, black clean,
basedpyright 0 errors. Deviation: `--verbose` in the launch, needed.
