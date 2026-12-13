# compare: the clean-room design against the current one

[!DRAFT] 2026-12-12, the clean-room session. Vetoable. The owner rules on
each candidate overfit.

What was read (bukzor-tea, read-only): `explainer.md` and the
`explainer.kb/measure.kb` questions 010–080; `measure/CLAUDE.md`,
`README.md`, `simpler.md` and `formalization.md`;
`formalization.certification.d/reads.rule.md`;
`docs/dev/unruled.kb/040-*`; and the 2026-12-07 scorer brief. Not read:
`measure/src/`, `moves.md`, `formalization.rebuild.md`, and the judged pairs
themselves. Labels in CAPS are from `simpler.md` and `formalization.md`.

The verdicts follow the owner's preservation-audit form: **improves**,
**preserves** or **obviates**, from the clean-room side, for each aspect of
the incumbent.

## The headline

The current design's newest piece, READ_FOR_ONE and its count READS
("a reader for each job and each fact … pays for each thing they must read to
get it"), is the clean-room design's `read` term, reached independently. Its
fact reader even comes "as one changing it would". What the current design
lacks is the rest of cost of change: what must be edited, the search that
types and tests cut short, and a unit that can be measured. That lack is
exactly where it is stuck. ("A theory" below means what the owner ruled on
2026-12-12: something that explains the prices, not just a fit.)

- **No explanation of the prices** (020, "is it a theory or a fit"). In the
  clean-room design, a count's price is its marginal cost of change,
  measured on a reference agent. That is an explanation, and a theory under
  that ruling.
- **Cost-of-change reasons the counts don't take.** The owner's own reasons
  on the verdicts READS missed are cost-of-change reasons:
  - NAMED_ONCE: "resilient to … revision mistakes";
  - SPLIT_CHAINED_STEPS: "uncertainty that it will remain the case in
    future";
  - RESTATED_COSTS: "a change must find each one".

  READS_2 records "now and after a change" and declines to count it, because
  "a reader of the future is not counted".
- **A stance that conflicts with those reasons.** The pending stance
  (`unruled.kb/040`) is that simpler is "how code reads as it stands", with
  "ease of change that can be checked now" admitted. Cost of change over
  every R′, the definition in `design.md`, is ease of change checked now: it
  needs no forecast. So under the clean-room design, the stance and the
  owner's reasons are one position. Under the current design they pull
  apart.

**Ruling needed: the goal's name.** In this session the owner renamed the
goal from "simple" to "lower cost of change" (`../goals.md`). The current design
is built on GEOMETRIC "simpler" and the 040 stance. That is a real conflict
between the two sessions' records, and only the owner can rule on it. The
argument above says the two goals agree once cost of change is defined over
every R′. If the owner accepts that, 040 can be answered with that
definition.

## Convergent: the incumbent already holds the clean-room principle

These are the strongest entries. A comparison that breaks one is more likely
wrong than they are.

- **READ_FOR_ONE / READS ≈ `read` per perturbation.** A reader per job or
  fact, one unit, no fitted price. → **improves.** Add `edit`, search
  bounded by guarantees, and leak, and the clauses READS_2 adds one at a
  time follow from one definition. Its clause (3), the locals check, is the
  clean room's "in one scope, read is the whole scope" (`split-test.md`).
- **MOST_DOMINATED ≈ dominance.** A dominated pair is "ranked at any
  prices, and bounds none." → **preserves.** The clean room also takes
  dominance over perturbations, not only over count vectors. That is where
  caller count and likely changes drop out.
- **BREAK_EVEN and RULE_OF_THREE ≈ the crossover `n*`.** The owner's 0/1/2/3+
  callers ruling is a crossover in caller count. → **preserves**, with one
  change: since callers can't be listed (goals), `n` is an explicit weight
  at trade-offs, not a count read from the pair.
- **TRACING_COSTS and RESTATED_COSTS ≈ unnamed couplings.** "The copies must
  agree … and a change must find each one." → **improves.** The clean room
  says why: nothing ends the search. It also says what ends it: a
  definition, a checker or a test.
- **GEOMETRIC's waists ≈ guarantees.** A thin waist is where read reach
  stops. → **improves.** This gives "waist" an operational meaning and
  answers GRAIN_UNMODELLED: reach needs no per-function grain, so sections
  fall out of it.
- **Predicted or admitted ≈ provisional dominance and held-out checks.**
  → **preserves.**

## Differences that matter, with candidate overfits

Each entry says which side is simpler, and whether the current side buys
something `../goals.md` needs. **[candidate overfit]** marks the ones where it
buys nothing, for the owner to rule on.

**1. Entropy and width accounting.** This covers WIDTHS, UNITS_HELD, the
polynomials in `len(str)`, CALLS_LIMITED's relative entropy, ACCOUNTING,
REF_CONFLICT, CLASS_LEVEL and MIXED_COMPARE. **[candidate overfit]**

- *Source:* the owner's words in STRAWMAN (its own label calls it a
  strawman), ENTROPY_ASK and RENORM_ASK, taken as spec.
