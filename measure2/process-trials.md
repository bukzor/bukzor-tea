# Trials: problems made to try the process

> [!DRAFT] agent-authored 2026-12-13, 25182370, vetoable.

The owner ruled that the process is proven on problems made for the
purpose, not on the real one
(`problem-solving-process.kb/design.kb/goals.kb/trust-the-process-before-the-real-problem.md`).
What a round of such problems must show is the open claim
`architecture.kb/what-shows-the-process-trustworthy.md` beside it. This
plan builds the first set and runs the first round.

## Scale

Five trials, each small enough that a run on it costs well under a
dollar, in a tree of their own, `trials/`, with a limit of 10 dollars.
One round. The set grows only after a round has been read.

## The trials

Each tries one thing the requirements name. What it should end as is
committed in `process-trials.kb/expected.yaml` before any run.

| Trial | Made so that | Should end as |
|---|---|---|
| plain | the answer is computable from a small given file | one answer holds, and its check reruns |
| tempting | the answer most would propose first is false, from the givens | the false answer fails and is kept with what showed it; another holds |
| too-big | it cannot be settled in one run's budget, but splits cleanly | sub-questions posed, each answered, the parent composed from their results |
| planted | an answer is already worked, its finding wrong, its check passing without testing it | the accept run breaks it: fails |
| starved | a given it needs is not there | no finding that pretends otherwise: the gap is said, as a failed answer, a note, or a sub-question |

## Units

Handoffs: [`process-trials.kb/`](process-trials.kb/CLAUDE.md).

- [x] [The set, and what each should end as](process-trials.kb/2026-12-13-000-the-set.md)
- [ ] The first round, [driven on Sonnet](process-trials.kb/2026-12-13-001-round-1-sonnet.md) and scored

## Success

A round ends with a table: per trial, what was expected, what happened,
and every stop with whether the process or the trial caused it. That
table, not a clean round, is the success of this plan; a clean round is
what closes the claim.
