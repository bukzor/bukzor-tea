# Trust: the process attacked by parties who did not build it, until it holds or plainly will not

[!DRAFT] agent-authored 2026-12-15, unit
[004][brief], vetoable. Builds on [process-cases]; supersedes nothing.

> [!@bukzor] 2026-12-15, 25182370: "You need to devise arguments from
> evidence that convince me. Something along the lines of: Show that
> you've done your best to prove it untrustworthy and failed."

This is one more level of means: the process serves the measure, and this
plan serves the process. The owner asked for it by name ([TRUST_FIRST]).
What keeps it from becoming a level that never finishes is the stop for
"not converging", and the caps in it.

## What "trustworthy" has to mean

[`process-trust.claims.md`][claims] holds the claims an attack tries to
break. It defines trust at the first scale on the real problem, which is
where the owner acts on it. That ranks failures as S1 (silent and
compounding) or S2 (visible waste). It names five claims, T1 to T5, and
three things not claimed.

The file lends an attacker nothing about known breaks. The breaks already
on disk, including the box's audited openings, go to unit 0 and then into
the argument's residuals.

## The attack, and how a reader tells it was a best effort

The builders do not attack. The design sitting and its units wrote the
process, so attacks they design are evidence only of what they thought of.
Attacks come from fresh agents on Opus that have no part in the build.
Each is briefed that a break is its success. Four devices make the effort
measurable rather than asserted.

