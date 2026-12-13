# The first system that carries out the problem-solving process

> [!DRAFT] agent-authored 2026-12-13, 821bd063, vetoable. The owner accepted
> the artifact list ("continue"); the shapes below are the agent's.

The process is `problem-solving-process.kb/design.md`. This plan builds the
smallest system that can run it on one question, by hand, with every record
the full system would keep. Rule: a first version may skip an enforcement,
never a record. Each skipped enforcement is a row in
`questions/tripwires.yaml` with a command that says when it is outgrown.

No design doc holds the concrete shapes yet, so this file is their home until
the schemas and code exist; from then the schemas and code are, and this
section is deleted at close.

## Layout

```
measure2/
  packages/ratchet/            reads the record tree: lint, states, next action
  packages/tripwires/          runs a register of outgrown-when commands (built)
  questions/
    CLAUDE.md                  record shapes every role shares; nothing else
    tripwires.yaml             the register
    spend-limit.yaml           the limits, newest last
    q=<slug>/question.yaml     a question
      need.yaml                the owner's judgment that it is needed
      a=<slug>/answer.yaml     a proposed answer
        finding.yaml  check  result.json  verdict.yaml  notes.yaml
        run.<role>.<n>.yaml    one per run pointed at this directory
        q=<slug>/...           sub-questions the answer rests on
  .claude/agents/{propose,work,accept}.md
  .claude/must-read.kb/when/driving-the-questions-tree.md
```

A question directory holds only its records and `a=` directories; an answer
directory holds its records and `q=` directories. Every record is written
once, by one role, and never edited.

## Records

| file | written by | fields |
|---|---|---|
| `question.yaml` | whoever poses it | `question`; `result-form` (what a result looks like; null means the question is underdefined); `givens`; `budget-minutes` (default 30) |
| `need.yaml` | owner or surrogate | `needed` (bool), `by`, `words`, `at` |
| `answer.yaml` | propose | `claim`, `approach`, `givens` |
| `finding.yaml` | work | `finding`: `supported` or `refuted`; `summary` |
| `check` | work | executable; run from its own directory; exits 0 iff the finding follows from the givens and `result.json`; under 60 s |
| `result.json` | work | the data the check reads; any shape |
| `verdict.yaml` | accept | `verdict`: `accepted` or `broken`; `check-exit` (from the acceptor's own rerun); `tried` (list: each attempt to break it); `evidence` |
| `notes.yaml` | any role | list of strings: things noticed that the question did not ask |
| `run.<role>.<n>.yaml` | the launcher, via `ratchet record-run` | `role`, `agent`, `started`, `ended`, `minutes`, `tokens`, `budget-minutes` |
| `spend-limit.yaml` | owner (first row: agent draft) | list of `{tokens, by, at, ground}`; the last row is in force |

A given is one of `{path, commit}` (a file at a fixed commit),
`{answer: <repo-relative a= directory>}` (an accepted answer), or
`{ruling, by: owner|surrogate, at}`.

## Derived, never stored

Answer state, first match:

| state | when |
|---|---|
| broken | `verdict: broken` |
| holds | `verdict: accepted`, `finding: supported` |
| fails | `verdict: accepted`, `finding: refuted` |
| worked | `finding.yaml`, no verdict |
| decomposed | no finding, has `q=` children |
| proposed | otherwise |

A question is answered iff one of its answers holds. An answer is live while
proposed, decomposed or worked.

Next actions, in this order across the tree: accept (a worked answer);
compose (a decomposed answer whose sub-questions are all answered; done by
the work role); work (a proposed answer); propose (an unanswered question
with no live answer). Nothing is listed beneath an answered question or a
holding, failing or broken answer.

## Lint

- every record validates against its schema;
- `q=` and `a=` alternate, roots are `q=`, and no other directories exist;
- `finding.yaml` requires an executable `check` and a `result.json`;
- an answer to an underdefined question (`result-form: null`) has a finding
  only if it has `q=` children;
- `verdict.yaml` requires a `finding.yaml`, a work run and an accept run, and
  no `agent` appears in both roles;
- a `{path, commit}` given resolves (`git cat-file -e <commit>:<path>`); an
  `{answer}` given names a directory whose answer holds.

## Command line

`ratchet [--root DIR]` (default `./questions`), JSON lines on stdout:

| subcommand | prints | exits nonzero when |
|---|---|---|
| `lint` | one line per error | any error |
| `status` | one line per question and answer: path, state | never |
| `next` | one line per action: `action`, `role`, `path`, in order | never |
| `checks` | reruns every `check`: path, exit, seconds | a check's exit disagrees with a holding or failing answer |
| `runs` | one line per run record | never |
| `spend` | `limit`, `spent`, `remaining` (tokens) | spent ≥ limit, or no limit |
| `edits-after-acceptance` | records changed in git after their answer's verdict commit | any found |
| `record-run DIR --role R --agent ID --started T --minutes M --tokens N` | the path written (next free `<n>`; `budget-minutes` from the governing question) | DIR is not a `q=` or `a=` directory |

## Roles

Each is one bounded run with a fixed view and one kind of output.

- propose: sees one question and its givens; writes `a=` directories, each
  with `answer.yaml`. Proposes a decomposition when the question is
  underdefined or too big for its budget.
- work: sees one answer, its question and givens, and (to compose) the
  holding answers of its sub-questions. Either writes `finding.yaml`, `check`,
  `result.json`, or poses `q=` sub-questions and exits. Reports a refutation
  as readily as a support.
- accept: sees the question, givens, answer and finding; never the worker's
  transcript. Reruns the check, tries to break the finding, writes
  `verdict.yaml`.

The driver (a session, by hand) runs `ratchet spend` and `ratchet next`,
launches the first action, records the run, runs `ratchet lint`, commits, and
repeats. It never does a role's work itself.

## Scale

`SCALE_FOLLOWS_TRUST`, `SPEND_EARNED`
(`problem-solving-process.kb/design.kb/`): one run at a time; the first limit
is 500 000 tokens; only the owner raises it, on the record of answers that
hold and that the owner judged needed.

Tokens are what a run can be charged with; the scarce thing is the account's
weekly allowance, shared with every other session and counted per model.
`claude-usage-rate --since WHEN` reports the pace since WHEN. So the driver
runs it before each launch, with WHEN its own first launch (the whole-week
pace also counts every other session), and launches nothing while any line
projects over 100% at reset: that is a question for the owner. Role agents name a model below the driver's, since
the top model's allowance is the tightest.

## Units

Handoffs: [`first-system.kb/`](first-system.kb/CLAUDE.md).

Wave 1
- [x] [ratchet package](first-system.kb/2026-12-13-000-ratchet-package.md)

Wave 2 (consumes the schemas and command line of wave 1)
- [ ] [role and driver instructions, tripwire register, spend limit](first-system.kb/2026-12-13-001-role-and-driver-instructions.md)
- [x] [the first question, seeded from `measure/`](first-system.kb/2026-12-13-002-first-question.md)

Then the coordinator drives the first question to a verdict by hand.

## Success

`ratchet lint` passes on a tree in which one real question has an answer
with a verdict, written by three separate runs, each with a run record; and
`tripwires questions/tripwires.yaml` runs every row.
