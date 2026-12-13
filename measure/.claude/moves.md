---
managed-by: Skill(llm-subtask)
status: superseded by cost-of-change.md
---

# Plan: the scorer agrees with the moves of a change of presentation

The owner's asks are MOVES and MOVES_EXAMPLES in `../simpler.md`, of the
moves in the formalize skill's ledger `claims.kb/presentation.md`; and,
2026-12-08: "I'm only describing the end-state, not the next steps".

> [!DRAFT] agent-authored 2026-12-08 by the session `design-scorer`, which
> runs it; vetoable: everything below.

## The end state

1. For each move of the theory (fold, cut, lift or lower, generalize,
   restrict, re-represent, drop or defer) and for its degrees (eliminated,
   localized, checked, restated), at least one example that a knowledgeable
   reader finds obviously simpler after the move, and at least one
   counterexample, the move badly applied, obviously worse after.
2. The owner has read them and agrees with each label (unmet for the 43
   move pairs before packet 1: their labels are blind agents' verdicts,
   units 002, 005 and 010, which the owner has not ruled on). They are labels: the
   scorer is never tuned against an example the owner has not seen.
3. The scorer ranks rightly, by its total, every pair of a packet judged
   after everything deciding its answer was committed: predicted, by the
   owner's ruling in `../CLAUDE.md`. Its agreement with pairs judged before
   is admitted, welcome, and no finish line. Where it disagrees, item 4's
   account may name the verdict as the error, if the owner, shown why,
   agrees. The brief's properties still hold, and `calibrate` has not
   fallen.
4. Every price the total uses is motivated, not only fitted: each follows
   from a principle in `../simpler.md` (what a reader must trace, GEOMETRIC's
   waists), stated before the packet that tests it. Predicting without that
   is a fit, not the theory asked for (`../CLAUDE.md`, 04c9177).

Where the model stands now, and what each move would need: `../README.md`,
"What counts as simpler". Every count of pairs ranked below is admitted
but the one marked predicted (`../CLAUDE.md`).

## Milestones

- [x] **M1, the examples.** Done 2026-12-09: 26 pairs, every label kept by a
      blind judge on `fable` (005: 8 of 8, a83f787..084c6cd, accepted:
      coordinator, the packet checked to match the cases). Written as cases under
      `test/examples/moves/`, each pair's agreement a test, the disagreements
      todos: [001](moves.kb/2026-12-08-001-examples.md), done (534545d,
      accepted: coordinator): 23 pairs, 17 agree; the six misses are a rule
      written where code tells nothing apart (an `assert`, a library call),
      and names pricing each field read. Then the owner reads them (end
      state 2), and their verdicts are filed on the cases. The owner,
      2026-12-08: "ask boss for a fable subagent to judge, then continue on
      your own judgement": the judge, [002](moves.kb/2026-12-08-002-judge.md),
      done (a535e0f, accepted: coordinator): 22 of 23 blind agreements; keep
      21, fix 11, drop 17 (the scorer was right), and five gaps. Applied by
      [004](moves.kb/2026-12-08-004-examples-revised.md), after 003; the new
      pairs judged blind again by 005.
- [x] **Paths**, from the todo entry, independent of the labels: the path
      rules the examples refuted, one of which (`assert`) is behind a miss:
      [003](moves.kb/2026-12-08-003-paths.md), done (e150f6f..065422d,
      accepted: coordinator, with its `Part.reach` outside the file list):
      all nine fixed; `calibrate` 5 of 5 (022 by one point); moves 20 of 23.
- [x] **Names and writes**, the design ledger's `(todo)`s
      (`../claims.md`): SIGNATURE_BY_USE, WRITES_PER_ATTRIBUTE, LOOKUPS:
      [006](moves.kb/2026-12-09-006-names-and-writes.md). The second judge,
      [005](moves.kb/2026-12-09-005-judge-again.md), runs beside it on
      `fable`, launched by the coordinator. Done 2026-12-09 (73d05a8..3e0429e,
      accepted: coordinator): WRITES_PER_ATTRIBUTE kept; SIGNATURE_BY_USE and
      LOOKUPS reverted on the gates, waiting on SHARED_NAME and PAIR_022;
      `calibrate` 5 of 5, moves 24 of 26.
