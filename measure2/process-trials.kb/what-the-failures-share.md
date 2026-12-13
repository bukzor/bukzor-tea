# What the failures so far share

> [!DRAFT] agent-authored 2026-12-13, vetoable. A finding, not a handoff:
> unit [`2026-12-13-006-what-the-failures-share.md`][brief] wrote it. It
> changes nothing; section 4 recommends.

The window is from `ratchet drive`'s first build (a7e2b56f, 12:36) to
e72abc1b (15:04). The sources are every handoff in `driver-script.kb/` and
`process-trials.kb/`, `round-1.md`, the Stops tables, `git log` of
`measure2/` for the day, the `verdict:` claims in
`problem-solving-process.kb/design.kb/`, and four more read for this
finding: the run and manager transcripts under `~/.claude/projects/`, file
times on disk, a cost table from `claude-tokens | claude-tokens-cost`, and
trees of its own under repo-root `trash/failures-share/`
(`verify.sh`, its output `verify.out`). No model was launched; `claude` there
is a stand-in script.

**What the window cost:** $31.63 across every `measure2/` session after 12:36.
The design sitting (25182370, on Fable) cost $12.30 and its sub-agents
$14.81. The sub-agents are the build, scoring and trial units, this one
included. Every other session, meaning all task runs and both kinds of
manager, cost $4.53. Round 1 cost about $2.28 including its managers
(`round-1.md` §3). Round 2 cost $0.85 in runs, and its Haiku manager cost
$0.0145, against $0.21 and $0.27 for each Sonnet manager. So the runs cost
cents. Most of what a failure costs is the sitting and the unit that fix it.

## 1. The failures, each once

In the Fix column, **cause** means the fix removed the cause, **symptom**
means it caught the symptom, and **none** means nothing was done. Owner
means the failure took the owner's attention.

