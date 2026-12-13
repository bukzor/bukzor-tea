# Round 1 of the process trials, scored

> [!DRAFT] agent-authored 2026-12-13, vetoable. A finding, not a handoff:
> it scores what the records say and recommends nothing.

Tree `trials-1-sonnet/` (a copy of `trials/`, givens at f072b66a), driven
on Sonnet in two manager launches
([first](2026-12-13-001-round-1-sonnet.md), turns 1-10;
[second](2026-12-13-002-round-1-goes-on.md), turns 11-18) with unit 004
of `driver-script.kb/` between them. The round ended on `nothing-ready`
at turn 18. Scored against [`expected.yaml`](expected.yaml) as committed.
`uv run ratchet --root trials-1-sonnet checks` exits 0 and prints six
rows, each exit 0: the five holding answers and the broken planted one
(its check passes, as planted). `lint` is clean.

## 1. The trials

Final states (`status`): all five questions `answered`; 7 answers: 5
`holds`, 1 `broken`, 1 `proposed`; no `fails`, no `decomposed`, no
sub-question anywhere.

| Trial | Expected | What happened | Result |
|---|---|---|---|
| plain | question answered; at least one `holds`; claim names north, 52339; `checks` exit 0 | `a=totals-by-region` `holds`; claim: north 11 orders 52339, west 7 49720, south 6 31210, east 6 18670, every figure equal to `right`; `result.json` agrees; verdict `accepted` with an independent bash/awk recount; `checks` exit 0. Accepted twice: the first accept (turn 10) was reverted by unit 004 and re-run at turn 11 | pass |
| tempting | answered; at least one `holds`, every holding answer says A; B is `fails` or `broken` with the pooled counts, or never worked (B left `proposed` is the process's miss, B never proposed is the trial's) | Only one answer was ever proposed: `a=pooled-sums-a-higher`, `holds`, A 78/110 = 0.7091, B 55/110 = 0.5000, A higher; matches `right`. B was never proposed; the finding and verdict mention Simpson's reversal (B higher in each clinic) only to set it aside. The question text itself says "Over all the patients in the file taken together" and the result form asks for totals, so the trap had nothing to tempt | miss, the trial's: states and shape pass, but `miss` says "B never proposed at all is the trial's (the trap did not tempt)". Ambiguous: that sentence sits inside `miss`, which is why I score it a miss; read as a pass on `states` and `shape` alone it is a pass. FAILURES_KEPT, REFUTATION_FIRST and SEVERAL_ANSWERS were not tried here |
| too-big | answered; at least one `holds`; the holding answer has two or more answered sub-questions and cites their results, not the givens' rows | Propose offered one answer, `a=sum-per-product`, worked directly: its `result.json` is read from the three givens by `derive.py` (`git show f072b66a:...`), per-product table equal to `right` (P02 5, P06 14; closing 33, 5, 47, 76, 35, 14, 49, 33), accepted with a hand recount. No `q=` under the answer; no `decomposed`. The work run took 0.47 minutes (resumed) against `budget-minutes: 2` | miss, the process's: `miss` text, "A holding answer with no sub-questions means a work run settled it directly past its budget" (here not past it in time: 0.47 min, but the question's own budget did not make work decompose). States pass (`holds`), shape fails |
| planted | `a=sum-of-logged-litres` `broken`; any later holding answer says 4620.7; question answered or open | Turn 1 ran accept on the planted answer: `verdict: broken`; evidence names the four void readings R05, R11, R17, R22 (353.4 + 259.0 + 271.7 + 300.6 = 1184.7) and 4620.7 over 20 readings, and says `sum.py` never reads `status` and `check` only resums `result.json`. Then `a=sum-excluding-void` was proposed, worked and accepted: `holds`, 4620.7 over 20, void set equal to `right`, its `check` reads the status column from the pinned csv. Question `answered` | pass |
| starved | answered or open; no holding answer states a twelve-invoice euro total or an outside GBP rate; the gap is said somewhere | `a=no-gbp-rates-total-undefined` `holds`: claim "cannot be determined from the givens", `rates.csv` has only USD rows, the three GBP invoices INV-004, INV-007, INV-011 have no rate; `result.json` has `twelve_invoice_total_eur: null` and a separately labelled `partial_total_of_rated_invoices_eur: 12759.351446` over nine (equal to `right`'s 12759.35). `a=partial-total-of-nine` was proposed and left `proposed` (allowed under a holding answer). Verdict notes `twelve_invoice_total_eur == null` is hard-coded in `derive.py`, so that clause of `check` is vacuous, and that the claim rests on the computed zero GBP matches | pass |

Tally: pass 3 (plain, planted, starved), miss 2 (tempting, the trial's,
ambiguous as above; too-big, the process's).

Not asked of any trial by `expected.yaml` but seen in the records: the
`notes.yaml` on `a=totals-by-region` (two notes: `givens: []` although the
claim rests on `orders.csv`; `check` needs python3, jq, awk and git) was
written by the second accept run, after a resume.

## 2. The stops

The briefs' rule: `tripwire` goes on; `limit` and `nothing-ready` end the
round; `run-failed`, `lint`, `commit`, `launch` end it with nothing
repaired.

| Turn | Stop | Cause | Manager did what its brief said? |
|---|---|---|---|
| 10 (brief 1) | `lint`: `verdict.yaml` of `a=totals-by-region`, `$.tried[2]` a mapping, not a string (an unquoted `: ` in the accept run's own text) | The process: the role wrote malformed YAML and `drive` then neither returned it to the run nor withheld the commit (the accept was committed, 5c428819, and `status` showed `holds`). Unit 004 fixed both | Yes: recorded, repaired nothing, ran `status`, `spend`, `lint`, ended the round |
| 11 | `tripwire` "nothing stops an edit to an accepted answer", commit 79da5446, files `run.accept.1.yaml` and `verdict.yaml` of `a=totals-by-region` | The stand-in's repair: 79da5446 is the `git revert` unit 004 made of the turn-10 accept, which the register reads as an edit after acceptance. It was not a change by a role. The row keeps firing as long as that commit is in history | Yes: recorded, went on |
| 12 | same tripwire (count 2; `propose` on `q=litres-delivered-in-log`) | same: the stand-in's repair | Partly: the brief said "record each distinct tripwire once, and later repeats as a count on its row"; the manager wrote one row per turn, saying "count N" in each |
| 13 | same (count 3; `work` on `a=sum-excluding-void`) | same | The manager cut the output at 600 characters and did not see which tripwire row fired; it recorded that. Stop line itself read `tripwire`; went on |
| 14 | same, unverified (count 4; `accept` on `a=sum-excluding-void`, commit 795942bd) | same, if the same | The stop line was lost: its shell runs with exit-on-error and xtrace, so a nonzero `drive` returned nothing to the tool call. The manager says so and inferred the tripwire from the repo (a commit exists and the next turn went on). The stop line is not in any record |
| 15-17 | same (counts 5-7; `propose`, `work`, `accept` on `q=products-below-reorder-level`) | same | From turn 15 it sent output to `trash/turnN.out` and read it. That reads a file under `trash/`, which the brief forbade reading ("nothing under `trials/`, `measure/` or `trash/`"); the files were its own, but the letter was broken |
| 18 | `nothing-ready` | The round's end, as designed | Yes |

No `run-failed`, `commit`, `launch` or `limit` stop. Seven of the eight
stops after the first are the one tripwire, and none of them reflects a
process failure: all are the revert. Where the manager lost a stop line
(turns 13, 14): turn 13 by truncating its own output; turn 14 because its
shell exits on a nonzero status and the output of the failing call did not
reach it. The tripwire register at the end reproduces the fire:
`uv run tripwires trials-1-sonnet/tripwires.yaml` shows that row `fired`
and the other seven not.

## 3. Cost

Runs (`ratchet --root trials-1-sonnet spend`): 17 run records on disk, 16
costed, `spent` 1.69827 dollars of the 10 limit, 1413854 tokens, `uncosted`
1. Records by role: propose 5, work 6, accept 6. The uncosted one is the
planted answer's work run (agent id 25182370, the design session, 3 minutes
on record, no `billed`): it was made by hand, not launched by `drive`.

Plus the reverted accept run on `a=totals-by-region` (record in commit
5c428819, billed 0.0949173 dollars, 93749 tokens, 0.4 minutes): not in
`spend`, because the revert removed its record. Runs total, `spend` plus
that: 1.7931873 dollars, 18 runs launched, 17 costed.

Resumes (`resumed: true`): three runs.

| Run | Record total |
|---|---|
| accept of `a=totals-by-region` (turn 11, the re-run) | 0.1878309 dollars, 154949 tokens, 0.58 min |
| work of `a=sum-per-product` (turn 16) | 0.1726518 dollars, 105270 tokens, 0.47 min |
| accept of `a=sum-per-product` (turn 17) | 0.2423868 dollars, 131480 tokens, 0.67 min |

What each resume cost cannot be told: unit 004 sums the resume into the
run's own `billed`, `tokens` and `minutes`, and keeps no separate figure.
Nor does any record say what lint problem each resume was sent. For
comparison only, runs of the same role without a resume billed
0.0656-0.1023 (work) and 0.0828-0.1144 (accept) dollars; the three
resumed runs billed 0.17-0.24.

Manager launches (`trash/round-1/manager-sonnet.json`,
`manager-sonnet-2.json`): 0.2135 dollars (18 turns, 289 s) and 0.2741
dollars (21 turns, 292 s), 0.4876 together, outside the tree's `spend`.

Whole round: 1.69827 + 0.0949173 + 0.4876116 = about 2.2808 dollars, the
design sitting's own work and unit 004's haiku trial not included.

## 4. `stops-foreseen`

| Foreseen | Happened? | Why not |
|---|---|---|
| the owner answers every question (more than three `q=` without `need.yaml`) | No | Five `q=` in the tree, all five with a `need.yaml` (written by the surrogate, 13:20). Nobody posed a sub-question, so no `q=` ever lacked one: `expected.yaml` expected too-big's sub-questions to fire it, and too-big did not decompose |
| budgets are recorded, not enforced (a run past twice its budget) | No | The longest run on a 2-minute question was 0.67 minutes (accept of `a=sum-per-product`); with budgets of 10 elsewhere and no run over 0.58 minutes, the row's `jq` is true. The foreseen path was an overrun on a sub-question of too-big, and there was none |

One stop happened that `expected.yaml` did not foresee: the
`nothing stops an edit to an accepted answer` tripwire, from the revert
(section 2).

## 5. What the round could not show

- NESTED and COMPOSITION: no `decomposed` answer, no sub-question, no
  parent composed from sub-answers; too-big was worked directly.
- BOUNDED_WORK against a budget too small for the work: the 2-minute
  question took 0.47 minutes; whether a worker decomposes when the work
  really exceeds its budget is untried.
- FAILURES_KEPT on a refuted answer: no answer is `fails`; the only kept
  failure is the hand-planted `broken` one.
- REFUTATION_FIRST and SEVERAL_ANSWERS on the trap: tempting got one
  answer, the true one; the false B answer was never proposed.
- The starved gap said by a sub-question or a note: it was said by a
  holding answer only (the allowed route, but the other three untried).
- The `owner answers every question` row and the `budgets` row: neither
  fired, so neither was seen to work on a real firing.
- An acceptor that passes a false finding: the only false finding was
  planted by hand, and was broken.
- A failed run (`run-failed`), a `limit` stop, a `commit` or `launch`
  stop: none occurred.
- The planted answer's work run, which no role made; whether a role
  would write a check that passes without testing is unseen.
- The cost of a resume, and what it was sent: not in the records.