- [x] **Names retried**, under SHARED_NAME and RETURN_ELEMENTS:
      [007](moves.kb/2026-12-09-007-names-retried.md). Done 2026-12-09 (f1abd79..2ead142, accepted:
      coordinator): both reverted on the gates; both wait on PAIR_022.
- [ ] **The new gate** (the owner, 2026-12-09: the real project's pairs
      demoted, `calibrate` reported only; ADVERSARIAL in `../claims.md`):
  - [x] [008](moves.kb/2026-12-09-008-names-under-the-new-gate.md): LOOKUPS
        back, SIGNATURE_BY_USE per element. Done 2026-12-09 (cf1920a,
        e2392a2, accepted: coordinator): both kept; moves 24 of 26.
  - [x] [009](moves.kb/2026-12-09-009-break-the-scorer.md): the red team.
        Done 2026-12-09 (cfe0a49, accepted: coordinator): 15 pairs, 3 hits,
        12 misses as todos, unjudged.
  - [x] [010](moves.kb/2026-12-10-010-judge-adversarial.md): a blind judge
        of 009's pairs, on `fable`. Done 2026-12-10 (31085c6..80fd249,
        accepted: coordinator): 14 kept, `equal/format-spellings` dropped;
        the scorer agrees on 3 of the 14.
  - [x] [011](moves.kb/2026-12-10-011-lambdas-as-parts.md): every
        function or lambda a part, nested ones included (PART, LIFT_FREE in
        `../claims.md`). Done 2026-12-10 (4a107e9, accepted: coordinator):
        `generalize/bad-rule-table` fixed, the `put` and closure defects
        closed; `bad-functions-as-lambdas` still ties.
- [ ] **Pairs at thresholds** (the owner, 2026-12-11: "minimalistic, small,
      and \"obvious\" examples"):
      [014](moves.kb/2026-12-11-014-pairs-at-thresholds.md): small pairs
      the owner judges unlabelled, each at one threshold of the
      formalization's theory. Built 2026-12-11 (abde0a3, accepted: coordinator):
      twelve pairs, the counts fixed there; `simple-f11n`'s predictions,
      then the owner's verdicts on `test/examples/threshold-judging/PACKET.md`. Judged
      2026-12-11 (f0919c8); the quality check `VERDICTS.md`.
      [x] [018](moves.kb/2026-12-11-018-file-the-owners-pairs.md): the twelve
      filed as judged pairs. Done 2026-12-11 (d699461, accepted:
      coordinator): the scorer ranks 1 of 12, predicted (its rules at
      c401872, the verdicts at f0919c8); moves 39 of 55, 16 misses: 1
      predicted, 38 admitted.
- [x] **PREMISE_TEST**, `simple-f11n`'s (`../formalization.md`, 3f9ed02): two
      crossed pairs, the join against the premise.
      [023](moves.kb/2026-12-12-023-premise-pairs.md), the pairs (732b5b3,
      accepted: coordinator); two blind counts (b82d6ac); `simple-f11n`'s
      verdicts (fe40276); the packet drawn (77c7d8b),
      `test/examples/premise-test/packet/`.
      UNSEEN_CALLERS failed before any pairs (`simple-f11n`, b14ae32,
      b959523); none are built for it. READ_FOR_ONE's count frozen at
      7a56298; packet `reads-1`, built by unit 024 (accepted: coordinator)
      under `../held-out/`, counted blind, predicted by `simple-f11n`, every
      commit sealed, judged (held-out 41b7a71, sealed 60e4a96), moved to
      `test/examples/reads-1/`: of five single verdicts, READ_FOR_ONE's count
      2, the cone 3, the scorer 3, all predicted (`VERDICTS.md`).
      Packet `reads-2` (`../held-out/`): new pairs and disguised re-reads
      chosen by READS_2 (ad6e6bc), counted blind, predicted by `simple-f11n`
      (READS, READS_2, the cone), drawn, every commit sealed (a147a21); out to
      the owner. After judging: ask the owner about each flip, keep both
      verdicts.
