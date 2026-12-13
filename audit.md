# The audit: how firmly the work stands, judged apart

Written for the owner by the session `auditor`. Each run starts in a fresh
session and judges from the records alone. `explainer.md` says what is
known. This says whether the records hold it as firmly as they claim, and
what no plan holds. The explainer cites this file. This file does not
write the explainer, and it directs no agent.

## How to read it

- `audit.kb/judgments.kb/`: one file per judgment, each naming the commit
  it judged. A newer run rewrites a judgment in place, so `git log -p`
  shows its history.
- `audit.kb/briefs.kb/`: what the auditor sent the coordinator, where a
  finding would direct work or touches two agents.

## The clean room, at d23fa5b

Since 22:21 the goal has been lower cost of change, with agent-measured
cost as the ground truth (`measure/goals.md`). The judgment is
`audit.kb/judgments.kb/does-the-clean-room-adoption-hold.md`, occasioned
by the librarian's concerns. In short, the change is right: it gives the
prices a source, which your ruling on theory asked for. Three faults
mattered, and all are settled:

- **"No likely changes", settled by your ruling.** Whole against split
  needed a weight on how wide changes run. You accepted an equal weight
  over every single-decision change, fixed in advance, as keeping likely
  changes out: "If we can get the same effect for cheap, the reason for
  the ruling goes away." That also lets your trade-off verdicts fail
  against it. One condition, mine: fix what counts as one decision before
  any pair is scored.
- **The ground truth checked against you below its noise:** resolved.
  If the pilot finds your pairs too small, you get a larger packet at a
  size it can measure.

All five items of the brief have landed (checked at d23fa5b). One residue:
the specs that set each pair's decisions were written by an agent that
could see your verdicts, though told to write "from what the code does".

The rest of this file judges the route the clean room replaced. It stays
as that route's record.

## Where the measure stood, at 2faa485 (your ruling on 010 at 38bdc04)

The held-out test stood. Every verdict was predicted, every miss is
recorded, and no rule was rescued. The model as frozen is refuted, since
no prices fit all your verdicts. Your account of why, that the code had
unseen callers or not, held on both new pairs. I withdraw my question
about which pairs you judged before the cover letter changed: your words
answer it.

Three things the records state more firmly than the evidence:

- **The sum pair was a miss of the counting rule**, on the very move GLUE
  was written for, and it is your plainest verdict of the eight. No
  premise explains it. The records file it as a pricing note.
- **The premise test's "two predicted agreements" are copies.** Each new
  pair has the exact counts of one pair you had already judged under the
  same premise. That design let the test tell premise from join, and it
  did. But neither agreement is evidence for a theory, and you knew the
  hypothesis, since it was your own.
- **Your premise account covers the twelve pairs you judged.** The
  records apply it to all 55, but you did not judge the other 43. Blind
  agent judges kept them, and no premise was put to them. You expect
  agents read such code as the whole codebase, and the judges' reasons
  bear that out. So the verdicts given with callers presumed are your
  twelve alone.

It is still a fit. You ruled that predicting alone keeps it one: a theory
"has something explanatory that *motivates* a fit, may even suggest
corrections to the thing that's being fit where it disagrees" (2026-12-12).
The rebuild plan's goal already says so. Its success line and
`measure/CLAUDE.md` do not, and no plan motivates the prices, which is now
the largest gap. One predicted agreement meets the bar I proposed, the
named rate. It is evidence, not a theory.
