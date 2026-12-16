# Unit 030: one launch for every worker

Protocol: `../driver-script.kb/CLAUDE.md`. Work in the main tree,
`measure2/`; no clone or copy of the repository. Commit by explicit
path in steps that each pass, push. Never read under `measure/`.

## Why

Read `../overview.md` sections 4 to 6 and the report of
`2026-12-16-028-can-a-unit-be-launched-like-a-run.md` (the probe: what
worked, with the exact commands, in `process-trust.kb/028/`).

The owner, 2026-12-16: "I'd like to avoid creating things that "need"
deletion"; of a rule that left the worker to choose where scratch goes,
"that's too much responsibility for a haiku agent ... instead, devise a
unconditional policy/process"; "I'd like to not lean that hard on
"instruction", if we can help it"; and "Is there any (easy, cheap) way
to devise "system reminders" sent to boxed agent as it spends? At what
intervals, levels it should be reminded, and what such reminders should
say exactly TBD."

Role runs are held by the box, the carry and the bound. The sitting's
own units (builders, testers, attackers) were held by a page of
instructions, launched through the sub-agent tool, unboxed; they filled
the disk on 2026-12-15 and overran the one cap set on them. The driver
is two things: the **launch** (box, bound, bill, commit of what is
kept) and the **schedule** (which node next, stall). A unit needs the
first only.

## What to make

1. **The cut.** A package `launch` holding what starts one boxed worker
   and ends it: the box invocation, the kill at the bound, the dollar
   cap, the reminders (5), reading the bill, and committing what is
   kept. `drive` keeps the schedule and calls `launch`. A pure move
   where it can be: the same tests pass before and after, an import pin
   for the new package, `launch` importing `box`, `record` and `carry`
   but not `drive`.