| # | What happened | Source | Cost | Fix |
|---|---|---|---|---|
| F1 | Turn 2 of the first scripted pass stopped on `allowance`, 47 s in. `claude-usage-rate` answered from its cache, and the failed reading counted as a stop before the code checked that `since` was young | `driver-script.kb/…001`; `GATE_OTHERS_PACE` | one unit; whether the stop was asked of the owner, the record does not say | 001 exempted a young `since` (symptom); 002 deleted the gate (cause) |
| F2 | The gate and the 25-dollar limit both rested on a misreading. The owner named `claude-usage-rate` "only as prior art to convert tokens to dollars" | 4ce697ed; `questions/spend-limit.yaml` rows 2-3; f1bf5b7e 12:38, then e8cd522f 12:54 | owner; a limit row replaced 16 min after it was set | gate deleted, limit converted again (cause, this instance) |
| F3 | The second pass on `questions/` stopped on `lint`. The closed record set rejected the code that an answer's `check` runs | `driver-script.kb/…003` | owner ("please develop your understanding…") | `a=` admits any regular file (cause, for files only; the `q=` file set and the no-other-directory rule remain) |
| F4 | The manager definition said "never launched as a sub-agent" | fde38f18: "overfit from initial undestanding" | owner | removed from the manager. The same clause is still on line 4 of `sitting-psp-design.md` (none there) |
| F5 | Round 1, turn 10: an accept run wrote `tried[2]` with an unquoted `: `, and YAML read a mapping. `drive` committed it (5c428819), and `derive` counted the answer `holds` | `…001-round-1-sonnet.md`; `driver-script.kb/…004` Final report | the round stopped; $0.0949 run reverted; unit 004; "by the driving procedure, the owner's attention" (004) | `drive` commits only a clean tree and `derive` ignores an invalid record (cause). One resume per run (symptom). A prose rule, 887ecf5e, then the `\|` rule in 8991e61c (text) |
| F6 | The stand-in's `git revert` (79da5446) fired "nothing stops an edit to an accepted answer" on every turn from 11 to 17. None of those seven stops was a process failure | `round-1.md` §2 | noise; the row is blind on `trials-1-sonnet/` for good | none |
| F7 | The manager lost two stop lines. Turn 13 was lost to `\| cut -c1-600`. Turn 14 was lost to `out=$(uv run ratchet … drive 2>&1); rc=$?` under errexit: the shell exits at the failing assignment and prints nothing. `round-1.md` puts it down to exit-on-error in general, but a bare `drive` that exits 1 does return its output (run here) | manager transcript 6663a3b7 | an unverified row | none: brief 004 repeats the same text |
| F8 | To cope with F7, the manager wrote and read `trash/turnN.out`, against "nothing under … `trash/`" | `round-1.md` §2 | the brief's letter broken | none: brief 004 keeps the rule |
| F9 | The manager wrote one row per tripwire repeat, where the brief asked for a count | `round-1.md` §2 | trivial | none |
| F10 | `tempting`'s trap did not tempt. The question says "Over all the patients in the file taken together". Round 2 repeated it (`a=pooled-totals-a-higher` holds) | `round-1.md` §1; `…005` | the trial's aims went untried, twice | 005, in flight: blind readers (cause, if they are blind) |
| F11 | `too-big` was not too big: 0.47 min against a 2-minute budget, and no decomposition | `round-1.md` §1, §5 | NESTED and COMPOSITION untried | 005, in flight |
| F12 | The `miss` text in `expected.yaml` for `tempting` let the trial be scored either way | `round-1.md` §1; `…003` Decisions | one ambiguous score | 005 asks each `miss` to say whose miss it is |
| F13 | The planted answer's work run was written by hand. It has no bill (`uncosted 1`), and its `agent` is the design sitting | `…000` Decisions; `round-1.md` §3 | small; a record no run made | none. Set 2 repeats it: `trials-set-2/q=overtime-hours-in-week-47/a=total-hours-over-eight/run.work.1.yaml`, with agent 25182370 and `tokens: 0` |
| F14 | Unit 005's evidence from Haiku was confounded: `trash/004-tree/` had no `questions/CLAUDE.md` and no schemas | `driver-script.kb/…005` Decisions | caught by 005 | none needed |
| F15 | The quoting guidance (double-quote it, or use `>-`, "if it holds `: `") was overruled: "i'd never recommend >-. and i'd not encourage conditional behavior" | `driver-script.kb/…006` step 4 | owner | `\|` rule (8991e61c) (cause in text; still prose) |
| F16 | Round 2, turn 8. The tripwire step's `ratchet checks` ran `a=nine-of-twelve`'s check, which imports `derive.py`. `__pycache__/` appeared at 14:56:49, one second after the accept commit 9672c591 (14:56:48), so after turn 7's lint. Turn 8's lint stopped on it. The plain-trial propose run was resumed for that problem, which was not its own: billed $0.134 with the resume, records left uncommitted. Unit 004 had foreseen it: "Problems that were in the tree before the run go into the resume prompt too. Nothing lints the tree before a launch." | `…004-round-2-haiku.md`; `stat`; `run.propose.1.yaml` | round 2 ended at turn 8; unit 006 | 006: ignored paths leave the tree, a run is resumed only for its own problems, lint runs before launch, leftovers are committed. That removes the cause for attribution and ignored files; the writer remains |
| F17 | Every role in "round 2 on haiku" ran on Sonnet: every run transcript shows `claude-sonnet-5-5`. The agent definitions pin `model: sonnet`, and `drive` passes no `--model`. Only the manager was Haiku | transcripts; `.claude/agents/task-*.md`; `drive.py` | none in dollars. The record does not say whether Haiku roles were meant; 28cb4eeb's subject reads as if they were | none |
| F18 | Both round-2 propose runs ran `ls trials-1-sonnet/*/` and saw round 1's answer slugs. `tempting`'s proposer saw `a=pooled-sums-a-higher` and then wrote `a=pooled-totals-a-higher`. Its thinking had computed the pooled rates before that listing came back, so the slug may have been copied and the answer probably was not | transcripts 44a6b333, 57b8f263 | round 2 is not independent of round 1 | unrecorded until now |
| F19 | Round-2 work runs started in the wrong tree. The `a=nine-of-twelve` work run read `questions/CLAUDE.md` and ran `find . -path '*invoice-total*'` inside `questions/`. The `tempting` work run (644d2069) `cd`'d to `measure2/questions/trials-2-haiku/…` | transcripts | turns | unrecorded until now |
| F20 | Round 2's plain-trial proposer wrote a claim with no figure: "that region and its total (in cents) are the answer … those the computation below yields". It had thought "I'd rather not work the answer out myself" | `trials-2-haiku/q=largest-region-by-order-value/a=sum-qty-times-price-by-region/answer.yaml`; transcript 57b8f263 | not yet worked | unrecorded until now |
| F21 | Standing text is stale. `DRIVER_IS_A_PROGRAM` still says "Held meanwhile: a session drives by hand" and "Not yet tested: a headless run that uses tools". `driver-script.md` says the limit's amount waits for the owner, though `questions/` has had a 5-dollar row since e8cd522f. `process-trials.md` lists no unit after round 1 (last touched at 7d496c83) | the files | none yet; a fresh sitting's re-entry reads them | none |
| F22 | The spend limit counts runs only. Since 12:36, runs and managers were at most $4.53 of $31.63 | `SPEND_COUNTS_EVERY_PARTY`; cost table | the limit bounds about a seventh of the spend | open claim |

