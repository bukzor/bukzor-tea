---
managed-by: Skill(llm-subtask)
status: open
---

# Plan: a measure of cost of change, the harness and benchmark side

> [!DRAFT] agent-authored 2026-12-12 by `design-scorer`, which runs it;
> vetoable: everything below.

The goal is lower cost of change (`../goals.md`; COST_OF_CHANGE in
`../simpler.md`), and agent-measured cost of change is its ground truth. The
route is `../clean-room/procedure.md`. Who does which of its items is agreed
with `simple-f11n` in `../formalization.cost-of-change.plan.md`, "Who does
what"; this plan is the `design-scorer` side. It supersedes `moves.md`,
whose end state was stated in "simpler" and GEOMETRIC's waists.

Accepted by the boss 2026-12-12 (621e308, 942ae12) on three conditions,
folded in below: a pilot before scale, the judged pairs byte-identical, and
re-reads at item 11.

## End state

The headline number of item 12: the share of refactors guided by the
measure that lower agent-measured cost of change, on a benchmark the
measure was not tuned on, with admissibility violations near zero (item
10's hard gate).

## Mine

- [ ] **Item 2, the reference changer.** A default proposed for the owner's
      ruling: model, prompt, tools (search, LSP references and diagnostics,
      the test runner), versioned with the measure.
- [ ] **Item 4, the harness and its noise, piloted first.** A few pairs, a
      few changes, each repeated: the noise margin and the tokens per run.
      Then, before any run at scale, this plan states how many runs the
      benchmark needs and roughly how many tokens. The boss puts that, with
      item 2, to the owner as one question. Run the reference changer on a
      variant and a change; cost in tokens read and written (item 3's unit,
      `simple-f11n`'s); repeated runs, medians, a noise margin from
      run-to-run variance on fixed pairs. The step most likely to force a
      redesign: if noise swamps small pairs, find the size below which the
      measure is undefined. If that size sits above the owner's judged pairs,
      the ground truth is checked against the owner another way: a larger
      packet for the owner to judge, its pairs at a size the pilot shows is
      measurable, offered with the pilot question.
- [ ] **Tests for every pair.** TESTS_READ, and item 5 perturbs test
      assertions, but the judged pairs have no tests. Each pair gains tests
      of the same requirements for each side, beside its sides, never in
      them: the code the owner and the agents judged stays byte-identical.
      The scorer reads tests "as both assertion and harness".
- [~] **Blind specs (the auditor, ffc5677).** The specs were written by
      agents who knew the verdicts, so a decision's grain may carry them. A
      writer seeing only the code writes second specs for four of the 16
      packet pairs, drawn by `secrets`; a third agent, seeing neither
      verdicts nor which spec is which, reads decisions from both by
      `decision.rule.md`. If any pair's decisions differ, every spec shares
      the cause: all are rewritten blind and the blind ones are used. The 16:
      all same, 4 of 4 (`../test/examples/blind-specs-1/`). The 55 under
      `moves/`, whose writers differ: the same check on four of them once
      units 001 and 002 land.
- [ ] **First agent runs after the pilot: item 11's candidates**
      (`simple-f11n`, OWNER_LOG, cc77815), run before the rest of the
      benchmark: owner ties both blind classes call a dominance
      (`moves/equal/restated-or-shared--2-users`,
      `moves/equal/special-or-general--2-rules`: if agents confirm, each
      becomes a disguised re-read); the small wholes judged as the whole
      codebase (the eight's 2x2 chained, product, one-record and 3x3
      chained, premise-test's sum: the paper finds the split cheaper); and
      the trade-offs no n ranks (reads-1's bundle as a library,
      `lower-bad-flag--2-of-3`).
- [ ] **Items 5, 6, 8, the benchmark.** Seeded from the pairs on disk: the
      28 the owner judged (item 11's, classed by `simple-f11n` first), the 43
      blind agents judged (their verdicts become hypotheses, labeled by agent
      runs and not by verdict), reads-2's 11 when judged, and reverse
      refactorings (item 8) for known dominance. Perturbations: mutated
      assertions, and changes to requirements proposed from each pair's
      spec. Don't-care candidates go to the owner.
- [ ] **Item 7, the static graph.** Nodes and edges from LSP and
      tree-sitter, and the hiding label checked by agent runs with the
      callee's body hidden, then fitted to a static proxy.
- [ ] **Item 9, the width weight, measured** in the form `simple-f11n`
      states, only over enumerated perturbations, every single-decision
      change weighted equally; item 5's LLM-proposed changes serve only as
      counterexamples to dominance (the auditor's brief, settled). The equal
      weight is the owner's ruling, "yes, equal weight counts, pretty sure"
      (unruled 010, filed in `../goals.md`, 2ecf953). What counts as one
      decision is fixed by `simple-f11n` before any pair is scored
      (2025491): `../formalization.certification.d/decision.rule.md`
      (6aa3236), read from each pair's `spec.md`; the perturbations, and the
      harness's changes, the pilot's included are enumerated by that definition, and
      none is enumerated before it is committed.
- [ ] **Item 10, s₀ computed,** and the scorer's present total run beside
      it as a second candidate, both against the same ground truth;
      `simple-f11n` certifies admissibility, its predictions committed
      before the runs.

## Order

Item 2 and the tests first, then item 4, which gates everything after it.
The benchmark grows while the harness's noise is measured. Item 12 comes
last.

## Packets to the owner

`reads-2` stands as evidence (the boss, 2026-12-12) and goes to item 11
once judged. No further packet is planned. Where agents contradict one of
the owner's verdicts, `simple-f11n` names the pair, and I build it as a
disguised re-read before the owner is asked whether a goal is missing (the
owner's "yes" to re-reads, landed at item 11).

## Units

`cost-of-change.kb/`, the protocol in its `CLAUDE.md`.
