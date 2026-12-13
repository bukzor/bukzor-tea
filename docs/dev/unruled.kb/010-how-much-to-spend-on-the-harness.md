# How much to spend on the harness

> [!DRAFT] agent-authored 2026-12-12 by the coordinator. Vetoable.

**Open:** `measure/harness/PILOT.md` (both pilots), then
`measure/harness/REFERENCE.md`, "The stipulation". **Talk it through with:**
`design-scorer`.

Your ground truth is an agent making changes (`measure/goals.md`). Two
pilots, 80 runs for $2, show:

- **Size doesn't help.** At 14 times the lines, the noise doubled, and no
  difference cleared it. Larger pairs, and so the larger packet for you,
  are dropped.
- **Repetition does.** At 20 runs per side, 6 of the 8 differences seen were
  resolved. One of them was your callers premise at work: the agent spent
  65% more searching for callers of public functions.

The changer is Claude Code running Sonnet 5.5 at medium effort, with tools
for files and the shell and no web. The unit is the tokens it reads and
writes for a change (`simple-f11n`'s choice). Costs are as Claude Code
reports them.

| option | what it covers | runs | cost |
| --- | --- | --- | --- |
| A, the full plan | all 71 pairs, changes and reverse refactorings, 20 repetitions | 96,560 | $1,840 |
| B, recommended | your 28 pairs, changes only; 5 repetitions, then up to 20 where a difference is close | about 12,000 | about $230 |
| C | nothing more | 0 | $0 |

B checks your verdicts first and costs an eighth of A. The 43 pairs agents
judged, and the reverse refactorings, wait on what B shows. Every estimate
assumes 17 decisions per pair, an agent's count that code is replacing now.

Which option, and is the changer acceptable?

**If you say nothing:** nothing runs (C). `design-scorer` and `simple-f11n`
go on with the counting code, which costs no runs.

**Recorded in:** `measure/goals.md`, beside the ground truth.