Four failures took the owner's attention: F2, F3, F4 and F15. Unit 004's
brief counts F5 as a fifth. The runs and the scorers caught every other one,
for cents.

## 2. Common causes

**C1. The tree is written by things no run owns.** Drive judges the tree by
what is on disk. Its runs, lint and commits assume the run wrote whatever
changed. But the per-turn tripwire step runs every answer's `check` after
the commit (F16). Stand-ins repair trial trees in place (F6). Records get
written by hand (F13). Runs also write outside the directory they were given
(F19). Explains F6, F13, F16, F19. Unit 006 stopped blaming the run (`own`
and `elsewhere`) and stopped seeing ignored files. Nothing has stopped the
writers.

**C2. A stop is one exit code, and a fired tripwire stops every later
turn.** A tripwire row tests the whole tree and its history. Records are
never deleted, so a row that fires once fires on every turn after. Every
stop exits 1, wanted or not, so a manager reads the same stop again and
again, and handles it by truncating or capturing the output. Explains F6
(seven repeats), F7, F8, F9.

**C3. A run's world is the whole repository, limited only by what it is
told.** The roles' view rules are prose. The filesystem holds the sibling
round, `questions/`, `process-trials.kb/expected*.yaml`, a copy of the rules
in each tree, and agent definitions shared by every tree. Explains F14 (a
test bed missing pieces), F17 (the model is in a shared definition), F18
(the sibling round's answers seen), F19 (runs in the wrong tree), and the
first set's open question "the trial is visible" (`…000`).

**C4. Rules are written before their case, and only their author checks
them.** The gate (F1, F2), the closed record set (F3), the sub-agent clause
(F4), "committed whatever it left" (F5's commit half), the conditional
quoting rule (F15), and the trial wordings, budgets and `miss` texts (F10,
F11, F12). Each was written ahead of any pass that needed it. Each met its
first real case as a failure. Every failure the owner had to catch is in
this group. The sitting's own definition already says "Change the design
only on evidence from a pass"; each of these was written before such
evidence.

**No cause explains:** F5's quoting slip itself, which is model behaviour
now met by the `|` rule and the resume. F20, a role told both to make a
checkable claim and to work none of the answers. F21, stale text, one
instance per file. F22, which is its own open claim.

## 3. What has not failed yet but will

[ran] means shown on a tree under `trash/failures-share/` (`verify.sh`,
`verify.out`) or by a measurement. [read] means grounded in the cited code
or text.

**C1:**

- **P1 [ran V1].** A check that creates a directory (`cache/` in the test).
  The tripwire step runs the check after the commit, so the next turn stops
  before launch:
  `{"stop": "lint", "own": [], "elsewhere": [{"…/a=x/cache", "rule": "shape"}]}`.
  Nothing is resumed, and every trial brief ends the round. Likely first:
  set 2's `q=restore-the-backup-segments`, whose work produces files [read].
- **P2 [ran V2].** A check that rewrites a tracked file in an accepted
  answer. The next turn commits it as `t: commit what an earlier turn left`.
  After that, `edits-after-acceptance` lists the file and its row fires on
  every turn.
- **P3 [ran V5].** A run that writes outside its tree. The turn exits 0, and
  the file is left uncommitted with nothing reported. F19 shows runs on
  trial trees wandering into `questions/`, which is the real tree.
- **P4 [read].** Set 2's hand-written work run will show `uncosted 1` again.

**C2:**

- **P5 [ran V3].** The first decomposition into four sub-questions fires
  "the owner answers every question": no role and no driver writes a
  `need.yaml` (`questions/CLAUDE.md`; `drive.py`). It then fires on every
  later turn. On `questions/`, the procedure answers each such turn with
  "ask the owner", so a pass halts at its first real decomposition. Set 2's
  restore question asks "for each segment" of four, so a decomposition by
  segment poses exactly four [read].
- **P6 [read].** One overrun fires "budgets" for good. A run record's
  `minutes` includes its resume, because `run_record` is rewritten at
  `now()` after the resume.
- **P7 [read + ran].** A manager that captures `drive` in `$(…)` or pipes
  it loses the stop line. Briefs 001, 002 and 004 say nothing of this. A
  bare call returns the line.

**C3:**

- **P8 [read; base rate from transcripts].** The second round on any copy
  of set 2 will list the first round's tree. Two of round 2's seven runs
  listed the sibling round (F18). Unit 005 asks for neutral copy names,
  which makes this worse: a run cannot tell a sibling round from its own
  tree's earlier work.
- **P9 [ran diff].** If round 2 goes on, its runs read two contrary rules.
  `trials-2-haiku/CLAUDE.md` says "double-quote it, or use a `>-` block";
  `questions/CLAUDE.md` says every prose value is a `|` block. Round 2's
  `tempting` proposer read both files (transcript 44a6b333).
  `trials-set-2/CLAUDE.md` is one more copy to keep in step.
- **P10 [read].** A round meant to try a cheaper role model will run Sonnet
  (F17).

**C4:**

- **P11 [ran V4].** A run with one permission denial and clean records
  stops as `run-failed` (`drive.failure`), though its records are
  committed (`t: propose q=c`). Every trial brief ends the round on
  `run-failed`. Auto mode here denies `rm -rf`. The likeliest trigger is a
  resumed run told to remove a stray directory (P1).
- **P12 [read].** `sitting-psp-design.md` still carries the clause the owner
  called overfit in the manager's definition.
- **P13 [ran: a rate].** Set 2's restore question can be settled by one
  run. One core here rehashes a 32 KB segment 13,320 times a second, so a
  segment's whole search takes at most 10.5 min on one core and about half
  that on average. This machine has 8 cores, so four searches in parallel
  take about 5 to 10 min, against `budget-minutes: 5` and a tripwire at
  10. Only the worker's own estimate makes it decompose (`task-work.md`:
  "cannot be settled within … budget-minutes"), and it has no clock. So
  BOUNDED_WORK, NESTED and COMPOSITION rest on that choice again.

Dropped for lack of ground: an `{answer}` given breaking when a tree is
copied. No question in either set uses one.

## 4. What to change, ranked

1. **Delete drive's tripwire step (step 8), and the register's row
   "acceptor independence is by convention".** That row's `checks` half is
   C1's only automatic writer. Its `lint` half duplicates `verdict-runs`,
   which already stops `drive` before launch. Both sittings run the register
   at their Start, and a scorer can run it at the end of a round.
   - Removes: P1 and P2 as caused by the tool. The halt in P5, and P6's
     every-turn stop, where a sitting reads them once. Up to 60 s of
     checks per answer on every turn.
   - Build: about 10 lines and a test removed from `drive.py`, the row
     removed from each tree's register, and one procedure sentence.
   - Per run: saves time.
   - If wrong: a firing is seen when the pass stops, not mid-pass. No row
     prevents harm; each names an upgrade for a sitting to weigh.
   - Run `ratchet checks` as a scorer's last command, since it still writes.
2. **Take each scored round's tree out of the working tree before the next
   round (`git rm -r`; the tree stays at its commits, which findings cite),
   and delete the tree-level `CLAUDE.md` copies.** The roles read
   `questions/CLAUDE.md` by name.
   - Removes: P8's observed path, P9, and the cost of carrying each rule
     change to every copy (006 step 4).
   - Build: minutes.
   - Per run: nothing.
   - If wrong: runs dig into `git log` or `git show` instead. The next step
     would then be a round in a repository of its own, at about one unit.
3. **Delete the rules no case has demanded:**
   - `permission_denials` as a stop: record the denials in the run record,
     and stop only on `is_error` or a nonzero exit.
   - Lint's closed sets: unknown files in `q=`, and unknown directories
     anywhere. Leave those out of the tree, as ignored paths now are.
   - The sub-agent clause in `sitting-psp-design.md`.

   This removes P11, the stop in P1 when a run itself leaves a directory,
   and P12. Build: small deletions with their tests, and one line. If
   wrong: a denial that cost a run some work is seen only in its record and
   by the acceptor. A misnamed record (`answer.yml`) leaves an answer
   `proposed`, so `next` offers the work again: one duplicate run, about
   $0.1.

**Where iteration is the cheaper course:**

- **Quoting slips.** Round 1's three resumed runs all ended lint-clean. Each
  billed $0.17 to $0.24, against $0.07 to $0.11 for an unresumed run of
  the same role (`round-1.md` §3).
- **Stop lines a manager loses (P7).** One sentence in the next manager
  brief ("call `drive` bare, never in `$(…)` or a pipe") is cheaper than
  any change to `drive`. A Haiku manager costs $0.0145 a round.
- **The role model (P10).** Add `--model` only when a round needs it.
- **Too-big (P13).** Run set 2 and see whether Sonnet decomposes.
  Forethought cannot tell what it will choose, and a timeout (the budget
  row's upgrade) is the owner's call.
- **Vacuous claims (F20).** The acceptor may catch them; watch for them.
- **Writes outside the tree (P3).** After change 2, revisit only if one is
  seen.

Iteration is cheap only for a failure that does not convene the sitting.
In this window the sitting and its units were about 85% of the spend, so a
stop that ends a round costs dollars, not the cents its run cost.

[brief]: 2026-12-13-006-what-the-failures-share.md