- [ ] **A held-out test of the amended rule**, the owner's, scheduled
      ahead of the rest (`/.claude/todo.kb/2026-12-11-001-*.md`):
      [020](moves.kb/2026-12-11-020-held-out-pairs.md), the pairs (step 2),
      done (6ba343c, accepted: coordinator): eight pairs; the blind counts
      (step 3) by two fresh counters (d4e6160); the model's verdicts
      committed by `simple-f11n` (ae6468c, EIGHT_PREDICTED); the owner's
      packet drawn, `test/examples/held-out/PACKET.md`. Released to the owner once the
      tie's width (a1190cd) and [022](moves.kb/2026-12-11-022-design-019-predicts.md),
      019's design scoring the eight (07a5b35), were committed; 019's build held until
      the packet is judged; judged (7b5c39e), and not built: BUNDLE, its one
      part active on the eight, turned two right verdicts wrong as the whole
      codebase (with callers unseen, untested); its other
      parts are untested by a prediction, and go to new pairs before any
      build (`../CLAUDE.md`). When built, its counts on the eight are compared
      with `test/examples/held-out/design-019.md`; on a pair where they
      differ, its agreement is admitted, not predicted (the auditor's
      `audit.kb/briefs.kb/2026-12-11-000-*.md`, item 4).
- [x] [019](moves.kb/2026-12-11-019-design-for-the-misses.md): the
      smallest change that ranks the owner's pairs, designed before built.
      Done 2026-12-11 (e611dc8, accepted: coordinator): six changes, 51 of
      55 by its approximation; for the owner before any build.
- [x] [015](moves.kb/2026-12-11-015-what-no-price-ranks.md), on `fable`
      at the owner's word: why no price ranks `bad-functions-as-lambdas`
      and `bad-names-as-letters`, and what follows. Done 2026-12-11 (c92407d,
      accepted: coordinator): names withheld, inside simpler and uncountable
      by syntax; filed as NAME_TELLS and its children in `../simpler.md`.
      [017](moves.kb/2026-12-11-017-name-measures.md), the owner's follow-up
      on `fable`: done 2026-12-11 (accepted: coordinator): bits a name is short
      of log2 of its namespace bound mute names from below (NAME_NEED,
      NAME_FLOOR); with them the cone admits all 43 pairs at a hand count.
- [x] [016](moves.kb/2026-12-11-016-self-names-its-class.md), after 014: a method's `self` names its class, as the function's
      annotation does (TOLD_OR_READ; `formalization.md`, JUDGE_FORCES);
      and the checker blind to the repository's `.venv`, which it now
      finds under the default configuration (`program.test.ts` fails).
      Done 2026-12-11 (e05fdfb, c401872, accepted: coordinator): both
      kept; `equal/method-or-function` agrees, moves 38 of 43.
- [ ] **Widths**, the design ledger's WIDTHS theory:
  - [x] [012](moves.kb/2026-12-10-012-contracts.md): CONTRACT, a
        parameter paying what its type fails to tell; widths as polynomials
        in the units. Done 2026-12-10 (7c145ae, accepted: coordinator): kept,
        no verdict changed. CONTRACT prices what a callee refuses, and none
        of the misses hides that: their untold facts are what a reader
        infers (TRACING_COSTS in `../simpler.md`), which nothing prices yet.
  - [ ] CHOICE, per-call bits: dropped unless a miss calls for it; none
        does today.
  - [x] [013](moves.kb/2026-12-10-013-untold.md): UNTOLD, a part paying
        for each fact it leaves its reader to find. Done 2026-12-10 (5a614e3,
        accepted: coordinator): moves 31 → 37 of 43, none lost; the price 2
        (UNTOLD_PRICE) for the owner's review.
- [ ] **M2, kinds as parts.** Each class, protocol and type alias scored by
      the package's kinds it names. Units briefed once M1 is ruled on.
- [ ] **M3**, folded into "Widths" above: a type parameter free, a `Literal` its cases,
      a union a sum, a product of fields.
- [ ] **M4, a reader per layer**, for lift and lower: one layer's parts and
      the interfaces it imports, the layers as `layering/policy.md` declares
      them.

M2 to M4 are the model's guesses at what the examples will need. The
examples decide: a milestone no disagreement calls for is dropped, and one
they call for that is not listed is added. Each change is kept if the
agreements do not fall, the properties hold, and `calibrate` does not fall.