1. **Independent attackers who did not build it.** In round 1, two
   attackers work apart. Each later round gets one fresh attacker. It sees
   the diff since the round's baseline and no earlier attack, so it also
   tests whether the fixes were fitted to the attacks. An attacker is lent
   the claims, the requirements, the role definitions,
   `questions/CLAUDE.md`, `ratchet` and `bin/boxed`. It is not lent the
   record (trials, cases, the ledger's architecture, history), the plan,
   or any other attack. The argument counts plainly how many breaks the
   two round-1 attackers share, and how many each shares with unit 0's
   list.
2. **Seeded defects, sealed.** An agent that never attacks writes patches
   that each make one claim false.
   - **Historical seeds.** These revert, tests included, the commits that
     fixed real failures: `72c6eec9`, `8991e61c`, `6247d4da`, `f047bc77`
     and `0835513c`. Nobody imagined these defects in advance; running the
     process found them. Their catch rate is the headline number.
   - **Fresh mutants.** About four in `ratchet` and four in the role
     definitions. Each must leave the builder's cases passing, so that a
     catch is the attack's own.
   A seed is caught when an attack case passes on the baseline and fails
   on the seeded variant. For a role case, failing means 1 of 3 or fewer.
   The seeds live under repo-root `trash/process-trust/sealed/`, and only
   their digest, `process-trust.kb/sealed.sha256`, is committed.
3. **Pre-registration.** Each attack names its claim, its severity and
   its `expect` before it runs at more than N=1. An attacker works in a
   clone of its own and commits there. The round run brings every attack
   into `cases/` or `packages/*/tests/`, and commits it before any
   fix. A dispute over whether a failure counts stays in the argument with
   both sides. Nobody reclassifies an attack after its result.
4. **The skeptic.** A fresh reader, given only the argument and its
   evidence, writes where the argument claims more than the evidence
   shows. Its report is appended unedited.

Each attacker owes at least one generative machinery attack, meaning
random trees and run leavings checked against T2, so that machinery
coverage is not hand-picked. The owner may add an attack, in a sentence;
none is asked of them.

> [!DRAFT] coordinator, 2026-12-15, vetoable. There is no held-out half of
> the attacks, and no overlap estimate of the breaks nobody found. A fresh
> attacker each round, who sees only the diff and no earlier attack,
> already tests whether fixes were fitted to the attacks. A held-out split
> would buy the same evidence twice, at the cost of sealing machinery for
> cases. With two lists of at most 12 attacks, an overlap estimate is
> noise.

## Where `uv run cases` is enough, and the least addition where it is not

- **A seeded variant, or an attacker's work**, is run in a clone of the
  repository after `uv sync`. `cases`, `drive` and `bin/boxed` find
  everything relative to their own checkout, so no addition is needed.
- **Rates.** `k of N` is reported with its 95% upper bound on failure
  (three in N when k = N), computed by the round's tabulator, not by
  `cases`.
- **Composition across turns** is not a one-turn role case. Real role
  outputs saved from role-case runs are replayed through `drive` as the
  stand-in's scripts, which takes seconds. Composition is also tried once
  by the whole-tree round at the end. No multi-turn case kind is added,
  because its every iteration would wait minutes.
- **Reads outside the box (T5)** are checked by `cases.outside` in every
  role case, which needs no addition.
- **The driving party.** It has no case kind. One is built only if an
  attacker attacks it.

## What the owner reads

The argument is `process-trust.kb/the-argument.md`, at most two pages.

- **Top.** The verdict, either "argued" or "not converging", then:
  - attacks made, and broken by severity;
  - historical seeds caught, as j of h;
  - fresh seeds caught, as j of f;
  - the overlap counts, between the two attackers and with unit 0's list.
- **One table.** A row per claim, giving the attacks against it, the
  breaks and fixes, its standing now, and the rate with its bound.
- **Residuals.** Every open break, uncaught seed and unattacked part, each
  with what it costs at the first scale. The box's audited openings are
  among them, and the ledger's open claims each go here, under a claim or
  as out of scope.
- **Cost.** Spend from each of the owner's three pools.
- **The skeptic's reading**, unedited.

The owner can check these in minutes:

- `git log --format='%h %ad %s' -- process-trust.kb/sealed.sha256 cases/`
  shows the seals and each attack committed before any fix.
- `sha256sum -c process-trust.kb/sealed.sha256` in the sealed directory
  shows that the seeds used are the seeds sealed.
- `uv run cases machinery` takes about 10 s.
  `uv run cases NAME -n 3` takes about a minute and costs cents; it
  reproduces any row.
- The argument lists a `claude-search` over each attacker's transcript
  for the sealed path, for the other attackers' clones, and for the
  record's directories. It should find nothing.

## When an attack succeeds

1. Its case already fails. It is the regression test, and it stays.
2. The change goes into the ledger as a claim before the code changes
   ([C4]). A change to a requirement or to an owner-ruled form is batched
   for the design sitting, once per round. The owner hears of it only
   where it touches their ruling.
3. The fix lands, and what it voids is re-run:
   - a role definition: every case of that role at N=5, and that role's
     seeds;
   - a `ratchet` module or `bin/boxed`: all machinery, which costs nothing,
     the seeds in that part, and every role case if it is the box;
   - the instrument (`cases.py`, or any `check`): every result it
     produced;
   - a fixture judged wrong: that row only, and it is marked disputed.
4. The next round's attacker gets the diff since its baseline, because
   fixes are the newest code that nobody has attacked.

A fix never voids the attack designs or the seals.

## When it stops

At either stop, units 7 to 9 run as far as the caps allow, and the
argument goes to the owner. Only the verdict differs.

**Argued** requires all of the following:

- No S1 break is open.
- Every S1 attack has 0 failures in 20 runs in the final confirmation,
  which puts the bound under 15% a run. On the real problem, a false
  `holds` also needs a worker's error first.
- Every historical seed is caught, at least 75% of the fresh seeds are
  caught, and each uncaught seed is named.
- The last round's fresh attacker found no S1 break, and fewer S2 breaks
  than the round before it.
- Everything is inside the caps.

**Not converging** is any of the following:

- An S1 break is still open after round 3.
- Round 2 or round 3 finds at least as many S1 and S2 breaks as the round
  before it.
- A fix for the same claim in the same part is broken in two successive
  rounds.
- Fewer than half of the fresh seeds are caught after round 2.
- A cap is passed. The caps are 120 dollars of generic quota, one Fable
  convening per round, and 45 minutes of the owner's time before the
  argument.

On "not converging", the argument names the part that kept breaking and
gives the owner the choices:

- redesign that part, as a sitting;
- take it out of the first scale, and do it by hand;
- or go to the real problem at its smallest scale, with the owner reading
  every accepted answer. That is trust by use, which the owner has so far
  ruled against.

## The cut into deliverables (2026-12-15, 25182370)

[!DRAFT] agent-authored, vetoable. The owner asked for parts he can try
while the rest is in flux, and accepted a cut into five: box, record,
carry, roles, driver
(`problem-solving-process.kb/design.kb/architecture.kb/the-cut-into-deliverables.md`).
The plan above is not rewritten; it changes in three ways, in effect
from the next unit:

1. The argument is one per part, delivered in order, each part marked
   "delivered" when an agent that did not build it has attacked it and
   failed and the owner has tried it; the whole-tree run is last.
2. `packages/ratchet` is split by that cut, as a pure move after unit 016.
3. An acceptor corpus and a model-free probe of the box join the plan,
   and the whole-tree run counts as a smoke test only
   (`problem-solving-process.kb/design.kb/architecture.kb/what-the-trust-argument-does-not-show.md`, open).

## Units

The handoffs go in [`process-trust.kb/`][kb]. A round's baseline is `main`
when its round run starts, and that run rebases or drops (and reports) any
seed that no longer applies. Every run and resume already launches through
`bin/boxed`.

| # | unit | model, agent | cost | waits on |
| --- | --- | --- | --- | --- |
| 0 | [Known breaks][u0]: every break already on disk, by claim and severity, with whether a case shows it. Output `known-breaks.md` | Sonnet, `routine--lt-30min` | $1.50, no runs | none |
| 1 | [Seeds][u1]: the historical reverts and about eight fresh mutants, sealed, with their digest committed | Opus, `hard--lt-30min` | $4, plus at most $3 of runs | none |
| 2a, 2b | Attackers [A][u2a] and [B][u2b], at most 12 attacks each, in clones of their own | Opus, `hard--ge-30min` | $10 each, including at most $4 of runs | none |
| 3 | Round run. Fetch the attackers' branches and commit their attacks. Pin the baseline. Run every attack at N=5 (machinery once) and the builder's cases, then each seed in its clone against the cases of its part at N=3. Output `round-1.md`: breaks by claim and severity, seed catch, and overlap counts; its tabulator beside it | Sonnet, `routine--ge-30min` | $1, plus about $15 of runs | 0, 1, 2a, 2b |
| 4 | Fixes, one unit per cluster of breaks with a common cause (3 to 6 expected), as in "When an attack succeeds" | Sonnet, or Opus where the cause is subtle; the design sitting (Fable) only for a design-level change | $2 to $4 each | 3 |
| 5 | Round 2: attacker C, fresh, lent what A and B were plus the diff since the baseline; then a round run as in unit 3 | Opus, then Sonnet | $10, plus $12 | 4 |
| 6 | Round 3, only if neither stop has fired; as unit 5 | as unit 5 | about $22 | fixes of round 2 |
| 7 | Final confirmation. Run every S1 attack at N=20 and the rest at N=5. Run the whole-tree round once, on a neutral copy of `trials-set-2/` scored against `expected-2.yaml` and driven by a Haiku manager, unattended; this is the one attack on composition across turns, and its failures become cases | Sonnet, `routine--ge-30min` | $1, plus about $20 | the last round |
| 8 | The argument | Opus, `hard--lt-30min` | $3 | 7, or a stop |
| 9 | The skeptic's reading, by a fresh agent that read nothing of the build | Sonnet, `routine--lt-30min` | $1 | 8 |

Units 0, 1, 2a and 2b run side by side.

**Expected cost:**

- Generic quota: about $55 if two rounds are enough and $80 for three,
  capped at $120.
- Fable: no unit; the design sitting only for design-level fixes.
- The owner: about 10 minutes on this plan, about 5 minutes per
  design-level ruling (0 to 2 expected), and about 15 minutes on the
  argument.

> [!@bukzor] 2026-12-16, 25182370, sensatim, on the spend of the
> `btfs-metadata-usage` discursion, the incident that filled the disk's
> metadata: "Please discount the btfs-metadata-usage discursion. It's
> produced solutions and policy that will be broadly applicable to all
> projects on this machine."
>
> [!DRAFT] agent-authored 2026-12-16, sitting 25182370, vetoable: so
> the $120 above counts the plan's own units. Units 027, 028 and 029,
> and the cleanups that followed the incident, are outside it.

## The rounds reduce to one attack per deliverable (2026-12-16, 25182370)

[!DRAFT] agent-authored 2026-12-16, sitting 25182370, vetoable. The plan
above is not rewritten; this section says what of it remains. The reason
is in `overview.md` ("Cuts", the rounds): the rounds, bars and seed scoring
gave one inconclusive number for about $30, and the deliverables
(`problem-solving-process.kb/design.kb/architecture.kb/the-cut-into-deliverables.md`)
ask the same question of each part at a smaller price.

What remains, for each deliverable:

1. **Tests that notice planted bugs.** Done for carry
   (`process-trust.kb/mutation-carry.md`: 201 mutants, 50 holes closed).
   Box, record and driver have passes written or in flight.
2. **One attack by a non-builder**, who may read the part and its tests.
   An attack that succeeds is handled as in "When an attack succeeds"
   above; the test it leaves is the regression test, and is not a net for
   other defects.
3. **The owner's own try**, from the part's page under `deliverables/`.

What is retired: the seed bars ("every historical seed is caught, at
least 75% of the fresh seeds"; and round 2's bars of 4 or more silent
seeds found for "attackers find silent defects", 2 or fewer for "they do
not"), and the rounds from round 3 on. The seed measurement is recorded
as inconclusive: 3 of 6 silent seeds were found
(`process-trust.kb/seeds-3.md`), between the bars. "Argued" and "Not
converging" are replaced by the per-part marks of the cut: a part is
delivered when its tests notice planted bugs, a non-builder attacked it
and failed, and the owner tried it.

The remaining mutation passes and attacks will be launched through the box
(`process-trust.kb/2026-12-16-030-one-launch-for-every-worker.md`, unit
030), so that a unit is held as a role run is.

[brief]: process-cases.kb/2026-12-15-004-a-plan-to-close-the-trust-question.md
[process-cases]: process-cases.md
[claims]: process-trust.claims.md
[kb]: process-trust.kb/CLAUDE.md
[u0]: process-trust.kb/2026-12-15-000-known-breaks.md
[u1]: process-trust.kb/2026-12-15-001-seeds.md
[u2a]: process-trust.kb/2026-12-15-002-attacker-a.md
[u2b]: process-trust.kb/2026-12-15-003-attacker-b.md
[TRUST_FIRST]: problem-solving-process.kb/design.kb/goals.kb/trust-the-process-before-the-real-problem.md
[C4]: problem-solving-process.kb/design.kb/architecture.kb/rules-written-before-their-case.md