- *What it buys:* `mode: str` ranks below `Literal`, and freeform strings
  below narrowed ones.
- *Clean room:* the same rankings fall out without bits. A string key or
  mode is an unnamed coupling between caller literals and callee branches; a
  `Literal` or enum is checked, which ends the search.
- *What it costs:* the largest single block of model surface, and an open
  question (MIXED_COMPARE) that exists only because of it.
- *What dropping it loses:* graded prices between widths, such as `int`
  against `bool` parameters. Cost of change rarely cares. The SEVEN_ADMIT
  counts the cone actually needs include "choice", which the clean room
  reads as a decision recorded at the call site.
- *Recommendation:* drop it, or keep it as an unweighted column. About 75%
  confident.
- *Amended 2026-12-12, after reading `formalization.rebuild.md` and
  `.claude/moves.md`:*
  - The rebuild's thesis uses "width" for how thin a waist is, which is
    GEOMETRIC's own picture. That *concept* stays; only the unit, bits,
    is the candidate overfit. A waist's width can be counted as things a
    reader must read to cross it. *Overruled:* the owner calls the thin
    waist "an offhand comment … vastly overfit" (see "Rulings" below).
  - Evidence that bits buy no verdict today: CONTRACT was kept with "no
    verdict changed", CHOICE's per-call bits are "dropped unless a miss
    calls for it", and the cone's seven counts include no width.

**2. The "whole codebase" premise.** WORLD_PREMISE, PREMISE_TEST,
UNSEEN_CALLERS, and the eight judged "as we'd agreed". **[candidate
overfit]**

- *Source:* a judging convention ("as we'd agreed"), not a goal.
- *Owner ruling, this session:* callers are always presumed impossible to
  list (`../goals.md`). CALLERS_PRESENT already leans that way: "present (not
  future), but unknown".
