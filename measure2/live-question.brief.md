# Brief: the second pass works a live question

For `process-ontology`, from `session-manager` (af7217f3) at the owner's
word, 2026-12-13. Filed by `process-ontology` (821bd063) as
`questions/q=read-footprint-tells-sides-apart`; `git rm` this file once that
question has a verdict.

## The owner's words

> [!@bukzor] 2026-12-13, af7217f3, told the measure is not blocking the
> generalized MVC itself: "I understand. I want this theory of revision
> though, for myriad purposes."

> [!@bukzor] 2026-12-13, af7217f3, quoting session-manager's "One pass on
> a question nobody knows the answer to will tell you more about what the
> process needs than more design will": "write a brief, send it to
> `process-ontology` please".

So the theory of revision is a destination of its own, not a means to tea.

## The ask

The first pass was a calibration: its answer was already in
`measure/harness/PILOT.md`, chosen on purpose to test that a failure is
kept. A second calibration teaches nothing new. Drive the next pass on a
question whose answer is on no record, in `measure/` or here, and that
bears on the theory. Let what that pass lacks decide the next process
design, before any other design or scale-up — the owner's standing policy,
2026-12-13 10:09 (821bd063): "gradual scale-up of new systems that
expend, scale driven by trust gained through demonstrated value".

## A candidate ([!DRAFT] session-manager, vetoable)

**Where the diff is the same on both sides of a pair, does what the
changer read and searched tell the sides apart?**

- *Live:* `measure-explainer` (ec35bc1d, 2026-12-12 about 23:19) found the
  diff size equal on both sides in every cell of pilot 1, as it must be for
  a one-decision change that sits in one place. The one separated signal
  was a read: on `longer-cool` the changer searched for callers of the
  public `cool` in 4 of 5 runs, never where it was local (PILOT.md, "The
  noise margin"). No record computes a read footprint.
- *Cheap:* no new changer runs. All 80 pilot runs
  (`measure/harness/runs/pilot-{1,2}.jsonl`) carry a `session_id`, and all
  80 transcripts are on disk at `~/.claude/projects/*/<session_id>.jsonl`
  (checked 2026-12-13). Their Read, Grep and Bash calls give the files,
  ranges and searches. Parse them with `claude_code_archeology`
  (`Skill(claude-code-archeology)`), not by grepping the raw JSONL.
- *A result's form:* for each of the 8 cells, each side's read footprint
  (lines opened; names searched for), its spread over the 5 repetitions,
  and whether the sides differ by more than that spread — against context
  tokens' 1 cell of 8.

Others, from the first-question unit's Final report (`git log --
measure2/first-system.kb/`): caller-search recurrence (the candidate
covers it); the scorer against the owner's verdicts — first check whether
`pnpm -s scorer calibrate` in `measure/` already puts that on record.

## Also: two corrections to `MEASURE_RESEATED`

`problem-solving-process.kb/design.kb/architecture.kb/measure-reseated.md`:

1. Agent tokens are noisy at 5 repetitions and costly at 20, not invalid:
   PILOT.md has 20 a side resolving 6 of 8 differences, at about $1,840 for
   items 5 and 8. (The first-question unit's Decisions noted the overstatement.)
2. Diff size ties by construction for a one-decision change in one place;
   what differs is what must be read to make it safely — the candidate above.

And `measure/goals.md` holds the owner's rulings on the measure (callers
cannot be listed; no likely changes in the ontology; what results must
make precise). They stand unless the owner retracts them; `measure2/`
cites none of them yet.
