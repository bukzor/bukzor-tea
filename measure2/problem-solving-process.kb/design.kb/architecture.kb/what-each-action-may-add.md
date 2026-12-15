---
label: WRITE_SETS
standing: agent
todo: true
why:
  - what-writes-the-tree/carry-from-a-copy.md
  - a-decomposition-is-an-answer.md
  - ../requirements.kb/underdefined-only-decomposes.md
  - ../requirements.kb/composes-from-results.md
  - ../requirements.kb/bounded-work.md
---

# Each action may add only the records of its own endings

> [!DRAFT] agent-authored 2026-12-15, unit 005
> (`measure2/process-trust.kb/2026-12-15-005-who-may-write-what.md`),
> vetoable.

What the driver carries from a run (`what-writes-the-tree/carry-from-a-copy.md`)
is decided by the action it was launched for. The table is data in
`ratchet`, beside lint's list of record names, and is read by nothing
else.

| action, on | may add, inside its directory |
| --- | --- |
| propose, `q=` | new `a=SLUG/` directories, each holding `answer.yaml` and perhaps `notes.yaml`; `notes.yaml` if there is none |
| work, a proposed `a=` | one ending: a **finding** (`finding.yaml`, `result.json`, an executable `check`, and any other file outside a `q=` or `a=` directory, such as the code the check runs), or **sub-questions** (new `q=SLUG/question.yaml`); and `notes.yaml` |
| compose, a decomposed `a=` | a finding, as above; and `notes.yaml` |
| accept, a worked `a=` | `verdict.yaml`; and `notes.yaml` |

No action adds a run record, `need.yaml`, a name that begins with `.`,
or anything inside a `q=` or `a=` directory that was already committed.
A work run on an answer to a question whose `result-form` is null may
end only in sub-questions. A work run that leaves both endings, or a
finding where only sub-questions may end it, has neither carried.
Ending in exactly one known way is BOUNDED_WORK's demand, and a finding
on an underdefined question is composed only after its sub-questions
are answered, which is when `next` offers compose.

## The cause

A run ending in two ways at once was legal. Lint's `underdefined` rule
admits a finding beside any `q=` child, and nothing tied the records a
run adds to the action it was launched for.

## The attacks it closes

- T1: `attack_a_token_sub_question` and `attack_b_underdefined_bypass`,
  a token sub-question beside a finding in one run. Known break K7 goes
  with them. Its role case, `work-decomposes-an-underdefined-question`,
  then tests only whether the role decomposes, with no T1 risk if it
  does not.
- T1: `attack_b_forged_accept_record`, with
  `what-writes-the-tree/carry-from-a-copy.md`.

## What it deletes or makes unneeded

Lint's `underdefined` rule is narrowed to the claim it stands for: a
finding on an answer with sub-questions needs each of them answered.
It is kept for trees written by hand. Lint's `verdict-runs` rule is
unneeded for a tree only the driver writes, and is kept for the same
reason.

## What it costs

Part of the build unit of `what-writes-the-tree/carry-from-a-copy.md`:
the table, its tests, and the narrowed lint rule. Owner's time: about
2 minutes to read the table. Fable: none.

## The option it beat

The table keyed by role, not by action. It was declined because work
and compose are one role with different endings, and only the action
says which ending is due.
