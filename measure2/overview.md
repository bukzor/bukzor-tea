# measure2: where it stands, what is in force, and what it is made of

> [!DRAFT] agent-authored 2026-12-16, sitting 25182370, vetoable. A
> snapshot for the owner, written at their request. It holds no state of
> its own: every line points at the file that does. When it disagrees
> with one of those files, the file is right and this is stale.

## 1. What this is for

The owner wants to trust the problem-solving process in this directory
enough to use it on real work, and set the bar: "Show that you've done
your best to prove it untrustworthy and failed." The governing goal:
"If I can get better results with less cost/effort, even if it doesn't
match my vision, I want to do that instead."
(`problem-solving-process.kb/design.md`; `process-trust.md`.)

## 2. Status

### The five deliverables
(`problem-solving-process.kb/design.kb/architecture.kb/the-cut-into-deliverables.md`)

| # | Deliverable | Try it | Tests would notice a regression? | Attacked by a non-builder | Owner tried |
|---|---|---|---|---|---|
| 1 | Box | `deliverables/box.md` | pass interrupted by the disk fault; its tests committed 2026-12-16 (unit 031) | planted box defect NOT caught by the probe | no |
| 2 | Record | `deliverables/record.md` | pass interrupted; its tests committed 2026-12-16 (unit 031) | rounds 1, 2 | no |
| 3 | Carry | `deliverables/carry.md` | yes: 201 deliberate bugs, 50 holes closed (`process-trust.kb/mutation-carry.md`) | rounds 1, 2 | no |
| 4 | Roles | `uv run cases` | n/a (measured by cases and corpus) | acceptor corpus | no |
| 5 | Driver | none yet | pass not done | rounds 1, 2 | no |

None is marked delivered. Suite on `main` (2026-12-16, after unit 031):
745 pass, 2 marked as known failures. The two are the box view's
(`packages/box/tests/test_box_view.py`, `LEDGER_BREAKS`). The other 18
marks were the round 1 attack tests that could only fail on correct
code; they and their marks are deleted, their `test_restated_attack_*`
twins stay. The six test files that stopped agents had left are
committed, clean under basedpyright (0 errors) and black.

### The trust argument
(`process-trust.kb/round-1.md`, `seeds-2.md`, `seeds-3.md`, `acceptor-corpus.md`)

- Round 1: 24 attacks, 21 broke it, 14 silently. All fixed.
- Restated by a non-builder: 13 of 15 held; the 2 that did not are fixed.
- Round 2, live attackers on copies with planted defects: found 6 of 13
  planted, 3 of 6 silent ones (bars were ≥4 and ≤2: inconclusive); and 8
  real breaks, 2 silent. All 8 fixed.
- Acceptor on 49 findings: no finding with a false claim accepted in 96
  runs on unsound items; no sound one refused. (The two accepts of the
  hard tier were of true claims whose check did not show them.) Its one weakness (a true
  claim with a check too weak to show it) is closed by a rule fitted on
  the items that showed it.
- The frozen attack tests noticed 0 of 13 planted defects: old attacks
  are not a net.
- **There has been no clean attack round yet.** The bar is not met.

### Role reliability (model runs; `cases/`)
Accept: 3/3 or 5/5 on every case. Work to a finding, compose, decompose
an underdefined question: 5/5 to 10/10. Two cases sit near 75%: the
proposer adding no answer when its givens cannot settle one, and
decomposing work that costs more than its budget.

### Spend
About $65 of the $120 generic cap in counted model runs. The sub-agents'
own tokens are not counted except round 2's attackers (about $29, over a
$10 cap that could not be enforced). So the true figure is higher and
unknown: the process's own claim that every party's spend is counted is
false of this sitting's units. The owner, 2026-12-16, discounted the
`btfs-metadata-usage` discursion: units 027, 028 and 029 and the cleanups
are outside the $120 (`process-trust.md`, "Expected cost").

### The incident of 2026-12-15
The disk's metadata filled. Causes and fixes: section 4, "No residue".
The store cleanup is another session's
(`~/.claude/sessions.kb/penguin.kb/prune-orphans-from-git-localhost-store.md`).

