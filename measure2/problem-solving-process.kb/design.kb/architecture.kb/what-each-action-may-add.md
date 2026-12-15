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

## Amended: decompose, and what no action adds

> [!DRAFT] agent-authored 2026-12-15, unit 016 via sitting 25182370,
> vetoable. Written against `ratchet`'s `lint.WRITE_SETS`,
> `lint.NEVER_ADDED` and `drive.py`'s carry. It supersedes the table above
> and the sentence on a null `result-form` where they differ.

- There is a fifth action, `decompose`: work on a proposed answer whose
  question's `result-form` is null. Its only ending is sub-questions
  (`q=*/question.yaml`), and `notes.yaml`. A decompose run that leaves both
  sub-questions and a finding keeps the sub-questions; the finding is not
  addable to it, so the carry drops it. (A work run that leaves both endings
  still has neither carried.)
- No action may add a `CLAUDE.md` or `CLAUDE.local.md` (nor `need.yaml`).
  A run now starts in its own directory, so any such file at or above it
  would be loaded as instructions by the next run there.
- Each role definition's `ends-in:` frontmatter is held equal to the write
  set of its action (without `notes`) by
  `packages/ratchet/tests/test_definitions.py`.

> [!DRAFT] agent-authored 2026-12-15, unit 024
> (`measure2/process-trust.kb/2026-12-15-024-round-2-breaks-fixed.md`),
> vetoable. Also not addable, by any action: a path beneath a committed
> file (it would replace that file), and a name that is not UTF-8 (git
> would hold it, and every later read of the record would fail on it).
> And a run that adds more than 500 files or 4 MiB has all its additions
> dropped unread (`too-large`), so judging a run is bounded by its bound.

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
