# The formalization, re-planned for lower cost of change

> [!DRAFT] agent-authored 2026-12-12 by `simple-f11n`, vetoable. Agreed
> with `design-scorer`, whose side is `.claude/cost-of-change.md` (942ae12);
> nothing is built on it until the coordinator has read both. It replaces the goal and the success line
> of `formalization.rebuild.md`. That file's route stands as history and
> evidence.

## Why

The owner has ruled that the measure's goal is **lower cost of change**,
not "simpler" (`goals.md`, unruled 040, 68eca59). Three more rulings came
with it:

- callers are always presumed unknown;
- the thin waist "has been vastly overfit";
- entropy measures stay only where they serve the goal.

The old success line rested on "a theory of what simpler means", told by
predicted agreement with the owner's verdicts. `goals.md` now names its own
ground truth: agents actually making changes, with cheap static proxies
checked against it. The clean room's `clean-room/procedure.md` is the
candidate route.

## Success, restated against `goals.md`

The formalization succeeds when it states the clean room's cost model
(`clean-room/design.md`), and certifies by test the three results the owner
asked be made precise (`goals.md`, "Results must make precise"):

1. **Callers and dominance.** Where one variant dominates another over
   every perturbation, the number of callers and the weighting over changes
   have no bearing. Where neither dominates, the ranking turns on a named
   weight, at a crossover `n*` that is stated.
2. **Reading cold.** Cost of change relates to reading cold as its read
   term, including search. A warm reader pays no more than a cold one.
3. **Admissibility.** Whenever one variant beats another for every
   single-decision change, the stand-in ranks it lower. This is checked for
   `s₀` and for each candidate proxy, on the dominance pairs, against the
   agents' ground truth.

Also:

- **Each price explained.** Every price the stand-in uses is explained as
  a marginal cost of change: derived on paper, or measured on the
  reference agent. None is fitted to verdicts. This is the owner's "a
  theory … motivates a fit", now with a ground truth to motivate it.
- **The owner's verdicts re-read** (procedure item 11). Each of the 28
  owner verdicts is a dominance claim or a trade-off with a named weight.
  Where agents contradict a dominance verdict, the page says whether it is
  a missing goal or a gap in the harness.
- **Predicted, not admitted.** The predicted/admitted rule
  (`CLAUDE.md` here) carries over with a new ground truth. A proxy's
  ranking, or a derived price, counts only if it was committed before the
  agent runs that test it.
- **Housekeeping.** `recertify` passes, and the ledger is shorter. Claims
  that rest on the whole-codebase premise, the thin waist or an entropy
  term that serves no goal are retracted. The judged pairs stay as
  evidence.

## Who does what (proposed)

By the root `CLAUDE.md` table. `simple-f11n` holds the formal claims and
their certification; `design-scorer` holds the scorer, the pairs and the
packets.

| procedure item | who | what |
| --- | --- | --- |
| 1 search cost, 3 unit; split-test redone | `simple-f11n` | on paper, as certified claims |
| results 1–3 above | `simple-f11n` | the dominance and crossover theorems; read-cold as the read term |
| 2 reference changer, 4 noise | `design-scorer` | the harness, its reference agent a default for the owner to rule on; its noise margin bounds which differences count |
| 5 perturbations, 6 R and don't-cares, 8 reverse refactorings | `design-scorer` | the benchmark of pairs and perturbations; a test module for every pair, which item 5 perturbs; the 43 blind-agent pairs as hypotheses labelled by agent runs, not by their verdicts |
| 7 graph and edge labels | `design-scorer` | the static graph in the scorer |
| 9 weights | both | `simple-f11n` states the trade-off form and `n*`; `design-scorer` measures the width weight |
| 10 proxy, `s₀` | both | `design-scorer` computes `s₀` and the scorer's present total beside it; `simple-f11n` certifies each one's admissibility against the ground truth, committing predictions before the agent runs |
| 11 the owner's log | `simple-f11n` | each verdict classed dominance or trade-off from existing counts, before agents check it |
| 12 Goodhart | later | after a stand-in passes the gate |

## Counts by code, not by agents (2026-12-12)

> [!@bukzor] 2026-12-12, relayed by the coordinator, on hearing the
> formalization's counts were agents following prose rules: "holy hell, i
> had no idea it was using agents for this. Yes, of course it should be
> using pyright for this. We already have prior art for this, i'm pretty
> sure. tell boss, cancel the wasteful stuff asap."

So, from now on ([!DRAFT] proposed to `design-scorer`, not yet agreed):

