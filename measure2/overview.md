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
| 1 | Box | `deliverables/box.md` | pass interrupted by the disk fault; tests written, uncommitted | planted box defect NOT caught by the probe | no |
| 2 | Record | `deliverables/record.md` | pass interrupted; tests written, uncommitted | rounds 1, 2 | no |
| 3 | Carry | `deliverables/carry.md` | yes: 201 deliberate bugs, 50 holes closed (`process-trust.kb/mutation-carry.md`) | rounds 1, 2 | no |
| 4 | Roles | `uv run cases` | n/a (measured by cases and corpus) | acceptor corpus | no |
| 5 | Driver | none yet | pass not done | rounds 1, 2 | no |

None is marked delivered. Suite on `main`: 717 pass, 20 marked as known
failures (the count includes six uncommitted test files).

### The trust argument
(`process-trust.kb/round-1.md`, `seeds-2.md`, `seeds-3.md`, `acceptor-corpus.md`)

- Round 1: 24 attacks, 21 broke it, 14 silently. All fixed.
- Restated by a non-builder: 13 of 15 held; the 2 that did not are fixed.
- Round 2, live attackers on copies with planted defects: found 6 of 13
  planted, 3 of 6 silent ones (bars were ≥4 and ≤2: inconclusive); and 8
  real breaks, 2 silent. All 8 fixed.
- Acceptor on 49 findings: no finding with a false claim accepted in 96
  runs on unsound items; no sound one refused. Its one weakness (a true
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
false of this sitting's units.

### The incident of 2026-12-15
The disk's metadata filled. Causes and fixes: section 4, "No residue".
The store cleanup is another session's
(`~/.claude/sessions.kb/penguin.kb/prune-orphans-from-git-localhost-store.md`).

### In flight
Unit 029: every transcript kept, in a home not called trash, with a
warning at twice the expected size and a stop at ten times
(`process-trust.kb/2026-12-16-029-transcripts-are-kept.md`).

## 3. What waits on the owner

- Trying the three pages.
- A boxed run can read the login token and the network is open
  (`.../architecture.kb/skipping-the-permission-check-in-the-box.md`,
  open, theirs).
- Three tripwire rows are stale (`questions/tripwires.yaml`: budgets not
  enforced; lint after the run; edits to an accepted answer).
- About 840 MiB of other sessions' directories in the repo-root `trash/`.
- Section 6: which folds and cuts to take.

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
- Every unit of work goes to a sub-agent, the cheapest that can do it;
  the sitting keeps judgment.
- `alert` when there is something to show.
- (draft, new) No cost is stated without a measurement.

**Confinement** (for role runs: built; for the sitting's units: not yet)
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
  size, stop at 10×.
- Interim, to be replaced by the launch (section 6, fold 1): "a unit
  removes what it put in `trash/`" (`driver-script.kb/CLAUDE.md`).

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

## 6. Folds and cuts

A fold: two things that are one thing under two names. A cut: a thing
that can go.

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

**Cut 1. The copy and the lent git directory.** With a memory layer in
the box and givens handed in as plain files, the driver makes nothing on
the host per run and the roles lose `git show`. This overturns two
recorded decisions (`what-writes-the-tree/judge-in-the-binds.md`,
`what-a-run-can-see/givens-as-plain-files.md`), made before "no residue"
was a requirement: a design question, not yet decided.

**Cut 2. The first real use is flat.** Propose, work, accept on one
question, no sub-questions. That is the part measured strong (the
acceptor, the rerun of the check, the carry). Decompose and compose are
the part measured weakest and attacked least; they wait for value shown
(`.../goals.kb/scale-follows-trust.md`).

**Cut 3. The rounds.** The plan's rounds, bars and seed scoring gave one
inconclusive number for about $30. Per deliverable, the same question is
answered by: tests that notice planted bugs, one non-builder attack, the
owner's own try. The remaining rounds in `process-trust.md` reduce to
one attack per deliverable.

**Cut 4. The old attack tests.** Sixteen of the 20 known-failure marks
are round 1 tests that assert the harm happened and so cannot pass on
correct code. Each has a restated twin that passes. They can go.

**Cut 5. The sub-agent tool for units**, once fold 1 is built.