### Done since the last snapshot
- Unit 027: the suite, the cases and the driver leave nothing behind
  (git isolated; the session fails if they do).
- Unit 028: a unit can be launched like a run; an overlay mode in
  `bin/boxed` is buildable (`process-trust.kb/2026-12-16-028-...md`).
- Unit 029: every transcript is kept in `transcripts/`, warning at twice
  the expected size and a stop at ten times
  (`process-trust.kb/2026-12-16-029-transcripts-are-kept.md`).
- Unit 031 (the tidying): the old attack tests deleted; the six stray test
  files committed; the record of each `cases` invocation kept in
  `transcripts/runs/<time>.jsonl`, the 40 old ones moved there, unit 029's
  count of runs (512) reading them; the paper items below.

- Unit 030: one launch for every worker, cut out of the driver: the
  package `launch`, and `uv run unit DIR` (`deliverables/launch.md`;
  `process-trust.kb/2026-12-16-030-one-launch-for-every-worker.md`). It
  holds twelve of the old handoff protocol's fifteen rules.
- Unit protocol-follows-the-launch: `driver-script.kb/CLAUDE.md` is now
  the frozen records' note, `units/CLAUDE.md` is new, and the sitting's
  agent sends units through `uv run unit`.

### In flight
Nothing is marked in flight here; this snapshot may be stale (see its
header).

## 3. What waits on the owner

- Trying the three pages.
- A boxed run can read the login token and the network is open
  (`.../architecture.kb/skipping-the-permission-check-in-the-box.md`,
  open, theirs).
- Three tripwire rows are stale (`questions/tripwires.yaml`: budgets not
  enforced; lint after the run; edits to an accepted answer).
- About 840 MiB of other sessions' directories in the repo-root `trash/`.
- Section 8's "design" row: the per-run copy and the lent git directory
  replaced by a memory layer and givens as files, after unit 030.

## 4. Policies in force

Each is the owner's ruling unless marked draft. "Where" is its home.

**Trust and evidence**
- The bar: tried to prove it untrustworthy and failed. Where:
  `.../architecture.kb/what-shows-the-process-trustworthy.md`.
- Probe with artificial problems made for the purpose, not the real one;
  test subsystems with synthetic cases; no design where one iteration
  must wait ten minutes. Where: `process-cases.kb/`, `process-trust.md`.
- The process changes only on evidence from a pass, as a claim in the
  ledger; rulings quoted as the owner's, the agent's marked draft.
- Derive, don't stipulate: before a rule, the claims that carry it.
- (draft) A deliverable is delivered when its tests notice planted
  regressions, a non-builder attacked it and failed, and the owner tried
  it; after that it changes only with a failing case first.

**Cost**
- Costs in order: the owner's time, Fable quota, generic quota. The
  sitting decides alone where being wrong is cheap.
  Where: `.../architecture.kb/what-the-surrogate-may-decide-alone.md`.
- Every unit of work goes through `uv run unit` (a brief in
  `units/NAME/`), the cheapest model that can do it; the sitting keeps
  judgment. The Agent tool stays for what the box cannot do, work outside
  `measure2/`.
- `alert` when there is something to show.
- (draft, new) No cost is stated without a measurement.

