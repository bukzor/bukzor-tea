# The harness pilot, and what the benchmark would cost

> [!DRAFT] agent-authored 2026-12-12 by the harness-pilot sub-agent of
> `design-scorer` (`../.claude/cost-of-change.kb/2026-12-12-004-harness-pilot.md`),
> vetoable. Procedure item 4 (`../clean-room/procedure.md`), on the
> reference changer of [REFERENCE.md]. The boss puts it to the owner.

## What ran

40 runs on 2026-12-12: 2 pairs of reads-1 × 2 changes × 2 sides × 5
repetitions, in a shuffled order, 4 at a time. Claude Code 2.1.346,
`claude-sonnet-5-5`. Records: [runs/pilot-1.jsonl]; tables:
`uv run measure/harness/report.py pilot-1`.

| pair | change | its decision (`../formalization.certification.d/decision.rule.md`) |
| --- | --- | --- |
| `bundle-or-split--3-users-need-both--library`: two helpers, or one returning both | `cup-240-ml` | a value: millilitres per cup |
| | `caption-without-colon` | a value: the text after the name |
| `four-steps-whole-or-split--whole-codebase`: four functions and a composer, or one function | `third-heat` | a case added to heat's case analysis |
| | `longer-cool` | a case's outcome: what cool adds at or below 320 |

The whole pilot cost $0.76; a run's median wall time was 12 s. No run had an
isolation problem or a permission denial, and none came near the 300k-token
stop: the largest read and wrote 39k. Every run passed its acceptance tests:
at this size, success does not tell the sides apart. A fifth change, `jar`
(a new function), was dropped as not one decision. Its 10 runs are in
[runs/pilot-1.superseded.jsonl].

## Two measures of tokens

- **total**: input, cache writes, cache reads and output, summed over the
  run's requests: what a run costs. Every request re-reads the fixed prompt
  and tools, 6.6k tokens, so 90% of a run's total is that prefix times the
  number of requests (3 to 5). Its noise comes in steps of one request,
  about 7.5k.
- **context**: the last request's input and output, less the first
  request's input. What the changer read and wrote for this change, each
  token once.

I propose **context** as the unit (procedure item 3). The total mostly counts
requests, and one extra request, which is common, hides any difference the
code makes. On the same runs, context resolves each side difference with 2
to 280 times fewer repetitions (the last column below).

## Results

| pair | change | side | ok | total: median (min-max) | context: median (min-max) | turns, median |
| --- | --- | --- | --- | --- | --- | --- |
| bundle-or-split | caption-without-colon | a | 5/5 | 22,118 (21,886-29,976) | 1,351 (1,066-1,785) | 3 |
| bundle-or-split | caption-without-colon | b | 5/5 | 21,958 (21,864-22,119) | 1,156 (1,123-1,187) | 3 |
| bundle-or-split | cup-240-ml | a | 5/5 | 30,265 (29,565-30,393) | 1,737 (1,397-1,943) | 4 |
| bundle-or-split | cup-240-ml | b | 5/5 | 31,303 (29,046-39,319) | 2,210 (1,250-2,662) | 6 |
| four-steps | longer-cool | a | 5/5 | 37,761 (29,592-38,412) | 1,751 (1,515-2,046) | 7 |
| four-steps | longer-cool | b | 5/5 | 28,834 (28,718-29,144) | 1,061 (1,005-1,246) | 4 |
| four-steps | third-heat | a | 5/5 | 29,201 (28,877-37,698) | 1,329 (1,167-1,686) | 4 |
| four-steps | third-heat | b | 5/5 | 29,143 (28,921-29,302) | 1,270 (1,133-1,465) | 4 |

| pair | change | measure | b - a (medians) | pooled sd | all runs of one side below the other's | runs per side to detect this b - a |
| --- | --- | --- | --- | --- | --- | --- |
| bundle-or-split | caption-without-colon | total | -160 | 2,495 | no | 3,800 |
| | | context | -195 | 209 | no | 18 |
| bundle-or-split | cup-240-ml | total | +1,038 | 2,833 | no | 117 |
| | | context | +473 | 408 | no | 12 |
| four-steps | longer-cool | total | -8,927 | 3,221 | yes | 2 |
| | | context | -690 | 162 | yes | 1 |
| four-steps | third-heat | total | -58 | 2,719 | no | 34,000 |
| | | context | -59 | 164 | no | 122 |