2. **Overlay mode in `bin/boxed`** (the probe's finding): the worker
   sees the tree at its real path, writable, over a memory layer that
   ends with the process; one named directory is bound through and is
   all that persists; the tree's `.venv`, `uv`'s Python and what the
   suite needs are readable; `.git` read-only with
   `GIT_DISCOVERY_ACROSS_FILESYSTEM`; no user config, no store. What is
   hidden is given by the launch, not by the worker: a list of paths
   masked with empty directories (for an attacker: the plan, earlier
   attacks, history). `measure/` beside this tree is never visible.
   The existing mode, as `ratchet drive` uses it, is unchanged.
3. **A command for a unit**: `uv run unit DIR --model M --minutes N
   --usd X [--hide PATH ...] [--apply PATCH ...]`, where `DIR` is the
   unit's directory in the tree and holds `brief.md`. It launches one
   headless worker in overlay mode with `DIR` as its directory and its
   cwd; the prompt is `Begin.`; the worker's standing text is one agent
   definition, `.claude/agents/unit.md`, which says only what is true
   of every unit: "You may change anything you can see. Only what is in
   this directory when you stop is kept. Your job is `brief.md`. Write
   `report.md` here before you stop." Plus whatever of
   `driver-script.kb/CLAUDE.md` is still needed once the box holds the
   rest: go through that file line by line and for each rule say in
   your report whether the launch now holds it (and how), or it stays
   as words (and why). `--apply` applies a patch inside the layer before
   the worker starts (for planted defects), unseen by it. When the
   worker ends the command prints one JSON line (how it ended, minutes,
   dollars, files kept), writes a run record beside the transcript, and
   commits `DIR` (not pushes). `--resume` continues the same worker
   with a new message from `DIR/message.md`. No sub-agent tool inside.
4. **A unit that builds** must be able to change `packages/` and have
   it kept, which "only your directory is kept" forbids. The sitting's
   draft: the worker leaves `DIR/changes.patch` (made with `git diff`
   inside the layer; the command can make it for the worker at exit,
   which asks nothing of it), and the command applies that patch to the
   real tree only if `--keep-changes PATHSPEC ...` named the paths it
   touches, refusing the whole patch otherwise, then runs the suite and
   commits, or leaves the patch and says why. Weigh this against
   binding the named paths through writable; choose, and say why.
5. **Reminders.** One table: resource (minutes, dollars) × level (told,
   warn at a fraction, stop), as data in one place, read by the kill,
   the cap and a `PostToolUse` hook the launch gives the boxed worker by
   `--settings` (the probe showed the mechanism and the `--clearenv`
   catch). The hook says nothing until a level is crossed, then one
   line. Levels and wording are the owner's to set: ship a placeholder
   (half, three quarters, and at the told budget; "N of M minutes
   used") and make changing them an edit to the table only. The harness
   already tells a worker its dollars under `--max-budget-usd`; do not
   repeat it. The role runs get the same hook through the same code.
   **The machine is in the table too.** The owner, 2026-12-16, of what
   cost is: "more: filesystem usage, in three flavors: bytes, inodes,
   btrfs metadata / these are comparable to claude quota, as work will
   halt if the "global quota" (the physical allowances) is expended /
   but somewhat less expensive than claude quota, as it just expends
   wall-time (usually) to rectify, not dollars / on the other hand,
   wall-time is the resource we can't make more of". So two kinds of
   row. A worker's own use (minutes, dollars): told, warn, stop, as
   above. A quota shared by everything on the machine (free bytes; free
   metadata and unallocated space as `btrfs filesystem usage` reports
   them, readable without root; entries, where the filesystem counts
   them): the launch reads what is left **before it starts anything**,
   warns below one level and refuses to launch below another, saying
   the numbers, as `bin/boxed` already refuses near the login's expiry.
   On 2026-12-15 the disk had 1 MiB unallocated and metadata 96% used
   for hours before a write failed; a refusal at, say, metadata 90%
   used with nothing unallocated would have stopped the day's damage at
   its start. Set the two levels from what the machine shows now, with
   the derivation beside them; where the filesystem is not btrfs, bytes
   and entries only. The same guard for `ratchet drive` and `cases`,
   through the same code. Unit 029's count of a tree's own records
   stays as it is: that is one consumer's use; this is the shared
   quota. Put the owner's words in the ledger where cost is ordered
   (`what-the-surrogate-may-decide-alone.md` or the spend claim; find
   the right one), quoted and marked. With it, the owner's correction of
   the same day: "claude quotas *can* be refilled via dollars, via the
   "extra credits" flow, and I probably would if my wall-time costs
   would be large enough or i found the paused work high-enough
   urgency". So when a Claude quota runs out the choice between waiting
   and paying is the owner's: the process stops and says so
   (`.claude/must-read.kb/when/blocked-on-the-owner.md`), and never
   chooses.
   Give each row of the table a **scope**, as data: `worker` (minutes,
   dollars of one launch), `tree` (the limit a tree's `drive` already
   holds, of which a launch's cap is what remains), `machine` (the disk
   rows). A row is then: resource, scope, how it is read, levels. Why
   a column and not three pieces of code: `../tripwires.yaml` holds, for
   later, sharing a quota out among sessions and kinds of resource a
   tree defines; with scope as data each is a row and a reader. Build
   neither. Where a launch warns or refuses for what the machine has
   left, write that in a record a tripwire can count (two rows there
   wait on it), and likewise a drive refused as `locked`.
6. **Try it for real**, as the first units launched this way, each
   under $1.50, on the cheapest model that finishes:
   a. a mutation pass on `packages/box` per
      `2026-12-15-026-a-mutation-pass-per-package.md`, restated as a
      `brief.md` (the worker mutates the source in place, since the
      layer forgets it; its new tests come back by item 4);
   b. the same on `packages/record`.
   After each: `git status` clean but for what was kept; the store's
   entry count unchanged; nothing new in `trash/`; the bill read.
   Report what the worker did with the freedom and where it stumbled.
7. A try-it page, `deliverables/launch.md`, as the other pages: every
   command run by you, a test that reruns the page's no-model blocks.
   Ledger (`Skill(llm-claims-kb)`): the claims on what a run can see,
   what writes the tree and how a run is held to its bound now say
   "worker", by dated draft callouts; the owner's three quoted rulings
   above go where they govern, marked `[!@bukzor] 2026-12-16, 25182370`.
   What is put off is in `../tripwires.yaml`, not here; once the two
   records above exist, give those rows real checks in place of `true`.

`uv run pytest packages -q`, `uv run cases machinery`, black,
basedpyright clean; `uv run cases -n 2` over the role cases (under $2)
to see role runs unharmed. $8 cap in all.

## Report

Append below: the cut as built; the choice in 4 and why; the protocol
file line by line (held by the launch / stays as words); what the two
real units did and cost; what a sitting must still do by hand to launch
a unit and read its result; anything that leaves residue.

## Steps

- [x] 1. The cut: `packages/launch` (worker start/kill/cap/bill), `drive` calls it; import pin.
- [x] 2. Overlay mode in `bin/boxed` (`BOXED_OVERLAY`, `BOXED_HIDE`), with box tests.
- [x] 5. The bounds table (`launch/bounds.yaml`), the hook, the machine guard for unit, drive, cases; the held-back record.
- [x] 3. `uv run unit`, `.claude/agents/unit.md`; the protocol line by line.
- [x] 4. Kept changes: `changes.patch` made in the box at exit, `--keep-changes`.
- [x] 6. Two real units (mutation passes on `box`, `record`).
- [x] 7. `deliverables/launch.md` and its test; ledger callouts and rulings; tripwire rows.
- [x] Checks: pytest, `cases machinery`, black, basedpyright; `cases -n 2`.

## Decisions

- Item 4: the patch, not a writable bind. A bind of the named paths
  would put a worker's every edit, a mutant included, into the shared
  working tree as it is made, seen by other sessions and left there if
  the worker is killed. The patch is made in the box at the worker's end
  by the launch (`inbox.sh`), whatever the worker does, and comes back
  whole or not at all, after the suite. Cost: about 40 lines of shell.
- Units live in `units/NAME/`, not beside the briefs: a directory under
  `process-trust.kb/` would load its `CLAUDE.md`, which makes the old
  protocol the worker's.
- The launch imports `box` and `record`, not `carry` (the brief named
  it): the carry's commit forces ignored files in, wrong for a unit's
  directory, so `unit` commits with its own two git commands. The pin
  says `{box, record}` and never `drive`.
- The cut is a move but for three test edits that retarget what they
  patch (`launch.worker.BOXED`, `CLAUDE_TOKENS`) and the one-place
  check of the permission flag, now across every package's source.
- In overlay mode the git directory is under a memory layer of its own,
  not read-only: a sparse index made by `GIT_INDEX_FILE` broke every
  other repository a worker makes (the suite's own), and a layer lets
  git write and forget. Hooks are switched off there.
- The machine guard reads metadata as one number: unused metadata less
  the global reserve plus unallocated over the metadata ratio, since
  either half alone is no danger.

## Final report

> [!DRAFT] agent-authored 2026-12-16, unit 030, vetoable.

### The cut as built

`packages/launch` (imports `box`, `record`; never `drive`, pinned by
`test_launch_imports.py`): `worker.py` (the box command, the kill at
twice the minutes, the dollar cap, the bill from the result or the
transcripts), moved out of `drive.drive` unchanged but for one fix (a
killed run's transcripts were priced one directory too high, so it was
charged its cap); `bounds.yaml` + `bounds.py` (the one table, with a
`scope` column, and its readers); `remind.py` (the PostToolUse hook,
lent into every box at `~/.claude/boxed/`); `inbox.sh` (what runs in
the box around the worker: planted patches, the end-of-run patch);
`unit.py` (`uv run unit`). `drive` and `cases` call `launch`; both run
the machine guard first and give the hook to every role run.
`bin/boxed` gains `BOXED_OVERLAY`, `BOXED_HIDE`, `BOXED_SECONDS`.

### The choice in item 4

The patch; see Decisions. It earned its keep twice: the record worker
was killed with `derive.py` still mutated, and the patch carrying that
mutant was refused whole; the box worker's patch carried files the
host changed while it ran (below), and was refused rather than applied.

### The protocol, line by line

Fifteen rules: the protocol's three (P1-P3) and "Every agent"'s twelve
(E1-E12), in `driver-script.kb/CLAUDE.md`'s order.

| # | Rule | Now |
|---|---|---|
| P1 | The coordinator writes the brief first | In part: `unit` refuses a DIR without `brief.md` and commits it before launch. Its naming: words, the sitting's |
| P2 | Steps, Decisions, Final report; commit; reply with the path | Held: `unit` commits DIR and prints the line; resume is from the transcript, so Steps-for-resuming are moot. Words (`unit.md`): `report.md`, departures, what is unfinished |
| P3 | A later instruction edits the brief; withdraw by stopping | Held: `--resume` with `message.md`; without it a launch is fresh |
| E1 | Read the brief's required reading first | Words: the brief's |
| E2 | Stay inside the file list; never read `measure/` | Held: writes outside DIR are forgotten or come back under `--keep-changes` only; `measure/` is never shown |
| E3 | No run on `questions/`; write nothing there | Writing: held. Launching a model: words (`unit.md`); the lent login could start one, uncounted |
| E4 | Say where plan and judgment differ | Words (`unit.md`) |
| E5 | Document an interface where it is defined | Words: the brief's |
| E6 | Git by named paths; never stash; do not push | Held: the git directory is under a memory layer; the command commits |
| E7 | Python via measure2's workspace; not the root's files | Held: the root is not shown |
| E8 | pytest, black, basedpyright clean | In part: the suite runs before kept changes are committed. black and basedpyright: words, and both kept test files failed them (fixed by hand) |
| E9 | Never end waiting on a background job | Held: nothing outlives the box |
| E10 | Scratch in `trash/`, never `/tmp` | Held, reversed: scratch anywhere is forgotten; `trash/` is not shown |
| E11 | Remove what you put in `trash/`; no clone kept | Held for the disk. Not for memory: the layer is RAM |
| E12 | The brief is the coordinator's | Held: a changed `brief.md` is put back |

Twelve of fifteen are held, eight whole (P2, P3, E2, E6, E7, E9, E10,
E12) and four in part (P1, E3, E8, E11); three stay as words only (E1,
E4, E5). `unit.md` carries the brief's four sentences and two more
(start no model run; report departures).

### The two real units, on haiku

- **box** (`units/2026-12-16-mutation-box`): 12 min told, ended itself
  at 12.09, $0.085. 48 mutants of `bin/boxed` run, 39 killed, 9
  survived: 4 holes it killed with a new file of 4 tests
  (`packages/box/tests/test_boxed_holes.py`), 4 it argued equivalent,
  1 left. It ran out of time before any `boxed.py` mutant and says so:
  `held`/`warn` have no test. Stumbles: inside the box, 7 overlay tests
  fail (a box cannot nest an overlay box under `/var/tmp`), so it
  dropped `-x` and counted only new failures as kills; sound. Its patch
  was refused for files the host changed during its run (the layer lies
  over the live tree, so its end diff showed my edits as its own). Fixed
  in `unit.keep_changes`: each file the tree already holds as the patch
  leaves it is dropped, with a test; through that its file applied and
  the suite passed.
- **record** (`units/2026-12-16-mutation-record`): 12 min told, killed
  at 24.02, $0.196; resumed with a `message.md` for 6 min, done in 0.7,
  $0.248 for the unit. 101 mutants (+4 re-runs), 95 killed, 4 argued
  equivalent, 2 holes plus 2 more found by its first batch, all killed
  by 6 new tests (`test_record_mutation_holes.py`). Stumbles: it threw
  away a whole batch to stale bytecode and reran it; it waited in
  10-minute blocking calls, so the hook (which speaks only after a tool
  call) reminded it at 10 and 21 minutes, not at 6 and 9; it never wrote
  `report.md` before the kill. The resume did, applied its tests, and
  the suite passed.
- After each: `git status` clean but for what was kept; `trash/`
  unchanged; the store's entries the same by name across the record
  unit; across the box unit's window 36690 to 36691, one entry no newer
  than 15:03 by mtime, which the box cannot reach (no host home), so not
  the unit's, and not traced.

### What a sitting types

Write `units/NAME/brief.md`, then
`uv run unit units/NAME --model haiku --minutes N --usd X [--keep-changes PATHS]`;
read the printed line, then `units/NAME/report.md` and `git show`. To
go on: write `units/NAME/message.md`, same line plus `--resume`. By
hand still: choosing the model, minutes and dollars, the paths to keep,
and black/basedpyright on kept files.

### Checks and cost

`uv run pytest packages -q`: 794 passed, 2 xfailed. `cases machinery`:
pass. black clean; basedpyright 0 errors. `cases -n 2` over the eleven
role cases: 20/22, $0.70; the two failures are
`attack-b-resumed-acceptor`, a lint stop, as in all 25 runs before.
Dollars: units $0.34 (smoke $0.003, reminders $0.002 actual / $0.10
recorded before the pricing fix, box $0.085, record $0.248), cases
$0.70; $1.04 in all.

### Residue

- Kept by design, gitignored: transcripts and each unit's record under
  `transcripts/<measure2>/unit-units-*`.
- None on disk outside DIR from any unit. A unit's layer is RAM while
  it runs; a worker that clones the repository many times can fill it.
- The reminder hook speaks only after a tool call; a worker blocked in
  one long call gets no reminder. Not fixed.
- A host edit to a file the worker also changed makes its patch fail to
  apply, and it is refused whole; conservative, not fixed.
- Departure: once, a `grep -r` from the repository root read files
  under `measure/` (nothing matched or was shown).