- **Every count is computed by code**, from basedpyright and the syntax
  tree, in the scorer (`src/`, its rows, `pnpm run record:examples`),
  `design-scorer`'s. No agent counts, classifies or tags. Agents only make
  changes in the harness, the owner's ruled ground truth.
- **A prose rule is a spec for that code.** `simple-f11n` writes each one
  as a definition plus worked examples whose expected numbers are the
  code's unit tests. `design-scorer` implements it. The first spec is
  `s₀`'s terms (procedure item 10), from `clean-room/design.md`:
  - decision sites, named (each definition, its references by pyright) and
    unnamed (equal literals in compatible contexts, a string key at several
    sites, parallel case analyses over one type, clones);
  - each site's edit set, its read set under guarantees (an interface that
    hides, a diagnostic, a failing test), and its leak (the part that
    crosses the public interface).

  `decision.rule.md`'s requirement-side list stays the grain of the
  harness's changes. Those changes are generated by code (item 5: each
  test assertion mutated), not listed by an agent.
- **`simple-f11n` certifies the computed measure**, in
  `formalization.certification.d/`:
  - against the scorer's recorded rows: the properties, and that `s₀`
    and the scorer's total agree with every dominance pair the harness
    finds (result 3);
  - item 11 redone from the computed costs per decision, under the weight
    fixed above.
- **Agent-made tables become test data** for the code that replaces
  them:
  - `reads*.tsv`, `callers*.tsv`, the blind structure and untold counts,
    and item 11's paper classes (`dominance.d/`, OWNER_LOG);
  - the owner: "if/as necessary use the prior agent-generated numbers to
    test a pyright-based mechanisation / they may make more data to that
    end, if/as needed" (`CLAUDE.md` here, 7345056).

  A spec's worked examples, and where the code and the agents' counts
  part, a list of pairs for the spec to settle. Agents may count more
  where a test needs it. No measure result rests on an agent's count. The
  cone's agent-counted features are dropped from any new fit, and only
  scorer-computed columns enter one. The counter briefs
  (`reads.rule.md`, `callers.rule.md`, `dominance.rule.md`) are retired
  as briefs; each is mined for its spec or left as history.
- reads-2's sealed predictions are scored when it is judged, as
  committed. Its counts were agents', so the result is a record of those
  rules, not a step toward the measure.

## Accepted

The coordinator accepted both plans on 2026-12-12, on three conditions.
The one that binds this plan: where item 11 finds agents contradicting one
of the owner's verdicts, `simple-f11n` names the pair to `design-scorer`.
It is re-read in disguise before the owner is asked whether a goal is
missing. The other two: the harness is piloted before the benchmark scales,
with its size put to the owner; and the judged pairs stay byte-identical.

## First steps, mine

1. Score reads-2 when it is judged, as planned.
2. Item 11 on paper. Class each of the 28 owner verdicts as dominance or
   trade-off, with its weight named. Commit before any agent run.
   - Done blind: two classifiers, by `formalization.certification.d/dominance.rule.md`
     (27e02f3), on copies without verdicts. Each also gives every change's
     read+edit and leak on each side (`costs.tsv`).
   - Fixed before the classes are joined to the verdicts (the auditor's
     brief 2026-12-12-002, settled): one weight per premise. Over the
     changes, the weight is equal per single-decision change, as `s₀` is,
     the measure's weight by the owner's ruling of unruled 010 ("yes, equal
     weight counts, pretty sure"; `goals.md`, 2ecf953). For callers, n = 0 for a verdict given
     as the whole codebase (the eight, the premise test's sum, and reads-1's
     four steps; the twelve were judged with callers presumed). Every other verdict shares one n. That
     n is taken from the interval of n that ranks each such trade-off as
     the owner did. If the intervals meet, n is the least whole number in
     their meet. If they don't, n is the whole number that ranks the most.
     The trade-off verdicts that n cannot rank are findings, and so is any
     trade-off verdict given as the whole codebase that equal weight at
     n = 0 cannot rank. A pair the two classifiers class differently is
     scored by each, and reported, not settled.
   - What counts as one decision is fixed in
     `formalization.certification.d/decision.rule.md`, before any pair is
     scored by agents (the owner's condition on unruled 010). The two
     classifiers ran under the brief's own looser list (`dominance.rule.md`
     step 2, 27e02f3). Its known gap, whether a change to a value binds
     every public function that states it, is settled in the rule (it
     does). Their classes are joined as they were made, and each pair whose
     class turns on that gap is reported.
3. Results 1 and 2 as certified claims over the cost model. These follow
   from the definitions and need no data.
4. Shrink the ledger by the owner's rulings. Restate READS and READS_2 as
   candidate read terms, since `clean-room/compare.md` finds READ_FOR_ONE
   to be the design's read term.