The last column is two-sided at 5% with 80% power, from the pooled sd.

## The noise margin

The margin is the run-to-run spread of 5 repetitions: the median over the 8
cells of each cell's range, max less min (procedure item 4).

| measure | median of the cells' medians | **margin**: median range | median sd |
| --- | --- | --- | --- |
| total | 29,172 | **4,459** (15%) | 1,937 |
| context | 1,340 | **525** (39%) | 201 |

One difference of four clears it: `longer-cool`, where side a, with the
steps as public functions, costs 690 context tokens more (65%), all 5 runs
of a above all 5 of b. In 4 of a's 5 runs the changer searched for callers
of `cool` (`grep cool|run|pipeline`); in b, where cool is a local, it never
did. That cost comes from the callers the changer cannot rule out, which is
`../goals.md`'s premise.

The other three differences, 59 to 473 context tokens, are inside the
margin. The noise swamps them, so the pilot cannot say which side they
favour.

## The program size at which differences would clear the noise

The coordinator asked for this, since the noise swamps most of the pairs'
differences. My estimate is **about 300 lines per side**, ten times these
pairs, which have 17 to 30 lines in `pkg/` and 12 to 29 in tests. It rests
on three numbers:

- **Noise.** The context noise is about 200 tokens sd, 525 range. It comes
  from the changer's choices: `sed` or Edit, reading the tests or not,
  how long its last message is. I assume it does not grow with the code.
- **Code.** Code costs about 7 tokens a line (25 characters a line here).
- **Difference.** I take the sides to differ, in what one change must read
  or write, by a quarter of the program (f = 0.25).

To clear the margin, f × lines × 7 ≥ 525, so lines ≥ 75 / f: 300 lines at
f = 0.25, 750 at f = 0.1, 150 at f = 0.5. Lines are what the numbers
support. Parts are not: these pairs have 1 to 5 parts of 2 to 6 lines each,
too few to price a part.

The weak assumption is the first. If the noise grows with the code, for
instance because a changer reads a file whole in some runs and in part in
others, the size rises with it. A second pilot of 40 runs on one or two
pairs of about 300 lines would settle it, for about $1.50 and 5 minutes.

## What the benchmark needs

The changes are those of items 5 and 8 over the 71 pairs (28 judged by the
owner, 43 by blind agents). By `decision.rule.md`, each pair has one change
per decision. By my count the two specs here have 16 decisions
(bundle-or-split) and 18 (four-steps), so I take 17 per pair. For item 8, I assume one reverse
refactoring per pair, with as many decisions. The costs per run are the
pilot's: 29k total tokens and $0.019 on average.

| plan | runs | total tokens | cost | wall, 8 at a time |
| --- | --- | --- | --- | --- |
| item 5 at 5 repetitions: 71 × 17 × 2 × 5 | 12,070 | 350M | $230 | 5 h |
| items 5 and 8 at 5 repetitions | 24,140 | 700M | $460 | 10 h |
| items 5 and 8 at 20 repetitions, to resolve ~200-token differences | 96,560 | 2.8G | $1,840 | 41 h |

At 5 repetitions, a difference counts as dominance only above the margin,
525 context tokens. At these pairs' size that leaves most single-decision
differences tied, as it left 3 of 4 here. Twenty repetitions bring the
smallest resolvable difference down to about 200 tokens (the 12 and 18 in
the second table).

**My recommendation**: run the benchmark on context at 5 repetitions, and
rerun at 20 only the cells whose difference falls within twice the margin.
Settle the size question first with the second pilot. If it holds, pairs of
about 300 lines (about $0.03 a run) give dominance at 5 repetitions, and a
packet of them could go to the owner.

[REFERENCE.md]: REFERENCE.md
[runs/pilot-1.jsonl]: runs/pilot-1.jsonl
[runs/pilot-1.superseded.jsonl]: runs/pilot-1.superseded.jsonl