**Confinement** (for role runs and for units launched by `uv run unit`:
built; for any other sub-agent: not).
Two claims, not one: a run cannot damage what is outside its directory
(T5a, shown by the probe and the box tests); it cannot send out what it
can read (T5b, false as built, the owner's, open)
- A run sees only its view; adds only what its action may add; is killed
  at twice its told budget, capped in dollars, always billed; stalls
  after two runs that leave nothing; one drive per tree.
  Where: `.../architecture.kb/` (`what-a-run-can-see/`,
  `what-writes-the-tree/`, `what-each-action-may-add.md`,
  `how-a-run-is-held-to-its-bound.md`, `when-a-node-stalls.md`).
- `--dangerously-skip-permissions` only inside the box.
- Do not lean on instruction where a mechanism can hold it; a policy a
  worker must follow asks no judgment of it (owner, 2026-12-16; not yet
  in the ledger).

**No residue** (owner, 2026-12-16; partly in the ledger)
- Avoid creating things that need deletion.
- Agents work in a subpath of the one worktree; no clones.
- The suite, the cases and the driver add nothing to the git store and
  leave nothing in `trash/`; the test session fails if they do
  (`process-trust.kb/2026-12-16-027-leave-nothing-behind.md`).
- Records are kept, not bounded by count: warn at 2× the expected total
  size, stop at 10×. Case results are records, not scratch: each
  invocation's `runs/<time>.jsonl` beside the transcripts, in
  `transcripts/`, never in `trash/`.
- The interim rule "a unit removes what it put in `trash/`" is gone: the
  launch replaced it (scratch outside the unit's directory is forgotten).

**Hygiene**
- Never read under `measure/held-out/`. Never print or commit a
  credential file's contents. `rm -r`, never `rm -rf`. Commit by
  explicit path; keep the repository pushed. Several sessions share the
  tree: change only what the task names.

## 5. What it is made of (the ontology as it stands)

- **The tree.** Questions (`q=`) holding answers (`a=`) holding
  sub-questions. Records: question, answer, finding, result, check,
  verdict, notes, need, run record. Givens: a file at a commit, or a
  ruling (root questions only).
- **Actions**, one agent definition each: propose, work, decompose,
  compose, accept.
- **Parties.** The owner. Sittings (this one, on the process; the
  manager, on a problem). Role runs. And, unnamed in the design, the
  sitting's **units**: builders, attackers, testers, runners.
- **Mechanisms.** Box. Carry (write sets, judge, commit). Driver (order,
  launch, bound, stall, bill, lock). Schemas and lint. The rerun of a
  check before an accepted verdict is carried.
- **Instruments.** Tests; cases (a fixture, a role run, a check on what
  it left, N times); the acceptor corpus; attacks; planted defects of
  three kinds (seeds, mutants, unsound corpus items); try-it pages.
- **Registers of what is not yet true.** Ledger claims marked open;
  tests marked as known failures; `known-breaks.md`; tripwire rows; the
  sessions entry's checkboxes; brief reports' "open questions".
- **Bounds.** Told budget, kill at 2×, dollar cap, token limit, stall
  after two, additions capped at 500 files and 4 MiB, records warn 2× /
  stop 10×.
- **Papers.** The ledger; four directories of briefs and reports; the
  trust plan and its claims file; the pages; the sessions entry; the
  occasion pages; the `CLAUDE.md` chain.

## 6. Folds and removals

A fold: two things that are one thing under two names. A removal: a thing
that can go. (Section 7 has the cut, the inverse of a fold.) Each carries
the sitting's decision; section 8 is the table.

**Fold 1. A unit is a run.** Both are an agent of uncertain reliability
given a bounded job, a place to write and things it may see. Role runs
are held by the box, the carry and the bound; units by a page of
instructions, and the units did yesterday's damage and overran the only
cap set on them. One launch for both: "You may change anything you can
see. Only what is in your directory when you stop is kept." The probe
(`process-trust.kb/2026-12-16-028-...md`) found this buildable with one
overlay mode in `bin/boxed`. It retires most of the handoff protocol's
rules, the cleanup rule, and the uncounted spend. Not yet: running units
as questions in a tree, which would use the whole process to build
itself before it is trusted.

**Fold 2. One principle, stated once: a claim holds when someone who did
not make it tried to break it and failed.** It is the acceptor's job on
a finding, the attackers' on the process, the delivered mark's second
condition, and the owner's bar. Four statements, one claim.

**Fold 3. Planted defects measure a checker.** Seeds measure attackers,
mutants measure tests, unsound corpus items measure the acceptor: one
procedure (plant, run the checker blind, count) with three checkers.
One description, one report shape, and the same blindness rules.

**Fold 4. A bound is three levels on a resource: told, warn, stop.**
Time is told at half and killed at 2×; records warn at 2× and stop at
10×; dollars have a cap and, from the harness, a running reminder;
empty runs stall at two. One table of resource × {told, warn, stop,
who is told}, read by one piece of code. Reminders to a running worker
are the "warn" column delivered inside the run.

**Fold 5. Cases, corpus items and tests are one kind**: a fixture and a
check on what was left. A case is a test whose subject is a model run,
so it has a count. The corpus already runs through the cases' code.

**Fold 6. The registers.** Six places hold "known not yet true". For
machinery, the test marked as a known failure is the register that
cannot go stale: `known-breaks.md` then repeats it and can be retired
into those marks, and the three stale tripwire rows are rows a test now
covers.

**Removal 1. The copy and the lent git directory.** With a memory layer in
the box and givens handed in as plain files, the driver makes nothing on
the host per run and the roles lose `git show`. This overturns two
recorded decisions (`what-writes-the-tree/judge-in-the-binds.md`,
`what-a-run-can-see/givens-as-plain-files.md`), made before "no residue"
was a requirement: a design question, not yet decided.

**Removal 2. The first real use is flat** (decided, paper written: `FIRST_USE_FLAT`). Propose, work, accept on one
question, no sub-questions. That is the part measured strong (the
acceptor, the rerun of the check, the carry). Decompose and compose are
the part measured weakest and attacked least; they wait for value shown
(`.../goals.kb/scale-follows-trust.md`).

**Removal 3. The rounds** (decided, paper written: `process-trust.md`, last section). The plan's rounds, bars and seed scoring gave one
inconclusive number for about $30. Per deliverable, the same question is
answered by: tests that notice planted bugs, one non-builder attack, the
owner's own try. The remaining rounds in `process-trust.md` reduce to
one attack per deliverable.

**Removal 4. The old attack tests.** Done (unit 031): twelve files, 18
tests, 18 of the 20 known-failure marks. They asserted the harm had
happened and so could not pass on correct code; each had a restated twin
that passes, and the twins stay.

**Removal 5. The sub-agent tool for units**, once fold 1 is built.

## 7. Cuts

A cut is the inverse of a fold: one name that is two (or more) things,
each needing its own. Seven, from the sitting's reading of the work:

- **`trash/` was three things:** scratch, records, work areas. Scratch
  is removed as it ends; records (transcripts, the record of each
  `cases` invocation) are kept in `transcripts/`; work areas are the
  worktree's own subpaths.
- **The driver is two:** the launch (box, bound, bill, commit of what is
  kept) and the schedule (order, stall). Units need the first only.
- **"Confined" is two:** cannot damage, cannot leak (T5a, T5b in
  `process-trust.claims.md`).
- **"Roles" is four deliverables of different strength** (accept, work,
  propose, decompose and compose; `the-cut-into-deliverables.md`).
- **An attack is two:** a search for breaks, and the test it leaves; the
  test is not a net for other defects (`process-trust.kb/seeds-2.md`).
- **"Spend" is four:** counted model dollars, the sitting's and its
  units' uncounted tokens, the machine, the owner's time.
- **"Trust" is two:** the records are honest; the answers are better than
  one session's (`what-the-trust-argument-does-not-show.md`).

## 8. The sitting's decisions

The owner, 2026-12-16, of the folds and removals above: "Please decide
what to do with your suggetions: implement, design, mothball". The
sitting's decisions:

| Suggestion | Decision | Where |
|---|---|---|
| A unit is a run; the launch cut out of the driver; no sub-agent tool for units | implement | unit 030 |
| A bound is told / warn / stop; reminders inside the run | implement for the launch only; the seven existing bounds stay as built | unit 030 |
| The old attack tests | implement | done, unit 031 item 1 |
| Records out of `trash/` | implement | done, unit 031 item 3 |
| First real use is flat; roles split by action | implement (paper) | `FIRST_USE_FLAT`, `the-cut-into-deliverables.md` |
| "Confined" split | implement (paper) | `process-trust.claims.md`, `RUN_VIEW` |
| Rounds reduce to one attack per deliverable | implement (paper) | `process-trust.md`, last section |
| The per-run copy and the lent git directory replaced by a memory layer and givens as files | design, after unit 030 lands | a design unit |
| One principle stated once (a claim holds when a non-author failed to break it) | mothball | `overview.md` |
| Planted defects measure a checker, as one procedure | mothball | `overview.md` |
| Cases, corpus items and tests as one kind | mothball | `overview.md` |
| The six registers folded | mothball | `overview.md` |
