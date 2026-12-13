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

## The second pilot: pairs of about 300 lines

The first pilot's estimate was that differences would clear the noise at
about 300 lines per side, if the noise did not grow with the code. This
pilot tested that (`../.claude/cost-of-change.kb/2026-12-12-005-pilot-at-size.md`):
40 runs on 2026-12-12, on two new pairs grown from the first pilot's
designs, with the same harness, changer and isolation. Records:
[runs/pilot-2.jsonl]; tables: `uv run measure/harness/report.py pilot-2`.

| pair ([pairs/]) | lines in `pkg/`, a / b | change | its decision |
| --- | --- | --- | --- |
| `firing-steps-whole-or-split`: five chained steps as functions, or inline in one | 318 / 284 | `slower-heavy-bisque` | a case's outcome: the bisque rate for a heavy load |
| | | `thick-above-12-mm` | a value: the thickness above which a load is thick, bound to two steps |
| `label-measures-bundle-or-split`: seven label parts as functions, or one `prepare` giving all | 291 / 275 | `cup-240-ml` | a value: millilitres per cup, bound to six labels |
| | | `serving-60-g` | a value: grams per serving, bound to one label |

The code under test is one or two modules, 27% and 42% of side a's lines;
the rest is the same on both sides. The pilot cost $1.24, and every run
passed its acceptance tests with no isolation problem and no permission
denial. The largest run read and wrote 66k tokens in total.

| pair | change | side | total: median (min-max) | context: median (min-max) |
| --- | --- | --- | --- | --- |
| firing-steps | slower-heavy-bisque | a | 35,335 (34,602-47,235) | 4,193 (3,770-4,949) |
| firing-steps | slower-heavy-bisque | b | 33,745 (32,559-43,964) | 3,335 (2,794-3,602) |
| firing-steps | thick-above-12-mm | a | 44,466 (43,716-45,925) | 3,763 (3,538-4,476) |
| firing-steps | thick-above-12-mm | b | 45,208 (44,900-45,971) | 4,117 (4,110-4,444) |
| label-measures | cup-240-ml | a | 45,060 (41,180-65,860) | 3,896 (2,845-4,822) |
| label-measures | cup-240-ml | b | 53,375 (43,209-54,861) | 4,196 (3,613-4,309) |
| label-measures | serving-60-g | a | 38,382 (33,250-63,445) | 2,478 (1,826-3,483) |
| label-measures | serving-60-g | b | 40,605 (36,304-54,575) | 1,604 (1,390-3,581) |

| change | context b - a | pooled sd | all runs of one side below the other's | runs per side to detect |
| --- | --- | --- | --- | --- |
| slower-heavy-bisque | -858 | 391 | yes | 3 |
| thick-above-12-mm | +354 | 311 | no | 12 |
| cup-240-ml | +300 | 615 | no | 66 |
| serving-60-g | -874 | 822 | no | 14 |

### The noise grows with the code

| | pilot 1 | pilot 2 | ratio |
| --- | --- | --- | --- |
| lines in `pkg/`, mean of the sides | 21 | 292 | 14.2 |
| context, median of the cells' medians | 1,340 | 3,830 | 2.9 |
| context sd, median over cells | 201 | 424 | 2.1 |
| **margin**: median within-cell range | 525 | 1,058 | 2.0 |
| side difference, median of the four sizes | 334 | 606 | 1.8 |
| that difference over the margin | 0.64 | 0.57 | |

So the assumption failed: the noise doubled. The changer reads the whole
module a change is in, and the edits, the test runs and its last message
vary with the code it read. Over this range the noise grows as about the
0.28 power of the lines (2.1 = 14.2^0.28) and the side differences as about
the 0.22 power.

### How many differences clear the margin

None of the four exceeds the margin of 1,058 context tokens. One is
separated: in `slower-heavy-bisque`, all 5 runs on side a cost more than
all 5 on side b, by 858. Side a's `firing.py` has 83 lines against 47, and
in every run the changer read the whole of it. In the first pilot, too, one
of four was separated, and that one cleared its margin.

### The size, revised

**No size clears the noise at 5 repetitions.** The differences grow more
slowly than the noise, so their ratio falls with size, from 0.64 to 0.57
here. The fitted powers rest on two sizes and four differences each, but
even if the differences grew as fast as the noise, the ratio would stay
near 0.6 and never reach 1. Repetitions are what resolves differences, at
any size: 20 per side would detect 6 of the 8 differences seen across both
pilots (the "runs per side" columns: 1 to 18). The other two need 66 and
122.

### What a benchmark costs

Since repetitions buy resolution and size does not, a benchmark should stay
at the owner's pairs' size and run 20 repetitions. Over items 5 and 8 that
is 96,560 runs, 2.8G total tokens and about $1,840 (the table below). At
300 lines it would cost more and resolve no more: $0.031 and 44k tokens a
run, so at least $2,990 and 4.2G tokens, and more, since a larger spec has
more decisions to change.

## What the benchmark needs

The changes are those of items 5 and 8 over the 71 pairs (28 judged by the
owner, 43 by blind agents). By `decision.rule.md`, each pair has one change
per decision. I assume 17 decisions per pair, near the two first-pilot
specs, until the decision counter in `../src/` gives the number. For item 8, I
assume one reverse refactoring per pair, with as many decisions. The costs
per run are the first pilot's: 29k total tokens and $0.019 on average.

| plan | runs | total tokens | cost | wall, 8 at a time |
| --- | --- | --- | --- | --- |
| item 5 at 5 repetitions: 71 × 17 × 2 × 5 | 12,070 | 350M | $230 | 5 h |
| items 5 and 8 at 5 repetitions | 24,140 | 700M | $460 | 10 h |
| **items 5 and 8 at 20 repetitions** | 96,560 | 2.8G | $1,840 | 41 h |

At 5 repetitions, most single-decision differences are ties: across both
pilots, 7 of 8 fell inside the margin. At 20, most are resolved.

**My recommendation**: run the benchmark on context, at the owner's pairs'
size, at 20 repetitions per side ($1,840). Or run it at 5 repetitions and
rerun at 20 only the cells whose difference falls within twice the margin,
which costs less by the share of cells already clear.

[REFERENCE.md]: REFERENCE.md
[runs/pilot-1.jsonl]: runs/pilot-1.jsonl
[runs/pilot-1.superseded.jsonl]: runs/pilot-1.superseded.jsonl
[runs/pilot-2.jsonl]: runs/pilot-2.jsonl
[pairs/]: pairs/