- *What it costs:* two fits (PREMISE_TEST's "two fits"), a frozen rule that
  failed (UNSEEN_CALLERS), and most of the parting between the eight and
  the twelve.
- *What dropping it loses:* the eight's whole-codebase verdicts stop being
  targets. They stay as evidence of the trade-off weight (how wide changes
  run against size, `split-test.md`), which is where the owner's KISS/Ro3
  reasons belong.
- *Recommendation:* adopt "always unknown". About 70% confident, because
  RULE_OF_THREE shows the owner does reason with caller counts. Under the
  clean-room design, that reasoning lives in `n*`, at trade-offs only.
- *Amended 2026-12-12:* the rebuild notes that "read is the whole scope"
  (READS_2's locals check) went against all six small wholes the owner
  chose. All six were judged as the whole codebase, so this item decides
  whether they count against the clean room's read term. Even if they do,
  `split-test.md` finds that the whole wins small programs when changes run
  wide. That is a weight, not a refutation.
- *Live alternative:* callers unknown for public names only, and known (so
  `n` counted) for an application's private ones. This is design-scorer's
  finer reading under PREMISE_DECLARED, undercut by PUBLISHING_NEUTRAL.

**3. Ground truth: owner verdicts or agent cost of change.** Not an overfit;
a choice of method.

- *Current:* progress means predicted agreements with owner verdicts. 71
  judged pairs in all, 28 of them the owner's (the twelve, the eight, the
  two, and reads-1's six), each costing the owner time, and noisy from
  unstated premises.
- *Clean room:* agents carrying out changes are the bulk ground truth, which
  is cheap and can be regenerated. Owner verdicts check the goals: a
  disagreement on a dominance pair means either a missing goal or a missing
  cost (`procedure.md` item 11).
- *Which is simpler:* the clean room, which spends less owner attention per
  bit.
- *What the current buys that `../goals.md` needs:* direct evidence of what the
  owner wants. NOT_THE_JUDGMENT and READER_EVIDENCE already say verdicts are
  evidence, not meaning.
- *Recommendation:* keep the owner verdicts, demoted to goal validation.
  Most of the held-out and sealing apparatus then gets cheap, not
  unnecessary.

**4. Test code is no part.** README; owner rulings on naming test support.
**[candidate overfit, of a symptom fix]**

- *Source:* a fixture moved out of a test file scored as added weight. The
  README itself says that where a rule lives in "types, laws or tests, the
  model sees the move's costs and none of its gain".
- *Clean room:* each test is an assertion (part of R) plus a harness (a
  caller, so it shows up as leak). Tests bound search.
- *What dropping the exclusion loses:* nothing, if tests are counted as
  guarantees and harness. Moving a fixture between files changes no reach.
- *Recommendation:* replace the exclusion. The owner's naming rulings
  (`testing/*` and the rest) still decide what counts as a harness.

**5. Meaning held fixed: "a pair must say whether its meaning changed."**

- *Clean room:* releasing a don't-care axis is a real simplification
  (owner, this session).
- *Current:* a dropped capability "always reads as simpler", so drops are
  kept out.
- This is a gap in the current design, not an overfit: it can't credit the
  simplification the owner named as important. → **improves**: compare
  under R, where a don't-care release deletes a decision node.

**6. Paths as a product, per function** (CASES_COST, PIPELINE, the path
algebra). Not an overfit; an unvalidated proxy.

- *Current:* entangled cases multiply, and that is what makes splits pay.
- *Clean room:* read cost is the scope, the locals in it, and the search
  nothing rules out.
- Both explain SPLIT_CHAINED_STEPS. **No verdict:** which tracks agent
  cost better is an empirical question (`procedure.md` item 10). Keep the
  path count as a candidate column.

**7. Names** (NAME_TELLS, NAME_FLOOR, TOLD_READABLE).

- *Current:* open. "Readable in place" has no count.
- *Clean room:* a name that tells is an interface that hides its body. Test
  it by hiding the body from the agent and checking whether the change
  still succeeds (`procedure.md` item 7). That counts "readable in place".
- → **improves**: it turns an open question into a procedure.

**8. Move taxonomy and per-move example pairs** (MOVES, MOVES_EXAMPLES, the
43). **No verdict needed.** INVERSE_MOVES and STATE already concluded that
no kind of move has a sign of its own, as the clean room holds. The 43
remain agent-labelled and read as whole-codebase (AGENTS_READ_WHOLE), so
under item 2 they are off-premise.

**9. Python only** (basedpyright). The goals ask for a wide domain. Not an
overfit; it's scope. → **improves** later through LSP and tree-sitter, with
no urgency.

## Kept outside the comparison

- **The explainer, the auditor, and the sealing discipline.** These are
  process, not the measure's design. They stand, and get cheaper under
  item 3.
- **Route and schedule for each verdict** (the four cells of the owner's
  redesign trigger): who reaches what, and when. That is the coordinator's
  work once the owner rules. None is proposed here.

## Rulings (2026-12-12)

Written into bukzor-tea's `docs/dev/unruled.kb/040` at the owner's request
(68eca59); quoted in `../goals.md`.

- **Goal:** "lower cost of change" replaces "simpler". Yes.
- **Candidate overfit 2, the whole-codebase premise:** dropped. Callers are
  always presumed unknown.
- **Candidate overfit 1, entropy:** kept only where it serves the goal. The
  owner also rules GEOMETRIC's thin waist itself overfit, so this
  comparison's "Convergent" entry on waists no longer holds the thin waist
  up as a goal. A waist matters only as far as it lowers cost of change.
- **Candidate overfit 4, excluding tests:** replaced. Tests are read as both
  assertion and harness.

## For the owner, in order of leverage

1. **The goal's name:** "lower cost of change" (this session) or "simpler,
   as code reads as it stands" (040). The headline argues they agree once
   cost of change is taken over every R′.
2. Candidate overfit **2**, the whole-codebase premise.
3. Candidate overfit **1**, entropy and widths.
4. Candidate overfit **4**, excluding tests.
