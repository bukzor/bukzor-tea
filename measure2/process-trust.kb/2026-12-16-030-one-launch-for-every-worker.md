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
- [~] 6. Two real units (mutation passes on `box`, `record`).
- [x] 7. `deliverables/launch.md` and its test; ledger callouts and rulings; tripwire rows.
- [ ] Checks: pytest, `cases machinery`, black, basedpyright; `cases -n 2`.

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
